from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC = Path("/workspace/terraria-tcg-pitch-deck/assets/garett-concept-cards")
DST = Path("/workspace/terraria-tcg-pitch-deck/assets/cards_v98")
DST.mkdir(parents=True, exist_ok=True)

FONT_BOLD = "/usr/share/fonts/truetype/sand-box/google/Barlow Condensed/BarlowCondensed-Bold.ttf"
FONT_SEMI = "/usr/share/fonts/truetype/sand-box/google/Barlow Semi Condensed/BarlowSemiCondensed-Bold.ttf"

def draw_rotated_banner(img, cx, cy, w, h, angle_deg, bg_rgb, text, text_rgb, font_path, font_size, outline_rgb=None, pad_x=0):
    """Draw a clean rotated rectangle fill + centered crisp text onto img."""
    # Oversample 2x for razor-sharp antialiasing
    scale = 2
    pw = int((w + 80) * scale)
    ph = int((h + 80) * scale)
    layer = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rx0 = (pw - w * scale) // 2
    ry0 = (ph - h * scale) // 2
    rx1 = rx0 + int(w * scale)
    ry1 = ry0 + int(h * scale)
    if bg_rgb is not None:
        d.rectangle([rx0, ry0, rx1, ry1], fill=(*bg_rgb, 255))
    # Auto-fit font size inside width - 16px
    fs = font_size * scale
    font = ImageFont.truetype(font_path, fs)
    while d.textbbox((0, 0), text, font=font)[2] > (w - 18) * scale and fs > 18:
        fs -= 2
        font = ImageFont.truetype(font_path, fs)
    bbox = d.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (pw - tw) // 2 - bbox[0] + int(pad_x * scale)
    ty = (ph - th) // 2 - bbox[1]
    if outline_rgb is not None:
        d.text((tx, ty), text, font=font, fill=(*text_rgb, 255), stroke_width=3, stroke_fill=(*outline_rgb, 255))
    else:
        d.text((tx, ty), text, font=font, fill=(*text_rgb, 255))
    if abs(angle_deg) > 0.05:
        layer = layer.rotate(angle_deg, resample=Image.BICUBIC, expand=False)
    layer = layer.resize((pw // scale, ph // scale), Image.LANCZOS)
    ox = int(cx - layer.width // 2)
    oy = int(cy - layer.height // 2)
    img.paste(layer, (ox, oy), layer)

def sample_ribbon_bg(img, x, y):
    arr = np.array(img.crop((x-4, y-4, x+5, y+5)))
    return tuple(int(v) for v in np.median(arr.reshape(-1, 3), axis=0))

# Card-specific exact ribbon/footer specs (calibrated on 1200x1600 images)
SPECS = {
    # FULL ART (5)
    "fullart-the-guide.jpg": {
        "top": dict(cx=326, cy=224, w=454, h=38, angle=5.5, bg=(122, 169, 86), text="FOREST BIOME • TOWN NPC", fg=(18, 28, 12), fs=26),
        "bot": dict(cx=600, cy=1558, w=720, h=40, angle=0, bg=None, text="TERRARIA TCG • 001/120 • FOREST • FULL ART", fg=(245, 250, 240), fs=25, outline=(12, 22, 12), blur_strip=(230, 1536, 970, 1582)),
    },
    "fullart-eye-of-cthulhu.jpg": {
        "top": dict(cx=386, cy=350, w=450, h=38, angle=13.2, bg=(178, 56, 48), text="NIGHTFALL • PRE-HARDMODE BOSS", fg=(252, 245, 238), fs=24),
        "bot": dict(cx=600, cy=1560, w=720, h=40, angle=0, bg=None, text="TERRARIA TCG • 014/120 • BOSS • FULL ART", fg=(250, 245, 245), fs=25, outline=(20, 8, 10), blur_strip=(230, 1538, 970, 1584)),
    },
    "fullart-the-dryad.jpg": {
        "top": dict(cx=382, cy=312, w=450, h=38, angle=11.0, bg=(216, 179, 82), text="FOREST & HALLOW • TOWN NPC", fg=(32, 24, 10), fs=25),
        "bot": dict(cx=600, cy=1560, w=720, h=40, angle=0, bg=None, text="TERRARIA TCG • 022/120 • FOREST • FULL ART", fg=(252, 248, 235), fs=25, outline=(20, 18, 10), blur_strip=(230, 1538, 970, 1584)),
    },
    "fullart-skeletron.jpg": {
        "top": dict(cx=340, cy=242, w=492, h=42, angle=0.0, bg=(129, 86, 162), text="DUNGEON • CURSED DUNGEON BOSS", fg=(252, 248, 255), fs=26),
        "bot": dict(cx=600, cy=1560, w=720, h=40, angle=0, bg=None, text="TERRARIA TCG • 068/120 • DUNGEON • FULL ART", fg=(248, 244, 255), fs=25, outline=(18, 12, 26), blur_strip=(230, 1538, 970, 1584)),
    },
    "fullart-the-truffle.jpg": {
        "top": dict(cx=396, cy=224, w=466, h=40, angle=0.0, bg=(84, 158, 214), text="GLOWING MUSHROOM • HARDMODE NPC", fg=(250, 253, 255), fs=24),
        "bot": dict(cx=600, cy=1560, w=740, h=40, angle=0, bg=None, text="TERRARIA TCG • 095/120 • MUSHROOM • FULL ART", fg=(242, 250, 255), fs=25, outline=(8, 18, 30), blur_strip=(220, 1538, 980, 1584)),
    },

    # INK VARIANTS (5) — dead-horizontal top & bottom ribbons!
    "ink-the-guide.jpg": {
        "top": dict(cx=514, cy=244, w=568, h=44, angle=0.0, bg=(243, 236, 218), text="FOREST BIOME • TOWN NPC", fg=(20, 22, 18), fs=31),
        "bot": dict(cx=600, cy=1503, w=710, h=44, angle=0.0, bg=(76, 134, 72), text="TERRARIA TCG • 001/120 • FOREST • INK VARIANT", fg=(18, 24, 14), fs=29),
    },
    "ink-eye-of-cthulhu.jpg": {
        "top": dict(cx=562, cy=260, w=536, h=42, angle=0.0, bg=(186, 58, 52), text="NIGHTFALL • PRE-HARDMODE BOSS", fg=(24, 10, 10), fs=28),
        "bot": dict(cx=600, cy=1511, w=710, h=42, angle=0.0, bg=(186, 58, 52), text="TERRARIA TCG • 014/120 • BOSS • INK VARIANT", fg=(22, 10, 10), fs=29),
    },
    "ink-the-dryad.jpg": {
        "top": dict(cx=548, cy=278, w=504, h=40, angle=0.0, bg=(243, 236, 218), text="FOREST & HALLOW • TOWN NPC", fg=(22, 20, 16), fs=28),
        "bot": dict(cx=600, cy=1488, w=690, h=42, angle=0.0, bg=(214, 173, 66), text="TERRARIA TCG • 022/120 • FOREST • INK VARIANT", fg=(22, 18, 10), fs=29),
    },
    "ink-skeletron.jpg": {
        "top": dict(cx=550, cy=262, w=516, h=42, angle=0.0, bg=(244, 238, 224), text="DUNGEON • CURSED DUNGEON BOSS", fg=(20, 16, 24), fs=28),
        "bot": dict(cx=600, cy=1488, w=700, h=42, angle=0.0, bg=(134, 92, 166), text="TERRARIA TCG • 068/120 • DUNGEON • INK VARIANT", fg=(20, 14, 24), fs=28),
    },
    "ink-the-truffle.jpg": {
        "top": dict(cx=548, cy=254, w=540, h=42, angle=0.0, bg=(243, 236, 218), text="GLOWING MUSHROOM • HARDMODE NPC", fg=(16, 22, 28), fs=26),
        "bot": dict(cx=600, cy=1515, w=700, h=46, angle=0.0, bg=(96, 166, 218), text="TERRARIA TCG • 095/120 • MUSHROOM • INK VARIANT", fg=(14, 20, 28), fs=28),
    },

    # PIXEL VARIANT (1)
    "pixel-the-dryad.png": {
        "top": dict(cx=382, cy=312, w=450, h=38, angle=11.0, bg=(216, 179, 82), text="FOREST & HALLOW • TOWN NPC", fg=(32, 24, 10), fs=25),
        "bot": dict(cx=600, cy=1572, w=740, h=38, angle=0.0, bg=(248, 241, 218), text="TERRARIA TCG • 022/120 • FOREST • PIXEL VARIANT", fg=(28, 24, 16), fs=27),
    },
}

for fname, spec in SPECS.items():
    p = SRC / fname
    im = Image.open(p).convert("RGB")
    # Retouch top ribbon
    t = spec["top"]
    draw_rotated_banner(
        im, t["cx"], t["cy"], t["w"], t["h"], t["angle"],
        t["bg"], t["text"], t["fg"], FONT_BOLD, t["fs"]
    )
    # Retouch bottom footer
    b = spec["bot"]
    if "blur_strip" in b:
        # Clean dark translucent pill matching the bottom dark strip on Full Art cards
        x0, y0, x1, y1 = b["blur_strip"]
        strip = im.crop((x0, y0 - 14, x1, y0)).resize((x1 - x0, y1 - y0), Image.BILINEAR)
        # Darken slightly for crisp print legibility
        arr = (np.array(strip, dtype=np.float32) * 0.42).clip(0, 255).astype(np.uint8)
        im.paste(Image.fromarray(arr), (x0, y0))
    draw_rotated_banner(
        im, b["cx"], b["cy"], b["w"], b["h"], b["angle"],
        b["bg"], b["text"], b["fg"], FONT_SEMI, b["fs"],
        outline_rgb=b.get("outline")
    )
    out_name = fname.replace(".png", ".jpg") if fname.endswith(".png") else fname
    out_path = DST / out_name
    im.save(out_path, "JPEG", quality=93, optimize=True)
    print(f"Retouched -> {out_path.name}")

# Build verification strip of all 11 retouched ribbons + footers
out_grid = Path("/workspace/terraria-tcg-pitch-deck/qa_renders/v98-retouched-check.jpg")
files = [DST / (k.replace(".png", ".jpg")) for k in SPECS.keys()]
canvas = Image.new("RGB", (1740, len(files) * 190), (20, 20, 24))
d = ImageDraw.Draw(canvas)
for idx, f in enumerate(files):
    im = Image.open(f)
    y0 = idx * 190
    canvas.paste(im.crop((60, 190, 840, 370)), (10, y0 + 5))
    canvas.paste(im.crop((150, 1465, 1050, 1595)), (810, y0 + 35))
    d.text((815, y0 + 8), f.name, fill=(255, 220, 80))
canvas.save(out_grid, quality=88)
print("Saved verification sheet:", out_grid)
