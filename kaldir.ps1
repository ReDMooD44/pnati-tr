# Poker Night at the Inventory - Turkce yamayi kaldir
# Birakilan serbest dosyalari siler, ana arsivi yedekten geri yazar.

$ErrorActionPreference = "Stop"

# Yonetici degilsek kendimizi yukselt (UAC penceresi cikar)
$kimlik = [Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()
if (-not $kimlik.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Host "Yonetici izni gerekiyor, UAC penceresi aciliyor..." -ForegroundColor Yellow
    Start-Process powershell -Verb RunAs -ArgumentList `
        "-NoProfile", "-ExecutionPolicy", "Bypass", "-NoExit", "-File", "`"$PSCommandPath`""
    return
}

$pack   = "C:\Program Files (x86)\Poker Night At The Inventory\Pack"
$kaynak = "C:\Users\harun\dev\pnati-tr\build\patch"
$yedek  = "C:\Users\harun\dev\pnati-tr\orijinal\1_CelebrityPoker_pc_data.ttarch"
$ana    = Join-Path $pack "1_CelebrityPoker_pc_data.ttarch"

if (Get-Process -Name CelebrityPoker -ErrorAction SilentlyContinue) {
    Write-Host "Oyun acik. Once kapat, sonra tekrar calistir." -ForegroundColor Red; exit 1
}

$silinen = 0
if (Test-Path $kaynak) {
    foreach ($d in Get-ChildItem $kaynak -File) {
        $y = Join-Path $pack $d.Name
        if (Test-Path $y) { Remove-Item $y -Force; $silinen++ }
    }
}
foreach ($eski in @("5_CelebrityPoker_pc_tr.ttarch", "0.ttarch")) {
    $y = Join-Path $pack $eski
    if (Test-Path $y) { Remove-Item $y -Force; $silinen++ }
}
if (Test-Path $yedek) { Copy-Item $yedek $ana -Force }

Write-Host ("Yama kaldirildi ({0} dosya silindi), oyun ilk haline dondu." -f $silinen) -ForegroundColor Green
