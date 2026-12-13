"""
Poker Night at the Inventory  --  .landb okuyucu/yazici

Format (tersine muhendislikle cozuldu):
  "ERTM" | u32 desc_count | desc_count * 12 bayt tip hash'i
  block8(deger)           -- 08 00 00 00 <u32>
  block8(deger)
  block(container)        -- u32 boyut (kendine dahil) + u32 giris_sayisi + girisler
  ... kuyruk ...

Her dizgi su ucluyle yazilir:   <u32 blok=len+8> <u32 len> <len bayt metin>
Metin dizgisini saran "dis blok":  <u32 dis = 4 + A + (len+8) + 8>
  A = metinden onceki blok (konusmaci dizgisi ya da block8)

Uzunluk degisince yamanacak alanlar: dizgi bloku, dis blok, container.
Kodlama: Windows-1252.
"""
import struct, re

ENC = "cp1252"
ASSET = re.compile(r"^\d+\.(anm|wav|vox)$")

# cp1252'de Turkce'ye ozgu 6 harf yok. Ingilizce metinde hic kullanilmayan
# 6 slotu kurban ediyoruz; font atlasinda bu hucreler yeniden cizilecek.
# Slotlar genislige gore secildi: Ğ/ğ genis hucre istiyor (Œ/œ),
# İ/ı ise dar oldugu icin Ž/ž hucresine rahat siğiyor.
TR_SLOTS = {
    "Ş": "Š",  # 0x8A  Š  (19px <- S 19px)
    "ş": "š",  # 0x9A  š  (14px <- s 14px)
    "Ğ": "Œ",  # 0x8C  Œ  (39px <- G 27px)
    "ğ": "œ",  # 0x9C  œ  (31px <- g 20px)
    "İ": "Ž",  # 0x8E  Ž  (20px <- I  9px)
    "ı": "ž",  # 0x9E  ž  (18px <- i  9px)
}
TR_BACK = {v: k for k, v in TR_SLOTS.items()}


def tr_encode(s):
    """Turkce metni oyunun bayt duzenine cevir."""
    for a, b in TR_SLOTS.items():
        s = s.replace(a, b)
    return s.encode(ENC)


_TYPO = {"‘": "'", "’": "'", "“": '"', "”": '"',
         "–": "-", "—": "-", "…": "...", " ": " "}


def norm(s):
    """Tipografik isaretleri duz ASCII'ye indirger (eslesme icin)."""
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return s


def tr_decode(raw):
    """Oyun baytlarini okunabilir Turkce'ye cevir."""
    s = raw.decode(ENC) if isinstance(raw, (bytes, bytearray)) else raw
    for a, b in TR_BACK.items():
        s = s.replace(a, b)
    return s


def u32(d, o):
    return struct.unpack_from("<I", d, o)[0]


def put32(b, o, v):
    struct.pack_into("<I", b, o, v)


class Str:
    """Dosyadaki tek bir dizgi."""
    __slots__ = ("blk", "off", "len", "text", "kind")

    def __init__(self, blk, off, ln, text, kind):
        self.blk = blk      # blok boyutu alaninin offseti
        self.off = off      # metnin kendisinin offseti
        self.len = ln
        self.text = text
        self.kind = kind    # "asset" | "speaker" | "text"

    def __repr__(self):
        return "<%s @%06x %r>" % (self.kind, self.off, self.text[:40])


