import os, struct, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ORIG_DIR = r"work\ui_textures\orig"
PNG_DIR = r"work\ui_textures\png"
EDIT_DIR = r"work\ui_textures\edited"
DDS_DIR = r"work\ui_textures\dds_tmp"
OUT_D3DTX = r"work\ui_textures\d3dtx_tr"
TEXCONV = r"tools\ttg-tools\Tools\DirectXTex\texconv.exe"

for d in [EDIT_DIR, DDS_DIR, OUT_D3DTX]:
    os.makedirs(d, exist_ok=True)

def load_font(candidates, size):
    for c in candidates:
        p = os.path.join(r"C:\Windows\Fonts", c)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

SCRIPT_FONTS = ["Gabriola.ttf", "segoesc.ttf", "segoepr.ttf"]
BOLD_FONTS = ["bahnschrift.ttf", "arialbd.ttf", "segoeuib.ttf"]

def make_menu_script(name, text):
    im = Image.new("RGBA", (1024, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(im)
    size = 360 if "Gabriola" in os.listdir(r"C:\Windows\Fonts") else 170
    font = load_font(SCRIPT_FONTS, size)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    while (tw > 1012 or th > 254) and size > 40:
        size -= 3
        font = load_font(SCRIPT_FONTS, size)
        bbox = draw.textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = 4 - bbox[0]
    y = (256 - th) // 2 - bbox[1]
    draw.text((x, y), text, font=font, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(255, 255, 255, 240))
    im.save(os.path.join(EDIT_DIR, f"{name}.png"))


def make_deal_button():
    im = Image.open(os.path.join(PNG_DIR, "ui_player_buttonDeal.png")).convert("RGBA")
    arr = np.array(im)
    x0, y0, x1, y1 = 92, 162, 708, 250
    for y in range(y0, y1):
        row = arr[y, x0:x1]
        non_white = row[row[:, 0] < 175]
        if len(non_white) > 0:
            fill_col = np.median(non_white, axis=0).astype(np.uint8)
            row[row[:, 0] >= 175] = fill_col
            arr[y, x0:x1] = row
    im = Image.fromarray(arr)
    draw = ImageDraw.Draw(im)
    text = "SONRAK\u0130 EL\u0130 DA\u011eIT"
    size = 54
    font = load_font(BOLD_FONTS, size)
    bbox = draw.textbbox((0, 0), text, font=font)
    while (bbox[2] - bbox[0]) > 535 and size > 24:
        size -= 2
        font = load_font(BOLD_FONTS, size)
        bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (800 - tw) // 2 - bbox[0]
    ty = 168 + (76 - th) // 2 - bbox[1]
    draw.text((tx, ty), text, font=font, fill=(255, 255, 255, 255))
    im.save(os.path.join(EDIT_DIR, "ui_player_buttonDeal.png"))

def make_stats_title():
    im = Image.open(os.path.join(PNG_DIR, "ui_statistics_title.png")).convert("RGBA")
    arr = np.array(im)
    x0, y0, x1, y1 = 195, 146, 1140, 314
    sub = arr[y0:y1, x0:x1].astype(np.float32)
    r, g, b = sub[:, :, 0], sub[:, :, 1], sub[:, :, 2]

    core = (r < 115) & (g < 115) & (b < 115)
    dilated = core.copy()
    for _ in range(6):
        p = np.pad(dilated, 1, constant_values=False)
        dilated = (
            p[:-2, :-2] | p[:-2, 1:-1] | p[:-2, 2:] |
            p[1:-1, :-2] | p[1:-1, 1:-1] | p[1:-1, 2:] |
            p[2:, :-2] | p[2:, 1:-1] | p[2:, 2:]
        )
    gray_halo = ((r - b) < 28) & (r < 248)
    mask = dilated | gray_halo

    known = ~mask
    for _ in range(60):
        if not np.any(~known):
            break
        acc = np.zeros_like(sub)
        cnt = np.zeros(sub.shape[:2], dtype=np.float32)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dy == 0 and dx == 0:
                    continue
                sy0, sy1 = max(0, dy), sub.shape[0] + min(0, dy)
                sx0, sx1 = max(0, dx), sub.shape[1] + min(0, dx)
                ty0, ty1 = max(0, -dy), sub.shape[0] - max(0, dy)
                tx0, tx1 = max(0, -dx), sub.shape[1] - max(0, dx)
                k_slice = known[sy0:sy1, sx0:sx1]
                acc[ty0:ty1, tx0:tx1][k_slice] += sub[sy0:sy1, sx0:sx1][k_slice]
                cnt[ty0:ty1, tx0:tx1][k_slice] += 1.0
        upd = (~known) & (cnt > 0)
        sub[upd] = acc[upd] / cnt[upd, None]
        known[upd] = True

    arr[y0:y1, x0:x1] = np.clip(sub, 0, 255).astype(np.uint8)
    im = Image.fromarray(arr)
    draw = ImageDraw.Draw(im)
    text = "ENVANTER"
    size = 156
    font = load_font(BOLD_FONTS, size)
    bbox = draw.textbbox((0, 0), text, font=font)
    while (bbox[2] - bbox[0]) > 875 and size > 60:
        size -= 2
        font = load_font(BOLD_FONTS, size)
        bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = 245 - bbox[0]
    ty = 152 + (145 - th) // 2 - bbox[1]
    draw.text((tx, ty), text, font=font, fill=(10, 10, 10, 255), stroke_width=4, stroke_fill=(10, 10, 10, 255))
    im.save(os.path.join(EDIT_DIR, "ui_statistics_title.png"))


def make_unlock_label(name, lines):
    orig = Image.open(os.path.join(PNG_DIR, f"{name}.png")).convert("RGBA")
    w, h = orig.size
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(im)
    if len(lines) == 2:
        size = 13
        font = load_font(BOLD_FONTS, size)
        while max(draw.textbbox((0, 0), ln, font=font)[2] for ln in lines) > (w - 4) and size > 8:
            size -= 1
            font = load_font(BOLD_FONTS, size)
        line_h = 15
        total_h = line_h * 2
        y_start = (h - total_h) // 2
        for idx, ln in enumerate(lines):
            bb = draw.textbbox((0, 0), ln, font=font)
            tw = bb[2] - bb[0]
            tx = (w - tw) // 2 - bb[0]
            ty = y_start + idx * line_h - bb[1]
            draw.text((tx, ty), ln, font=font, fill=(250, 250, 250, 255))
    else:
        ln = lines[0]
        size = 14
        font = load_font(BOLD_FONTS, size)
        while draw.textbbox((0, 0), ln, font=font)[2] > (w - 6) and size > 8:
            size -= 1
            font = load_font(BOLD_FONTS, size)
        bb = draw.textbbox((0, 0), ln, font=font)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        tx = (w - tw) // 2 - bb[0]
        ty = (h - th) // 2 - bb[1]
        draw.text((tx, ty), ln, font=font, fill=(248, 248, 248, 255))
    im.save(os.path.join(EDIT_DIR, f"{name}.png"))

def make_accessory_bar(name, text, align):
    orig = Image.open(os.path.join(PNG_DIR, f"{name}.png")).convert("RGBA")
    arr = np.array(orig)
    # Zemin rengi ve pembemsi-bej cizgi/yazi rengini orijinalden al
    bg_col = tuple(int(v) for v in arr[5, 5])
    # Cizgi pikselinden renk ornekle (ortadaki yatay cizgi)
    mid_col = arr[:, 256]
    ink_mask = mid_col[:, 0] < 235
    ink_rgb = tuple(int(v) for v in mid_col[ink_mask][0][:3]) if ink_mask.any() else (211, 174, 169)
    line_ys = np.where(ink_mask)[0]
    ly0, ly1 = (int(line_ys.min()), int(line_ys.max())) if len(line_ys) else ((20, 22) if align == "right" else (48, 50))

    im = Image.new("RGBA", (512, 64), bg_col)
    draw = ImageDraw.Draw(im)
    size = 34
    font = load_font(BOLD_FONTS, size)
    bb = draw.textbbox((0, 0), text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]

    if align == "right":
        tx = 496 - tw - bb[0]
        ty = 16 - bb[1]
        draw.rectangle([16, ly0, tx + bb[0] - 8, ly1], fill=ink_rgb + (255,))
    else:
        tx = 18 - bb[0]
        ty = 26 - bb[1]
        draw.rectangle([tx + bb[0] + tw + 8, ly0, 496, ly1], fill=ink_rgb + (255,))
    draw.text((tx, ty), text, font=font, fill=ink_rgb + (255,))
    im.save(os.path.join(EDIT_DIR, f"{name}.png"))

# 1. 13 PNG'yi uret
make_menu_script("ui_menu_buttonContinueGame", "Devam Et")
make_menu_script("ui_menu_buttonNewGame", "Yeni Oyun")
make_menu_script("ui_menu_buttonPlayGame", "Oyna")
make_deal_button()
make_stats_title()
make_unlock_label("ui_unlock_label_deck", ["DESTE", "DEĞİŞTİR"])
make_unlock_label("ui_unlock_label_table", ["MASA", "DEĞİŞTİR"])
make_unlock_label("ui_unlock_label_move", ["GEZİN"])
make_unlock_label("ui_unlock_label_select", ["SEÇ"])
make_accessory_bar("ui_unlock_accessory_decks_bottom", "DESTELER", "right")
make_accessory_bar("ui_unlock_accessory_decks_top", "DESTELER", "left")
make_accessory_bar("ui_unlock_accessory_tables_bottom", "MASALAR", "right")
make_accessory_bar("ui_unlock_accessory_tables_top", "MASALAR", "left")

targets = [
    "ui_menu_buttonContinueGame",
    "ui_menu_buttonNewGame",
    "ui_menu_buttonPlayGame",
    "ui_player_buttonDeal",
    "ui_statistics_title",
    "ui_unlock_label_deck",
    "ui_unlock_label_move",
    "ui_unlock_label_select",
    "ui_unlock_label_table",
    "ui_unlock_accessory_decks_bottom",
    "ui_unlock_accessory_decks_top",
    "ui_unlock_accessory_tables_bottom",
    "ui_unlock_accessory_tables_top",
]

# 2. Onizleme tablosu olustur
sheet = Image.new("RGB", (1100, len(targets) * 155), (38, 44, 58))
sdraw = ImageDraw.Draw(sheet)
for i, name in enumerate(targets):
    y0 = i * 155
    sdraw.rectangle([4, y0 + 4, 1095, y0 + 110], outline=(80, 90, 110))
    im = Image.open(os.path.join(EDIT_DIR, f"{name}.png")).convert("RGBA")
    thumb = im.copy()
    thumb.thumbnail((720, 96))
    sheet.paste(thumb, (360, y0 + (155 - thumb.height) // 2), thumb)
    sdraw.text((14, y0 + 35), name, fill=(235, 240, 250))
    sdraw.text((14, y0 + 60), f"{im.width}x{im.height}", fill=(160, 180, 210))
preview_path = r"work\ui_textures\onizleme_13_tr.png"
sheet.save(preview_path)

# 3. texconv.exe ile DDS'ye cevir ve orijinal .d3dtx basligiyla paketle
packed = 0
for name in targets:
    orig_path = os.path.join(ORIG_DIR, f"{name}.d3dtx")
    edit_png = os.path.join(EDIT_DIR, f"{name}.png")
    data = open(orig_path, "rb").read()
    msv_ver, def_sz, dbg_sz, async_sz = struct.unpack("<4sIII", data[:16])
    num_types = struct.unpack("<I", data[16:20])[0]
    hdr_end = 20 + num_types * 12
    meta = data[hdr_end:hdr_end+def_sz]
    nlen = struct.unpack("<I", meta[24:28])[0]
    w, h, _, mips, fmt = struct.unpack("<IIIII", meta[28+nlen+17:28+nlen+37])
    header_bytes = data[:hdr_end+def_sz+dbg_sz]
    orig_payload = data[hdr_end+def_sz+dbg_sz:]

    dxt_fmt = "DXT1" if fmt == 64 else "DXT5"
    subprocess.run([TEXCONV, "-f", dxt_fmt, "-m", "1", "-nologo", "-y", "-o", DDS_DIR, edit_png], check=True)
    dds_bytes = open(os.path.join(DDS_DIR, f"{name}.dds"), "rb").read()
    new_payload = dds_bytes[128:]
    assert len(new_payload) == len(orig_payload), f"Boyut uyusmazligi: {name} ({len(new_payload)} != {len(orig_payload)})"

    out_path = os.path.join(OUT_D3DTX, f"{name}.d3dtx")
    with open(out_path, "wb") as f:
        f.write(header_bytes + new_payload)
    packed += 1

print(f"\nBASARILI: {packed} adet .d3dtx dosyasi paketlendi -> {OUT_D3DTX}")
