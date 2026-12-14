# -*- coding: utf-8 -*-
import sys, io, os, glob, json
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
from landb import LangDB, norm, u32, put32

ASCII_MAP = {"Ğ": "G", "ğ": "g", "İ": "I", "ı": "i", "Ş": "S", "ş": "s"}
def to_ascii(s):
    for a, b in ASCII_MAP.items():
        s = s.replace(a, b)
    return s

def norm_quotes(s):
    s = s.replace("\u2018", "'").replace("\u2019", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2026", "...").replace("\u2013", "-").replace("\u2014", "-")
    return s

src = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives\backup_english"
dst = r"C:\Users\harun\dev\pnati-tr\work\tr_clean"
os.makedirs(dst, exist_ok=True)

tr = json.load(open(r"C:\Users\harun\dev\pnati-tr\work\ui_tr.json", encoding="utf-8-sig"))
tr = {k: v for k, v in tr.items() if not k.startswith("_")}
tr = {k: to_ascii(v) for k, v in tr.items()}
print("Ceviri girdisi: %d" % len(tr))

tr_lc = {norm_quotes(norm(k)).lower(): v for k, v in tr.items()}

# Oyun motorunun dahili karakter kimlikleri ASLA cevrilmemeli
SPEAKER_IDS = {
    "HOST", "MAX", "TYCHO", "STRONGBAD", "STRONG BAD",
    "HEAVY", "THE HEAVY", "PLAYER", "THE PLAYER", "ANNOUNCER"
}

def set_text_ascii(db, st, new_text):
    raw = new_text.encode("utf-8")
    delta = len(raw) - st.len
    if delta == 0:
        db.d[st.off:st.off + st.len] = raw
        st.text = new_text
        return True
    outer = db.outer_of(st)
    if outer is None:
        raise ValueError("dis blok bulunamadi @%06x" % st.blk)
    db.d[st.off:st.off + st.len] = raw
    put32(db.d, st.blk, st.len + 8 + delta)
    put32(db.d, st.blk + 4, st.len + delta)
    put32(db.d, outer, u32(db.d, outer) + delta)
    put32(db.d, db.container, u32(db.d, db.container) + delta)
    put32(db.d, 4, u32(db.d, 4) + delta)
    st.len += delta
    st.text = new_text
    db.strings = db._scan()
    return True

for f in sorted(glob.glob(os.path.join(src, "*.landb"))):
    n = os.path.basename(f)
    is_ui = n.startswith("ui_")
    db = LangDB(open(f, "rb").read())
    file_done = 0
    while True:
        changed = False
        for st in db.strings:
            if st.kind == "asset":
                continue
            if st.kind == "speaker":
                if not is_ui or st.text.strip().upper() in SPEAKER_IDS:
                    continue
            k = norm_quotes(norm(st.text)).lower()
            if k in tr_lc and tr_lc[k] != st.text:
                try:
                    if set_text_ascii(db, st, tr_lc[k]):
                        file_done += 1
                        changed = True
                        break
                except ValueError:
                    pass
        if not changed:
            break
    out = os.path.join(dst, n)
    open(out, "wb").write(db.bytes())
    print("%-40s %3d satir" % (n, file_done))

print("\nISLEM TAMAMLANDI")
