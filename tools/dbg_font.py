import sys; sys.path.insert(0,r"C:\Users\harun\dev\pnati-tr\tools")
import numpy as np
from PIL import Image
from fontpatch import Font, diff, bbox

f = Font(r"C:\Users\harun\dev\pnati-tr\extract\font\futura_lt_book_24.font")
items = {}
items["A"]=f.get(0x41); items["Adia"]=f.get(0xC4)
items["dia_up"]=diff(f.get(0xC4), f.get(0x41))
items["o"]=f.get(0x6F); items["odia"]=f.get(0xF6)
items["dia_lo"]=diff(f.get(0xF6), f.get(0x6F))
items["C"]=f.get(0x43); items["Cced"]=f.get(0xC7)
items["ced_up"]=diff(f.get(0xC7), f.get(0x43))
items["i"]=f.get(0x69)
for k,v in items.items():
    print("%-8s sekil=%s  bbox=%s" % (k, v.shape, bbox(v)))
i=f.get(0x69); rows=(i>8).sum(axis=1)
print("\ni satir dolulugu:", list(rows))
# birlestirip kaydet
pad=4; H=max(v.shape[0] for v in items.values()); W=sum(v.shape[1]+pad for v in items.values())
canvas=np.zeros((H,W),np.int16); x=0
for k,v in items.items():
    canvas[:v.shape[0], x:x+v.shape[1]] = v; x += v.shape[1]+pad
a=np.clip(canvas,0,255).astype(np.uint8)
Image.fromarray(np.dstack([a,a,a]),"RGB").resize((W*3,H*3),Image.NEAREST).save(
    r"C:\Users\harun\dev\pnati-tr\build\parcalar.png")
print("\nsira:", " | ".join(items))
