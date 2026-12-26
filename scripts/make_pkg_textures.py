import os, math
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

BASE = "/workspace/terraria-tcg-pitch-deck"
ASSETS = os.path.join(BASE, "assets")
TEX = os.path.join(ASSETS, "packaging_v6/textures")
os.makedirs(TEX, exist_ok=True)

def find_font(cands, size):
    for p in cands:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

SERIF_B = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"]
SANS_B = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]

def fit_cover(im, tw, th, focus=(0.5, 0.4)):
    iw, ih = im.size
    sc = max(tw / iw, th / ih)
    nw, nh = int(round(iw * sc)), int(round(ih * sc))
    im2 = im.resize((nw, nh), Image.Resampling.LANCZOS)
    x = max(0, min(nw - tw, int(round((nw - tw) * focus[0]))))
    y = max(0, min(nh - th, int(round((nh - th) * focus[1]))))
    return im2.crop((x, y, x + tw, y + th))

logo_raw = Image.open(os.path.join(ASSETS, "terraria-logo.png")).convert("RGBA")

def paste_logo(canvas, cx, y, target_w):
    lh = int(logo_raw.height * (target_w / logo_raw.width))
    lg = logo_raw.resize((target_w, lh), Image.Resampling.LANCZOS)
    # Soft dark drop shadow behind logo
    sh = Image.new("RGBA", (target_w + 16, lh + 16), (0, 0, 0, 0))
    sh_a = lg.split()[3]
    blk = Image.new("RGBA", (target_w, lh), (0, 0, 0, 210))
    sh.paste(blk, (8, 8), sh_a)
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    canvas.alpha_composite(sh, (cx - target_w // 2 - 8, y - 4))
    canvas.alpha_composite(lg, (cx - target_w // 2, y))
    return lh

def draw_crimp_band(img, y0, y1, base_rgb):
    """Draw ultra-fine realistic vertical foil crimp ridges + metallic highlights."""
    d = ImageDraw.Draw(img)
    w = img.width
    r, g, b = base_rgb
    for x in range(w):
        # Fine periodic serrated ridges every 5px
        wave = 0.5 + 0.5 * math.sin(x * math.pi * 2 / 5.0)
        # Subtle sheen modulation across width
        sheen = 0.85 + 0.35 * math.exp(-((x / w - 0.35) ** 2) / 0.04)
        cr = min(255, int((r * (0.55 + 0.65 * wave)) * sheen))
        cg = min(255, int((g * (0.55 + 0.65 * wave)) * sheen))
        cb = min(255, int((b * (0.55 + 0.65 * wave)) * sheen))
        d.line([(x, y0), (x, y1)], fill=(cr, cg, cb, 255))
    # Horizontal heat-seal crease line
    crease = y1 if y0 == 0 else y0
    d.line([(0, crease), (w, crease)], fill=(255, 245, 210, 170), width=2)

# 1. FOUR UNIFIED FOIL BOOSTER PACK TEXTURES (512 x 860)
# Unified SKU trade-dress band at bottom + top Terraria lockup across all 4!
PACKS = [
    ("pack-1-solar.png", "art-hero-solar.jpg", (0.5, 0.25), (178, 72, 24), "SOLAR VANGUARD"),
    ("pack-2-eye.png", "art-eye-of-cthulhu.jpg", (0.5, 0.45), (146, 30, 38), "EYE OF CTHULHU"),
    ("pack-3-nights.png", "art-nights-edge.jpg", (0.5, 0.38), (94, 42, 148), "NIGHT'S EDGE"),
    ("pack-4-queen.png", "art-queen-bee.jpg", (0.5, 0.40), (168, 122, 22), "QUEEN BEE"),
]

for fname, art_file, focus, crimp_rgb, hero_lbl in PACKS:
    pw, ph = 512, 860
    im = Image.new("RGBA", (pw, ph), (12, 16, 26, 255))
    art = Image.open(os.path.join(ASSETS, art_file)).convert("RGB")
    art = fit_cover(art, pw, ph - 128, focus=focus)
    art = ImageEnhance.Contrast(art).enhance(1.16)
    art = ImageEnhance.Color(art).enhance(1.18)
    art = ImageEnhance.Brightness(art).enhance(1.06)
    im.paste(art, (0, 64))

    # Top & bottom subtle gradient for crisp trade-dress contrast
    grad = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for y in range(64, 260):
        a = int(170 * (1 - (y - 64) / 196) ** 1.3)
        gd.line([(0, y), (pw, y)], fill=(8, 12, 20, a))
    for y in range(ph - 260, ph - 64):
        t = (y - (ph - 260)) / 196
        a = int(235 * (t ** 1.15))
        gd.line([(0, y), (pw, y)], fill=(8, 12, 22, a))
    im = Image.alpha_composite(im, grad)

    # Fine serrated metallic foil crimps top & bottom
    draw_crimp_band(im, 0, 64, crimp_rgb)
    draw_crimp_band(im, ph - 64, ph - 1, crimp_rgb)

    d = ImageDraw.Draw(im)
    # Tear notch on upper right edge
    d.polygon([(pw, 82), (pw - 18, 92), (pw, 102)], fill=(8, 10, 16, 255))

    # Official Terraria Logo + unified TCG subtitle
    lh = paste_logo(im, pw // 2, 86, 360)
    f_sub = find_font(SERIF_B, 21)
    st = "TRADING CARD GAME"
    d.text(((pw - d.textlength(st, font=f_sub)) / 2, 86 + lh + 6), st, font=f_sub, fill=(252, 226, 148))

    # UNIFIED SKU TRADE-DRESS BAND across all 4 packs (exact same y, height, gold trim!)
    band_y0, band_y1 = ph - 196, ph - 74
    d.rectangle([0, band_y0, pw, band_y1], fill=(12, 16, 26, 232))
    d.line([(0, band_y0), (pw, band_y0)], fill=(248, 214, 118, 255), width=4)
    d.line([(0, band_y1), (pw, band_y1)], fill=(248, 214, 118, 255), width=3)

    f_set = find_font(SERIF_B, 29)
    f_meta = find_font(SANS_B, 14)
    t_set = "BENEATH THE WORLD"
    d.text(((pw - d.textlength(t_set, font=f_set)) / 2, band_y0 + 18), t_set, font=f_set, fill=(255, 248, 226))
    t_m1 = f"SET 1  ·  {hero_lbl}"
    d.text(((pw - d.textlength(t_m1, font=f_meta)) / 2, band_y0 + 58), t_m1, font=f_meta, fill=(248, 214, 118))
    t_m2 = "12 ADDITIONAL GAME CARDS  ·  AGES 8+"
    d.text(((pw - d.textlength(t_m2, font=f_meta)) / 2, band_y0 + 84), t_m2, font=f_meta, fill=(200, 212, 228))

    im.save(os.path.join(TEX, fname), optimize=True)
    print("Saved texture", fname)

# 2. OPEN-TRAY DISPLAY FRONT PANEL (900 x 360) — ~58% height of packs!
fw, fh = 900, 360
front = Image.new("RGBA", (fw, fh), (14, 18, 28, 255))
art_f = Image.open(os.path.join(ASSETS, "art-10th-anniversary.jpg")).convert("RGB")
art_f = fit_cover(art_f, fw, fh, focus=(0.55, 0.32))
art_f = ImageEnhance.Contrast(art_f).enhance(1.12)
front.paste(art_f, (0, 0))
grad = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for y in range(fh):
    a = int(130 + 95 * (y / fh))
    gd.line([(0, y), (fw, y)], fill=(10, 14, 24, a))
front = Image.alpha_composite(front, grad)
d = ImageDraw.Draw(front)
d.rectangle([0, 0, fw-1, fh-1], outline=(248, 214, 118, 255), width=8)
d.rectangle([14, 14, fw-15, fh-15], outline=(248, 214, 118, 130), width=2)
paste_logo(front, fw // 2, 26, 400)
f_t1 = find_font(SERIF_B, 34)
f_t2 = find_font(SANS_B, 18)
t1 = "SET 1  ·  BENEATH THE WORLD"
d.text(((fw - d.textlength(t1, font=f_t1)) / 2, 174), t1, font=f_t1, fill=(255, 248, 226))
t2 = "24 BOOSTER PACKS  ·  12 CARDS PER PACK  ·  1 CODE CARD INSIDE"
d.text(((fw - d.textlength(t2, font=f_t2)) / 2, 232), t2, font=f_t2, fill=(248, 214, 118))
t3 = "ROYAL AUTHORITY GAMES LLC  ·  HOBBY COUNTER DISPLAY"
d.text(((fw - d.textlength(t3, font=f_t2)) / 2, 286), t3, font=f_t2, fill=(208, 218, 232))
front.save(os.path.join(TEX, "display-front.png"), optimize=True)

# 3. OPEN-TRAY DISPLAY SIDE PANEL (760 x 360)
sw, sh = 760, 360
side = Image.new("RGBA", (sw, sh), (14, 18, 28, 255))
art_s = Image.open(os.path.join(ASSETS, "art-crystal-caverns.jpg")).convert("RGB")
art_s = fit_cover(art_s, sw, sh, focus=(0.5, 0.5))
art_s = ImageEnhance.Brightness(art_s).enhance(0.68)
side.paste(art_s, (0, 0))
d = ImageDraw.Draw(side)
d.rectangle([0, 0, sw-1, sh-1], outline=(248, 214, 118, 255), width=8)
paste_logo(side, sw // 2, 42, 340)
t_s1 = "TRADING CARD GAME"
d.text(((sw - d.textlength(t_s1, font=f_t1)) / 2, 175), t_s1, font=f_t1, fill=(248, 214, 118))
t_s2 = "24-PACK BOOSTER DISPLAY  ·  SET 1"
d.text(((sw - d.textlength(t_s2, font=f_t2)) / 2, 238), t_s2, font=f_t2, fill=(245, 240, 224))
side.save(os.path.join(TEX, "display-side.png"), optimize=True)

# 4. POP-UP DIE-CUT DISPLAY HEADER (900 x 560, RGBA with die-cut arch silhouette!)
hw, hh = 900, 560
hdr = Image.new("RGBA", (hw, hh), (0, 0, 0, 0))
# Die-cut mask: arched top crown silhouette with stepped side shoulders
mask = Image.new("L", (hw, hh), 0)
md = ImageDraw.Draw(mask)
md.rectangle([0, 180, hw, hh], fill=255)
md.pieslice([60, 10, hw - 60, 420], 180, 360, fill=255)
md.rectangle([60, 180, hw - 60, 280], fill=255)

hdr_bg = Image.new("RGBA", (hw, hh), (14, 18, 30, 255))
art_h = Image.open(os.path.join(ASSETS, "art-journeys-sunset.jpg")).convert("RGB")
art_h = fit_cover(art_h, hw, hh, focus=(0.5, 0.35))
art_h = ImageEnhance.Contrast(art_h).enhance(1.15)
hdr_bg.paste(art_h, (0, 0))
# Overlay official 10th anniversary heroes subtly in center
art_h2 = Image.open(os.path.join(ASSETS, "art-hero-solar.jpg")).convert("RGB")
art_h2 = fit_cover(art_h2, hw, hh, focus=(0.5, 0.25))
hdr_bg = Image.blend(hdr_bg, art_h2.convert("RGBA"), 0.42)
# Subtle dark scrim for logo pop
scrim = Image.new("RGBA", (hw, hh), (8, 12, 22, 115))
hdr_bg = Image.alpha_composite(hdr_bg, scrim)

hdr.paste(hdr_bg, (0, 0), mask)
d = ImageDraw.Draw(hdr)
# Gold die-cut border outline
d.arc([60, 10, hw - 60, 420], 180, 360, fill=(248, 214, 118, 255), width=8)
d.line([(0, 180), (64, 180)], fill=(248, 214, 118, 255), width=8)
d.line([(hw - 64, 180), (hw, 180)], fill=(248, 214, 118, 255), width=8)
d.line([(4, 180), (4, hh)], fill=(248, 214, 118, 255), width=8)
d.line([(hw - 4, 180), (hw - 4, hh)], fill=(248, 214, 118, 255), width=8)
# Perforated fold line near bottom
for px in range(20, hw - 20, 24):
    d.line([(px, hh - 18), (px + 12, hh - 18)], fill=(248, 214, 118, 180), width=3)

paste_logo(hdr, hw // 2, 72, 540)
f_hb = find_font(SERIF_B, 42)
f_hs = find_font(SANS_B, 22)
th1 = "TRADING CARD GAME"
d.text(((hw - d.textlength(th1, font=f_hb)) / 2, 258), th1, font=f_hb, fill=(252, 226, 148))
th2 = "SET 1: BENEATH THE WORLD  ·  DIG · FIGHT · EXPLORE · BUILD"
d.text(((hw - d.textlength(th2, font=f_hs)) / 2, 326), th2, font=f_hs, fill=(255, 250, 238))
hdr.save(os.path.join(TEX, "display-header.png"), optimize=True)

# 5. TWO SLIM 50-CARD STARTER DECK TUCK BOX FRONTS (440 x 660) + SPINES (180 x 660)
def make_deck_tuck(fname_front, fname_spine, art_file, focus, title, sub, accent_rgb):
    dw, dh = 440, 660
    im = Image.new("RGBA", (dw, dh), (14, 18, 28, 255))
    art = Image.open(os.path.join(ASSETS, art_file)).convert("RGB")
    art = fit_cover(art, dw, dh, focus=focus)
    art = ImageEnhance.Contrast(art).enhance(1.14)
    im.paste(art, (0, 0))
    grad = Image.new("RGBA", (dw, dh), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for y in range(210):
        gd.line([(0, y), (dw, y)], fill=(8, 12, 22, int(190 * (1 - y/210))))
    for y in range(dh - 230, dh):
        gd.line([(0, y), (dw, y)], fill=(8, 12, 22, int(242 * ((y - (dh - 230))/230))))
    im = Image.alpha_composite(im, grad)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, dw-1, dh-1], outline=(248, 214, 118, 255), width=7)
    d.rectangle([0, dh-168, dw, dh], fill=(12, 16, 26, 235))
    d.line([(0, dh-168), (dw, dh-168)], fill=(*accent_rgb, 255), width=6)
    paste_logo(im, dw // 2, 24, 310)
    f_d1 = find_font(SERIF_B, 25)
    f_d2 = find_font(SANS_B, 14)
    d.text(((dw - d.textlength(title, font=f_d1)) / 2, dh - 144), title, font=f_d1, fill=(255, 248, 226))
    d.text(((dw - d.textlength(sub, font=f_d2)) / 2, dh - 102), sub, font=f_d2, fill=(248, 214, 118))
    m3 = "50-CARD READY-TO-PLAY STARTER DECK"
    d.text(((dw - d.textlength(m3, font=f_d2)) / 2, dh - 62), m3, font=f_d2, fill=(205, 216, 232))
    im.save(os.path.join(TEX, fname_front), optimize=True)

    # Spine
    sp = Image.new("RGBA", (180, dh), (*accent_rgb, 255))
    sd = ImageDraw.Draw(sp)
    sd.rectangle([0, 0, 179, dh-1], fill=(16, 20, 32, 255), outline=(248, 214, 118, 255), width=6)
    sd.rectangle([10, 10, 169, 44], fill=(*accent_rgb, 255))
    sd.rectangle([10, dh-44, 169, dh-10], fill=(*accent_rgb, 255))
    # Vertical rotated text on spine
    txt_im = Image.new("RGBA", (dh - 140, 120), (0, 0, 0, 0))
    td = ImageDraw.Draw(txt_im)
    f_sp = find_font(SERIF_B, 28)
    sstr = f"TERRARIA TCG  ·  {title}"
    td.text(((dh - 140 - td.textlength(sstr, font=f_sp)) / 2, 40), sstr, font=f_sp, fill=(252, 226, 148))
    txt_rot = txt_im.rotate(90, expand=True)
    sp.alpha_composite(txt_rot, (30, 70))
    sp.save(os.path.join(TEX, fname_spine), optimize=True)

make_deck_tuck("starter-1-front.png", "starter-1-spine.png", "art-hero-solar.jpg", (0.5, 0.25), "SOLAR VANGUARD", "MELEE & FOREST · 1 FOIL HERO", (196, 96, 26))
make_deck_tuck("starter-2-front.png", "starter-2-spine.png", "art-hero-seeker.jpg", (0.5, 0.30), "SHADOW SEEKER", "MAGIC & CORRUPTION · 1 FOIL HERO", (122, 54, 178))

# 6. TALL 2-DECK TCG RIGID SLIPCASE (560 x 720 — TALL portrait TCG slipcase, ZERO board-game box!)
tw, th = 560, 720
slip = Image.new("RGBA", (tw, th), (14, 18, 28, 255))
# Split left/right diagonal battle art: Solar Vanguard vs Eye of Cthulhu
a1 = fit_cover(Image.open(os.path.join(ASSETS, "art-hero-solar.jpg")).convert("RGB"), tw, th, focus=(0.5, 0.25))
a2 = fit_cover(Image.open(os.path.join(ASSETS, "art-eye-of-cthulhu.jpg")).convert("RGB"), tw, th, focus=(0.55, 0.45))
smask = Image.new("L", (tw, th), 0)
smd = ImageDraw.Draw(smask)
smd.polygon([(tw//2 + 45, 0), (tw, 0), (tw, th), (tw//2 - 45, th)], fill=255)
slip.paste(a1, (0, 0))
slip.paste(a2, (0, 0), smask)
grad = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for y in range(210):
    gd.line([(0, y), (tw, y)], fill=(8, 12, 22, int(200 * (1 - y/210))))
for y in range(th - 240, th):
    gd.line([(0, y), (tw, y)], fill=(8, 12, 22, int(245 * ((y - (th - 240))/240))))
slip = Image.alpha_composite(slip, grad)
d = ImageDraw.Draw(slip)
d.line([(tw//2 + 45, 0), (tw//2 - 45, th)], fill=(248, 214, 118, 220), width=5)
d.rectangle([0, 0, tw-1, th-1], outline=(248, 214, 118, 255), width=8)
d.rectangle([0, th-188, tw, th], fill=(12, 16, 26, 238))
d.line([(0, th-188), (tw, th-188)], fill=(248, 214, 118, 255), width=5)
paste_logo(slip, tw // 2, 26, 390)
f_sl1 = find_font(SERIF_B, 30)
f_sl2 = find_font(SANS_B, 16)
t_sl1 = "TWO-PLAYER DUEL SLIPCASE"
d.text(((tw - d.textlength(t_sl1, font=f_sl1)) / 2, th - 158), t_sl1, font=f_sl1, fill=(255, 248, 226))
t_sl2 = "2 COMPLETE 50-CARD DECKS  ·  2 PLAYMATS  ·  ORE COUNTERS"
d.text(((tw - d.textlength(t_sl2, font=f_sl2)) / 2, th - 108), t_sl2, font=f_sl2, fill=(248, 214, 118))
t_sl3 = "RIGID COLLECTOR TUCK SLIPCASE  ·  LEARN IN 5 MINUTES"
d.text(((tw - d.textlength(t_sl3, font=f_sl2)) / 2, th - 66), t_sl3, font=f_sl2, fill=(205, 216, 232))
slip.save(os.path.join(TEX, "slipcase-front.png"), optimize=True)

print("All packaging textures built successfully.")
