# -*- coding: utf-8 -*-
import sys, io, glob, os
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
from landb import LangDB

base = r"C:\Users\harun\dev\pnati-tr\remaster\extract\landb"
ok = bad = 0; tot = {"asset":0,"speaker":0,"text":0}; uniq=set(); hi=set()
for f in sorted(glob.glob(os.path.join(base, "*.landb"))):
    n = os.path.basename(f); raw = open(f,"rb").read()
    try:
        db = LangDB(raw)
    except Exception as e:
        print("HATA %-44s %s" % (n, e)); bad += 1; continue
    same = db.bytes() == raw
    texts = [s for s in db.strings if s.kind == "text"]
    miss = sum(1 for s in texts if db.outer_of(s) is None)
    for s in db.strings:
        tot[s.kind] += 1
        if s.kind == "text":
            uniq.add(s.text)
            for b in s.text.encode("cp1252","replace"):
                if b > 127: hi.add(b)
    good = same and miss == 0
    ok += good; bad += (not good)
    print("%s %-44s %s dizgi=%-5d metin=%-5d dis_blok_yok=%d" % (
        "OK " if good else "!! ", n, db.fmt, len(db.strings), len(texts), miss))
print("\n%d OK, %d sorunlu" % (ok, bad))
print("dizgi turleri:", tot)
print("benzersiz metin: %d satir, %d karakter" % (len(uniq), sum(len(s) for s in uniq)))
print("127 ustu bayt kullanimi:", sorted(hi)[:20])
