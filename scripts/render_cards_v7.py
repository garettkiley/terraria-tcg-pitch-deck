import os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops

BASE = "/workspace/terraria-tcg-pitch-deck"
ASSETS = os.path.join(BASE, "assets")
OUT = os.path.join(ASSETS, "cards_v7")
os.makedirs(OUT, exist_ok=True)

W, H = 750, 1050

# Find clean fonts on box
def find_font(candidates, size):
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

SERIF_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf",
]
SANS_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
SANS_REG = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
]
SERIF_ITALIC = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
]
MONO_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
]

def rounded_mask(size, radius):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, 0, size[0]-1, size[1]-1], radius=radius, fill=255)
    return m

def fit_cover(im, tw, th, focus=(0.5, 0.4)):
    iw, ih = im.size
    scale = max(tw / iw, th / ih)
    nw, nh = int(round(iw * scale)), int(round(ih * scale))
    im2 = im.resize((nw, nh), Image.Resampling.LANCZOS)
    x = int(round((nw - tw) * focus[0]))
    y = int(round((nh - th) * focus[1]))
    x = max(0, min(nw - tw, x))
    y = max(0, min(nh - th, y))
    return im2.crop((x, y, x + tw, y + th))

def wrap_text(draw, text, font, max_w):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=font) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def add_diagonal_holo(card, intensity=0.38, rainbow=True, angle_offset=0.0):
    w, h = card.size
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = overlay.load()
    for y in range(h):
        for x in range(w):
            # Diagonal wave
            t = (x * 0.72 + y * 0.58) / (w * 0.9) + angle_offset
            # Sharp specular bands
            band1 = math.exp(-((t - 0.55) ** 2) / 0.012)
            band2 = math.exp(-((t - 0.88) ** 2) / 0.006) * 0.7
            band3 = math.exp(-((t - 1.18) ** 2) / 0.018) * 0.55
            shimmer = min(1.0, band1 + band2 + band3)
            if shimmer > 0.02:
                if rainbow:
                    # Prismatic foil hue shift along diagonal
                    phase = t * 6.5
                    r = int(165 + 90 * math.sin(phase))
                    g = int(175 + 80 * math.sin(phase + 2.1))
                    b = int(185 + 70 * math.sin(phase + 4.2))
                else:
                    r, g, b = 255, 240, 195
                a = int(255 * shimmer * intensity)
                px[x, y] = (r, g, b, a)
    return Image.alpha_composite(card, overlay)

def add_micro_etch_gold(card):
    w, h = card.size
    etch = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(etch)
    # Fine diagonal micro-etch lines around border & subtle shimmer
    for i in range(-h, w + h, 7):
        d.line([(i, 0), (i + h, h)], fill=(255, 224, 130, 18), width=1)
    for i in range(-h, w + h, 14):
        d.line([(i, h), (i + h, 0)], fill=(215, 165, 55, 14), width=1)
    # Crisp double metallic gold edge bevel
    d.rounded_rectangle([8, 8, w-9, h-9], radius=30, outline=(255, 232, 145, 235), width=6)
    d.rounded_rectangle([18, 18, w-19, h-19], radius=24, outline=(185, 132, 32, 220), width=3)
    d.rounded_rectangle([24, 24, w-25, h-25], radius=20, outline=(255, 244, 195, 180), width=2)
    return Image.alpha_composite(card, etch)

def draw_hex_badge(draw, cx, cy, r, fill, outline, text, subtext):
    pts = []
    for k in range(6):
        ang = math.radians(60 * k - 30)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=fill, outline=outline)
    # Inner hex highlight
    pts2 = []
    for k in range(6):
        ang = math.radians(60 * k - 30)
        pts2.append((cx + (r-4) * math.cos(ang), cy + (r-4) * math.sin(ang)))
    draw.polygon(pts2, outline=(255, 245, 210, 160))
    f_val = find_font(SERIF_BOLD, 34)
    f_sub = find_font(SANS_BOLD, 12)
    tw = draw.textlength(text, font=f_val)
    draw.text((cx - tw/2, cy - 22), text, font=f_val, fill=(255, 252, 240))
    sw = draw.textlength(subtext, font=f_sub)
    draw.text((cx - sw/2, cy + 13), subtext, font=f_sub, fill=(245, 220, 155))

