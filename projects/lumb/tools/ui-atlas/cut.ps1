param([string]$Src,[string]$Spec,[string]$OutDir,[string]$Prefix,[string]$Contact)
Add-Type -AssemblyName System.Drawing
$bmp=[System.Drawing.Bitmap]::FromFile($Src)
New-Item -ItemType Directory -Force $OutDir | Out-Null
$items=Get-Content $Spec | Where-Object { $_ -and -not $_.StartsWith('#') }
$outs=@()
foreach($line in $items){
  $p=$line -split '\s+'
  $name=$p[0];$cx=[int]$p[1];$cy=[int]$p[2];$w=[int]$p[3];$h=[int]$p[4]
  $x0=$cx-[int]($w/2);$y0=$cy-[int]($h/2)
  $o=New-Object System.Drawing.Bitmap $w,$h,([System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
  for($y=0;$y -lt $h;$y++){for($x=0;$x -lt $w;$x++){
    $c=$bmp.GetPixel($x0+$x,$y0+$y)
    $m=[Math]::Max($c.R,[Math]::Max($c.G,$c.B))
    $a=[int][Math]::Min(255,[Math]::Max(0,($m-38)*255/110))
    if($a -gt 0){$k=255.0/[Math]::Max($m,1);$r=[Math]::Min(255,[int]($c.R*$k));$g=[Math]::Min(255,[int]($c.G*$k));$b=[Math]::Min(255,[int]($c.B*$k))}else{$r=0;$g=0;$b=0}
    $o.SetPixel($x,$y,[System.Drawing.Color]::FromArgb($a,$r,$g,$b))
  }}
  $o.Save((Join-Path $OutDir "$Prefix$name.png"),[System.Drawing.Imaging.ImageFormat]::Png)
  $outs+=,@($name,$o)
}
if($Contact){
  $cols=12;$cell=100;$rows=[Math]::Ceiling($outs.Count/$cols)
  $sheet=New-Object System.Drawing.Bitmap ($cols*$cell),($rows*$cell)
  $g=[System.Drawing.Graphics]::FromImage($sheet);$g.Clear([System.Drawing.Color]::FromArgb(70,70,74))
  $f=New-Object System.Drawing.Font 'Arial',7
  for($i=0;$i -lt $outs.Count;$i++){
    $cx=($i%$cols)*$cell;$cy=[Math]::Floor($i/$cols)*$cell
    $im=$outs[$i][1]
    $g.DrawImage($im,$cx+4,$cy+4,[Math]::Min($im.Width,92),[Math]::Min($im.Height,76))
    $g.DrawString($outs[$i][0],$f,[System.Drawing.Brushes]::White,$cx+2,$cy+84)
  }
  $sheet.Save($Contact);$g.Dispose();$sheet.Dispose()
}
$bmp.Dispose()
