param(
    [Parameter(Mandatory = $true)][string]$Report,
    [string]$Project = 'lumb',
    [string]$Workspace = $(if ($env:OV_WORKSPACE) { $env:OV_WORKSPACE } else { Join-Path $HOME 'ov-workspace' }),
    [int]$Cap = 10,
    [switch]$Apply
)

$ErrorActionPreference = 'Stop'
$MaxTitle = 85
$MarkerName = 'playtest-fingerprint'
$ClosedStates = @('closed', 'done')
$ExcerptErrors = 3

function Get-Fingerprint([string]$Source) {
    $sha = [System.Security.Cryptography.SHA1]::Create()
    $bytes = $sha.ComputeHash([System.Text.Encoding]::UTF8.GetBytes($Source))
    'pt-' + (-join ($bytes[0..5] | ForEach-Object { $_.ToString('x2') }))
}

# Windows PowerShell 5.1 passes arguments to ov unescaped, so a double quote or a trailing backslash would split the argument.
function Format-Arg([string]$Text) {
    ($Text -replace '"', "'") -replace '\\', '/'
}

function Limit-Text([string]$Text, [int]$Max) {
    $line = (($Text -split "`n")[0]).Trim()
    if ($line.Length -le $Max) { return $line }
    $line.Substring(0, $Max - 3) + '...'
}

function Format-Stamp($State, $Seed) {
    $flags = if ($State.flags) { $State.flags -join ', ' } else { 'none' }
    $deeds = if ($State.deeds) { $State.deeds -join ', ' } else { 'none' }
    @(
        "- Repro: seed $Seed; position ($($State.x), $($State.y), $($State.z)); game time $($State.time) s; scene $($State.scene)"
        "- Flags: $flags"
        "- Deeds: $deeds"
    )
}

function Get-ZoneExcerpt($Data, [string]$Zone) {
    $rows = @($Data.errors | Where-Object { $_.state.zone -eq $Zone } | Select-Object -First $ExcerptErrors)
    if ($rows.Count -eq 0) { return 'No errors or exceptions were logged in this zone.' }
    ($rows | ForEach-Object { "$($_.type) x$($_.count): $($_.message)" }) -join "`n"
}

function New-Body($Item, $Data) {
    $shot = if ($Item.Screenshot) { $Item.Screenshot } else { 'none' }
    $lines = @(
        'Found by the automated Ch1 playtest (Lumb.Playtest PlayMode run). UNVERIFIED: not triaged by a human; the bot or its check may be wrong. Confirm the symptom in the game or the report before fixing, and close the ticket if it is a bot artefact.'
        "${MarkerName}: $($Item.Fingerprint)"
        ''
        "- Zone: $($Item.Zone)"
        "- Check: $($Item.CheckId)"
        "- Symptom: $($Item.Symptom)"
    ) + (Format-Stamp $Item.State $Data.seed) + @(
        "- Screenshot: $shot"
        "- Run: started $($Data.startedUtc), Unity $($Data.unityVersion), report $Report"
        ''
        'Log excerpt:'
        $Item.Excerpt
    )
    $lines -join "`n"
}

function Get-Candidates($Data) {
    $items = @()
    foreach ($zone in @($Data.zones)) {
        if ($null -eq $zone -or $zone.status -eq 'pass') { continue }
        $kind = if ($zone.softLock) { 'softlock' } else { 'check' }
        $label = if ($zone.softLock) { 'soft-lock' } else { 'failed' }
        $items += [pscustomobject]@{
            Fingerprint = Get-Fingerprint "$kind|$($zone.checkId)"
            Title       = Limit-Text "$($zone.checkId) ${label}: $($zone.measured)" $MaxTitle
            Zone        = $zone.zone
            CheckId     = $zone.checkId
            Symptom     = $zone.measured
            State       = $zone.state
            Screenshot  = $zone.screenshot
            Excerpt     = Get-ZoneExcerpt $Data $zone.zone
            Criteria    = "$($zone.checkId) passes in the Lumb.Playtest PlayMode run"
        }
    }
    foreach ($err in @($Data.errors | Where-Object { $_ } | Sort-Object -Property count -Descending)) {
        $items += [pscustomobject]@{
            Fingerprint = Get-Fingerprint "error|$($err.key)"
            Title       = Limit-Text "$($err.type) in $($err.state.zone): $($err.message)" $MaxTitle
            Zone        = $err.state.zone
            CheckId     = 'log-error'
            Symptom     = "$($err.type) logged $($err.count) time(s): $(Limit-Text $err.message 200)"
            State       = $err.state
            Screenshot  = ''
            Excerpt     = "$($err.message)`n$($err.stack)"
            Criteria    = "This error no longer appears in PlaytestReport.json for a $($err.state.zone) run"
        }
    }
    $items
}

