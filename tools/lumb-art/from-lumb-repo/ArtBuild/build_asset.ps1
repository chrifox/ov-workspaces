param(
    [Parameter(Mandatory = $true, Position = 0)][string]$Name,
    [string]$Repo = (Get-Location).Path,
    [string]$Unity = "C:/Program Files/Unity/Hub/Editor/6000.6.9f1/Editor/Unity.exe"
)
$ErrorActionPreference = "Stop"
$manifestPath = Join-Path $PSScriptRoot "$Name/asset.json"
if (-not (Test-Path $manifestPath)) { Write-Host "FAIL: no manifest $manifestPath"; exit 2 }
$m = Get-Content $manifestPath -Raw | ConvertFrom-Json
$Repo = (Resolve-Path $Repo).Path
$buildDir = $m.buildDir
function Expand($s) { $s.Replace("{buildDir}", $buildDir) }

$lock = Join-Path $Repo "Temp/UnityLockfile"
$open = $false
if (Test-Path $lock) {
    try { $fs = [System.IO.File]::Open($lock, "Open", "ReadWrite", "None"); $fs.Close() } catch { $open = $true }
}
$repoFwd = $Repo.Replace("\", "/")
$procs = Get-CimInstance Win32_Process -Filter "Name='Unity.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and $_.CommandLine.Replace("\", "/") -like "*$repoFwd*" -and $_.CommandLine -notmatch "-batchmode" }
if ($open -or $procs) { Write-Host "FAIL: the Unity editor has $Repo open. Close it and rerun."; exit 3 }

$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$shotDir = Join-Path $buildDir "shots/$stamp"
$logDir = Join-Path $buildDir "logs"
New-Item -ItemType Directory -Force $logDir | Out-Null
$results = New-Object System.Collections.ArrayList
$script:failed = $false

function Step($label, [scriptblock]$body) {
    if ($script:failed) { [void]$results.Add([pscustomobject]@{ Step = $label; Result = "SKIP"; Detail = "" }); return }
    try { $detail = & $body; $ok = $true } catch { $ok = $false; $detail = $_.Exception.Message }
    if ($ok) { [void]$results.Add([pscustomobject]@{ Step = $label; Result = "PASS"; Detail = "$detail" }) }
    else { $script:failed = $true; [void]$results.Add([pscustomobject]@{ Step = $label; Result = "FAIL"; Detail = "$detail" }) }
}

function Run-Native($exe, $argList) {
    & $exe @argList | Out-Host
    if ($LASTEXITCODE -ne 0) { throw "$exe exited $LASTEXITCODE" }
}

function Run-Unity($label, $argList) {
    $log = Join-Path $logDir "$Name-$label-$stamp.log"
    $p = Start-Process -FilePath $Unity -ArgumentList (@("-batchmode", "-projectPath", "`"$Repo`"", "-logFile", "`"$log`"") + $argList) -Wait -PassThru
    if ($p.ExitCode -ne 0) { throw "Unity exited $($p.ExitCode), log $log" }
    $err = Select-String -Path $log -Pattern "error CS\d+|Compilation failed|Exception:" | Select-Object -First 1
    if ($err) { throw "Unity log error: $($err.Line.Trim()) (log $log)" }
}

Step "scene build" {
    Run-Native "unity-tools" @("run", $m.buildConfig)
    $fbx = Join-Path $buildDir $m.outputFbx
    if (-not (Test-Path $fbx)) { throw "missing $fbx" }
    $fbx
}
Step "textures" {
    Run-Native "python" @($m.textureScript, (Expand $m.textureDir), "$($m.textureSize)")
    $n = @(Get-ChildItem (Expand $m.textureDir) -Filter *.png).Count
    if ($n -eq 0) { throw "no PNGs written" }
    "$n PNGs"
}
Step "copy" {
    $dest = Join-Path $Repo $m.resourcesDir
    Copy-Item (Join-Path $buildDir $m.outputFbx) $dest -Force
    $texDest = Join-Path $dest "Textures"
    New-Item -ItemType Directory -Force $texDest | Out-Null
    Copy-Item (Join-Path (Expand $m.textureDir) "*.png") $texDest -Force
    "copied to $dest"
}
Step "materials" {
    Run-Unity "materials" @("-quit", "-executeMethod", $m.materialBuilder)
    "ok"
}
Step "shots" {
    Run-Unity "shots" @("-quit", "-executeMethod", $m.shotMethod, "-shotDir", "`"$shotDir`"")
    $pngs = @(Get-ChildItem $shotDir -Filter *.png -ErrorAction SilentlyContinue)
    if ($pngs.Count -eq 0) { throw "no shots in $shotDir" }
    ($pngs | ForEach-Object { $_.FullName }) -join "; "
}
Step "tests" {
    $xml = Join-Path $logDir "$Name-tests-$stamp.xml"
    $log = Join-Path $logDir "$Name-tests-$stamp.log"
    $p = Start-Process -FilePath $Unity -ArgumentList @("-batchmode", "-nographics", "-projectPath", "`"$Repo`"", "-runTests", "-testPlatform", "EditMode", "-testFilter", $m.testFilter, "-testResults", "`"$xml`"", "-logFile", "`"$log`"") -Wait -PassThru
    if (-not (Test-Path $xml)) { throw "no result file, Unity exited $($p.ExitCode)" }
    $r = ([xml](Get-Content $xml)).'test-run'
    if ($p.ExitCode -ne 0 -or [int]$r.failed -gt 0) { throw "failed=$($r.failed) exit=$($p.ExitCode) $xml" }
    "passed=$($r.passed)"
}

$results | Format-Table -AutoSize -Wrap | Out-Host
Write-Host "Shot dir: $shotDir"
if ($script:failed) { exit 1 }
exit 0
