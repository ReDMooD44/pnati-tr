# -*- coding: utf-8 -*-
import sys, io, os, glob, json, shutil
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
from landb import LangDB, norm

# 6 Turkce harfi ASCII'ye donustur (oyun Unicode >255'i gostermiyor: Ğ, İ, Ş, ğ, ı, ş)
ASCII_MAP = {
    "Ğ": "G", "ğ": "g",
    "İ": "I", "ı": "i",
    "Ş": "S", "ş": "s",
}

def to_ascii(s):
    for a, b in ASCII_MAP.items():
        s = s.replace(a, b)
    return s

src = r"C:\Users\harun\dev\pnati-tr\remaster\extract\landb"
dst = r"C:\Users\harun\dev\pnati-tr\remaster\build\landb"
os.makedirs(dst, exist_ok=True)
tr = json.load(open(r"C:\Users\harun\dev\pnati-tr\remaster\work\ui_tr.json", encoding="utf-8"))
tr = {k: v for k, v in tr.items() if not k.startswith("_")}
# Ceviri degerlerini ASCII'ye donustur (c, C, o, O, u, U UTF-8 olarak kalir)
tr = {k: to_ascii(v) for k, v in tr.items()}
print("ceviri girdisi: %d" % len(tr))

# Harf duyarsiz eslestirme icin anahtarlari kucult
tr_lc = {norm(k).lower(): v for k, v in tr.items()}

total = 0; unused = set(tr)
for f in sorted(glob.glob(os.path.join(src, "*.landb"))):
    n = os.path.basename(f)
    db = LangDB(open(f, "rb").read())
    done, missing = db.apply(tr)
    # Speaker (buyuk harfli UI) stringleri de cevir
    for st in db.strings:
        if st.kind != "speaker":
            continue
        k = norm(st.text).lower()
        if k in tr_lc and tr_lc[k] != st.text:
            try:
                db.set_text(st, tr_lc[k])
                done += 1
            except ValueError:
                pass  # dis blok bulunamadi -> atla
    unused &= missing
    out = os.path.join(dst, n)
    open(out, "wb").write(db.bytes())
    total += done
    if done:
        d2 = LangDB(open(out, "rb").read())
        bad = sum(1 for s in d2.strings if s.kind == "text" and d2.outer_of(s) is None)
        print("  %-40s %3d satir  (yeniden ayristirma: %d dizgi, bozuk=%d)" % (
            n, done, len(d2.strings), bad))
print("\nTOPLAM %d satir cevrildi" % total)
if unused:
    print("\nESLESMEYEN %d anahtar:" % len(unused))
    for k in sorted(unused)[:20]: print("   ! " + k[:95])
