from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from pathlib import Path
import numpy as np

SRC = Path("/workspace/terraria-tcg-pitch-deck/assets/cards_v98/fullart-eye-of-cthulhu.jpg")
OUT = Path("/workspace/terraria-tcg-pitch-deck/assets/cards_v98/bloodmoon-eye-of-cthulhu.jpg")
QA = Path("/workspace/terraria-tcg-pitch-deck/qa_renders/v99-bloodmoon-preview.jpg")

FONT_BOLD = "/workspace/terraria-tcg-pitch-deck/scripts/fonts/BarlowCondensed-Bold.ttf"
FONT_SEMI = "/workspace/terraria-tcg-pitch-deck/scripts/fonts/BarlowSemiCondensed-Bold.ttf"

im = Image.open(SRC).convert("RGB")
W, H = im.size
arr = np.array(im, dtype=np.float32) / 255.0

# Compute luminance
lum = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]

# 1. Rich Obsidian-and-Crimson Blood Moon duotone grade (preserve comic crispness & white eye highlights)
# Deep shadows -> obsidian (#0a050b), midtones -> rich blood crimson (#9e1124), highlights -> glowing scarlet-rose (#ffd6d6)
r_grade = np.clip(np.power(lum, 0.78) * 1.18 + 0.04, 0, 1)
g_grade = np.clip(np.power(lum, 1.55) * 0.42, 0, 1)
b_grade = np.clip(np.power(lum, 1.45) * 0.46 + 0.02, 0, 1)
crimson_map = np.stack([r_grade, g_grade, b_grade], axis=-1)

# Blend 76% crimson-obsidian grade + 24% original so crisp white teeth/sclera & typography pop cleanly
# Keep text box (y=1060..1490) slightly higher contrast for 100% legibility
yy, xx = np.mgrid[0:H, 0:W]
text_mask = np.ones((H, W, 1), dtype=np.float32)
text_mask[1065:1485, 70:1130, 0] = 0.62

# Preserve bright white highlights (sclera, teeth, typography) naturally
white_keep = np.clip((lum - 0.76) / 0.22, 0, 1)[:, :, None]
blend_w = 0.78 * text_mask * (1.0 - 0.55 * white_keep)
graded = arr * (1.0 - blend_w) + crimson_map * blend_w

# 2. Luminous Blood Moon Eclipse Halo in upper sky behind Eye of Cthulhu (center x=600, y=540)
dx = (xx - 610.0) / 360.0
dy = (yy - 540.0) / 360.0
dist = np.sqrt(dx * dx + dy * dy)
# Soft glowing crimson eclipse ring + atmospheric vignette
moon_glow = np.exp(-((dist - 0.72) ** 2) / 0.085) * 0.36 + np.exp(-(dist ** 2) / 0.45) * 0.14
# Mask moon glow away from bottom text box
sky_mask = np.clip((1080.0 - yy) / 220.0, 0, 1)
glow_rgb = np.stack([
    moon_glow * sky_mask * 0.95,
    moon_glow * sky_mask * 0.10,
    moon_glow * sky_mask * 0.16,
], axis=-1)

# 3. Subtle diagonal crimson-ruby holo foil gleam across the card
diag = (xx * 0.62 + yy * 0.78) / float(W)
holo_band = (
    np.exp(-((diag - 0.46) ** 2) / 0.009) * 0.22
    + np.exp(-((diag - 1.08) ** 2) / 0.012) * 0.18
) * text_mask[:, :, 0]
holo_rgb = np.stack([holo_band * 1.0, holo_band * 0.28, holo_band * 0.38], axis=-1)

# 4. Deep obsidian vignette on outer corners for dramatic eclipse framing
vx = (xx - W / 2.0) / (W / 2.0)
vy = (yy - H / 2.0) / (H / 2.0)
vig = np.clip(1.0 - 0.34 * np.power(np.clip(vx * vx + vy * vy - 0.45, 0, 2), 1.2), 0.58, 1.0)[:, :, None]

final = np.clip((graded + glow_rgb + holo_rgb) * vig, 0, 1)
out_im = Image.fromarray((final * 255).astype(np.uint8))

