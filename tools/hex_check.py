import os, sys, glob, struct
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB, u32

arch = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"
out = []

def dump_hex(data, start, length):
    lines = []
    for off in range(start, min(len(data), start + length), 16):
        chunk = data[off:off+16]
        hx = " ".join(f"{b:02x}" for b in chunk)
        asc = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        lines.append(f"  {off:06x}: {hx:<47}  {asc}")
    return "\n".join(lines)

# 1) host_english.landb container baslangici ve ilk 5 string etrafindaki ham baytlar
host_p = os.path.join(arch, "backup_english", "host_english.landb")
db_h = LangDB(open(host_p, "rb").read())
out.append(f"=== HOST_ENGLISH.LANDB (len={len(db_h.d)}, hdr_end={db_h.hdr_end:#x}, container={db_h.container:#x}) ===")
out.append("Container basi hex:")
out.append(dump_hex(db_h.d, db_h.container, 160))

out.append("\nIlk 8 string ve outer_of sonucu:")
for idx, st in enumerate(db_h.strings[:8]):
    o = db_h.outer_of(st)
    oval = u32(db_h.d, o) if o is not None else -1
    out.append(f"  #{idx} [{st.kind}] blk={st.blk:#x} off={st.off:#x} len={st.len} outer={hex(o) if o is not None else None} (S={oval}) text={repr(st.text[:50])}")
    if idx < 4:
        out.append(dump_hex(db_h.d, max(db_h.container, st.blk - 48), 112))

# 2) max_english.landb icinde farkli blok yapisi olan kayitlari tara
max_p = os.path.join(arch, "backup_english", "max_english.landb")
db_m = LangDB(open(max_p, "rb").read())
out.append(f"\n=== MAX_ENGLISH.LANDB (len={len(db_m.d)}, strings={len(db_m.strings)}) ===")
weird = 0
for idx, st in enumerate(db_m.strings):
    if st.kind not in ("text", "speaker"):
        continue
    o = db_m.outer_of(st)
    if o is None:
        out.append(f"  OUTER NONE #{idx} blk={st.blk:#x}: {repr(st.text[:50])}")
        weird += 1
    else:
        S = u32(db_m.d, o)
        # Dis bloktan bir onceki 4 bayta bak (ust sarmalayici var mi?)
        prev_u32 = u32(db_m.d, o - 4) if o - 4 >= db_m.container else -1
        if prev_u32 == S + 4 or prev_u32 == S + 8 or prev_u32 == S + 12:
            out.append(f"  IC ICE BLOK #{idx} [{st.kind}] blk={st.blk:#x} outer={o:#x} S={S} prev_u32={prev_u32} text={repr(st.text[:40])}")
            weird += 1
            if weird <= 10:
                out.append(dump_hex(db_m.d, o - 32, 96))

# 3) El sonu anonslari (kart/kazanan) hangi dosyada?
out.append("\n=== EL SONU ANONSLARI ARAMASI ===")
for f in sorted(glob.glob(os.path.join(arch, "backup_english", "*.landb"))):
    n = os.path.basename(f)
    db = LangDB(open(f, "rb").read())
    hits = [st.text for st in db.strings if any(w in st.text.lower() for w in ["wins the pot", "two pair", "three of a kind", "full house", "royal flush", "high card"])]
    if hits:
        out.append(f"  {n}: {len(hits)} eslesme -> ornek: {hits[:3]}")

open(r"work\hex_analiz.txt", "w", encoding="utf-8").write("\n".join(out))
print("TAMAM! work\\hex_analiz.txt olusturuldu.")