def render_standard_card(cfg):
    """Render Normal, Foil, Gold, or Serialized card."""
    tier = cfg.get("tier", "normal")  # normal | foil | gold | serialized
    accent = cfg.get("accent", (175, 48, 42))
    frame_tint = cfg.get("frame", (24, 28, 38))
    if tier == "gold":
        frame_tint = (44, 32, 12)
        accent = (196, 146, 36)
    elif tier == "serialized":
        frame_tint = (38, 16, 18)
        accent = (198, 62, 42)

    card = Image.new("RGBA", (W, H), (*frame_tint, 255))
    d = ImageDraw.Draw(card)

    # Metallic outer border
    gold_hi = (248, 218, 132, 255) if tier in ("gold", "serialized") else (218, 186, 112, 255)
    gold_lo = (140, 102, 34, 255)
    d.rounded_rectangle([6, 6, W-7, H-7], radius=32, fill=(*frame_tint, 255), outline=gold_hi, width=6)
    d.rounded_rectangle([16, 16, W-17, H-17], radius=24, outline=gold_lo, width=3)

    # Header bar
    d.rounded_rectangle([28, 28, W-28, 116], radius=14, fill=(14, 17, 24, 235), outline=(*accent, 230), width=2)
    f_title = find_font(SERIF_BOLD, 34)
    f_sub = find_font(SANS_BOLD, 16)
    d.text((48, 38), cfg["name"], font=f_title, fill=(255, 247, 224))
    d.text((48, 82), cfg["subtitle"], font=f_sub, fill=(214, 188, 126))

    # Cost / HP hex badge
    badge_fill = (28, 112, 68) if cfg.get("is_hero") else accent
    if cfg.get("is_hero"):
        draw_hex_badge(d, W - 78, 72, 38, accent, gold_hi, cfg.get("hero_tag", "H1"), "HERO")
    else:
        draw_hex_badge(d, W - 78, 72, 38, badge_fill, gold_hi, str(cfg["cost"]), "ORE")

    # Art frame
    art_box = (32, 130, W - 32, 608)
    aw, ah = art_box[2] - art_box[0], art_box[3] - art_box[1]
    art = Image.open(os.path.join(ASSETS, cfg["art"])).convert("RGB")
    art = fit_cover(art, aw, ah, focus=cfg.get("focus", (0.5, 0.35)))
    if cfg.get("brighten"):
        art = ImageEnhance.Brightness(art).enhance(cfg["brighten"])
        art = ImageEnhance.Contrast(art).enhance(1.12)
    if tier == "gold":
        # Warm golden gilded tint on artwork
        art = ImageEnhance.Color(art).enhance(1.15)
        gold_wash = Image.new("RGB", (aw, ah), (242, 194, 72))
        art = Image.blend(art, gold_wash, 0.14)
    card.paste(art, (art_box[0], art_box[1]))
    d.rectangle(art_box, outline=gold_hi, width=4)

    # Type bar
    d.rounded_rectangle([32, 622, W-32, 666], radius=10, fill=(*accent, 245), outline=gold_hi, width=2)
    f_type = find_font(SANS_BOLD, 17)
    d.text((48, 634), cfg["type_line"].upper(), font=f_type, fill=(255, 250, 238))
    depth_txt = cfg["depth"].upper()
    dw = d.textlength(depth_txt, font=f_type)
    d.rounded_rectangle([W - 50 - dw - 22, 628, W - 40, 660], radius=7, fill=(14, 17, 24, 240))
    d.text((W - 50 - dw - 11, 634), depth_txt, font=f_type, fill=(248, 218, 132))

    # Rules box
    rules_bg = (244, 236, 216, 255) if tier in ("normal", "foil") else (26, 22, 16, 242)
    rules_fg = (28, 24, 18) if tier in ("normal", "foil") else (248, 240, 222)
    kw_fg = accent if tier in ("normal", "foil") else (248, 214, 118)
    d.rounded_rectangle([32, 680, W-32, 956], radius=12, fill=rules_bg, outline=gold_lo, width=2)

    f_kw = find_font(SANS_BOLD, 21)
    f_body = find_font(SANS_REG, 20)
    f_flav = find_font(SERIF_ITALIC, 17)
    y = 700
    for kw, body in cfg["abilities"]:
        d.text((52, y), f"◆ {kw}", font=f_kw, fill=kw_fg)
        y += 28
        for ln in wrap_text(d, body, f_body, W - 110):
            d.text((52, y), ln, font=f_body, fill=rules_fg)
            y += 25
        y += 10

    # Flavor divider + quote
    d.line([(52, 896), (W-52, 896)], fill=(185, 165, 125, 150), width=1)
    flav_col = (95, 84, 66) if tier in ("normal", "foil") else (206, 188, 148)
    d.text((52, 908), f"\"{cfg['flavor']}\"", font=f_flav, fill=flav_col)

    # Bottom footer & combat stats
    f_foot = find_font(SANS_BOLD, 15)
    f_micro = find_font(SANS_REG, 12)
    d.rounded_rectangle([32, 972, 102, 1006], radius=6, fill=(*accent, 255))
    d.text((45, 980), "BTW", font=f_foot, fill=(255, 250, 238))
    d.text((114, 976), f"{cfg['code']}  ·  {cfg['rarity_label'].upper()}", font=f_foot, fill=(238, 224, 184))
    d.text((114, 998), "© Re-Logic · SAMPLE CONCEPT · NOT FOR COMMERCIAL USE", font=f_micro, fill=(165, 172, 186))

    # ATK / HP stat boxes
    f_stat = find_font(SERIF_BOLD, 30)
    f_slbl = find_font(SANS_BOLD, 11)
    if cfg.get("atk") is not None:
        bx = W - 196 if cfg.get("hp") is not None else W - 112
        is_ore = cfg.get("atk_label") == "ORE"
        box_col = (20, 128, 124) if is_ore else (172, 40, 40)
        lbl_txt = "ORE" if is_ore else "ATK"
        lbl_col = (205, 255, 248) if is_ore else (255, 222, 190)
        d.rounded_rectangle([bx, 962, bx + 78, 1018], radius=10, fill=box_col, outline=gold_hi, width=2)
        tw = d.textlength(str(cfg["atk"]), font=f_stat)
        d.text((bx + 39 - tw/2, 965), str(cfg["atk"]), font=f_stat, fill=(255, 252, 244))
        d.text((bx + 26, 1000), lbl_txt, font=f_slbl, fill=lbl_col)
    if cfg.get("hp") is not None:
        bx = W - 110
        d.rounded_rectangle([bx, 962, bx + 78, 1018], radius=10, fill=(32, 126, 72), outline=gold_hi, width=2)
        tw = d.textlength(str(cfg["hp"]), font=f_stat)
        d.text((bx + 39 - tw/2, 965), str(cfg["hp"]), font=f_stat, fill=(255, 252, 244))
        d.text((bx + 30, 1000), "HP", font=f_slbl, fill=(210, 255, 226))

    # Apply tier physical finishes
    if tier == "foil":
        card = add_diagonal_holo(card, intensity=0.44, rainbow=True, angle_offset=-0.05)
    elif tier == "gold":
        card = add_micro_etch_gold(card)
        card = add_diagonal_holo(card, intensity=0.38, rainbow=False, angle_offset=0.04)
    elif tier == "serialized":
        card = add_micro_etch_gold(card)
        card = add_diagonal_holo(card, intensity=0.46, rainbow=True, angle_offset=-0.02)
        # Integrated metallic serialized stamp medallion (007/100)
        sd = ImageDraw.Draw(card)
        mx, my, mr = W - 112, 540, 56
        sd.ellipse([mx-mr-4, my-mr-4, mx+mr+4, my+mr+4], fill=(248, 214, 118, 245), outline=(255, 248, 215, 255), width=3)
        sd.ellipse([mx-mr+3, my-mr+3, mx+mr-3, my+mr-3], fill=(42, 24, 12, 245), outline=(248, 214, 118, 255), width=2)
        f_ser_lbl = find_font(SANS_BOLD, 12)
        f_ser_num = find_font(MONO_BOLD, 21)
        lw = sd.textlength("SERIALIZED", font=f_ser_lbl)
        sd.text((mx - lw/2, my - 28), "SERIALIZED", font=f_ser_lbl, fill=(248, 218, 132))
        nw = sd.textlength("007/100", font=f_ser_num)
        sd.text((mx - nw/2, my - 8), "007/100", font=f_ser_num, fill=(255, 252, 240))
        ew = sd.textlength("CHASE FOIL", font=f_ser_lbl)
        sd.text((mx - ew/2, my + 20), "CHASE FOIL", font=f_ser_lbl, fill=(248, 218, 132))

    # Apply rounded outer card mask
    mask = rounded_mask((W, H), 34)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(card, (0, 0), mask)
    return out

