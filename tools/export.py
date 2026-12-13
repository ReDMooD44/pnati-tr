# -*- coding: utf-8 -*-
import sys, os, glob, json
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB, tr_decode

base = r"C:\Users\harun\dev\pnati-tr\extract\landb"
names = sys.argv[1:] if len(sys.argv) > 1 else None
out = {}
for f in sorted(glob.glob(os.path.join(base, "*.landb"))):
    n = os.path.basename(f)
    if names and not any(k in n for k in names): continue
    db = LangDB(open(f, "rb").read())
    seen = []
    for s in db.strings:
        if s.kind == "text" and s.text not in seen:
            seen.append(s.text)
    if seen: out[n] = seen
tot = sum(len(v) for v in out.values())
with open(r"C:\Users\harun\dev\pnati-tr\work\ui_kaynak.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
for n, v in out.items():
    print("### %s  (%d benzersiz)" % (n, len(v)))
    for t in v: print("   | " + t.replace("\n", "\n"))
print("\nTOPLAM %d" % tot)