# Slight contrast boost for print punch
out_im = ImageEnhance.Contrast(out_im).enhance(1.12)

# 5. Crisp beveled crimson-ruby metallic holo frame around outer border
draw = ImageDraw.Draw(out_im, "RGBA")
# Outer obsidian hairline + glowing crimson metallic bevel + inner ruby trim
draw.rounded_rectangle([6, 6, W - 7, H - 7], radius=44, outline=(18, 6, 12, 255), width=12)
draw.rounded_rectangle([14, 14, W - 15, H - 15], radius=38, outline=(228, 38, 64, 245), width=8)
draw.rounded_rectangle([22, 22, W - 23, H - 23], radius=32, outline=(255, 130, 148, 185), width=3)
draw.rounded_rectangle([27, 27, W - 28, H - 28], radius=28, outline=(62, 10, 20, 230), width=4)

# 6. Update top ribbon -> BLOOD MOON • PRE-HARDMODE BOSS (matching exact rotated pill angle on fullart-eye-of-cthulhu)
def draw_rot_pill(base_im, cx, cy, w, h, ang, bg, txt, fg, fs=26):
    pad = 12
    layer = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([pad, pad, pad + w, pad + h], radius=5, fill=bg + (255,), outline=(255, 125, 140, 220), width=2)
    f = ImageFont.truetype(FONT_BOLD, fs)
    bb = d.textbbox((0, 0), txt, font=f, stroke_width=1)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text((pad + (w - tw)//2 - bb[0], pad + (h - th)//2 - bb[1]), txt, font=f, fill=fg + (255,), stroke_width=1, stroke_fill=(36, 4, 10, 255))
    rot = layer.rotate(ang, resample=Image.Resampling.BICUBIC, expand=True)
    base_im.paste(rot, (int(cx - rot.width // 2), int(cy - rot.height // 2)), rot)

draw_rot_pill(out_im, 368, 356, 488, 44, 11.2, (132, 14, 28), "BLOOD MOON • PRE-HARDMODE BOSS", (255, 240, 242), fs=25)

# 7. Sleek BLOOD MOON CHASE badge tucked in upper-right below the ATK/HP shields and the 5 ORE · D2 pill (v10: y=338..386, zero overlap)
draw = ImageDraw.Draw(out_im, "RGBA")
bx1, by1, bx2, by2 = 836, 340, 1136, 388
draw.rounded_rectangle([bx1, by1, bx2, by2], radius=24, fill=(24, 6, 12, 232), outline=(244, 63, 94, 255), width=3)
# Crimson moon icon inside badge
draw.ellipse([bx1 + 14, by1 + 11, bx1 + 40, by1 + 37], fill=(244, 63, 94, 255), outline=(255, 185, 195, 255), width=2)
f_badge = ImageFont.truetype(FONT_BOLD, 25)
btxt = "BLOOD MOON CHASE"
bb = draw.textbbox((0, 0), btxt, font=f_badge)
draw.text((bx1 + 52, by1 + (48 - (bb[3] - bb[1])) // 2 - bb[1]), btxt, font=f_badge, fill=(255, 236, 240, 255))

# 8. Crisp collector footer -> TERRARIA TCG • 014/120 • BLOOD MOON CHASE
draw.rectangle([168, 1538, 1032, 1578], fill=(28, 6, 12, 248))
draw.rectangle([168, 1538, 1032, 1541], fill=(228, 42, 68, 210))
f_foot = ImageFont.truetype(FONT_SEMI, 23)
ftxt = "TERRARIA TCG • 014/120 • BLOOD MOON CHASE"
fb = draw.textbbox((0, 0), ftxt, font=f_foot)
fw, fh = fb[2] - fb[0], fb[3] - fb[1]
draw.text((600 - fw // 2 - fb[0], 1538 + (40 - fh) // 2 - fb[1]), ftxt, font=f_foot, fill=(255, 224, 230, 255))

out_im.save(OUT, "JPEG", quality=93, optimize=True)
out_im.resize((720, 960), Image.Resampling.LANCZOS).save(QA, "JPEG", quality=86)
print("Generated bloodmoon-eye-of-cthulhu.jpg!")
