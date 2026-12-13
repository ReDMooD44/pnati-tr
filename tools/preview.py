# -*- coding: utf-8 -*-
"""Yamali fontla Turkce yazi basip gozle kontrol etmek icin."""
import sys
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
import numpy as np
from PIL import Image
from fontpatch import Font
from landb import tr_encode


def render(fontpath, lines, scale=1, pad=4):
    f = Font(fontpath)
    rows = [tr_encode(ln) for ln in lines]
    ch = max(f.cell(b)[3] - f.cell(b)[1] for bs in rows for b in bs)
    w = max(sum(int(f.rec(b)[5]) for b in bs) for bs in rows)
    img = np.zeros(((ch + pad) * len(rows), w + 8), np.int16)
    for r, bs in enumerate(rows):
        x, y = 2, r * (ch + pad)
        for b in bs:
            x0, y0, x1, y1 = f.cell(b)
            g = f.alpha[y0:y1, x0:x1]
            adv = int(f.rec(b)[5])
            gw = min(g.shape[1], adv, img.shape[1] - x)
            gh = min(g.shape[0], img.shape[0] - y)
            if gw > 0 and gh > 0:
                img[y:y + gh, x:x + gw] = np.maximum(img[y:y + gh, x:x + gw], g[:gh, :gw])
            x += adv
    a = np.clip(img, 0, 255).astype(np.uint8)
    im = Image.fromarray(np.dstack([a, a, a]), "RGB")
    if scale != 1:
        im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    return im


def stack(paths, text, out, scale=1):
    ims = [render(p, [text], scale) for p in paths]
    W = max(i.width for i in ims); H = sum(i.height for i in ims)
    c = Image.new("RGB", (W, H), (0, 0, 0))
    y = 0
    for i in ims:
        c.paste(i, (0, y)); y += i.height
    c.save(out)
    return c.size


if __name__ == "__main__":
    base = r"C:\Users\harun\dev\pnati-tr\build\font"
    out = r"C:\Users\harun\dev\pnati-tr\build"
    render(base + r"\futura_lt_book_24.font", [
        "ŞAŞIRTICI ĞIĞ İSTANBUL",
        "sisli siğir ılık işık",
        "Çıkmak istediğine emin misin?",
        "Şu an bir şey yapamazsın, ahbap.",
    ], 2).save(out + r"\onizleme.png")
    names = ["bello_script_50", "pencilpete_60", "futura_lt_book_40",
             "bello_smcp_55", "lazy_dog_36", "text_serif_italic_20"]
    print(stack([base + "\\%s.font" % n for n in names],
                "ĞĞ ışık ŞŞ İİ siğir", out + r"\fontlar.png"))
    print(" / ".join(names))
