#!/usr/bin/env python3
"""v10.0 retouch: ATK/HP shields, ORE·Depth pill, synced Terraria TCG rules text on 16 base cards.
Reads clean v9.8 cards from /tmp/cards_v98_backup, writes to assets/cards_v98/."""
import sys, json
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC = Path("/tmp/cards_v98_backup")
OUT = Path("/workspace/terraria-tcg-pitch-deck/assets/cards_v98")
DBG = Path("/workspace/terraria-tcg-pitch-deck/v10work")
G = "/usr/share/fonts/truetype/sand-box/google/"
F_SHIELD = G + "Lilita One/LilitaOne-Regular.ttf"
F_TITLE = G + "Lilita One/LilitaOne-Regular.ttf"
F_BODY = G + "Barlow Semi Condensed/BarlowSemiCondensed-Bold.ttf"
F_BODY_INK = G + "Barlow Semi Condensed/BarlowSemiCondensed-SemiBold.ttf"
F_BAR = G + "Barlow Condensed/BarlowCondensed-Bold.ttf"
F_PILL = G + "Barlow Condensed/BarlowCondensed-ExtraBold.ttf"

CHARS = {
  "the-guide": dict(cost=2, depth=1, atk=3, hp=5, abil=[
      ("GUIDING LIGHT", "Day: Look at the top 3 cards of your deck and add 1 Weapon or Biome to your hand."),
      ("FLAMING ARROW", "Exhaust: Deal 2 damage to an opposing unit or Boss.")]),
  "eye-of-cthulhu": dict(cost=5, depth=2, atk=5, hp=9, abil=[
      ("SWARM ATTACK", "Nightfall: Summon two 1/1 Servant tokens with Intercept."),
      ("RAPID DASH", "Attack: Deal +3 ATK burst damage if your opponent controls no Biome.")]),
  "the-dryad": dict(cost=3, depth=1, atk=4, hp=6, abil=[
      ("DRYAD\u2019S BLESSING", "Your Town NPCs and Hero gain +1 HP at the start of each Day."),
      ("PURIFYING ROOTS", "Exhaust: Restore 2 HP to an ally and clear Nightfall debuffs.")]),
  "skeletron": dict(cost=6, depth=3, atk=7, hp=10, abil=[
      ("HAND SWEEP", "Attack: Deal 3 damage to up to two opposing Town NPCs or units."),
      ("SPINNING SKULL", "Nightfall: Exhaust 1 opposing blocker and deal 2 damage to the opposing Hero.")]),
  "the-truffle": dict(cost=4, depth=2, atk=3, hp=6, abil=[
      ("SHROOMITE SPORES", "Glowing Mushroom Biome: Generate +1 Ore at the start of your turn."),
      ("FUNGI SHIELD", "Intercept: Prevent 2 combat damage and restore 1 HP to an ally.")]),
}
# HP shield palettes (face_top, face_bottom, rim)
HP_PAL = {
  "the-guide": ((126, 196, 92), (46, 118, 52), (196, 236, 150)),
  "eye-of-cthulhu": ((232, 84, 84), (150, 22, 34), (255, 170, 160)),
  "the-dryad": ((110, 206, 120), (28, 122, 72), (190, 245, 190)),
  "skeletron": ((176, 132, 222), (92, 52, 150), (226, 200, 250)),
  "the-truffle": ((96, 190, 245), (28, 104, 186), (186, 230, 255)),
}
ATK_PAL = ((248, 210, 96), (176, 112, 30), (255, 238, 170))
INK_ACC = {"the-guide": (76, 140, 72), "eye-of-cthulhu": (196, 54, 52), "the-dryad": (214, 166, 58),
           "skeletron": (132, 92, 170), "the-truffle": (64, 140, 210)}
# Title colors for parchment/ink boxes (fill, stroke)
TITLE_COL = {
  "the-guide": ((150, 214, 72), (24, 52, 20)),
  "eye-of-cthulhu": ((240, 60, 52), (52, 8, 10)),
  "the-dryad": ((244, 196, 72), (60, 38, 8)),
  "skeletron": ((182, 132, 232), (34, 16, 56)),
  "the-truffle": ((80, 182, 240), (10, 34, 60)),
}