def render_full_art_card(cfg):
    """True edge-to-edge borderless Full Art with minimal floating transparent rules overlay."""
    art = Image.open(os.path.join(ASSETS, cfg["art"])).convert("RGB")
    art = fit_cover(art, W, H, focus=cfg.get("focus", (0.5, 0.3)))
    card = art.convert("RGBA")

    # Top subtle vignette for title legibility + bottom smoked glass gradient for floating rules
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for y in range(180):
        a = int(175 * (1 - y / 180) ** 1.5)
        gd.line([(0, y), (W, y)], fill=(8, 12, 22, a))
    for y in range(620, H):
        t = (y - 620) / (H - 620)
        a = int(218 * (t ** 1.15))
        gd.line([(0, y), (W, y)], fill=(8, 12, 22, a))
    card = Image.alpha_composite(card, grad)

    d = ImageDraw.Draw(card)
    # Razor-thin hairline silver-gold accent (NO heavy outer border box!)
    d.rounded_rectangle([3, 3, W-4, H-4], radius=34, outline=(235, 220, 175, 165), width=2)

    f_title = find_font(SERIF_BOLD, 38)
    f_sub = find_font(SANS_BOLD, 16)
    # Title with soft shadow directly over art
    d.text((38, 34), cfg["name"], font=f_title, fill=(0, 0, 0, 180))
    d.text((36, 32), cfg["name"], font=f_title, fill=(255, 252, 244))
    d.text((36, 80), cfg["subtitle"].upper(), font=f_sub, fill=(168, 226, 255))

    draw_hex_badge(d, W - 66, 68, 38, (24, 96, 152), (230, 240, 255, 240), str(cfg["cost"]), "ORE")

    # Minimal floating glass rules panel
    d.rounded_rectangle([28, 706, W-28, 948], radius=16, fill=(10, 16, 28, 172), outline=(170, 218, 255, 140), width=2)
    f_type = find_font(SANS_BOLD, 15)
    d.text((48, 722), f"{cfg['type_line'].upper()}  ·  {cfg['depth'].upper()}", font=f_type, fill=(142, 218, 255))
    d.line([(48, 748), (W-48, 748)], fill=(142, 218, 255, 110), width=1)

    f_kw = find_font(SANS_BOLD, 21)
    f_body = find_font(SANS_REG, 20)
    y = 762
    for kw, body in cfg["abilities"]:
        d.text((48, y), f"◆ {kw}", font=f_kw, fill=(255, 226, 138))
        y += 28
        for ln in wrap_text(d, body, f_body, W - 104):
            d.text((48, y), ln, font=f_body, fill=(242, 246, 252))
            y += 25

    f_foot = find_font(SANS_BOLD, 15)
    f_micro = find_font(SANS_REG, 12)
    d.text((38, 972), f"BTW · {cfg['code']} · FULL ART BORDERLESS", font=f_foot, fill=(224, 236, 252))
    d.text((38, 996), "© Re-Logic · SAMPLE CONCEPT · NOT FOR COMMERCIAL USE", font=f_micro, fill=(175, 188, 208))

    f_stat = find_font(SERIF_BOLD, 30)
    f_slbl = find_font(SANS_BOLD, 11)
    d.rounded_rectangle([W-192, 958, W-114, 1014], radius=10, fill=(172, 40, 40, 235), outline=(240, 224, 180), width=2)
    tw = d.textlength(str(cfg["atk"]), font=f_stat)
    d.text((W-153 - tw/2, 961), str(cfg["atk"]), font=f_stat, fill=(255, 252, 244))
    d.text((W-166, 996), "ATK", font=f_slbl, fill=(255, 222, 190))

    d.rounded_rectangle([W-106, 958, W-28, 1014], radius=10, fill=(32, 126, 72, 235), outline=(240, 224, 180), width=2)
    tw = d.textlength(str(cfg["hp"]), font=f_stat)
    d.text((W-67 - tw/2, 961), str(cfg["hp"]), font=f_stat, fill=(255, 252, 244))
    d.text((W-76, 996), "HP", font=f_slbl, fill=(210, 255, 226))

    card = add_diagonal_holo(card, intensity=0.32, rainbow=True, angle_offset=0.08)
    mask = rounded_mask((W, H), 34)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(card, (0, 0), mask)
    return out

