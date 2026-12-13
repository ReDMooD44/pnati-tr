import sys, glob, os, random
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB, u32

base = r"C:\Users\harun\dev\pnati-tr\extract\landb"
random.seed(7)
fail = 0
for f in sorted(glob.glob(os.path.join(base, "*.landb"))):
    raw = open(f, "rb").read()
    db = LangDB(raw)
    texts = [s for s in db.strings if s.kind == "text" and s.text != "<<ID"]
    if not texts: continue
    picks = random.sample(texts, min(5, len(texts)))
    want = {}
    for s in picks:
        # bir uzat bir kisalt
        want[s.text] = (s.text + " ÇÖĞÜŞİ uzatma testi") if len(want) % 2 == 0 else s.text[:max(1, len(s.text)//2)]
    n = db.apply(want)
    out = db.bytes()
    # yeniden ayristir
    db2 = LangDB(out)
    from landb import tr_decode
    t2 = {tr_decode(s.text) for s in db2.strings}
    okcount = sum(1 for v in want.values() if v in t2)
    # yapisal dogrulama: dizgi sayisi korunmali, container govdeyi asmamali
    same_n = len(db2.strings) == len(db.strings)
    v, csz = db2.verify()
    # her metnin dis bloku hala bulunabiliyor mu
    miss = sum(1 for s in db2.strings if s.kind == "text" and db2.outer_of(s) is None)
    good = (okcount == len(want)) and same_n and v and miss == 0
    if not good:
        fail += 1
        print("!! %-42s yazildi=%d/%d dizgi=%d/%d miss=%d" % (
            os.path.basename(f), okcount, len(want), len(db2.strings), len(db.strings), miss))
print("mutasyon testi:", "TUMU GECTI" if fail == 0 else "%d DOSYA BASARISIZ" % fail)

# kodlama kontrolu: cp1252'de olmayan harfler
for ch in "ĞğİıŞş":
    try: ch.encode("cp1252"); print(ch, "cp1252'de VAR")
    except UnicodeEncodeError: print(ch, "cp1252'de YOK -> slot eslemesi gerekli")
