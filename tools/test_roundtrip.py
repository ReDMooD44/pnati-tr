import sys, glob, os
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB

base = r"C:\Users\harun\dev\pnati-tr\extract\landb"
ok = bad = 0
tot = {"asset":0,"speaker":0,"text":0}
for f in sorted(glob.glob(os.path.join(base, "*.landb"))):
    raw = open(f, "rb").read()
    try:
        db = LangDB(raw)
    except Exception as e:
        print("HATA  %-42s %s" % (os.path.basename(f), e)); bad += 1; continue
    # 1) degistirmeden yaz -> ayni mi?
    same = db.bytes() == raw
    for s in db.strings: tot[s.kind] += 1
    # 2) her metnin dis bloku bulunabiliyor mu?
    texts = [s for s in db.strings if s.kind == "text"]
    missing = sum(1 for s in texts if db.outer_of(s) is None)
    v, csz = db.verify()
    flag = "OK " if (same and missing == 0 and v) else "!! "
    if same and missing == 0 and v: ok += 1
    else: bad += 1
    print("%s%-42s dizgi=%-5d metin=%-5d dis_blok_yok=%-3d container=%d" % (
        flag, os.path.basename(f), len(db.strings), len(texts), missing, csz))
print("\n%d dosya OK, %d sorunlu" % (ok, bad))
print("dizgi turleri:", tot)
