# Export the PPTX to PDF and per-slide PNGs using desktop PowerPoint (COM).
# Usage: powershell -File export_deck.ps1
# Output: ../output/YENI_Ignite_Innovation_2026_Deck.pdf and ../output/render/slide-NN.png
$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$out = Join-Path (Split-Path -Parent $here) "output"
$pptx = Join-Path $out "YENI_Ignite_Innovation_2026_Deck.pptx"
$pdf = Join-Path $out "YENI_Ignite_Innovation_2026_Deck.pdf"
$render = Join-Path $out "render"
New-Item -ItemType Directory -Force $render | Out-Null
Get-ChildItem $render -Filter *.png | Remove-Item -Force

$app = New-Object -ComObject PowerPoint.Application
try {
    $pres = $app.Presentations.Open($pptx, $true, $false, $false)   # read-only, untitled=false, window=false
    $pres.SaveAs($pdf, 32)                                          # 32 = ppSaveAsPDF
    $i = 1
    foreach ($s in $pres.Slides) {
        $s.Export((Join-Path $render ("slide-{0:D2}.png" -f $i)), "PNG", 1600, 900)
        $i++
    }
    $pres.Close()
    Write-Output "exported $($i-1) slides"
} finally {
    # Quit only if no other presentation is open, so a deck the user has open stays open.
    if ($app.Presentations.Count -eq 0) { $app.Quit() }
}
