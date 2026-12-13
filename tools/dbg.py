import sys; sys.path.insert(0,r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB, u32
db = LangDB(open(r"C:\Users\harun\dev\pnati-tr\extract\landb\tycho_english.landb","rb").read())
bad=[s for s in db.strings if s.kind=="text" and db.outer_of(s) is None]
print("sorunlu:",len(bad))
for s in bad[:6]:
    print("\n--- @%06x len=%d ---"%(s.blk,s.len))
    print("   metin:",repr(s.text[:90]))
    # onundeki 48 bayti coz
    for k in range(12,0,-1):
        o=s.blk-4*k
        if o>=db.container: print("    -%2d  @%06x  u32=%d"%(4*k,o,u32(db.d,o)))
