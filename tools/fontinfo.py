import struct
p = r"C:\Users\harun\dev\pnati-tr\extract\font\futura_lt_book_24.font"
d = open(p, "rb").read()
nd = struct.unpack_from("<I", d, 4)[0]
hdr = 8 + nd*12
bs, nl = struct.unpack_from("<II", d, hdr)
name = d[hdr+8:hdr+8+nl].decode()
o = hdr + bs
print("desc=%d  isim=%r  sonraki=%04x  stray=%02x" % (nd, name, o, d[o]))
o += 1
for lbl in ("f_a","f_b","f_c"):
    print("  %s = %.4f" % (lbl, struct.unpack_from("<f", d, o)[0])); o += 4
tblk, cnt = struct.unpack_from("<II", d, o)
print("glif bloku=%d  glif sayisi=%d  tablo basi=%04x  bitis=%04x" % (tblk, cnt, o+8, o+8+cnt*28))
base = o + 8
print("DDS @%04x  ara=%d bayt" % (d.find(b"DDS "), d.find(b"DDS ") - (o+8+cnt*28)))
print("\nkarakter  ", "  ".join("f%d" % i for i in range(7)))
for ch in "AISGig s\u0160\u017D\u0152\u0161\u017E\u0153":
    i = ord(ch)
    if i > 255: continue
    r = struct.unpack_from("<7f", d, base + i*28)
    print(" %-3s %3d  %s" % (repr(ch)[1:-1], i, "  ".join("%8.4f" % x for x in r)))
