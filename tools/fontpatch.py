"""
Poker Night at the Inventory  --  font yamacisi

Ingilizce metinde hic kullanilmayan 6 cp1252 slotunu Turkce harflerle
yeniden cizer. Harfler disaridan getirilmez; fontun KENDI parcalarindan
uretilir (S + C'nin sedili, G + 'o'nun alt yayi, I + 'i'nin noktasi),
boylece kalinlik ve karakter birebir tutar.

Atlas DXT5. Sadece degisen 4x4 bloklar yeniden kodlanir; geri kalan
atlas bayt bayt korunur, yani diger harflerde hicbir kalite kaybi olmaz.
"""
import struct, io
import numpy as np
from PIL import Image

W_SLOT = {              # hedef harf -> (kaynak bayt, ev sahibi slot bayti)
    # Latin-1 slot takasi (Remaster UTF-8 uyumlu):
    # 0xD0 (Ð) -> Ğ,  0xF0 (ð) -> ğ,
    # 0xDD (Ý) -> İ,  0xFD (ý) -> ı,
    # 0xDE (Þ) -> Ş,  0xFE (þ) -> ş
    "Ğ": (0x47, 0xD0),   # G -> Ð slot
    "ğ": (0x67, 0xF0),   # g -> ð slot
    "İ": (0x49, 0xDD),   # I -> Ý slot
    "ı": (0x69, 0xFD),   # i -> ý slot
    "Ş": (0x53, 0xDE),   # S -> Þ slot
    "ş": (0x73, 0xFE),   # s -> þ slot
}


# ---------------------------------------------------------------- font yapisi
class Font:
    def __init__(self, path):
        self.path = path
        self.d = bytearray(open(path, "rb").read())
        nd = struct.unpack_from("<I", self.d, 4)[0]
        hdr = 8 + nd * 12
        bs = struct.unpack_from("<I", self.d, hdr)[0]
        o = hdr + bs + 1 + 12                      # stray bayt + 3 float
        self.tblk, self.count = struct.unpack_from("<II", self.d, o)
        self.base = o + 8
        self.dds = self.d.index(b"DDS ")
        im = Image.open(io.BytesIO(bytes(self.d[self.dds:]))).convert("RGBA")
        self.W, self.H = im.size
        self.alpha = np.array(im)[:, :, 3].astype(np.int16)
        self.orig = self.alpha.copy()

    def rec(self, b):
        return list(struct.unpack_from("<7f", self.d, self.base + b * 28))

    def setrec(self, b, r):
        struct.pack_into("<7f", self.d, self.base + b * 28, *r)

    def cell(self, b):
        r = self.rec(b)
        x0 = int(round(r[1] * self.W)); x1 = int(round(r[2] * self.W))
        y0 = int(round(r[3] * self.H)); y1 = int(round(r[4] * self.H))
        return x0, y0, x1, y1

    def get(self, b):
        x0, y0, x1, y1 = self.cell(b)
        return self.alpha[y0:y1, x0:x1].copy()


def bbox(a):
    ys, xs = np.nonzero(a > 8)
    if len(ys) == 0:
        return None
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def diff(big, small):
    """Aksanli harften temel harfi cikar -> aksan isareti."""
    h = min(big.shape[0], small.shape[0]); w = min(big.shape[1], small.shape[1])
    d = big[:h, :w] - small[:h, :w]
    return np.clip(d, 0, 255)