# per card: shield union box (x0,y0,x1,y1); text rect (x0,y0,x1,y1); style
CARDS = {
  "framed-the-guide":       dict(sh=(822, 82, 1122, 266), tr=(242, 1176, 1092, 1510), st="framed"),
  "framed-eye-of-cthulhu":  dict(sh=(814, 74, 1130, 266), tr=(234, 1164, 1092, 1510), st="framed"),
  "framed-the-dryad":       dict(sh=(838, 70, 1144, 242), tr=(272, 1140, 1098, 1510), st="framed"),
  "framed-skeletron":       dict(sh=(836, 52, 1128, 248), tr=(226, 1222, 1098, 1510), st="framed"),
  "framed-the-truffle":     dict(sh=(844, 86, 1132, 242), tr=(242, 1176, 1100, 1506), st="framed"),
  "fullart-the-guide":      dict(sh=(822, 82, 1122, 264), tr=(244, 1176, 1094, 1508), st="fullart"),
  "fullart-eye-of-cthulhu": dict(sh=(814, 72, 1130, 264), tr=(238, 1172, 1100, 1512), st="fullart"),
  "fullart-the-dryad":      dict(sh=(838, 72, 1128, 242), tr=(284, 1140, 1104, 1510), st="fullart"),
  "fullart-skeletron":      dict(sh=(838, 54, 1128, 252), tr=(238, 1174, 1100, 1510), st="fullart"),
  "fullart-the-truffle":    dict(sh=(842, 78, 1132, 244), tr=(246, 1172, 1100, 1508), st="fullart"),
  "ink-the-guide":          dict(sh=(838, 116, 1098, 260), tr=(272, 1058, 1052, 1446), st="ink"),
  "ink-eye-of-cthulhu":     dict(sh=(868, 116, 1082, 242), tr=(306, 1054, 1050, 1453), st="ink"),
  "ink-the-dryad":          dict(sh=(822, 134, 1040, 264), tr=(330, 1056, 1046, 1446), st="ink"),
  "ink-skeletron":          dict(sh=(842, 122, 1076, 234), tr=(318, 1058, 1044, 1448), st="ink"),
  "ink-the-truffle":        dict(sh=(838, 98, 1076, 264), tr=(310, 1060, 1066, 1446), st="ink"),
  "pixel-the-dryad":        dict(sh=(838, 72, 1144, 242), tr=(274, 1140, 1104, 1510), st="pixel"),
}
if Path(DBG / "card_overrides.json").exists():
    for k, v in json.load(open(DBG / "card_overrides.json")).items():
        CARDS[k].update({kk: tuple(vv) if isinstance(vv, list) else vv for kk, vv in v.items()})

SS = 4  # supersample

def font(p, s): return ImageFont.truetype(p, s)

def shield_poly(w, h, inset=0):
    pts = [(0.20, 0.0), (0.80, 0.0), (1.0, 0.13), (1.0, 0.66), (0.5, 1.0), (0.0, 0.66), (0.0, 0.13)]
    # inset approximately by scaling about center
    cx, cy = w / 2, h * 0.47
    sx = (w - 2 * inset) / w; sy = (h - 2 * inset) / h
    return [((x * w - cx) * sx + cx, (y * h - cy) * sy + cy) for x, y in pts]

def grad_layer(w, h, top, bot):
    a = np.linspace(0, 1, h)[:, None]
    arr = (np.array(top)[None, None, :] * (1 - a[..., None]) + np.array(bot)[None, None, :] * a[..., None])
    arr = np.repeat(arr, w, axis=1)
    return Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")