def render_vg_alt_art_card():
    """Tier 6: Video Game Alternate Art — Iconic 16-Bit Terraria Pixel Sprite Tribute (Moon Lord)."""
    card = Image.new("RGBA", (W, H), (10, 14, 28, 255))
    d = ImageDraw.Draw(card)

    # Retro celestial starfield + crisp 16-bit pixel grid sky
    bg = Image.open(os.path.join(ASSETS, "art-journeys-night.jpg")).convert("RGB")
    bg = fit_cover(bg, W, H, focus=(0.5, 0.35))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    bg = ImageEnhance.Color(bg).enhance(1.35)
    card.paste(bg, (0, 0))

    # Crisp pixel-grid CRT / retro holo overlay
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for y in range(0, H, 12):
        gd.line([(0, y), (W, y)], fill=(80, 235, 215, 16), width=1)
    for x in range(0, W, 12):
        gd.line([(x, 0), (x, H)], fill=(80, 235, 215, 12), width=1)
    # Celestial aura behind Moon Lord sprite
    cx, cy = W // 2, 405
    for rad in range(290, 20, -14):
        a = int(14 * (1 - rad / 290))
        gd.ellipse([cx-rad, cy-rad, cx+rad, cy+rad], fill=(48, 224, 198, a))
    card = Image.alpha_composite(card, grid)

    # Official Re-Logic 16-bit Moon Lord sprite scaled NEAREST for razor-sharp pixel heritage!
    spr = Image.open(os.path.join(ASSETS, "sprites/sprite-skeletron.png")).convert("RGBA")
    # Crop tight around non-transparent pixels
    bbox = spr.getbbox()
    if bbox:
        spr = spr.crop(bbox)
    scale = min((W - 96) / spr.width, 520 / spr.height)
    nw, nh = max(1, int(spr.width * scale)), max(1, int(spr.height * scale))
    spr_s = spr.resize((nw, nh), Image.Resampling.NEAREST)
    # Subtle teal outer glow behind sprite
    glow = Image.new("RGBA", (nw + 24, nh + 24), (0, 0, 0, 0))
    gmask = spr_s.split()[3]
    teal = Image.new("RGBA", (nw, nh), (64, 245, 214, 160))
    glow.paste(teal, (12, 12), gmask)
    glow = glow.filter(ImageFilter.GaussianBlur(10))
    sx = (W - nw) // 2
    sy = 148 + (520 - nh) // 2
    card.alpha_composite(glow, (sx - 12, sy - 12))
    card.alpha_composite(spr_s, (sx, sy))

    d = ImageDraw.Draw(card)
    # Stepped retro-pixel teal-and-gold collector border
    d.rounded_rectangle([8, 8, W-9, H-9], radius=30, outline=(72, 242, 214, 255), width=6)
    d.rounded_rectangle([18, 18, W-19, H-19], radius=22, outline=(248, 214, 118, 235), width=3)

    # Retro header bar
    d.rounded_rectangle([32, 30, W-32, 118], radius=10, fill=(10, 18, 34, 230), outline=(72, 242, 214, 240), width=3)
    f_title = find_font(MONO_BOLD, 34)
    f_sub = find_font(MONO_BOLD, 14)
    d.text((52, 40), "SKELETRON", font=f_title, fill=(120, 255, 232))
    d.text((52, 84), "VIDEO GAME ALT-ART · OPTIONAL 16-BIT TRIBUTE", font=f_sub, fill=(248, 218, 132))
    draw_hex_badge(d, W - 78, 74, 36, (18, 118, 114), (120, 255, 232), "8", "ORE")

    # Retro dialogue-style floating rules box
    d.rounded_rectangle([32, 694, W-32, 952], radius=12, fill=(10, 18, 36, 255), outline=(72, 242, 214, 230), width=3)
    f_type = find_font(MONO_BOLD, 15)
    d.text((52, 710), "BOSS · DUNGEON · GUARDIAN", font=f_type, fill=(120, 255, 232))
    d.text((W - 144, 710), "DEPTH 3", font=f_type, fill=(248, 218, 132))
    d.line([(52, 738), (W-52, 738)], fill=(72, 242, 214, 140), width=2)

    f_kw = find_font(MONO_BOLD, 19)
    f_body = find_font(SANS_REG, 19)
    f_flav = find_font(SERIF_ITALIC, 16)
    d.text((52, 752), "◆ Cursed Dungeon Grip.", font=f_kw, fill=(248, 218, 132))
    y = 782
    for ln in wrap_text(d, "When summoned, exhaust 2 opposing Town NPCs or Threats. Gains +2 ATK during Night turns.", f_body, W - 110):
        d.text((52, y), ln, font=f_body, fill=(238, 248, 252))
        y += 26
    d.line([(52, 892), (W-52, 892)], fill=(72, 242, 214, 110), width=1)
    d.text((52, 906), "\"Impending doom approaches...\"", font=f_flav, fill=(154, 224, 218))

    # Footer + Stats
    f_foot = find_font(MONO_BOLD, 14)
    f_micro = find_font(SANS_REG, 12)
    d.text((38, 974), "BTW · 120/120 · VIDEO GAME ALT-ART", font=f_foot, fill=(120, 255, 232))
    d.text((38, 998), "© Re-Logic · Optional 16-Bit Tribute · SAMPLE", font=f_micro, fill=(168, 186, 206))

    f_stat = find_font(MONO_BOLD, 30)
    f_slbl = find_font(SANS_BOLD, 11)
    d.rounded_rectangle([W-196, 960, W-118, 1016], radius=8, fill=(172, 40, 40), outline=(120, 255, 232), width=2)
    d.text((W-176, 964), "10", font=f_stat, fill=(255, 252, 244))
    d.text((W-168, 998), "ATK", font=f_slbl, fill=(255, 222, 190))

    d.rounded_rectangle([W-110, 960, W-32, 1016], radius=8, fill=(22, 134, 102), outline=(120, 255, 232), width=2)
    d.text((W-90, 964), "14", font=f_stat, fill=(255, 252, 244))
    d.text((W-80, 998), "HP", font=f_slbl, fill=(210, 255, 226))

    card = add_diagonal_holo(card, intensity=0.35, rainbow=True, angle_offset=-0.10)
    mask = rounded_mask((W, H), 34)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(card, (0, 0), mask)
    return out

