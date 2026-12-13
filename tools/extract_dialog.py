# -*- coding: utf-8 -*-
"""Tum dialog .landb dosyasindan benzersiz metinleri cikarip ceviri sablonu olusturur."""
import sys, io, os, glob, json
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
from landb import LangDB

src = r"C:\Users\harun\dev\pnati-tr\extract\landb"
out_json = r"C:\Users\harun\dev\pnati-tr\work\dialog_kaynak.json"

ui_prefix = "ui_"
out = {}
total = 0
for f in sorted(glob.glob(os.path.join(src, "*.landb"))):
    n = os.path.basename(f)
    if n.startswith(ui_prefix):
        continue
    db = LangDB(open(f, "rb").read())
    seen = []
    for s in db.strings:
        if s.kind == "text" and s.text not in seen:
            seen.append(s.text)
    if seen:
        out[n] = seen
        total += len(seen)

with open(out_json, "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)

print("Cikarilan dosya sayisi: %d" % len(out))
print("Toplam benzersiz satir: %d" % total)
for n, v in out.items():
    print("  %-45s %d" % (n, len(v)))
