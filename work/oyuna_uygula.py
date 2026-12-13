import json
import os
import re
import sys
import glob

sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB, norm

PARCALAR_KLASOR = r"C:\Users\harun\dev\pnati-tr\work\parcalar"
CEVRILENLER_KLASOR = r"C:\Users\harun\dev\pnati-tr\work\cevrilenler"
EXTRACT_LANDB = r"C:\Users\harun\dev\pnati-tr\remaster\extract\landb"
BUILD_LANDB = r"C:\Users\harun\dev\pnati-tr\remaster\build\landb"
OYUN_LANDB = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"

def oku_json(yol):
    with open(yol, "r", encoding="utf-8") as f:
        return json.load(f)

def yaz_json(yol, veri):
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)

def main():
    # 1. Tum ceviriX.json dosyalari birlestirilmeli: {orijinal: ceviri}
    cesitli_tr = {}
    eslesen = 0
    for ad in sorted(os.listdir(CEVRILENLER_KLASOR)):
        m = re.match(r"c?eviri_?(\d+)\.json", ad)
        if not m:
            continue
        dosya_yolu = os.path.join(CEVRILENLER_KLASOR, ad)
        veri = oku_json(dosya_yolu)
        for g in veri.get("veri", []):
            orijinal = g.get("orijinal", "")
            ceviri = g.get("cevirisi", "")
            if orijinal and ceviri:
                cesitli_tr[orijinal] = ceviri
                eslesen += 1

    print(f"Toplam benzersiz ceviri anahtari: {len(cesitli_tr)} (tum girdiler sayisi: {eslesen})")

    # 2. Extract landb dosyalari tara ve ceviri uygula
    os.makedirs(BUILD_LANDB, exist_ok=True)

    landb_dosyalari = sorted(glob.glob(os.path.join(EXTRACT_LANDB, "*.landb")))
    print(f"Islenecek landb dosya sayisi: {len(landb_dosyalari)}")

    toplam_degisiklik = 0
    for landb_yolu in landb_dosyalari:
        dosya_adi = os.path.basename(landb_yolu)
        data = open(landb_yolu, "rb").read()
        db = LangDB(data)

        done, missing = db.apply(cesitli_tr)

        # Speaker (buyuk harfli UI basliklari) icin de dene
        tr_lc = {norm(k).lower(): v for k, v in cesitli_tr.items()}
        for st in db.strings:
            if st.kind != "speaker":
                continue
            k = norm(st.text).lower()
            if k in tr_lc and tr_lc[k] != st.text:
                try:
                    db.set_text(st, tr_lc[k])
                    done += 1
                except ValueError:
                    pass

        # Build klasorune yaz
        cikti_yolu = os.path.join(BUILD_LANDB, dosya_adi)
        open(cikti_yolu, "wb").write(db.bytes())
        toplam_degisiklik += done
        print(f"  {dosya_adi}: {done} satir cevirildi")

    print(f"\nToplam degisiklik: {toplam_degisiklik}")

    # 3. Build landb dosyalari oyun klasorune kopyala
    print(f"\nOyun klasorune kopyalaniyor: {OYUN_LANDB}")
    kopyalama = 0
    for dosya in os.listdir(BUILD_LANDB):
        if dosya.endswith(".landb"):
            src = os.path.join(BUILD_LANDB, dosya)
            dst = os.path.join(OYUN_LANDB, dosya)
            import shutil
            shutil.copy2(src, dst)
            kopyalama += 1
            print(f"  Kopyalandi: {dosya}")

    print(f"\nToplam kopyalama: {kopyalama}")
    print("\nTamamlandi! Oyun dosyalari guncellendi.")

if __name__ == "__main__":
    main()
