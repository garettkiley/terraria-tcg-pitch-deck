from PIL import Image, ImageDraw, ImageFont, ImageChops
from pathlib import Path
import numpy as np

SRC = Path("/workspace/terraria-tcg-pitch-deck/assets/garett-concept-cards")
OUT = Path("/workspace/terraria-tcg-pitch-deck/assets/cards_v98")
QA = Path("/workspace/terraria-tcg-pitch-deck/qa_renders")
OUT.mkdir(parents=True, exist_ok=True)

FONT_BOLD = "/workspace/terraria-tcg-pitch-deck/scripts/fonts/BarlowCondensed-Bold.ttf"
FONT_SEMI = "/workspace/terraria-tcg-pitch-deck/scripts/fonts/BarlowSemiCondensed-Bold.ttf"

def draw_rotated_pill(im, cx, cy, w, h, angle_deg, bg_rgb, text, text_rgb, font_path=FONT_BOLD, font_size=28, stroke_rgb=None, stroke_w=0):
    pad = 12
    pw, ph = w + pad * 2, h + pad * 2
    layer = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([pad, pad, pad + w, pad + h], radius=4, fill=bg_rgb + (255,))
    # Fit font
    fs = font_size
    while fs >= 14:
        f = ImageFont.truetype(font_path, fs)
        bb = d.textbbox((0, 0), text, font=f, stroke_width=stroke_w)
        if (bb[2] - bb[0]) <= w - 16:
            break
        fs -= 1
    f = ImageFont.truetype(font_path, fs)
    bb = d.textbbox((0, 0), text, font=f, stroke_width=stroke_w)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = pad + (w - tw) // 2 - bb[0]
    ty = pad + (h - th) // 2 - bb[1]
    d.text((tx, ty), text, font=f, fill=text_rgb + (255,), stroke_width=stroke_w, stroke_fill=(stroke_rgb + (255,)) if stroke_rgb else None)
    rot = layer.rotate(angle_deg, resample=Image.Resampling.BICUBIC, expand=True)
    im.paste(rot, (int(cx - rot.width // 2), int(cy - rot.height // 2)), rot)

def draw_flat_bar(im, x1, y1, x2, y2, bg_rgb, text, text_rgb, font_path=FONT_SEMI, font_size=25, stroke_rgb=None, stroke_w=0):
    d = ImageDraw.Draw(im)
    d.rectangle([x1, y1, x2, y2], fill=bg_rgb)
    w, h = x2 - x1, y2 - y1
    fs = font_size
    while fs >= 14:
        f = ImageFont.truetype(font_path, fs)
        bb = d.textbbox((0, 0), text, font=f, stroke_width=stroke_w)
        if (bb[2] - bb[0]) <= w - 16:
            break
        fs -= 1
    f = ImageFont.truetype(font_path, fs)
    bb = d.textbbox((0, 0), text, font=f, stroke_width=stroke_w)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = x1 + (w - tw) // 2 - bb[0]
    ty = y1 + (h - th) // 2 - bb[1]
    d.text((tx, ty), text, font=f, fill=text_rgb, stroke_width=stroke_w, stroke_fill=stroke_rgb)

# Sample accurate fill colors from each card and apply clean retouch
specs = [
    {
        "file": "framed-the-guide.jpg",
        "top_type": "rot",
        "top": (322, 236, 476, 38, 5.8, (239, 198, 78), "FOREST BIOME • TOWN NPC", (26, 20, 14), 29, None, 0),
        "bot": (325, 1543, 875, 1574, (44, 102, 54), "TERRARIA TCG • 001/120 • FOREST • NORMAL", (245, 245, 238), 23, (18, 30, 18), 2),
    },
    {
        "file": "framed-eye-of-cthulhu.jpg",
        "top_type": "rot",
        "top": (368, 348, 492, 42, 9.5, (176, 35, 44), "NIGHTFALL • PRE-HARDMODE BOSS", (248, 240, 236), 26, (40, 10, 12), 1),
        "bot": (325, 1544, 875, 1576, (140, 28, 36), "TERRARIA TCG • 014/120 • BOSS • NORMAL", (248, 238, 234), 23, (35, 10, 12), 2),
    },
    {
        "file": "framed-the-dryad.jpg",
        "top_type": "rot",
        "top": (382, 302, 466, 44, 8.2, (232, 188, 78), "FOREST & HALLOW • TOWN NPC", (34, 24, 12), 27, None, 0),
        "bot": (325, 1544, 875, 1576, (214, 162, 62), "TERRARIA TCG • 022/120 • FOREST • NORMAL", (252, 246, 232), 23, (36, 24, 10), 2),
    },
    {
        "file": "framed-skeletron.jpg",
        "top_type": "flat",
        "top": (106, 224, 602, 260, (132, 74, 178), "DUNGEON • CURSED DUNGEON BOSS", (248, 244, 255), 27, (28, 12, 42), 2),
        "bot": (325, 1544, 875, 1576, (90, 50, 118), "TERRARIA TCG • 068/120 • DUNGEON • NORMAL", (248, 244, 255), 23, (24, 10, 34), 2),
    },
    {
        "file": "framed-the-truffle.jpg",
        "top_type": "flat",
        "top": (170, 204, 646, 238, (226, 182, 92), "GLOWING MUSHROOM • HARDMODE NPC", (248, 248, 255), 26, (20, 26, 40), 2),
        "bot": (325, 1532, 875, 1568, (74, 164, 226), "TERRARIA TCG • 095/120 • MUSHROOM • NORMAL", (250, 252, 255), 23, (12, 24, 42), 2),
    },
]

# Build check sheet
sheet = Image.new("RGB", (1520, 1100), (16, 18, 26))
sd = ImageDraw.Draw(sheet)

for idx, sp in enumerate(specs):
    im = Image.open(SRC / sp["file"]).convert("RGB")
    if sp["top_type"] == "rot":
        cx, cy, w, h, ang, bg, txt, fg, fs, st, sw = sp["top"]
        draw_rotated_pill(im, cx, cy, w, h, ang, bg, txt, fg, FONT_BOLD, fs, st, sw)
    else:
        x1, y1, x2, y2, bg, txt, fg, fs, st, sw = sp["top"]
        draw_flat_bar(im, x1, y1, x2, y2, bg, txt, fg, FONT_BOLD, fs, st, sw)

    x1, y1, x2, y2, bg, txt, fg, fs, st, sw = sp["bot"]
    draw_flat_bar(im, x1, y1, x2, y2, bg, txt, fg, FONT_SEMI, fs, st, sw)

    dest = OUT / sp["file"]
    im.save(dest, "JPEG", quality=93, optimize=True)

    # Paste crops into check sheet
    top_crop = im.crop((50, 160, 770, 360))
    bot_crop = im.crop((240, 1500, 960, 1595))
    sheet.paste(top_crop, (10, 10 + idx * 215))
    sheet.paste(bot_crop, (760, 60 + idx * 215))
    sd.text((760, 35 + idx * 215), sp["file"], fill=(255, 255, 255))

# Also create Tier 02 Holographic Foil treatment on framed-eye-of-cthulhu.jpg -> foil-eye-of-cthulhu.jpg
base = Image.open(OUT / "framed-eye-of-cthulhu.jpg").convert("RGB")
arr = np.array(base, dtype=np.float32)
H, W, _ = arr.shape
yy, xx = np.mgrid[0:H, 0:W]
diag = (xx * 0.65 + yy * 0.75) / float(W)
# Subtle prismatic rainbow diagonal sheen
r_band = 0.5 + 0.5 * np.sin(diag * 14.0 + 0.0)
g_band = 0.5 + 0.5 * np.sin(diag * 14.0 + 2.1)
b_band = 0.5 + 0.5 * np.sin(diag * 14.0 + 4.2)
# Concentrated diagonal specular gleam
gleam = np.exp(-((diag - 0.58) ** 2) / 0.018) * 0.42 + np.exp(-((diag - 1.12) ** 2) / 0.014) * 0.28 + 0.09
holo = np.stack([r_band, g_band, b_band], axis=-1) * 255.0
# Keep text area slightly calmer while framing/art gleams
mask = np.ones((H, W, 1), dtype=np.float32)
mask[1100:1490, 90:1110, 0] = 0.35
alpha = gleam[:, :, None] * mask * 0.38
blended = np.clip(arr * (1.0 - alpha * 0.35) + holo * alpha + (gleam[:, :, None] * mask * 34.0), 0, 255).astype(np.uint8)
foil_im = Image.fromarray(blended)
# Crisp FOIL footer
draw_flat_bar(foil_im, 325, 1544, 875, 1576, (140, 28, 36), "TERRARIA TCG • 014/120 • BOSS • FOIL", (255, 245, 210), FONT_SEMI, 23, (35, 10, 12), 2)
foil_im.save(OUT / "foil-eye-of-cthulhu.jpg", "JPEG", quality=93, optimize=True)

sheet.save(QA / "v98-framed-retouched-check.jpg", "JPEG", quality=86)
print("Retouched all 5 Framed Base cards + foil-eye-of-cthulhu.jpg!")
