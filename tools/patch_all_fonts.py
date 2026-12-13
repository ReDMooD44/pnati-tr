import sys, glob, os, shutil
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from fontpatch import patch
src = r"C:\Users\harun\dev\pnati-tr\extract\font"
dst = r"C:\Users\harun\dev\pnati-tr\build\font"
os.makedirs(dst, exist_ok=True)
# El yazisi fontu; atlasta glif hucreleri birbirine girmis durumda, kaynak
# harfi kopyalarken komsu cizim de geliyor. Dokunmadan birakiyoruz: yalnizca
# ui_statistics_texthandwritten stilinde kullaniliyor.
SKIP = {"lazy_dog_36.font"}

ok = []; bad = []; skipped = []
for p in sorted(glob.glob(os.path.join(src, "*.font"))):
    n = os.path.basename(p); o = os.path.join(dst, n)
    if n in SKIP:
        shutil.copyfile(p, o)
        print("--  %-34s atlandi (hucreler cakisik), orijinal kopyalandi" % n)
        skipped.append(n); continue
    try:
        f, nb, sk = patch(p, o)
        same = os.path.getsize(p) == os.path.getsize(o)
        print("OK  %-34s blok=%-4d boyut=%-7s %s" % (n, nb, "ayni" if same else "FARKLI!", "ATLANAN: "+str(sk) if sk else ""))
        ok.append(n)
    except Exception as e:
        print("HATA %-33s %s: %s" % (n, type(e).__name__, e))
        bad.append(n)
print("\n%d basarili, %d basarisiz" % (len(ok), len(bad)))
if bad: print("basarisiz:", ", ".join(bad))
