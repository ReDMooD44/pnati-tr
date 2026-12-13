import json
import os
import re
import sys

PARCALAR_KLASOR = r"C:\Users\harun\dev\pnati-tr\work\parcalar"
CEVRILENLER_KLASOR = r"C:\Users\harun\dev\pnati-tr\work\cevrilenler"

# Tag kalibi: {tag}, [...], %s, \n, \\n, %d, %f, %%
TAG_PATTERN = re.compile(r"\{[A-Za-z0-9_]+\}|\[[^\]]*\]|%[sdifgoxeE%]|\\n|\\t|\\r|\\\"|\\\\")

def etiketleri_bul(metin):
    if not metin:
        return set()
    return set(TAG_PATTERN.findall(metin))

def oku_json(yol):
    try:
        with open(yol, "r", encoding="utf-8") as f:
            return json.load(f), None
    except json.JSONDecodeError as e:
        return None, str(e)
    except Exception as e:
        return None, str(e)

def qa_parca(orijinal, cevrilen):
    hatalar = []
    guncellemeler = {}

    parca_no_o = orijinal.get("parca_no")
    parca_no_c = cevrilen.get("parca_no")
    if parca_no_o != parca_no_c:
        hatalar.append(f"parca_no eslesmiyor: {parca_no_o} vs {parca_no_c}")

    gs_o = orijinal.get("girdi_sayisi")
    gs_c = cevrilen.get("girdi_sayisi")
    if gs_o != gs_c:
        hatalar.append(f"girdi_sayisi eslesmiyor: {gs_o} vs {gs_c}")

    veri_o = orijinal.get("veri", [])
    veri_c = cevrilen.get("veri", [])

    if len(veri_o) != len(veri_c):
        hatalar.append(f"veri uzunlugu farkli: orijinal={len(veri_o)}, cevirilen={len(veri_c)}")
        return hatalar, guncellemeler, {"bos": [], "tag_eksik": []}

    bos_satirlar = []
    tag_eksik_satirlar = []

    for i, (g_o, g_c) in enumerate(zip(veri_o, veri_c)):
        satir_no = i + 1

        if g_o.get("no") != g_c.get("no"):
            hatalar.append(f"[{satir_no}] no eslesmiyor: {g_o.get('no')} vs {g_c.get('no')}")
            continue

        if g_o.get("orijinal") != g_c.get("orijinal"):
            hatalar.append(f"[{satir_no}] orijinal metin farkli: '{str(g_o.get('orijinal'))[:60]}...' vs '{str(g_c.get('orijinal'))[:60]}...'")
            continue

        etiket_o = etiketleri_bul(g_o.get("orijinal", ""))
        etiket_c = etiketleri_bul(g_c.get("cevirisi", ""))
        eksik = etiket_o - etiket_c
        if eksik:
            tag_eksik_satirlar.append({
                "satir": satir_no,
                "no": g_o.get("no"),
                "eksik_etiketler": sorted(eksik),
                "orijinal": g_o.get("orijinal", ""),
                "cevirisi": g_c.get("cevirisi", "")
            })

        ceviri = g_c.get("cevirisi", "")
        if ceviri is None or str(ceviri).strip() == "":
            bos_satirlar.append({
                "satir": satir_no,
                "no": g_o.get("no"),
                "orijinal": g_o.get("orijinal", ""),
                "kaynak_dosya": g_o.get("kaynak_dosya", ""),
                "konusmaci": g_o.get("konusmaci", "")
            })

        kaynak = g_o.get("kaynak_dosya", "")
        anahtar = g_o.get("orijinal", "")
        guncellemeler.setdefault(kaynak, {})[anahtar] = g_c.get("cevirisi", "")

    return hatalar, guncellemeler, {"bos": bos_satirlar, "tag_eksik": tag_eksik_satirlar}