def draw_shield(im, x0, y0, x1, y1, label, value, pal, ink=False, ink_col=None):
    w, h = (x1 - x0), (y1 - y0)
    W, H = w * SS, h * SS
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    def mask_for(inset):
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).polygon(shield_poly(W, H, inset * SS), fill=255)
        return m
    if ink:
        layer.paste((14, 12, 14, 255), (0, 0), mask_for(0))
        layer.paste((250, 246, 234, 255), (0, 0), mask_for(6))
        layer.paste(ink_col + (255,), (0, 0), mask_for(10))
        # halftone dots lower area
        dots = Image.new("L", (W, H), 0); dd = ImageDraw.Draw(dots)
        step = 9 * SS
        for yy in range(int(H * 0.55), H, step):
            for xx in range((yy // step % 2) * step // 2, W, step):
                dd.ellipse([xx, yy, xx + 2.4 * SS, yy + 2.4 * SS], fill=70)
        dm = Image.composite(dots, Image.new("L", (W, H), 0), mask_for(10))
        layer.paste((0, 0, 0, 255), (0, 0), dm)
    else:
        top, bot, rim = pal
        layer.paste((18, 14, 12, 255), (0, 0), mask_for(0))
        rimg = grad_layer(W, H, rim, tuple(int(c * 0.55) for c in bot))
        layer.paste(rimg, (0, 0), mask_for(6))
        layer.paste((26, 20, 16, 255), (0, 0), mask_for(13))
        face = grad_layer(W, H, top, bot)
        layer.paste(face, (0, 0), mask_for(16))
        # gloss on upper face
        gl = Image.new("L", (W, H), 0)
        ImageDraw.Draw(gl).polygon([(p[0], min(p[1], H * 0.40)) for p in shield_poly(W, H, 18 * SS)], fill=46)
        layer.paste((255, 255, 255, 255), (0, 0), gl)
        # bevel shine line on top edge
        ImageDraw.Draw(layer).line([(W * 0.24, 9.5 * SS), (W * 0.76, 9.5 * SS)], fill=rim + (220,), width=2 * SS)
    layer = layer.resize((w, h), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(layer)
    fill = (255, 250, 232) if not ink else (255, 255, 255)
    stroke = (22, 16, 12) if not ink else (10, 10, 10)
    fl = font(F_SHIELD, int(h * 0.19))
    bb = d.textbbox((0, 0), label, font=fl, stroke_width=3)
    d.text(((w - (bb[2] - bb[0])) / 2 - bb[0], h * 0.10 - bb[1]), label, font=fl, fill=fill, stroke_width=3, stroke_fill=stroke)
    fs = int(h * (0.46 if len(str(value)) == 1 else 0.42))
    fn = font(F_SHIELD, fs)
    bb = d.textbbox((0, 0), str(value), font=fn, stroke_width=5)
    tw = bb[2] - bb[0]
    while tw > w * 0.80:
        fs -= 2; fn = font(F_SHIELD, fs); bb = d.textbbox((0, 0), str(value), font=fn, stroke_width=5); tw = bb[2] - bb[0]
    cy = h * 0.58
    d.text(((w - tw) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]), str(value), font=fn, fill=fill, stroke_width=5, stroke_fill=stroke)
    # drop shadow
    sh = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 120), (8 + 3, 8 + 5), layer.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(4))
    im.alpha_composite(sh, (x0 - 8, y0 - 8))
    im.alpha_composite(layer, (x0, y0))

def draw_pill(im, x0, y0, x1, y1, text, ink=False, ink_col=None):
    w, h = x1 - x0, y1 - y0
    W, H = w * SS, h * SS
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    r = H // 2
    if ink:
        d.rounded_rectangle([0, 0, W - 1, H - 1], radius=r, fill=(14, 12, 14, 255))
        d.rounded_rectangle([4 * SS, 4 * SS, W - 1 - 4 * SS, H - 1 - 4 * SS], radius=r - 4 * SS, outline=(250, 246, 234, 255), width=int(1.6 * SS))
    else:
        d.rounded_rectangle([0, 0, W - 1, H - 1], radius=r, fill=(16, 12, 10, 255))
        rim = grad_layer(W, H, (255, 232, 150), (150, 96, 26))
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([3 * SS, 3 * SS, W - 1 - 3 * SS, H - 1 - 3 * SS], radius=r - 3 * SS, fill=255)
        L.paste(rim, (0, 0), m)
        face = grad_layer(W, H, (48, 40, 52), (14, 12, 20))
        m2 = Image.new("L", (W, H), 0); ImageDraw.Draw(m2).rounded_rectangle([7 * SS, 7 * SS, W - 1 - 7 * SS, H - 1 - 7 * SS], radius=r - 7 * SS, fill=255)
        L.paste(face, (0, 0), m2)
    L = L.resize((w, h), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(L)
    # ore gem
    gx, gy, gs = h * 0.62, h / 2, h * 0.24
    gem = [(gx, gy - gs), (gx + gs * 0.85, gy), (gx, gy + gs), (gx - gs * 0.85, gy)]
    d.polygon(gem, fill=(255, 196, 64) if not ink else (255, 255, 255), outline=(30, 20, 10) if not ink else (0, 0, 0))
    fs = int(h * 0.60)
    fn = font(F_SHIELD, fs)
    bb = d.textbbox((0, 0), text, font=fn)
    while bb[2] - bb[0] > w - h * 1.6:
        fs -= 1; fn = font(F_SHIELD, fs); bb = d.textbbox((0, 0), text, font=fn)
    tx = h * 0.62 + gs + (w - (h * 0.62 + gs) - (bb[2] - bb[0])) / 2 - bb[0] - h * 0.12
    d.text((tx, (h - (bb[3] - bb[1])) / 2 - bb[1]), text, font=fn, fill=(255, 238, 190) if not ink else (255, 255, 255))
    sh = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 110), (8 + 2, 8 + 4), L.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(3))
    im.alpha_composite(sh, (x0 - 8, y0 - 8)); im.alpha_composite(L, (x0, y0))