class LangDB:
    def __init__(self, data):
        self.d = bytearray(data)
        magic = bytes(self.d[:4])
        if magic == b"ERTM":            # 2010 Telltale Tool
            self.fmt = "ERTM"
            self.enc = "cp1252"         # Turkce harfler slot eslemesi ister
            n = u32(self.d, 4)
            self.hdr_end = 8 + n * 12
        elif magic == b"6VSM":          # Skunkape Remastered (MSV6)
            self.fmt = "MSV6"
            self.enc = "utf-8"          # Turkce dogrudan yazilabilir
            n = u32(self.d, 0x10)
            self.hdr_end = 0x14 + n * 12
        else:
            raise ValueError("taninmayan imza: %r" % magic)
        self.desc_count = n
        self.container = self.hdr_end + 16      # iki block8'den sonra
        self.strings = self._scan()

    # ---- tarama -------------------------------------------------------
    def _scan(self):
        d = self.d
        out, i, n = [], self.container, len(self.d)
        while i + 8 <= n:
            bs = u32(d, i)
            if 8 <= bs <= 65535 and i + bs <= n:
                ln = u32(d, i + 4)
                if bs == ln + 8 and ln >= 0 and i + 8 + ln <= n:
                    raw = bytes(d[i + 8:i + 8 + ln])
                    if self._plausible(raw):
                        try:
                            s = raw.decode(self.enc)   # UTF-8'de gecersiz dizi -> aday degil
                        except UnicodeDecodeError:
                            i += 1
                            continue
                        out.append(Str(i, i + 8, ln, s, self._kind(s)))
                        i += bs
                        continue
            i += 1
        return out

    @staticmethod
    def _plausible(raw):
        if not raw:
            return False
        for b in raw:
            if b < 32 and b not in (9, 10, 13):
                return False
        return True

    @staticmethod
    def _kind(s):
        if ASSET.match(s):
            return "asset"
        if len(s) <= 20 and s.upper() == s and re.match(r"^[A-Z][A-Z0-9_ ]*$", s):
            return "speaker"
        return "text"

    # ---- dis blok bulma ----------------------------------------------
    def _boundary(self, e):
        """e, bir girisin bittigi gecerli bir sinir mi?

        Girisler 'ayni degerin iki kez yazildigi' 64-bit anahtarla basliyor;
        arada 0..8 baytlik bayrak alani olabiliyor.
        """
        d, n = self.d, len(self.d)
        if e > n:
            return False
        if e == n:
            return True
        cend = self.container + u32(d, self.container)   # container'in bittigi yer
        for pad in (0, 4, 8, 12, 16):
            if e + pad == cend:
                return True
        # Giris anahtari tekrar eden bir u32 ile basliyor:
        #   ERTM  -> X X        (4 bayt arayla)
        #   MSV6  -> X h h X    (12 bayt arayla)
        # Dis blok ile anahtar arasinda bayrak/blok alanlari var:
        # ERTM'de 4 bayt, MSV6'da 12 bayta kadar cikiyor.
        for pad in (0, 4, 8, 12, 16):
            o = e + pad
            for gap in (4, 12):
                if o + gap + 4 <= n and u32(d, o) == u32(d, o + gap) and u32(d, o) != 0:
                    return True
        return False

    def outer_of(self, st):
        """Metin blokunu saran dis blokun offsetini bul; bulunamazsa None."""
        d, tbs, sb = self.d, st.blk, st.len + 8
        # 1) yaygin bicim:  <dis> <A> <dizgi> <block8>
        for asz in range(8, 600):
            p = tbs - asz
            if p - 4 < self.container:
                break
            if u32(d, p) != asz:
                continue
            o = p - 4
            S = 4 + asz + sb + 8
            if u32(d, o) == S and self._boundary(o + S):
                return o
        # 2) dizgi dis blokun hemen basinda:  <dis> <dizgi> ...
        o = tbs - 4
        if o >= self.container:
            S = u32(d, o)
            if 4 + sb <= S <= 65535 and o + S <= len(d) and self._boundary(o + S):
                return o
        return None

    # ---- yazma --------------------------------------------------------
    def set_text(self, st, new):
        # cp1252'de Turkce harfler yok -> slot eslemesi; UTF-8'de dogrudan yazilir
        raw = tr_encode(new) if self.enc == "cp1252" else new.encode("utf-8")
        delta = len(raw) - st.len
        if delta == 0:
            self.d[st.off:st.off + st.len] = raw
            st.text = new
            return
        outer = self.outer_of(st)
        if outer is None:
            raise ValueError("dis blok bulunamadi @%06x" % st.blk)
        # once govdeyi degistir
        self.d[st.off:st.off + st.len] = raw
        # sonra boyut alanlarini guncelle (offsetler kaymadan once okundu)
        put32(self.d, st.blk, st.len + 8 + delta)
        put32(self.d, st.blk + 4, st.len + delta)
        put32(self.d, outer, u32(self.d, outer) + delta)
        put32(self.d, self.container, u32(self.d, self.container) + delta)
        if self.fmt == "MSV6":
            # MSV6 basliginda govde boyutu ayrica yaziyor:
            #   baslik + u32@0x04 + u32@0x08 == dosya boyutu
            put32(self.d, 4, u32(self.d, 4) + delta)
        st.len += delta
        st.text = new
        # offsetler kaydi -> yeniden tara
        self.strings = self._scan()

    def apply(self, mapping):
        """{eski_metin: yeni_metin} toplu uygula. Degisen satir sayisini dondurur.

        Eslesme normallestirilmis metin uzerinden yapilir: kaynakta tipografik
        tirnak/tire var, ceviri dosyasinda duz ASCII yazilabilsin diye.
        """
        m = {norm(k).lower(): v for k, v in mapping.items()}
        done, hit = 0, set()
        while True:
            for st in self.strings:
                if st.kind != "text":
                    continue
                k = norm(st.text).lower()
                if k in m and m[k] != st.text:
                    hit.add(k)
                    self.set_text(st, m[k])
                    done += 1
                    break
            else:
                return done, set(m) - hit

    def bytes(self):
        return bytes(self.d)

    def verify(self):
        """Container boyutu govdeyle tutarli mi?"""
        c = u32(self.d, self.container)
        return self.container + c <= len(self.d), c
