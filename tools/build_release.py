import os, glob, shutil, zipfile

os.system(r"python tools\apply_tr_remaster.py")

rel_dir = r"release\pkg_temp"
if os.path.exists(rel_dir):
    shutil.rmtree(rel_dir)
tr_sub = os.path.join(rel_dir, "turkce_dosyalar")
os.makedirs(tr_sub, exist_ok=True)

for f in glob.glob(r"work\tr_clean\*.landb"):
    shutil.copy2(f, os.path.join(tr_sub, os.path.basename(f)))

for f in glob.glob(r"work\ui_textures\d3dtx_tr\*.d3dtx"):
    shutil.copy2(f, os.path.join(tr_sub, os.path.basename(f)))

bat_in = r"""@echo off
title Poker Night Remastered - Turkce Yama Kurulumu
set "ARCH="
for %%D in (C D E F G) do (
    if exist "%%D:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives\*.ttarch2" set "ARCH=%%D:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"
    if exist "%%D:\SteamLibrary\steamapps\common\Poker Night at the Inventory Remastered\Archives\*.ttarch2" set "ARCH=%%D:\SteamLibrary\steamapps\common\Poker Night at the Inventory Remastered\Archives"
)
if "%ARCH%"=="" (
    echo Oyun klasoru otomatik bulunamadi. Lutfen "Archives" klasor yolunu yapistirin:
    set /p "ARCH=Klasor Yolu: "
)
set "ARCH=%ARCH:"=%"
if not exist "%ARCH%\*.ttarch2" (
    echo [HATA] Belirtilen klasorde oyun dosyalari ^(.ttarch2^) bulunamadi!
    pause
    exit /b 1
)
if not exist "%ARCH%\backup_english" (
    mkdir "%ARCH%\backup_english"
    if exist "%ARCH%\*.landb" copy /Y "%ARCH%\*.landb" "%ARCH%\backup_english\" >nul
    for %%F in ("%~dp0turkce_dosyalar\*.d3dtx") do (
        if exist "%ARCH%\%%~nxF" copy /Y "%ARCH%\%%~nxF" "%ARCH%\backup_english\" >nul
    )
)
copy /Y "%~dp0turkce_dosyalar\*.landb" "%ARCH%\" >nul
copy /Y "%~dp0turkce_dosyalar\*.d3dtx" "%ARCH%\" >nul
echo [BASARILI] Turkce yama (.landb ve .d3dtx) kuruldu! Iyi oyunlar!
pause
"""

bat_out = r"""@echo off
title Poker Night Remastered - Yamayi Kaldir
set "ARCH="
for %%D in (C D E F G) do (
    if exist "%%D:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives\*.ttarch2" set "ARCH=%%D:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"
    if exist "%%D:\SteamLibrary\steamapps\common\Poker Night at the Inventory Remastered\Archives\*.ttarch2" set "ARCH=%%D:\SteamLibrary\steamapps\common\Poker Night at the Inventory Remastered\Archives"
)
if "%ARCH%"=="" (
    echo Oyun klasoru otomatik bulunamadi. Lutfen "Archives" klasor yolunu yapistirin:
    set /p "ARCH=Klasor Yolu: "
)
set "ARCH=%ARCH:"=%"
if not exist "%ARCH%\*.ttarch2" (
    echo [HATA] Belirtilen klasorde oyun dosyalari bulunamadi!
    pause
    exit /b 1
)
for %%F in ("%~dp0turkce_dosyalar\*.landb") do (
    if exist "%ARCH%\%%~nxF" del /F /Q "%ARCH%\%%~nxF" >nul
)
for %%F in ("%~dp0turkce_dosyalar\*.d3dtx") do (
    if exist "%ARCH%\%%~nxF" del /F /Q "%ARCH%\%%~nxF" >nul
)
if exist "%ARCH%\backup_english\*.landb" (
    copy /Y "%ARCH%\backup_english\*.landb" "%ARCH%\" >nul
)
if exist "%ARCH%\backup_english\*.d3dtx" (
    copy /Y "%ARCH%\backup_english\*.d3dtx" "%ARCH%\" >nul
)
echo [BASARILI] Turkce yama kaldirildi, oyun orijinal haline dondu.
pause
"""

with open(os.path.join(rel_dir, "Yama_Kur.bat"), "w", encoding="utf-8") as f:
    f.write(bat_in)
with open(os.path.join(rel_dir, "Yamayi_Kaldir.bat"), "w", encoding="utf-8") as f:
    f.write(bat_out)
with open(os.path.join(rel_dir, "BENI_OKU.txt"), "w", encoding="utf-8") as f:
    f.write("1. Yama_Kur.bat dosyasina cift tiklayin.\n2. Kaldirmak icin Yamayi_Kaldir.bat dosyasini calistirin.\n")

zip_path = r"release\PokerNightRemastered_TR_v1.0.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, _, files in os.walk(rel_dir):
        for file in files:
            fp = os.path.join(root, file)
            zf.write(fp, os.path.relpath(fp, rel_dir))

shutil.rmtree(rel_dir)
print("GUNCEL ZIP HAZIR:", zip_path)