def coons_fill(arr, x0, y0, x1, y1, band=6):
    """Smooth fill of rect from its border ring (median over a band outside)."""
    reg = arr.astype(np.float32)
    top = np.median(reg[y0 - band:y0, x0:x1], axis=0)
    bot = np.median(reg[y1:y1 + band, x0:x1], axis=0)
    lef = np.median(reg[y0:y1, x0 - band:x0], axis=1)
    rig = np.median(reg[y0:y1, x1:x1 + band], axis=1)
    from scipy.ndimage import gaussian_filter1d as g1
    top = g1(top, 30, axis=0, mode="nearest"); bot = g1(bot, 30, axis=0, mode="nearest")
    lef = g1(lef, 30, axis=0, mode="nearest"); rig = g1(rig, 30, axis=0, mode="nearest")
    h, w = y1 - y0, x1 - x0
    v = np.linspace(0, 1, h)[:, None, None]; u = np.linspace(0, 1, w)[None, :, None]
    P = (1 - v) * top[None] + v * bot[None] + (1 - u) * lef[:, None] + u * rig[:, None]
    c00 = (top[0] + lef[0]) / 2; c01 = (top[-1] + rig[0]) / 2
    c10 = (bot[0] + lef[-1]) / 2; c11 = (bot[-1] + rig[-1]) / 2
    P -= (1 - u) * (1 - v) * c00 + u * (1 - v) * c01 + (1 - u) * v * c10 + u * v * c11
    return P

def wrap(d, text, fn, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=fn) <= maxw: cur = t
        else: lines.append(cur); cur = wd
    lines.append(cur); return lines

def detect_text_rows(arr, tr):
    """Find vertical extent of existing content inside tr, to align new titles with icons."""
    return None

def typeset(im, tr, abil, char, style):
    x0, y0, x1, y1 = tr
    d = ImageDraw.Draw(im)
    maxw = x1 - x0 - 34
    tfill, tstroke = TITLE_COL[char]
    if style == "fullart":
        tstroke = (10, 12, 18); body_fill = (250, 250, 246); body_stroke = (8, 10, 16); bsw = 2
    elif style == "ink":
        tfill = INK_ACC[char]; tstroke = (16, 14, 16); body_fill = (22, 20, 22); body_stroke = None; bsw = 0
    else:
        body_fill = (26, 22, 20); body_stroke = None; bsw = 0
    # choose sizes to fit
    for tsize, bsize in [(56, 36), (52, 34), (50, 33), (48, 32), (46, 31), (44, 30), (42, 29), (40, 28)]:
        ft = font(F_TITLE, tsize); fb = font(F_BODY_INK if style == "ink" else F_BODY, bsize)
        blocks = [(t, wrap(d, b, fb, maxw)) for t, b in abil]
        lh = int(bsize * 1.18)
        hts = [tsize * 1.08 + 6 + len(ls) * lh for _, ls in blocks]
        if sum(hts) + 40 <= (y1 - y0) - 24: break
    gap = ((y1 - y0) - sum(hts)) / 3.0
    # align each block to the icon centers: icons sit at roughly 1/4 and 3/4 of box height
    y = y0 + gap
    for (t, ls), hh in zip(blocks, hts):
        tx = x0 + 10
        tsw = 4 if style != "ink" else 2
        d.text((tx + (3 if style != "ink" else 0), y + 3), t, font=ft, fill=(0, 0, 0, 90) if style != "ink" else None) if style != "ink" else None
        d.text((tx, y), t, font=ft, fill=tfill, stroke_width=tsw, stroke_fill=tstroke)
        yy = y + tsize * 1.08 + 6
        for ln in ls:
            # bold rules keyword before colon
            if ":" in ln and ln == ls[0]:
                kw, rest = ln.split(":", 1)
                kwf = font(G + "Barlow Semi Condensed/BarlowSemiCondensed-ExtraBold.ttf", fb.size)
                d.text((tx, yy), kw + ":", font=kwf, fill=body_fill if style != "fullart" else (255, 224, 140), stroke_width=bsw, stroke_fill=body_stroke)
                kx = tx + d.textlength(kw + ":", font=kwf)
                d.text((kx, yy), rest, font=fb, fill=body_fill, stroke_width=bsw, stroke_fill=body_stroke)
            else:
                d.text((tx, yy), ln, font=fb, fill=body_fill, stroke_width=bsw, stroke_fill=body_stroke)
            yy += lh
        y += hh + gap

