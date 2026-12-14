import os, sys, glob, json, shutil, re
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB, norm, u32, put32

ui_path = r"work\ui_tr.json"
ui = json.load(open(ui_path, encoding="utf-8-sig"))

# 1) Pause ekranindaki tasmayi duzelt (38 karakterlik orijinale uygun 36 karakter)
pause_updated = []
for k in list(ui.keys()):
    if "game paused" in k.lower():
        ui[k] = "DURAKLATILDI. DEVAM ICIN BOSLUK BAS."
        pause_updated.append(k)

json.dump(ui, open(ui_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
os.system(r"python tools\apply_tr_remaster.py")

arch = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"
for f in glob.glob(r"work\tr_clean\*.landb"):
    shutil.copy2(f, os.path.join(arch, os.path.basename(f)))

# 2) Teshis raporu olustur
lines = []
lines.append("=== 1. PAUSE GUNCELLEMESI ===")
lines.append(f"Guncellenen anahtarlar: {pause_updated}\n")

lines.append("=== 2. WINSLOW GIRIS & SHOWDOWN KONTROLU ===")
for target in ["banter_english.landb", "host_english.landb", "showdown_english.landb", "max_english.landb"]:
    p_orig = os.path.join(arch, "backup_english", target)
    p_new = os.path.join(r"work\tr_clean", target)
    if not os.path.exists(p_orig):
        continue
    db_o = LangDB(open(p_orig, "rb").read())
    db_n = LangDB(open(p_new, "rb").read())
    lines.append(f"\n--- {target} (orig={len(db_o.d)}B, new={len(db_n.d)}B, strings={len(db_o.strings)}) ---")
    if target == "showdown_english.landb":
        for st in db_o.strings:
            lines.append(f"  [{st.kind}] @{st.off:06x} len={st.len}: {repr(st.text)}")
        raw_ascii = re.findall(b"[ -~]{4,}", db_o.d)
        lines.append(f"  Ham ASCII parcalar: {raw_ascii}")
    for st in db_o.strings:
        if any(w in st.text.lower() for w in ["enthusiast", "first timer", "back channels", "legion", "showdown", "wins with"]):
            lines.append(f"  ESLESME [{st.kind}] @{st.off:06x} blk={st.blk:06x} outer={db_o.outer_of(st)}: {repr(st.text[:70])}")

lines.append("\n=== 3. OUTER_OF HATALARI VE ATLANAN STRINGLER ===")
for f in sorted(glob.glob(os.path.join(arch, "backup_english", "*.landb"))):
    n = os.path.basename(f)
    db = LangDB(open(f, "rb").read())
    err_cnt = 0
    for st in db.strings:
        if st.kind not in ("text", "speaker"):
            lines.append(f"  [DIGER TUR: {st.kind}] {n}: {repr(st.text[:60])}")
        elif db.outer_of(st) is None:
            err_cnt += 1
            if err_cnt <= 5:
                lines.append(f"  [OUTER YOK] {n} @{st.blk:06x}: {repr(st.text[:60])}")
    if err_cnt > 0:
        lines.append(f"  -> {n} toplam outer_of=None sayisi: {err_cnt}")

lines.append("\n=== 4. CONTINUE / NEW GAME ARAMASI ===")
for f in sorted(glob.glob(os.path.join(arch, "backup_english", "*.landb"))):
    n = os.path.basename(f)
    db = LangDB(open(f, "rb").read())
    for st in db.strings:
        if any(w in st.text.lower() for w in ["continue", "new game", "resume"]):
            lines.append(f"  {n} [{st.kind}]: {repr(st.text)}")

lines.append("\n=== 5. TOOLS/LANDB.PY ICERIGI ===")
lines.append(open(r"tools\landb.py", encoding="utf-8").read())

out_txt = r"work\diag_rapor.txt"
open(out_txt, "w", encoding="utf-8").write("\n".join(lines))
print(f"\nTAMAM! Rapor olusturuldu: {out_txt}")
