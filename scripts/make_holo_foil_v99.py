from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
from pathlib import Path
import numpy as np

SRC = Path("/workspace/terraria-tcg-pitch-deck/assets/cards_v98/framed-eye-of-cthulhu.jpg")
OUT = Path("/workspace/terraria-tcg-pitch-deck/assets/cards_v98/foil-eye-of-cthulhu.jpg")
QA_CMP = Path("/workspace/terraria-tcg-pitch-deck/qa_renders/v99-normal-vs-foil-vs-bloodmoon.jpg")

FONT_BOLD = "/workspace/terraria-tcg-pitch-deck/scripts/fonts/BarlowCondensed-Bold.ttf"
FONT_SEMI = "/workspace/terraria-tcg-pitch-deck/scripts/fonts/BarlowSemiCondensed-Bold.ttf"

base = Image.open(SRC).convert("RGB")
W, H = base.size
arr = np.array(base, dtype=np.float32) / 255.0

yy, xx = np.mgrid[0:H, 0:W]
nx = xx / float(W)
ny = yy / float(H)

# Diagonal coordinate for holographic foil light sweep
diag = nx * 0.68 + ny * 0.72

# 1. Vibrant rainbow prismatic spectrum (multi-frequency metallic refraction like real TCG holofoil)
hue_phase = diag * 18.0 + np.sin(nx * 10.0 - ny * 7.0) * 0.6
r_holo = 0.5 + 0.5 * np.sin(hue_phase + 0.0)
g_holo = 0.5 + 0.5 * np.sin(hue_phase + 2.094)
b_holo = 0.5 + 0.5 * np.sin(hue_phase + 4.188)
rainbow = np.stack([r_holo, g_holo, b_holo], axis=-1)

# 2. Strong diagonal holographic specular light streaks (unmistakable even in a static thumbnail!)
band1 = np.exp(-((diag - 0.34) ** 2) / 0.0045) * 0.85
band2 = np.exp(-((diag - 0.52) ** 2) / 0.0018) * 0.95  # crisp white-rainbow highlight streak
band3 = np.exp(-((diag - 0.74) ** 2) / 0.0065) * 0.72
band4 = np.exp(-((diag - 1.05) ** 2) / 0.0040) * 0.80
# Fine etched diagonal holo foil lines
micro_lines = (0.5 + 0.5 * np.sin((nx * 160.0 + ny * 160.0) * np.pi)) * 0.14
intensity = np.clip(band1 + band2 + band3 + band4 + 0.18 + micro_lines, 0, 1.35)

# 3. Mask: strongest on outer crimson frame & art sky/edges, softer over ability text box for 100% legibility
mask = np.ones((H, W), dtype=np.float32)
# Soften over ability text box (y=1100..1490, x=85..1115) so text stays razor sharp
mask[1095:1495, 85:1115] = 0.24
# Boost slightly on outer metallic frame border
frame_boost = ((xx < 78) | (xx > W - 78) | (yy < 78) | (yy > H - 95)).astype(np.float32)
mask = np.clip(mask + frame_boost * 0.45, 0, 1.4)

# Blend rainbow prismatic refraction + bright metallic specular glare
holo_alpha = np.clip(intensity * mask * 0.44, 0, 0.72)[:, :, None]
spec_white = np.clip((band2 * 0.58 + band1 * 0.25 + band4 * 0.30) * mask, 0, 0.65)[:, :, None]

out = arr * (1.0 - holo_alpha * 0.42) + rainbow * holo_alpha + spec_white * 0.78
out = np.clip(out, 0, 1)

foil_im = Image.fromarray((out * 255).astype(np.uint8))
foil_im = ImageEnhance.Contrast(foil_im).enhance(1.08)
foil_im = ImageEnhance.Color(foil_im).enhance(1.12)

