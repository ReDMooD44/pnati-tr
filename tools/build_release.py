import os, glob, shutil, zipfile

os.system(r"python tools\apply_tr_remaster.py")
arch = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"
if os.path.exists(arch):
    for f in glob.glob(r"work\tr_clean\*.landb"):
        shutil.copy2(f, os.path.join(arch, os.path.basename(f)))

open("LICENSE", "w", encoding="utf-8").write("""MIT License

Copyright (c) 2026 Harun Akbulut (ReDMooD44)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
""")

open("README.md", "w", encoding="utf-8").write("""# Poker Night at the Inventory Remastered — Türkçe Yama (v1.0)

**Poker Night at the Inventory Remastered** (Skunkape Games, v1.5.0) için geliştirilmiş açık kaynaklı Türkçe yerelleştirme yamasıdır. Oyundaki **27 `.landb` metin dosyasının tamamı** (sansürlü ve sansürsüz tüm replikler, masa içi diyaloglar, sunucu anonsları, istatistikler ve jenerik metinleri) Türkçeleştirilmiştir.

## Kurulum (Oyuncular İçin)

1. **[Releases](https://github.com/ReDMooD44/pnati-tr/releases)** bölümünden **`PokerNightRemastered_TR_v1.0.zip`** dosyasını indirin ve bir klasöre çıkartın.
2. **`Yama_Kur.bat`** dosyasına çift tıklayın. Betik, oyunun `Archives` klasörünü otomatik bulur, orijinal dosyaları `Archives\\backup_english` içine yedekler ve Türkçe dosyaları kurar.
3. Oyunu tekrar İngilizce yapmak isterseniz **`Yamayi_Kaldir.bat`** dosyasını çalıştırın.

## Bilinen Sınırlamalar (v1.0)
- **Türkçe Karakterler:** Oyunun orijinal font atlasında `ğ, ş, ı, İ` karakterleri yer almadığı için kutucuk oluşmaması adına bu harfler `g, s, i, I` olarak işlenmiştir (`ö, ü, ç` harfleri desteklenir).
- **Ana Menü Görselleri:** Ana menüdeki *Continue* ve *New Game* butonları `.ttarch2` içindeki doku görselleri (`.d3dtx`) olduğu için v1.0 sürümünde orijinal bırakılmıştır.

## Lisans
[MIT Lisansı](LICENSE) altında açık kaynak topluluğuna armağan edilmiştir.
""")

rel_dir = r"release\pkg_temp"
tr_sub = os.path.join(rel_dir, "turkce_dosyalar")
os.makedirs(tr_sub, exist_ok=True)
for f in glob.glob(r"work\tr_clean\*.landb"):
    shutil.copy2(f, os.path.join(tr_sub, os.path.basename(f)))

open(os.path.join(rel_dir, "Yama_Kur.bat"), "w", encoding="utf-8").write("""@echo off
title Poker Night Remastered - Turkce Yama Kurulumu
set "ARCH=C:\\Program Files (x86)\\Steam\\steamapps\\common\\Poker Night at the Inventory Remastered\\Archives"
if not exist "%ARCH%\\host_english.landb" (
    echo Varsayilan Steam dizini bulunamadi. Lutfen "Archives" klasor yolunu yapistirin:
    set /p "ARCH=Klasor Yolu: "
)
set "ARCH=%ARCH:"=%"
if not exist "%ARCH%\\host_english.landb" (
    echo [HATA] Oyun dosyalari bulunamadi!
    pause
    exit /b 1
)
if not exist "%ARCH%\\backup_english" (
    mkdir "%ARCH%\\backup_english"
    copy /Y "%ARCH%\\*.landb" "%ARCH%\\backup_english\\" >nul
)
copy /Y "%~dp0turkce_dosyalar\\*.landb" "%ARCH%\\" >nul
echo [BASARILI] Turkce yama kuruldu! Iyi oyunlar!
pause
""")

open(os.path.join(rel_dir, "Yamayi_Kaldir.bat"), "w", encoding="utf-8").write("""@echo off
title Poker Night Remastered - Yamayi Kaldir
set "ARCH=C:\\Program Files (x86)\\Steam\\steamapps\\common\\Poker Night at the Inventory Remastered\\Archives"
if not exist "%ARCH%\\backup_english\\host_english.landb" (
    echo Yedek dizini bulunamadi. Lutfen "Archives" klasor yolunu yapistirin:
    set /p "ARCH=Klasor Yolu: "
)
set "ARCH=%ARCH:"=%"
if exist "%ARCH%\\backup_english\\host_english.landb" (
    copy /Y "%ARCH%\\backup_english\\*.landb" "%ARCH%\\" >nul
    echo [BASARILI] Oyun orijinal Ingilizce haline donduruldu.
) else (
    echo [HATA] Yedek dosyalar bulunamadi.
)
pause
""")

open(os.path.join(rel_dir, "BENI_OKU.txt"), "w", encoding="utf-8").write("""POKER NIGHT AT THE INVENTORY REMASTERED - TURKCE YAMA (v1.0)
GitHub: https://github.com/ReDMooD44/pnati-tr

1. "Yama_Kur.bat" dosyasina cift tiklayin (otomatik yedek alir ve kurar).
2. Oyunu tekrar Ingilizce yapmak icin "Yamayi_Kaldir.bat" dosyasini calistirin.
""")

zip_path = r"release\PokerNightRemastered_TR_v1.0.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, _, files in os.walk(rel_dir):
        for file in files:
            fp = os.path.join(root, file)
            zf.write(fp, os.path.relpath(fp, rel_dir))

shutil.rmtree(rel_dir)
print("TAMAM! Hazirlanan paket:", zip_path)
