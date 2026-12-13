import json
import os
import re

PARCALAR_KLASOR = r"C:\Users\harun\dev\pnati-tr\work\parcalar"
CEVRILENLER_KLASOR = r"C:\Users\harun\dev\pnati-tr\work\cevrilenler"
SANSURSUZ_DOSYA = r"C:\Users\harun\dev\pnati-tr\work\sansursuz_duzenlenecek.json"

def oku_json(yol):
    with open(yol, "r", encoding="utf-8") as f:
        return json.load(f)

def yaz_json(yol, veri):
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)

def main():
    # Sansursuz duzenlenecek dosyayi oku
    sansursuz = oku_json(SANSURSUZ_DOSYA)
    girdiler = sansursuz["veri"]
    print(f"Toplam guncellenecek satir: {len(girdiler)}")

    # Tum ceviri dosylarini bellege al
    ceviri_cache = {}
    for ad in os.listdir(CEVRILENLER_KLASOR):
        m = re.match(r"c?eviri_?(\d+)\.json", ad)
        if m:
            num = int(m.group(1))
            yol = os.path.join(CEVRILENLER_KLASOR, ad)
            ceviri_cache[num] = (ad, oku_json(yol))

    guncelleme_sayisi = 0
    bulunamayan = []

    for g in girdiler:
        parca_no = g["parca_no"]
        no = g["no"]
        yeni_ceviri = g["mevcut_cevirisi"]

        if parca_no not in ceviri_cache:
            bulunamayan.append((parca_no, no, "dosya yok"))
            continue

        dosya_adi, veri = ceviri_cache[parca_no]
        veri_listesi = veri.get("veri", [])

        # no'ya gore bul (1-based)
        bulundu = False
        for item in veri_listesi:
            if item.get("no") == no:
                item["cevirisi"] = yeni_ceviri
                guncelleme_sayisi += 1
                bulundu = True
                break

        if not bulundu:
            bulunamayan.append((parca_no, no, "satir no yok"))

    # Degisiklikleri yaz
    for num, (dosya_adi, veri) in ceviri_cache.items():
        yaz_json(os.path.join(CEVRILENLER_KLASOR, dosya_adi), veri)

    print(f"\nGuncellenecek satir sayisi: {len(girdiler)}")
    print(f"Basarili guncelleme: {guncelleme_sayisi}")
    print(f"Bulunamayan: {len(bulunamayan)}")

    if bulunamayan:
        print("\nBulunamayan satirlar:")
        for p, n, neden in bulunamayan:
            print(f"  parca_no={p}, no={n}: {neden}")

if __name__ == "__main__":
    main()