def main():
    if not os.path.isdir(PARCALAR_KLASOR):
        print(f"HATA: Parcalar klasörü yok: {PARCALAR_KLASOR}")
        sys.exit(1)
    if not os.path.isdir(CEVRILENLER_KLASOR):
        print(f"HATA: Cevrilenler klasörü yok: {CEVRILENLER_KLASOR}")
        sys.exit(1)

    orijinal_dosyalari = sorted([f for f in os.listdir(PARCALAR_KLASOR) if f.endswith(".json")])
    print(f"Orijinal parca sayısı: {len(orijinal_dosyalari)}")

    # Dosya eslestirmesi: parca_01.json <-> ceviri1.json (caviri13.json da ceviri13 olarak sayilir)
    eslestirme = {}
    for orig in orijinal_dosyalari:
        m = re.match(r"parca_(\d+)\.json", orig)
        if not m:
            print(f"UYARI: Eslesemeyen orijinal dosya: {orig}")
            continue
        num = int(m.group(1))  # leading zero olmadan
        ceviri_dosya = None
        for ad in os.listdir(CEVRILENLER_KLASOR):
            m2 = re.match(r"c?eviri_?(\d+)\.json", ad)
            if m2 and int(m2.group(1)) == num:
                ceviri_dosya = ad
                break
        if ceviri_dosya:
            eslestirme[orig] = ceviri_dosya
        else:
            print(f"UYARI: {orig} icin cevirilen dosya bulunamadi (ceviri{num}.json)")

    print(f"Eslesen cift sayısı: {len(eslestirme)}")

    toplam_hata = 0
    toplam_guncelleme = 0
    tum_bos = []
    tum_tag_eksik = []
    islenen = 0

    for orig, cev in sorted(eslestirme.items()):
        orig_path = os.path.join(PARCALAR_KLASOR, orig)
        cev_path = os.path.join(CEVRILENLER_KLASOR, cev)

        orig_veri, orig_err = oku_json(orig_path)
        cev_veri, cev_err = oku_json(cev_path)

        if orig_err:
            print(f"HATA: {orig} (orijinal) JSON bozuk: {orig_err}")
            toplam_hata += 1
            continue
        if cev_err:
            print(f"HATA: {cev} (cevirilen) JSON bozuk: {cev_err}")
            toplam_hata += 1
            continue

        hatalar, guncellemeler, detaylar = qa_parca(orig_veri, cev_veri)

        if hatalar:
            print(f"\n=== {orig} <-> {cev} — QA HATALARI ===")
            for h in hatalar:
                print(f"  ! {h}")
            toplam_hata += len(hatalar)
            continue

        if detaylar["bos"]:
            print(f"\nBOS CEVIRI VAR: {orig} <-> {cev} ({len(detaylar['bos'])} satir)")
            for b in detaylar["bos"][:10]:
                print(f"    - no {b['no']} ({b['konusmaci']}): '{b['orijinal'][:80]}...'")
            if len(detaylar["bos"]) > 10:
                print(f"    ... ve {len(detaylar['bos'])-10} daha")
            tum_bos.extend(detaylar["bos"])

        if detaylar["tag_eksik"]:
            print(f"\nEKSIK ETIKET VAR: {orig} <-> {cev} ({len(detaylar['tag_eksik'])} satir)")
            for t in detaylar["tag_eksik"][:10]:
                print(f"    - no {t['no']}: eksik={t['eksik_etiketler']} | '{t['orijinal'][:60]}...' -> '{t['cevirisi'][:60]}...'")
            if len(detaylar["tag_eksik"]) > 10:
                print(f"    ... ve {len(detaylar['tag_eksik'])-10} daha")
            tum_tag_eksik.extend(detaylar["tag_eksik"])

        for kaynak, sozluk in guncellemeler.items():
            toplam_guncelleme += len(sozluk)

        islenen += 1
        print(f"OK: {orig} <-> {cev}")

    print(f"\n{'='*60}")
    print("QA SONUCLARI")
    print(f"{'='*60}")
    print(f"Islenen parca: {islenen}/{len(eslestirme)}")
    print(f"Toplam hata: {toplam_hata}")
    print(f"Toplam bos ceviri satir: {len(tum_bos)}")
    print(f"Toplam eksik etiket satir: {len(tum_tag_eksik)}")
    print(f"Toplam guncellenebilir ceviri: {toplam_guncelleme}")

    if toplam_hata > 0:
        print("\nQA BASARISIZ — hata var. Hiçbir dosya guncellenmedi.")
        sys.exit(1)
    else:
        print("\nQA BASARILI — tum parcalar gecti.")

if __name__ == "__main__":
    main()
