import json
import os
import re

PARCALAR_KLASOR = r"C:\Users\harun\dev\pnati-tr\work\parcalar"
CEVRILENLER_KLASOR = r"C:\Users\harun\dev\pnati-tr\work\cevrilenler"
CIKTI_DOSYA = r"C:\Users\harun\dev\pnati-tr\work\sansursuz_duzenlenecek.json"

# Yildiz (sansur) iceren kalip
YILDIZ_PATTERN = re.compile(r"\*")

def oku_json(yol):
    try:
        with open(yol, "r", encoding="utf-8") as f:
            return json.load(f), None
    except Exception as e:
        return None, str(e)

def main():
    if not os.path.isdir(PARCALAR_KLASOR):
        print(f"HATA: Parcalar klasörü yok: {PARCALAR_KLASOR}")
        return
    if not os.path.isdir(CEVRILENLER_KLASOR):
        print(f"HATA: Cevrilenler klasörü yok: {CEVRILENLER_KLASOR}")
        return

    orijinal_dosyalari = sorted([f for f in os.listdir(PARCALAR_KLASOR) if f.endswith(".json")])
    eslestirme = {}

    for orig in orijinal_dosyalari:
        m = re.match(r"parca_(\d+)\.json", orig)
        if not m:
            continue
        num = int(m.group(1))
        ceviri_dosya = None
        for ad in os.listdir(CEVRILENLER_KLASOR):
            m2 = re.match(r"c?eviri_?(\d+)\.json", ad)
            if m2 and int(m2.group(1)) == num:
                ceviri_dosya = ad
                break
        if ceviri_dosya:
            eslestirme[orig] = ceviri_dosya

    print(f"Eslesen cift sayisi: {len(eslestirme)}")

    sansursuz = []

    for orig, cev in sorted(eslestirme.items()):
        orig_path = os.path.join(PARCALAR_KLASOR, orig)
        cev_path = os.path.join(CEVRILENLER_KLASOR, cev)

        orig_veri, orig_err = oku_json(orig_path)
        cev_veri, cev_err = oku_json(cev_path)

        if orig_err or cev_err:
            print(f"HATA: {orig} <-> {cev} okunamadi: {orig_err or cev_err}")
            continue

        # parca_no aliniyor
        parca_no = orig_veri.get("parca_no", 0)

        veri_o = orig_veri.get("veri", [])
        veri_c = cev_veri.get("veri", [])

        for g_o, g_c in zip(veri_o, veri_c):
            no = g_o.get("no", 0)
            orijinal = g_o.get("orijinal", "")
            mevcut_cevirisi = g_c.get("cevirisi", "")

            # Orijinal veya cevirisinde yildiz var mi?
            if YILDIZ_PATTERN.search(orijinal) or YILDIZ_PATTERN.search(mevcut_cevirisi or ""):
                sansursuz.append({
                    "parca_no": parca_no,
                    "no": no,
                    "orijinal": orijinal,
                    "mevcut_cevirisi": mevcut_cevirisi
                })

    print(f"Toplam sansurlu/yildizli satir: {len(sansursuz)}")

    cikti = {
        "toplam_satir": len(sansursuz),
        "veri": sansursuz
    }

    with open(CIKTI_DOSYA, "w", encoding="utf-8") as f:
        json.dump(cikti, f, ensure_ascii=False, indent=2)

    print(f"Kaydedildi: {CIKTI_DOSYA}")

    # Ornek ilk 5
    for item in sansursuz[:5]:
        print(f"  parca_no={item['parca_no']}, no={item['no']} | {item['orijinal'][:80]}... || {item['mevcut_cevirisi'][:80]}...")

if __name__ == "__main__":
    main()