# 4. Crisp 4-point holographic starlight sparkles across upper frame, corners & art rim
draw = ImageDraw.Draw(foil_im, "RGBA")
rng = np.random.default_rng(42)
sparkles = [
    (118, 128, 34), (822, 168, 28), (1095, 295, 36), (175, 490, 26),
    (990, 560, 32), (108, 860, 28), (1088, 920, 30), (245, 1020, 22),
    (895, 390, 24), (620, 230, 26), (1060, 1465, 26), (125, 1480, 24),
    (460, 340, 20), (760, 740, 22), (310, 650, 18), (940, 810, 20),
]
for sx, sy, sr in sparkles:
    # Soft rainbow halo
    draw.ellipse([sx - sr//2, sy - sr//2, sx + sr//2, sy + sr//2], fill=(255, 255, 255, 85))
    # 4-point crisp star flare
    draw.polygon([(sx, sy - sr), (sx + 3, sy - 3), (sx + sr, sy), (sx + 3, sy + 3),
                  (sx, sy + sr), (sx - 3, sy + 3), (sx - sr, sy), (sx - 3, sy - 3)],
                 fill=(255, 255, 255, 235))
    # Diagonal short cross
    dr = int(sr * 0.45)
    draw.line([(sx - dr, sy - dr), (sx + dr, sy + dr)], fill=(180, 245, 255, 180), width=2)
    draw.line([(sx + dr, sy - dr), (sx - dr, sy + dr)], fill=(255, 200, 255, 180), width=2)

# 5. Subtle prismatic metallic holo rim border around card edge
draw.rounded_rectangle([12, 12, W - 13, H - 13], radius=38, outline=(190, 245, 255, 170), width=5)
draw.rounded_rectangle([18, 18, W - 19, H - 19], radius=34, outline=(255, 185, 245, 130), width=3)

# 6. Crisp FOIL footer bar
draw.rectangle([325, 1544, 875, 1576], fill=(120, 24, 38, 250))
f_foot = ImageFont.truetype(FONT_SEMI, 23)
ftxt = "TERRARIA TCG • 014/120 • BOSS • HOLO FOIL"
fb = draw.textbbox((0, 0), ftxt, font=f_foot, stroke_width=2)
fw, fh = fb[2] - fb[0], fb[3] - fb[1]
draw.text((600 - fw // 2 - fb[0], 1544 + (32 - fh) // 2 - fb[1]), ftxt, font=f_foot, fill=(255, 250, 215, 255), stroke_width=2, stroke_fill=(32, 8, 14, 255))

foil_im.save(OUT, "JPEG", quality=93, optimize=True)

# Generate side-by-side comparison: Normal vs Holographic Foil vs Blood Moon Chase
norm = Image.open(SRC).convert("RGB").resize((420, 560), Image.Resampling.LANCZOS)
foil_s = foil_im.resize((420, 560), Image.Resampling.LANCZOS)
bm = Image.open("/workspace/terraria-tcg-pitch-deck/assets/cards_v98/bloodmoon-eye-of-cthulhu.jpg").convert("RGB").resize((420, 560), Image.Resampling.LANCZOS)

cmp = Image.new("RGB", (1340, 640), (12, 16, 26))
cd = ImageDraw.Draw(cmp)
f_lbl = ImageFont.truetype(FONT_BOLD, 28)
labels = ["TIER 01 • NORMAL (MATTE)", "TIER 02 • HOLOGRAPHIC FOIL", "TIER 04 • BLOOD MOON CHASE"]
for i, (img_c, lbl) in enumerate(zip([norm, foil_s, bm], labels)):
    x = 20 + i * 440
    cmp.paste(img_c, (x, 60))
    lb = cd.textbbox((0, 0), lbl, font=f_lbl)
    cd.text((x + 210 - (lb[2] - lb[0]) // 2, 16), lbl, font=f_lbl, fill=(250, 224, 120) if i == 1 else (238, 244, 252))
cmp.save(QA_CMP, "JPEG", quality=88)
print("Generated unmistakable Holographic Foil card + 3-up comparison!")