def paste(dst, src, ox, oy):
    h, w = src.shape
    H, W = dst.shape
    x0, y0 = max(0, ox), max(0, oy)
    x1, y1 = min(W, ox + w), min(H, oy + h)
    if x1 <= x0 or y1 <= y0:
        return
    sub = src[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    dst[y0:y1, x0:x1] = np.maximum(dst[y0:y1, x0:x1], sub)


def scale(a, w, h):
    im = Image.fromarray(a.astype(np.uint8), "L").resize((max(1, w), max(1, h)), Image.LANCZOS)
    return np.array(im).astype(np.int16)


# ---------------------------------------------------------------- glif uretimi
def build(f):
    """6 Turkce glifi uret; {slot_bayti: (alfa, genislik, ilerleme)} dondurur."""
    out = {}

    # aksan kaynaklari ------------------------------------------------
    ch_h = f.cell(0x41)[3] - f.cell(0x41)[1]     # hucre yuksekligi

    def cedilla(acc_b, base_b):
        """Aksanli harften sedili ayikla; hucre boylari tutmuyorsa None."""
        a, b = f.get(acc_b), f.get(base_b)
        if abs(a.shape[0] - b.shape[0]) > 2:     # bozuk UV -> kullanilamaz
            return None
        d = diff(a, b)
        bb = bbox(d)
        if bb is None or bb[3] <= bb[1]:
            return None
        return d[bb[1]:bb[3], bb[0]:bb[2]], int(bb[1])      # parca + dikey konum

    def zone(acc_b, base_b):
        """Aksanin oturacagi dikey bant: (ust, alt)."""
        a, b = f.get(acc_b), f.get(base_b)
        ba, bb = bbox(a), bbox(b)
        if ba is not None and bb is not None and abs(a.shape[0] - b.shape[0]) <= 2 \
                and ba[1] < bb[1]:
            return ba[1], bb[1]
        if bb is None:
            return 0, max(3, int(ch_h * 0.14))
        return max(0, bb[1] - int(ch_h * 0.14)), bb[1]      # harfin tepesinin ustu

    def from_comma():
        """Sedil yoksa virgulden turet -- tipografide zaten boyle yapilir."""
        c = f.get(0x2C)
        bb = bbox(c)
        if bb is None:
            return None
        piece = c[bb[1]:bb[3], bb[0]:bb[2]]
        base = bbox(f.get(0x43)) or bbox(f.get(0x41))
        if base is None:
            return None
        return piece, int(base[3] - piece.shape[0] * 0.25)   # taban cizgisinin altina

    ced_up = cedilla(0xC7, 0x43) or from_comma()   # C -> buyuk sedil
    ced_lo = cedilla(0xE7, 0x63) or ced_up         # c -> kucuk sedil
    zone_up = zone(0xC4, 0x41)                   # Ä tepesi .. A tepesi
    zone_lo = zone(0xF6, 0x6F)                   # ö tepesi .. o tepesi

    # brev: 'o' harfinin alt yayindan
    o = f.get(0x6F); ob = bbox(o)
    arc = o[ob[1] + int((ob[3] - ob[1]) * 0.62):ob[3], ob[0]:ob[2]]

    # 'i' harfinin noktasi: govdeyle arasindaki bos satir bandindan ayir
    i = f.get(0x69)
    rows = (i > 8).sum(axis=1)
    nz = np.nonzero(rows)[0]
    gap = None
    if len(nz) == 0:
        nz = [0, 0]
    for y in range(nz[0], nz[-1]):
        if rows[y] == 0 and rows[y + 1] == 0:
            gap = y
            break
    dot = i[:gap].copy() if gap else None
    if dot is None or bbox(dot) is None:
        # nokta ayrilamadi (gövdeye degen el yazisi fontlar) -> noktadan al
        per = f.get(0x2E)
        pb = bbox(per)
        dot = per[pb[1]:pb[3], pb[0]:pb[2]] if pb is not None else None

    for ch, (src_b, host_b) in W_SLOT.items():
        src = f.get(src_b)
        hx0, hy0, hx1, hy1 = f.cell(host_b)
        cell = np.zeros((hy1 - hy0, hx1 - hx0), np.int16)
        paste(cell, src, 0, 0)
        sb = bbox(src)

        if ch in ("Ş", "ş"):
            ced = ced_up if ch == "Ş" else ced_lo
            if ced is None:
                continue
            piece, cy = ced
            cx = sb[0] + (sb[2] - sb[0] - piece.shape[1]) // 2
            paste(cell, piece, cx, cy)

        elif ch in ("Ğ", "ğ"):
            zt, zbot = zone_up if ch == "Ğ" else zone_lo
            lw = sb[2] - sb[0]
            bw = max(6, int(lw * 0.60))
            bh = max(3, zbot - zt - 1)
            br = scale(arc, bw, bh)
            bx = sb[0] + (lw - bw) // 2
            paste(cell, br, bx, zt)

        elif ch == "İ":
            if dot is None:
                continue
            zt, zbot = zone_up
            db = bbox(dot)
            if db is None:
                continue
            piece = dot[db[1]:db[3], db[0]:db[2]]
            cx = sb[0] + (sb[2] - sb[0] - piece.shape[1]) // 2
            paste(cell, piece, cx, max(0, zbot - 1 - piece.shape[0]))

        elif ch == "ı":
            cell[:] = 0
            if gap is None:
                paste(cell, i, 0, 0)              # small-caps: 'i' zaten noktasiz
            else:
                paste(cell, i[gap:], 0, gap)      # noktayi at, govdeyi birak

        out[host_b] = (cell, f.rec(src_b)[5])
    return out


def used_mask(f):
    """Atlasta hangi pikseller bir glif tarafindan sahiplenilmis?"""
    m = np.zeros((f.H, f.W), bool)
    for b in range(f.count):
        x0, y0, x1, y1 = f.cell(b)
        if x1 > x0 and y1 > y0:
            m[max(0, y0):min(f.H, y1), max(0, x0):min(f.W, x1)] = True
    return m


def allocate(f, mask, w, h):
    """Atlasta w x h boyutunda bos bir dikdortgen bul ve sahiplen."""
    for y in range(0, f.H - h + 1):
        free = ~mask[y:y + h]
        colfree = free.all(axis=0)
        run = 0
        for x in range(f.W):
            run = run + 1 if colfree[x] else 0
            if run >= w:
                x0 = x - w + 1
                mask[y:y + h, x0:x + 1] = True
                return x0, y
    return None


def apply_glyphs(f, built):
    """Cakisan slotlara (ayni atlas hucresini paylasanlara) yeni yer acar."""
    mask = used_mask(f)
    seen = {}
    skipped = []
    for host_b, (cell, adv) in built.items():
        hx0, hy0, hx1, hy1 = f.cell(host_b)
        key = (hx0, hy0, hx1, hy1)
        if key in seen:                       # bu hucre baska bir harfe verildi
            h, w = cell.shape
            spot = allocate(f, mask, w, h)
            if spot is None:
                skipped.append(host_b)
                continue
            nx, ny = spot
            f.alpha[ny:ny + h, nx:nx + w] = cell
            r = f.rec(host_b)
            r[1] = nx / f.W; r[2] = (nx + adv) / f.W
            r[3] = ny / f.H; r[4] = (ny + h) / f.H
            r[5] = adv
            f.setrec(host_b, r)
            continue
        seen[key] = host_b
        f.alpha[hy0:hy1, hx0:hx1] = cell
        r = f.rec(host_b)
        r[2] = r[1] + adv / f.W          # u1 = u0 + ilerleme
        r[5] = adv
        f.setrec(host_b, r)
    return skipped


# ---------------------------------------------------------------- DXT5 kodlama
def enc_block(a):
    """4x4 alfa blogunu DXT5 olarak kodla (renk daima beyaz)."""
    a0, a1 = int(a.max()), int(a.min())
    if a0 == a1:
        idx = [0] * 16
    else:
        pal = [a0, a1] + [((6 - k) * a0 + (k + 1) * a1) // 7 for k in range(6)]
        idx = [min(range(8), key=lambda k: abs(pal[k] - int(v))) for v in a.ravel()]
    bits = 0
    for n, v in enumerate(idx):
        bits |= v << (3 * n)
    blk = bytes([a0, a1]) + bits.to_bytes(6, "little")
    blk += struct.pack("<HHI", 0xFFFF, 0x0000, 0)      # saf beyaz renk blogu
    return blk


def write_dds(f):
    """Yalnizca degisen 4x4 bloklari yeniden kodla."""
    data = f.dds + 128
    bw = (f.W + 3) // 4
    changed = 0
    ys, xs = np.nonzero(f.alpha != f.orig)
    blocks = {(y // 4, x // 4) for y, x in zip(ys, xs)}
    for by, bx in sorted(blocks):
        a = f.alpha[by * 4:by * 4 + 4, bx * 4:bx * 4 + 4]
        if a.shape != (4, 4):
            p = np.zeros((4, 4), np.int16); p[:a.shape[0], :a.shape[1]] = a; a = p
        off = data + (by * bw + bx) * 16
        f.d[off:off + 16] = enc_block(a)
        changed += 1
    return changed


def patch(path, out):
    f = Font(path)
    built = build(f)
    skipped = apply_glyphs(f, built)
    n = write_dds(f)
    open(out, "wb").write(bytes(f.d))
    return f, n, skipped
