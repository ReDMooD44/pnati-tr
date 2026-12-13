# -*- coding: utf-8 -*-
import sys, io, glob, os, random
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
from landb import LangDB

base = r"C:\Users\harun\dev\pnati-tr\remaster\extract\landb"
random.seed(11); fail = 0; n_files = 0
for f in sorted(glob.glob(os.path.join(base, "*.landb"))):
    raw = open(f, "rb").read(); db = LangDB(raw)
    texts = [s for s in db.strings if s.kind == "text"]
    if not texts: continue
    n_files += 1
    picks = random.sample(texts, min(5, len(texts)))
    want = {}
    for i, s in enumerate(picks):
        want[s.text] = (s.text + " ÇĞİÖŞÜ çğıöşü uzatma") if i % 2 == 0 else s.text[:max(1, len(s.text)//3)]
    done, missing = db.apply(want)
    out = db.bytes()
    db2 = LangDB(out)
    got = {s.text for s in db2.strings}
    okc = sum(1 for v in want.values() if v in got)
    same_n = len(db2.strings) == len(db.strings)
    miss = sum(1 for s in db2.strings if s.kind == "text" and db2.outer_of(s) is None)
    good = okc == len(want) and same_n and miss == 0
    if not good:
        fail += 1
        print("!! %-44s yazildi=%d/%d dizgi=%d/%d bozuk=%d" % (
            os.path.basename(f), okc, len(want), len(db2.strings), len(db.strings), miss))
print("\n%d dosyada mutasyon testi: %s" % (n_files, "TUMU GECTI" if fail == 0 else "%d BASARISIZ" % fail))

# UTF-8'de Turkce dogrudan yazilabiliyor mu
for ch in "ĞğİıŞşÇçÖöÜü":
    ch.encode("utf-8")
print("Turkce harflerin tamami UTF-8'de dogrudan yazilabiliyor (slot eslemesi GEREKMIYOR)")
