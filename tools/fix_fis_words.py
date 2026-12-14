# -*- coding: utf-8 -*-
import os, sys, glob, json, re, shutil

ui_path = r"work\ui_tr.json"
ui = json.load(open(ui_path, encoding="utf-8-sig"))

def replace_fis_token(m):
    w = m.group(0)
    cap = w[0].isupper()
    suf = m.group(1).lower()
    suf_map = {
        "": "",
        "lar": "ler", "ları": "leri", "lari": "leri",
        "ların": "lerin", "larin": "lerin",
        "lara": "lere", "lardan": "lerden", "larda": "lerde",
        "ı": "i", "i": "i",
        "ını": "ini", "ini": "ini",
        "ının": "inin", "inin": "inin",
        "ına": "ine", "ine": "ine",
        "ından": "inden", "inden": "inden",
        "ında": "inde", "inde": "inde",
        "ımız": "imiz", "imiz": "imiz",
        "ınız": "iniz", "iniz": "iniz",
    }
    mapped_suf = suf_map.get(suf, suf.replace("a", "e").replace("ı", "i"))
    return ("Fiş" if cap else "fiş") + mapped_suf

degisen = 0
for k, v in list(ui.items()):
    if k.startswith("_"):
        continue
    nv = v
    nv = re.sub(r"\b[Ff][ıi][şs][çc][ıi]k\s+[Ff][ıi][şs][çc][ıi]k\b", "fişler", nv)
    nv = re.sub(r"\b[Ff][ıi][şs][çc][ıi][kğ]([a-zçğıöşü]*)\b", replace_fis_token, nv)
    if "chip" in k.lower():
        nv = re.sub(r"\b(?:[Ff][ıi][şs]t?[ıi][kğ]?|[Çç][ıi]t)([a-zçğıöşü]*)\b", replace_fis_token, nv)
    nv = re.sub(r"\bÇIKIŞ\b", "AYRIL", nv)
    nv = re.sub(r"\bÇıkış\b", "Ayrıl", nv)
    nv = re.sub(r"\bçıkış([a-zçğıöşü]*)\b", r"ayrılış\1", nv)

    if nv != v:
        ui[k] = nv
        degisen += 1
        print(f"[DUZELTILDI] {nv}")

json.dump(ui, open(ui_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"\nGuncellenen satir: {degisen}")

os.system(r"python tools\apply_tr_remaster.py")

arch_150 = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"
for f in glob.glob(r"work\tr_clean\*.landb"):
    shutil.copy2(f, os.path.join(arch_150, os.path.basename(f)))
print("v1.5.0 Archives klasoru guncellendi.")

if os.path.exists(r"tools\build_release.py"):
    os.system(r"python tools\build_release.py")