function Get-KnownFingerprints {
    $known = @{}
    $dir = Join-Path $Workspace "projects/$Project/tickets"
    if (-not (Test-Path -LiteralPath $dir)) { throw "no tickets folder at $dir" }
    foreach ($file in Get-ChildItem -LiteralPath $dir -Filter '*.md') {
        $text = Get-Content -Raw -LiteralPath $file.FullName
        $found = [regex]::Matches($text, "${MarkerName}: (pt-[0-9a-f]{12})")
        if ($found.Count -eq 0) { continue }
        $status = [regex]::Match($text, '(?m)^status\s*=\s*"([^"]*)"').Groups[1].Value
        if ($ClosedStates -contains $status) { continue }
        foreach ($hit in $found) { $known[$hit.Groups[1].Value] = "$($file.BaseName) ($status)" }
    }
    $known
}

function New-Overflow($Rest, $Data) {
    $lines = @(
        "The automated Ch1 playtest run started $($Data.startedUtc) found more new failures than the per-run cap of $Cap. The rest are listed here, one line each, so they are tracked without flooding the board."
        ''
    )
    foreach ($item in $Rest) { $lines += "- $($item.Title) [zone $($item.Zone), check $($item.CheckId)] ${MarkerName}: $($item.Fingerprint)" }
    $lines += @('', "Full details for every line are in $Report.")
    [pscustomobject]@{
        Title    = "Playtest overflow: $($Rest.Count) more failures beyond the cap of $Cap"
        Body     = $lines -join "`n"
        Criteria = 'Every failure listed in the body is fixed or has its own ticket'
    }
}

function Submit-Ticket($Ticket) {
    $title = Format-Arg "[unverified] $($Ticket.Title)"
    $body = Format-Arg $Ticket.Body
    $criteria = Format-Arg $Ticket.Criteria
    if (-not $Apply) {
        Write-Output "WOULD CREATE (draft, no milestone): $title"
        Write-Output "  ov new -p $Project --milestone none --label toaster --change fix --title <title> --summary <title> --criteria `"$criteria`" -m <body>"
        Write-Output (($body -split "`n" | ForEach-Object { "  | $_" }) -join "`n")
        return
    }
    $id = & ov new -p $Project --milestone none --label toaster --change fix --title $title --summary $title --criteria $criteria -m $body
    if ($LASTEXITCODE -ne 0) { throw "ov new failed for '$title'" }
    Write-Output "CREATED $id (draft, no milestone): $title"
}

if (-not (Test-Path -LiteralPath $Report)) { throw "no report at ${Report}: the Unity run did not write one, see its log" }
$data = Get-Content -Raw -LiteralPath $Report | ConvertFrom-Json
$known = Get-KnownFingerprints
$fresh = @()
$seen = @{}
foreach ($item in @(Get-Candidates $data)) {
    if ($seen.ContainsKey($item.Fingerprint)) { continue }
    $seen[$item.Fingerprint] = $true
    if ($known.ContainsKey($item.Fingerprint)) {
        Write-Output "SKIP $($item.Fingerprint): already tracked by $($known[$item.Fingerprint]): $($item.Title)"
        continue
    }
    $fresh += $item
}

$single = @($fresh | Select-Object -First $Cap)
$rest = @($fresh | Select-Object -Skip $Cap)
foreach ($item in $single) {
    Submit-Ticket ([pscustomobject]@{ Title = $item.Title; Body = (New-Body $item $data); Criteria = $item.Criteria })
}
if ($rest.Count -gt 0) { Submit-Ticket (New-Overflow $rest $data) }

$mode = if ($Apply) { 'filed' } else { 'dry run, nothing filed' }
Write-Output "playtest tickets: $($single.Count) single, $($rest.Count) rolled into overflow, $($seen.Count - $fresh.Count) skipped as duplicates ($mode)"
