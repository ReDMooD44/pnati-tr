import struct
p = r"C:\Users\harun\dev\pnati-tr\extract\font\futura_lt_book_24.font"
d = open(p, "rb").read()
base = 0x7e
def rec(i): return struct.unpack_from("<7f", d, base + i*28)
pairs = [("S",0x53),("s",0x73),("G",0x47),("g",0x67),("I",0x49),("i",0x69),
         ("C",0x43),("Cced",0xC7),("cced",0xE7),("o",0x6F),("Adia",0xC4),
         ("Scaron",0x8A),("scaron",0x9A),("Zcaron",0x8E),("zcaron",0x9E),
         ("OE",0x8C),("oe",0x9C)]
print("%-8s %-5s %8s %8s %8s %8s %6s" % ("ad","bayt","u0","u1","genislik","v0","adv"))
for nm,b in pairs:
    r = rec(b)
    w = (r[2]-r[1])*512
    print("%-8s 0x%02X  %8.4f %8.4f %8.1f %8.4f %6.1f" % (nm,b,r[1],r[2],w,r[3],r[5]))
print("\nGEREKEN vs MEVCUT")
for tgt,src,host in [("S",0x53,0x8A),("s",0x73,0x9A),("G",0x47,0x8C),
                     ("g",0x67,0x9C),("I",0x49,0x8E),("i",0x69,0x9E)]:
    ws=(rec(src)[2]-rec(src)[1])*512; wh=(rec(host)[2]-rec(host)[1])*512
    print("  %s(%.0fpx) -> slot 0x%02X (%.0fpx)  %s" % (tgt,ws,host,wh,"SIGAR" if ws<=wh else "SIGMAZ!"))
