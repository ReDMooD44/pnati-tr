import os, sys, glob, re, shutil
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB, u32

os.system(r"python tools\apply_tr_remaster.py")

arch = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"
for f in glob.glob(r"work\tr_clean\*.landb"):
    shutil.copy2(f, os.path.join(arch, os.path.basename(f)))

# Max ve diger dosyalarda bozuk {etiket} veya supheli blok boyutu denetimi
audit = []
for f in sorted(glob.glob(os.path.join(arch, "backup_english", "*.landb"))):
    n = os.path.basename(f)
    dbo = LangDB(open(f, "rb").read())
    dbn = LangDB(open(os.path.join(r"work\tr_clean", n), "rb").read())
    if len(dbo.strings) != len(dbn.strings):
        audit.append(f"STRING SAYISI FARKLI {n}: orig={len(dbo.strings)} new={len(dbn.strings)}")
    for so, sn in zip(dbo.strings, dbn.strings):
        to = re.findall(r"\{[^}]*\}", so.text)
        tn = re.findall(r"\{[^}]*\}", sn.text)
        if to != tn or sn.text.count("{") != sn.text.count("}"):
            audit.append(f"ETIKET FARKI [{n}] orig={to} new={tn} -> {repr(sn.text)}")
    for st in dbo.strings:
        if st.kind in ("text", "speaker"):
            o = dbo.outer_of(st)
            if o is None:
                audit.append(f"OUTER_NONE [{n}] @{st.blk:#x}: {repr(st.text[:50])}")
            else:
                S = u32(dbo.d, o)
                if S > st.len + 200:
                    audit.append(f"BUYUK_OUTER [{n}] @{st.blk:#x} S={S} len={st.len}: {repr(st.text[:50])}")

open(r"work\max_audit.txt", "w", encoding="utf-8").write("\n".join(audit) if audit else "TEMIZ - HIC HATA YOK")
print(f"\nKOPYALAMA VE DENETIM TAMAM! Bulgu sayisi: {len(audit)}")
