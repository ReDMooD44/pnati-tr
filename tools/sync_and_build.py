import os, sys, glob, json, shutil
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB, norm

ui_path = r"work\ui_tr.json"
ui = json.load(open(ui_path, encoding="utf-8-sig"))

for fn in ["ceviri_eksik_1.json", "ceviri_eksik_2a.json", "ceviri_eksik_2b.json"]:
    p = os.path.join(r"work\cevrilenler", fn)
    if os.path.exists(p):
        ui.update(json.load(open(p, encoding="utf-8-sig")))

json.dump(ui, open(ui_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

os.system(r"python tools\apply_tr_remaster.py")

arch = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"
for f in glob.glob(r"work\tr_clean\*.landb"):
    shutil.copy2(f, os.path.join(arch, os.path.basename(f)))

def nq(s):
    return s.replace("\u2018","'").replace("\u2019","'").replace("\u201c",'"').replace("\u201d",'"').replace("\u2026","...").replace("\u2013","-").replace("\u2014","-")

tr_lc = {nq(norm(k)).lower() for k in ui if not k.startswith("_")}
missing = set()
for f in sorted(glob.glob(os.path.join(arch, "backup_english", "*.landb"))):
    db = LangDB(open(f, "rb").read())
    for st in db.strings:
        if st.kind in ("text", "speaker"):
            t = st.text.strip()
            if t and nq(norm(t)).lower() not in tr_lc:
                missing.add(t)

missing_sorted = sorted(missing)
json.dump(missing_sorted, open(r"work\eksik_ceviriler.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"\nTAMAM! Toplam sozluk: {len(ui)} | Kalan gercek eksik: {len(missing_sorted)}")
