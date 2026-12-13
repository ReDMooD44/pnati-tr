# Poker Night at the Inventory - Turkce yama kurulumu
#
# Yamali dosyalar Pack klasorune serbest dosya olarak birakilir; motor
# arsivdekilerin yerine bunlari okur. Oyunun kendi arsivlerine dokunulmaz.
# Daha once denenen arsiv yontemleri varsa temizlenir ve ana arsiv
# yedekten geri yazilir.

$ErrorActionPreference = "Stop"

# Yonetici degilsek kendimizi yukselt (UAC penceresi cikar)
$kimlik = [Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()
if (-not $kimlik.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Host "Yonetici izni gerekiyor, UAC penceresi aciliyor..." -ForegroundColor Yellow
    Start-Process powershell -Verb RunAs -ArgumentList `
        "-NoProfile", "-ExecutionPolicy", "Bypass", "-NoExit", "-File", "`"$PSCommandPath`""
    return
}

$pack  = "C:\Program Files (x86)\Poker Night At The Inventory\Pack"
$kaynak = "C:\Users\harun\dev\pnati-tr\build\patch"
$yedek = "C:\Users\harun\dev\pnati-tr\orijinal\1_CelebrityPoker_pc_data.ttarch"
$ana   = Join-Path $pack "1_CelebrityPoker_pc_data.ttarch"

if (-not (Test-Path $pack))   { Write-Host "Oyun klasoru bulunamadi: $pack" -ForegroundColor Red; exit 1 }
if (-not (Test-Path $kaynak)) { Write-Host "Yama klasoru bulunamadi: $kaynak" -ForegroundColor Red; exit 1 }
if (Get-Process -Name CelebrityPoker -ErrorAction SilentlyContinue) {
    Write-Host "Oyun acik. Once kapat, sonra tekrar calistir." -ForegroundColor Red; exit 1
}

# 1) Ana arsivi orijinaline dondur (onceki deneme onu degistirmis olabilir)
if (Test-Path $yedek) {
    $simdiki = (Get-FileHash $ana   -Algorithm MD5).Hash
    $dogru   = (Get-FileHash $yedek -Algorithm MD5).Hash
    if ($simdiki -ne $dogru) {
        Copy-Item $yedek $ana -Force
        Write-Host "Ana arsiv orijinaline geri yazildi." -ForegroundColor DarkGray
    }
}

# 2) Eski denemeleri temizle: serbest dosyalar ve 5_ arsivi
$temiz = 0
foreach ($d in Get-ChildItem $kaynak -File) {
    $y = Join-Path $pack $d.Name
    if (Test-Path $y) { Remove-Item $y -Force; $temiz++ }
}
$y5 = Join-Path $pack "5_CelebrityPoker_pc_tr.ttarch"
if (Test-Path $y5) { Remove-Item $y5 -Force; $temiz++ }
if ($temiz) { Write-Host "$temiz eski deneme dosyasi temizlendi." -ForegroundColor DarkGray }

# 3) Yama arsivini kur. Adi onemli: motor arsivleri alfabetik tarayip ilk
#    eslesmeyi kullaniyor; "0.ttarch" digerlerinden once geliyor.
$arsiv = "C:\Users\harun\dev\pnati-tr\build\0.ttarch"
if (-not (Test-Path $arsiv)) { Write-Host "Yama arsivi bulunamadi: $arsiv" -ForegroundColor Red; exit 1 }
Copy-Item $arsiv (Join-Path $pack "0.ttarch") -Force

Write-Host "Kuruldu: 0.ttarch (43 dosya)" -ForegroundColor Green
Write-Host "Geri almak icin: kaldir.ps1"