def clean_parchment(im, tr):
    x0, y0, x1, y1 = tr
    arr = np.array(im.convert("RGB"))
    P = coons_fill(arr, x0, y0, x1, y1, band=4)
    # subtle grain matching surroundings
    ring = arr[y0 - 6:y0, x0:x1].astype(np.float32)
    sd = float(np.clip(ring.std(axis=(0, 1)).mean(), 0, 6))
    rng = np.random.default_rng(7)
    P = P + rng.normal(0, sd * 0.6, P.shape[:2])[..., None]
    patch = np.clip(P, 0, 255).astype(np.uint8)
    # feathered alpha (8px)
    h, w = y1 - y0, x1 - x0
    fe = 8
    ay = np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]; ax = np.minimum(np.arange(w), np.arange(w)[::-1])[None, :]
    a = np.clip(np.minimum(ay, ax) / fe, 0, 1)[..., None]
    base = arr[y0:y1, x0:x1].astype(np.float32)
    arr[y0:y1, x0:x1] = (base * (1 - a) + patch * a).astype(np.uint8)
    return Image.fromarray(arr).convert("RGBA")

def clean_ink(im, tr):
    x0, y0, x1, y1 = tr
    arr = np.array(im.convert("RGB"))
    sub = arr[y0:y1, x0:x1].copy()
    gray = cv2.cvtColor(sub, cv2.COLOR_RGB2GRAY).astype(np.int16)
    bg = cv2.medianBlur(cv2.cvtColor(sub, cv2.COLOR_RGB2GRAY), 41).astype(np.int16)
    hsv = cv2.cvtColor(sub, cv2.COLOR_RGB2HSV)
    m = (((bg - gray) > 45) | (hsv[..., 1] > 70)).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for k in range(1, n):
        if stats[k, cv2.CC_STAT_AREA] >= 25: keep[lab == k] = 1
    keep = cv2.morphologyEx(keep * 255, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))
    keep = cv2.dilate(keep, np.ones((5, 5), np.uint8))
    pad = 12
    big = arr[y0 - pad:y1 + pad, x0 - pad:x1 + pad].copy()
    bm = np.zeros(big.shape[:2], np.uint8); bm[pad:pad + (y1 - y0), pad:pad + (x1 - x0)] = keep
    inp = cv2.inpaint(big, bm, 6, cv2.INPAINT_TELEA)
    arr[y0:y1, x0:x1] = inp[pad:pad + (y1 - y0), pad:pad + (x1 - x0)]
    return Image.fromarray(arr).convert("RGBA")

def clean_fullart(im, tr):
    x0, y0, x1, y1 = tr
    arr = np.array(im.convert("RGB"))
    pad = 30
    sub = arr[y0 - pad:y1 + pad, x0 - pad:x1 + pad].copy()
    blur = cv2.GaussianBlur(sub, (0, 0), 12)
    diff = np.abs(sub.astype(np.int16) - blur.astype(np.int16)).max(axis=2)
    lum = sub.mean(axis=2)
    m = ((diff > 38) | (lum > 200)).astype(np.uint8) * 255
    m[:pad, :] = 0; m[-pad:, :] = 0; m[:, :pad] = 0; m[:, -pad:] = 0
    m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    inp = cv2.inpaint(sub, m, 7, cv2.INPAINT_TELEA)
    inp = cv2.GaussianBlur(inp, (0, 0), 14)
    # composite blurred inpaint inside rect only (feather 10)
    h, w = y1 - y0, x1 - x0
    region = inp[pad:pad + h, pad:pad + w].astype(np.float32)
    fe = 10
    ay = np.minimum(np.arange(h), np.arange(h)[::-1])[:, None]; ax = np.minimum(np.arange(w), np.arange(w)[::-1])[None, :]
    a = np.clip(np.minimum(ay, ax) / fe, 0, 1)[..., None]
    base = arr[y0:y1, x0:x1].astype(np.float32)
    arr[y0:y1, x0:x1] = (base * (1 - a) + region * a).astype(np.uint8)
    out = Image.fromarray(arr).convert("RGBA")
    # dark translucent rounded scrim + 1px highlight
    sc = Image.new("RGBA", out.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sc)
    sd.rounded_rectangle([x0 - 2, y0 - 2, x1 + 2, y1 + 2], radius=22, fill=(10, 14, 22, 196))
    sd.rounded_rectangle([x0 - 2, y0 - 2, x1 + 2, y1 + 2], radius=22, outline=(255, 255, 255, 70), width=2)
    out.alpha_composite(sc)
    return out