def render_code_card():
    """Render Physical-to-Digital Code Card for Slide 10."""
    card = Image.new("RGBA", (W, H), (14, 20, 34, 255))
    bg = Image.open(os.path.join(ASSETS, "art-the-hallow.jpg")).convert("RGB")
    bg = fit_cover(bg, W, H, focus=(0.5, 0.4))
    bg = ImageEnhance.Brightness(bg).enhance(0.32)
    card.paste(bg, (0, 0))

    d = ImageDraw.Draw(card)
    d.rounded_rectangle([12, 12, W-13, H-13], radius=32, outline=(248, 214, 118, 255), width=6)
    d.rounded_rectangle([26, 26, W-27, H-27], radius=24, outline=(72, 220, 196, 200), width=2)

    # Terraria Logo at top
    logo = Image.open(os.path.join(ASSETS, "terraria-logo.png")).convert("RGBA")
    lw = 440
    lh = int(logo.height * (lw / logo.width))
    logo = logo.resize((lw, lh), Image.Resampling.LANCZOS)
    card.alpha_composite(logo, ((W - lw)//2, 56))

    f_sub = find_font(SERIF_BOLD, 24)
    f_big = find_font(SERIF_BOLD, 34)
    f_code = find_font(MONO_BOLD, 42)
    f_body = find_font(SANS_REG, 22)
    f_small = find_font(SANS_BOLD, 16)

    t1 = "TRADING CARD GAME"
    d.text(((W - d.textlength(t1, font=f_sub))/2, 205), t1, font=f_sub, fill=(248, 214, 118))

    d.line([(90, 260), (W-90, 260)], fill=(248, 214, 118, 160), width=2)

    # Place official Terra Blade + Empress sprites as preview of in-game digital unlock
    tb = Image.open(os.path.join(ASSETS, "sprites/sprite-terra-blade.png")).convert("RGBA")
    tb = tb.resize((tb.width * 3, tb.height * 3), Image.Resampling.NEAREST)
    eol = Image.open(os.path.join(ASSETS, "sprites/sprite-empress-of-light.png")).convert("RGBA")
    eol = eol.resize((int(eol.width * 0.9), int(eol.height * 0.9)), Image.Resampling.NEAREST)
    card.alpha_composite(eol, ((W - eol.width)//2, 286))
    card.alpha_composite(tb, (W//2 + 125, 305))

    t2 = "EXCLUSIVE DIGITAL UNLOCK"
    d.text(((W - d.textlength(t2, font=f_big))/2, 492), t2, font=f_big, fill=(255, 250, 236))

    # Code pill box
    d.rounded_rectangle([64, 564, W-64, 676], radius=18, fill=(250, 246, 234, 255), outline=(248, 214, 118, 255), width=4)
    code_str = "TRRA-7G9K-4M2X"
    d.text(((W - d.textlength(code_str, font=f_code))/2, 596), code_str, font=f_code, fill=(18, 24, 38))

    lines = [
        "Redeem via Steam/Console voucher or web portal",
        "to unlock exclusive TCG-only Vanity Armor,",
        "Collector Pets, and Boss Banners."
    ]
    y = 720
    for ln in lines:
        d.text(((W - d.textlength(ln, font=f_body))/2, y), ln, font=f_body, fill=(224, 234, 246))
        y += 34

    d.rounded_rectangle([96, 868, W-96, 926], radius=12, fill=(22, 134, 102, 235), outline=(120, 255, 232), width=2)
    btxt = "1 UNIQUE CODE CARD IN EVERY BOOSTER PACK"
    d.text(((W - d.textlength(btxt, font=f_small))/2, 888), btxt, font=f_small, fill=(255, 252, 244))

    f_micro = find_font(SANS_REG, 13)
    ft = "© Re-Logic · SAMPLE CONCEPT · NOT FOR COMMERCIAL USE"
    d.text(((W - d.textlength(ft, font=f_micro))/2, 976), ft, font=f_micro, fill=(170, 184, 204))

    card = add_diagonal_holo(card, intensity=0.25, rainbow=True, angle_offset=0.12)
    mask = rounded_mask((W, H), 34)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(card, (0, 0), mask)
    return out

CARDS = [
    # Core Gameplay / Hero Cards (100% official Re-Logic art!)
    ("card-solar-vanguard.png", {
        "name": "Solar Vanguard",
        "subtitle": "Starter Hero · Blades of the Surface",
        "cost": 20, "is_hero": True,
        "art": "art-hero-solar.jpg", "focus": (0.5, 0.25),
        "accent": (196, 96, 26), "frame": (34, 22, 14),
        "type_line": "Hero · Surface · Melee", "depth": "Depth 1",
        "abilities": [
            ("Dig & Forge.", "Once per turn, excavate +1 Ore from your active Biome."),
            ("Solar Flare Strike.", "Equipped Melee Weapons gain +1 ATK while you control a Town NPC.")
        ],
        "flavor": "Forged from surface ore, destined to stand against the lunar tide.",
        "code": "001/120", "hero_tag": "I", "rarity_label": "Hero Rare", "atk": None, "hp": 20, "tier": "foil"
    }),
    ("card-shadow-seeker.png", {
        "name": "Shadow Seeker",
        "subtitle": "Starter Hero · Shadows of Corruption",
        "cost": 18, "is_hero": True,
        "art": "art-hero-seeker.jpg", "focus": (0.5, 0.3),
        "accent": (122, 54, 178), "frame": (24, 16, 36),
        "type_line": "Hero · Corruption · Magic", "depth": "Depth 1",
        "abilities": [
            ("Corrupt Harvest.", "When you descend a Depth tier, draw 1 card and gain +1 Ore."),
            ("Nightfall Surge.", "Your Magic Weapons and Bosses cost 1 less Ore during Night.")
        ],
        "flavor": "Power sleeps beneath the purple stone for those bold enough to dig.",
        "code": "002/120", "hero_tag": "II", "rarity_label": "Hero Rare", "atk": None, "hp": 18, "tier": "foil"
    }),
    ("card-the-guide.png", {
        "name": "The Guide",
        "subtitle": "Keeper of Crafting Lore",
        "cost": 1, "is_hero": False,
        "art": "art-the-guide.jpg", "focus": (0.45, 0.35),
        "accent": (46, 128, 76), "frame": (20, 28, 22),
        "type_line": "Town NPC · Surface · Ally", "depth": "Depth 1",
        "abilities": [
            ("Crafting Lore.", "Exhaust: look at the top 3 cards of your deck, reveal 1 Weapon or Tool, and add it to hand.")
        ],
        "flavor": "He knows every recipe in the world, if you keep the door shut.",
        "code": "019/120", "rarity_label": "Normal", "atk": 1, "hp": 4, "tier": "normal", "brighten": 1.24
    }),
    ("card-glowing-mushroom.png", {
        "name": "Glowing Mushroom",
        "subtitle": "Bioluminescent Underground Biome",
        "cost": 2, "is_hero": False,
        "art": "art-glowing-mushrooms.jpg", "focus": (0.5, 0.45),
        "accent": (36, 118, 172), "frame": (14, 24, 36),
        "type_line": "Biome · Underground", "depth": "Depth 2",
        "abilities": [
            ("Bioluminescent Harvest.", "At the start of your turn, generate +2 Ore and heal your Hero for 1 HP.")
        ],
        "flavor": "Blue spores light the deep caverns long before the lanterns do.",
        "code": "102/120", "rarity_label": "Uncommon", "atk": "+2", "atk_label": "ORE", "hp": None, "tier": "normal"
    }),
    # 6-Tier Rarity Ladder Cards!
    ("tier-1-normal.png", {
        "name": "Eye of Cthulhu",
        "subtitle": "Dread Watcher of the First Night",
        "cost": 4, "is_hero": False,
        "art": "art-eye-of-cthulhu.jpg", "focus": (0.5, 0.45),
        "accent": (176, 46, 46), "frame": (26, 18, 22),
        "type_line": "Boss · Surface · Nightfall", "depth": "Depth 1",
        "abilities": [
            ("Phase II Frenzy.", "When damaged to 4 HP or less, gains +3 ATK and Swift Charge until end of turn.")
        ],
        "flavor": "You feel an evil presence watching you.",
        "code": "042/120", "rarity_label": "Normal", "atk": 5, "hp": 9, "tier": "normal"
    }),
    ("tier-2-foil.png", {
        "name": "Night's Edge",
        "subtitle": "Blade of Four Forged Biomes",
        "cost": 3, "is_hero": False,
        "art": "art-nights-edge.jpg", "focus": (0.5, 0.4),
        "accent": (118, 62, 186), "frame": (22, 18, 36),
        "type_line": "Weapon · Melee · Forged", "depth": "Depth 2",
        "abilities": [
            ("Dark Cleave.", "Equip to your Hero. Deals 1 splash damage to an opposing Town NPC or Threat on hit.")
        ],
        "flavor": "Tempered in shadow, jungle venom, dungeon bone, and hellstone.",
        "code": "064/120", "rarity_label": "Holographic Foil", "atk": "+4", "hp": None, "tier": "foil"
    }),
    ("tier-4-gold.png", {
        "name": "Queen Bee",
        "subtitle": "Sovereign of the Underground Jungle",
        "cost": 5, "is_hero": False,
        "art": "art-queen-bee.jpg", "focus": (0.5, 0.42),
        "accent": (196, 146, 36), "frame": (42, 30, 12),
        "type_line": "Boss · Jungle Hive · Swarm", "depth": "Depth 2",
        "abilities": [
            ("Royal Swarm.", "When Queen Bee attacks, summon two 1/1 Hornet tokens with Swift."),
            ("Enraged.", "Gains +2 ATK if played outside a Jungle Biome.")
        ],
        "flavor": "Break the larva, face the hive.",
        "code": "051/120", "rarity_label": "Etched Gold Foil", "atk": 6, "hp": 10, "tier": "gold"
    }),
    ("tier-5-serialized.png", {
        "name": "Wall of Flesh",
        "subtitle": "Master and Core of the Underworld",
        "cost": 7, "is_hero": False,
        "art": "art-wall-of-flesh.jpg", "focus": (0.5, 0.45),
        "accent": (196, 52, 40), "frame": (38, 16, 18),
        "type_line": "Boss · Underworld · Guardian", "depth": "Depth 4",
        "abilities": [
            ("Enter Hardmode.", "When summoned, banish all Surface Biomes and reveal 1 Hardmode Biome from your deck.")
        ],
        "flavor": "The ancient spirits of light and dark have been released.",
        "code": "088/120", "rarity_label": "Serialized 007/100", "atk": 8, "hp": 12, "tier": "serialized"
    }),
]

for fname, cfg in CARDS:
    im = render_standard_card(cfg)
    im.save(os.path.join(OUT, fname), optimize=True)
    print("Rendered", fname)

# Tier 3: Full Art Borderless
full_art = render_full_art_card({
    "name": "Eater of Worlds",
    "subtitle": "Colossal Guardian of the Corruption",
    "cost": 5,
    "art": "art-eater-of-worlds.jpg", "focus": (0.5, 0.32),
    "type_line": "Boss · Corruption · Worm", "depth": "Depth 2",
    "abilities": [
        ("Split & Swarm.", "When damaged, summon two 2/2 Eater Segments with Swift to your Arena.")
    ],
    "code": "095/120", "atk": 6, "hp": 9
})
full_art.save(os.path.join(OUT, "tier-3-fullart.png"), optimize=True)
print("Rendered tier-3-fullart.png")

# Tier 6: Video Game Alternate Art (Moon Lord 16-bit Sprite Tribute)
vg_alt = render_vg_alt_art_card()
vg_alt.save(os.path.join(OUT, "tier-6-vg-altart.png"), optimize=True)
print("Rendered tier-6-vg-altart.png")

# Physical-to-Digital Code Card
code_c = render_code_card()
code_c.save(os.path.join(OUT, "card-digital-code.png"), optimize=True)
print("Rendered card-digital-code.png")
