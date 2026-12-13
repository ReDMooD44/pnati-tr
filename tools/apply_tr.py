# -*- coding: utf-8 -*-
import sys, os, glob, json
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB

src = r"C:\Users\harun\dev\pnati-tr\extract\landb"
dst = r"C:\Users\harun\dev\pnati-tr\build\landb"
os.makedirs(dst, exist_ok=True)
tr = json.load(open(r"C:\Users\harun\dev\pnati-tr\work\ui_tr.json", encoding="utf-8"))
tr = {k: v for k, v in tr.items() if not k.startswith("_")}
print("ceviri girdisi: %d" % len(tr))

total = 0; unused = set(tr)
import shutil
for f in sorted(glob.glob(os.path.join(src, "*.landb"))):
    n = os.path.basename(f)
    db = LangDB(open(f, "rb").read())
    done, missing = db.apply(tr)
    unused &= missing
    out = os.path.join(dst, n)
    open(out, "wb").write(db.bytes())
    total += done
    if done:
        d2 = LangDB(open(out, "rb").read())
        bad = sum(1 for s in d2.strings if s.kind == "text" and d2.outer_of(s) is None)
        print("  %-42s %3d satir cevrildi  (yeniden ayristirma: %d dizgi, bozuk=%d)" % (
            n, done, len(d2.strings), bad))
print("\nTOPLAM %d satir cevrildi" % total)
if unused:
    print("\nHICBIR DOSYADA ESLESMEYEN %d anahtar:" % len(unused))
    for k in sorted(unused)[:25]: print("   ! " + k[:90])
