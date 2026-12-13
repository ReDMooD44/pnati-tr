# -*- coding: utf-8 -*-
import sys, io, os, glob, json
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
from landb import LangDB

base = r"C:\Users\harun\dev\pnati-tr\remaster\extract\landb"
out = {}
for f in sorted(glob.glob(os.path.join(base, "ui_*.landb"))):
    n = os.path.basename(f)
    db = LangDB(open(f, "rb").read())
    seen = []
    for s in db.strings:
        if s.kind == "text" and s.text not in seen:
            seen.append(s.text)
    if seen:
        out[n] = seen
with open(r"C:\Users\harun\dev\pnati-tr\remaster\work\ui_kaynak.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
tot = 0
for n, v in out.items():
    print("### %s  (%d)" % (n, len(v))); tot += len(v)
    for t in v:
        print("   | " + t.replace("\n", "\n"))
print("\nTOPLAM %d benzersiz satir" % tot)
