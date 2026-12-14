import os, sys, struct
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB, u32

arch = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"
orig_p = os.path.join(arch, "backup_english", "host_english.landb")
new_p  = r"work\tr_clean\host_english.landb"

do = open(orig_p, "rb").read()
dn = open(new_p, "rb").read()
dbo = LangDB(do)
dbn = LangDB(dn)

def hexdump(data, start, length):
    res = []
    for off in range(start, min(len(data), start + length), 16):
        chunk = data[off:off+16]
        hx = " ".join(f"{b:02x}" for b in chunk)
        asc = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        res.append(f"  {off:06x}: {hx:<47}  {asc}")
    return "\n".join(res)

out = []
out.append(f"ORIG len={len(do)} ({hex(len(do))}), container={hex(dbo.container)}, csize={hex(u32(do, dbo.container))}, cend={hex(dbo.container + u32(do, dbo.container))}")
out.append(f"NEW  len={len(dn)} ({hex(len(dn))}), container={hex(dbn.container)}, csize={hex(u32(dn, dbn.container))}, cend={hex(dbn.container + u32(dn, dbn.container))}")

out.append("\n=== ORIG HEADER (0x00 .. 0xA8) ===")
out.append(hexdump(do, 0, 0xA8))

out.append("\n=== NEW HEADER (0x00 .. 0xA8) ===")
out.append(hexdump(dn, 0, 0xA8))

cend_o = dbo.container + u32(do, dbo.container)
out.append(f"\n=== ORIG TAIL ({hex(cend_o - 16)} .. {hex(cend_o + 256)}) ===")
out.append(hexdump(do, cend_o - 16, 272))

out.append(f"\n=== ORIG EN SONU ({hex(len(do) - 128)} .. EOF) ===")
out.append(hexdump(do, len(do) - 128, 128))

out.append("\n=== WINSLOW GIRIS SATIRI CEVRESI (ORIG vs NEW) ===")
for st in dbo.strings:
    if "enthusiast" in st.text.lower():
        out.append(f"ORIG @{hex(st.blk)}: {repr(st.text)}")
        out.append(hexdump(do, st.blk - 48, 160))
for st in dbn.strings:
    if "merak" in st.text.lower() or "enthusiast" in st.text.lower():
        out.append(f"NEW  @{hex(st.blk)}: {repr(st.text)}")
        out.append(hexdump(dn, st.blk - 48, 160))

open(r"work\host_tail.txt", "w", encoding="utf-8").write("\n".join(out))
print("TAMAM! work\\host_tail.txt olusturuldu.")