def draw_flat_bar(im, x1, y1, x2, y2, bg, text, fg, fs=26, stroke=None, sw=0):
    d = ImageDraw.Draw(im)
    d.rectangle([x1, y1, x2, y2], fill=bg)
    w, h = x2 - x1, y2 - y1
    while fs >= 14:
        f = font(F_BAR, fs); bb = d.textbbox((0, 0), text, font=f, stroke_width=sw)
        if bb[2] - bb[0] <= w - 16: break
        fs -= 1
    d.text((x1 + (w - (bb[2] - bb[0])) // 2 - bb[0], y1 + (h - (bb[3] - bb[1])) // 2 - bb[1]), text, font=f, fill=fg, stroke_width=sw, stroke_fill=stroke)

TRUFFLE_BAR = {
  "framed-the-truffle": ((170, 204, 646, 238), (226, 182, 92), (248, 248, 255), 26, (20, 26, 40), 2),
  "fullart-the-truffle": ((163, 204, 629, 244), (84, 158, 214), (250, 253, 255), 24, None, 0),
  "ink-the-truffle": ((278, 233, 818, 275), (243, 236, 218), (16, 22, 28), 26, None, 0),
}

def process(name):
    cfg = CARDS[name]
    char = name.split("-", 1)[1]
    st = cfg["st"]; c = CHARS[char]
    im = Image.open(SRC / (name + ".jpg")).convert("RGBA")
    # 1) ability text
    tr = cfg["tr"]
    im = clean_fullart(im, tr) if st == "fullart" else (clean_ink(im, tr) if st == "ink" else clean_parchment(im, tr))
    import os
    if os.environ.get("NOTEXT"):
        im.convert("RGB").crop((80, 1020, 1180, 1560)).save(DBG / ("clean_" + name + ".jpg"), quality=88); return None
    typeset(im, tr, c["abil"], char, st)
    # 2) truffle subtitle
    if name in TRUFFLE_BAR:
        (bx), bg, fg, fs, stc, sw = TRUFFLE_BAR[name]
        draw_flat_bar(im, *bx, bg, "GLOWING MUSHROOM \u2022 HARDMODE PREVIEW", fg, fs, stc, sw)
    # 3) shields
    sx0, sy0, sx1, sy1 = cfg["sh"]
    m = 6
    sx0 -= m; sy0 -= m; sx1 += m; sy1 += m
    gapw = 10
    sw_ = (sx1 - sx0 - gapw) // 2
    ink = st == "ink"
    draw_shield(im, sx0, sy0, sx0 + sw_, sy1, "ATK", c["atk"], ATK_PAL, ink=ink, ink_col=(30, 28, 32))
    draw_shield(im, sx1 - sw_, sy0, sx1, sy1, "HP", c["hp"], HP_PAL[char], ink=ink, ink_col=INK_ACC[char])
    # 4) ore/depth pill
    pw = max(250, sx1 - sx0)
    pcx = (sx0 + sx1) // 2
    px0 = min(pcx - pw // 2, 1150 - pw); py0 = sy1 + 8
    draw_pill(im, px0, py0, px0 + pw, py0 + 50, f"{c['cost']} ORE \u00b7 D{c['depth']}", ink=ink)
    im.convert("RGB").save(OUT / (name + ".jpg"), "JPEG", quality=93, optimize=True)
    return (px0, py0, px0 + pw, py0 + 50)

if __name__ == "__main__":
    names = sys.argv[1:] or list(CARDS)
    pills = {}
    for n in names:
        pills[n] = process(n)
        print("ok", n, "pill", pills[n])
    json.dump(pills, open(DBG / "pills.json", "w"))
