"""Sculpted top-left Ore Cost hex emblem for Terraria TCG v10.1."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

G = "/usr/share/fonts/truetype/sand-box/google/"
F_NUM = G + "Lilita One/LilitaOne-Regular.ttf"
F_LBL = G + "Barlow Condensed/BarlowCondensed-ExtraBold.ttf"
SS = 4

# palette: core_top, core_bottom, rim_light, rim_dark, facet highlight
PAL = {
  "the-guide":      dict(core=((34, 140, 92), (8, 62, 42)), rim=((255, 226, 140), (150, 100, 28)), edge=(46, 30, 8)),
  "eye-of-cthulhu": dict(core=((214, 48, 62), (92, 8, 22)), rim=((255, 214, 130), (140, 84, 26)), edge=(48, 16, 8)),
  "bloodmoon":      dict(core=((226, 36, 64), (70, 4, 18)), rim=((255, 150, 168), (120, 14, 36)), edge=(30, 2, 8)),
  "the-dryad":      dict(core=((70, 196, 128), (14, 104, 70)), rim=((255, 220, 130), (176, 116, 30)), edge=(56, 34, 6)),
  "skeletron":      dict(core=((150, 96, 210), (58, 26, 110)), rim=((236, 240, 248), (110, 116, 132)), edge=(24, 22, 34)),
  "the-truffle":    dict(core=((64, 140, 236), (14, 52, 140)), rim=((226, 244, 255), (96, 150, 190)), edge=(10, 30, 56)),
  "ink":            dict(core=((252, 249, 238), (222, 216, 200)), rim=((250, 246, 234), (150, 146, 138)), edge=(12, 10, 12)),
}

def hex_pts(cx, cy, r, rot=0.0):
    return [(cx + r * math.cos(math.radians(60 * i + rot)), cy + r * math.sin(math.radians(60 * i + rot))) for i in range(6)]

def vgrad(W, H, top, bot):
    a = np.linspace(0, 1, H)[:, None, None]
    arr = np.array(top)[None, None] * (1 - a) + np.array(bot)[None, None] * a
    return Image.fromarray(np.repeat(arr, W, axis=1).astype(np.uint8), "RGB").convert("RGBA")

def radial(W, H, cx, cy, r, inner, outer):
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.clip(np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r, 0, 1) ** 1.3
    arr = np.array(inner)[None, None] * (1 - d[..., None]) + np.array(outer)[None, None] * d[..., None]
    return Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")

def make_hex(size, pal_key, num, ink=False):
    """Return RGBA emblem of `size` px wide (pointy-top hexagon), with padding for shadow."""
    pad = 14
    S = size
    W = (S + pad * 2) * SS
    H = (int(S * 1.12) + pad * 2) * SS
    cx, cy = W / 2, H / 2
    R = S * SS / 2 / math.cos(math.radians(30))  # vertex radius; width = 2*R*cos30 = S
    p = PAL[pal_key]
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    def mask(rr, rot=-90):
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).polygon(hex_pts(cx, cy, rr, rot), fill=255)
        return m

    # outer dark stroke
    L.paste(p["edge"] + (255,), (0, 0), mask(R))
    # metallic rim gradient
    rim = vgrad(W, H, p["rim"][0], p["rim"][1])
    L.paste(rim, (0, 0), mask(R - 3.2 * SS))
    # rim bevel: lighter upper-left facet band via second hex offset
    hi = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    hd = ImageDraw.Draw(hi)
    hd.polygon(hex_pts(cx, cy, R - 3.2 * SS, -90), outline=(255, 255, 255, 150))
    # dark inner groove
    L.paste(p["edge"] + (255,), (0, 0), mask(R - 11.5 * SS))
    # inner rim highlight line
    inner_rim = vgrad(W, H, tuple(min(255, int(c * 1.05)) for c in p["rim"][0]), p["rim"][1])
    L.paste(inner_rim, (0, 0), mask(R - 13.0 * SS))
    L.paste(p["edge"] + (255,), (0, 0), mask(R - 16.0 * SS))
    # gemstone core
    Rc = R - 17.5 * SS
    core = radial(W, H, cx - Rc * 0.25, cy - Rc * 0.35, Rc * 1.5, p["core"][0], p["core"][1])
    cm = mask(Rc)
    L.paste(core, (0, 0), cm)
    # crystal facets: 6 triangles from center to vertices, alternating light/dark
    fac = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fac)
    verts = hex_pts(cx, cy, Rc, -90)
    alphas = [70, 0, 40, 0, 55, 0] if not ink else [40, 0, 26, 0, 34, 0]
    darks = [0, 60, 0, 70, 0, 50] if not ink else [0, 30, 0, 36, 0, 26]
    for i in range(6):
        tri = [(cx, cy), verts[i], verts[(i + 1) % 6]]
        if alphas[i]:
            fd.polygon(tri, fill=(255, 255, 255, alphas[i]))
        if darks[i]:
            fd.polygon(tri, fill=(0, 0, 0, darks[i]))
    fm = Image.composite(fac.split()[3], Image.new("L", (W, H), 0), cm)
    fac.putalpha(fm)
    L.alpha_composite(fac)
    # facet seam lines
    sd = ImageDraw.Draw(L)
    for v in verts:
        sd.line([(cx, cy), v], fill=(255, 255, 255, 38) if not ink else (0, 0, 0, 30), width=max(1, SS // 2))
    # glossy top highlight
    gl = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(gl)
    gd.ellipse([cx - Rc * 0.72, cy - Rc * 0.95, cx + Rc * 0.55, cy - Rc * 0.25], fill=70 if not ink else 0)
    gl = Image.composite(gl, Image.new("L", (W, H), 0), cm)
    L.paste((255, 255, 255, 255), (0, 0), gl)

    out_w, out_h = W // SS, H // SS
    L = L.resize((out_w, out_h), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(L)
    ccx, ccy = out_w / 2, out_h / 2
    # numeral
    fs = int(S * 0.50)
    fn = ImageFont.truetype(F_NUM, fs)
    txt = str(num)
    bb = d.textbbox((0, 0), txt, font=fn, stroke_width=4)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    fill = (18, 16, 18) if ink else (255, 252, 240)
    stroke = (255, 255, 255) if ink else (20, 10, 8)
    ny = ccy - S * 0.10
    if not ink:
        d.text((ccx - tw / 2 - bb[0] + 2, ny - th / 2 - bb[1] + 3), txt, font=fn, fill=(0, 0, 0, 120))
    d.text((ccx - tw / 2 - bb[0], ny - th / 2 - bb[1]), txt, font=fn, fill=fill, stroke_width=4 if not ink else 0, stroke_fill=stroke)
    # ORE micro label
    fl = ImageFont.truetype(F_LBL, int(S * 0.15))
    bb = d.textbbox((0, 0), "ORE", font=fl, stroke_width=2)
    lw, lh = bb[2] - bb[0], bb[3] - bb[1]
    ly = ccy + S * 0.25
    d.text((ccx - lw / 2 - bb[0], ly - lh / 2 - bb[1]), "ORE", font=fl,
           fill=(20, 18, 20) if ink else (255, 236, 180),
           stroke_width=0 if ink else 2, stroke_fill=(30, 14, 6))
    # drop shadow
    canvas = Image.new("RGBA", L.size, (0, 0, 0, 0))
    shm = L.split()[3]
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (3, 6), shm)
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    canvas.alpha_composite(sh)
    canvas.alpha_composite(L)
    return canvas, pad

def paste_hex(im, cx, cy, size, pal_key, num, ink=False):
    em, pad = make_hex(size, pal_key, num, ink)
    im.alpha_composite(em, (int(round(cx - em.width / 2)), int(round(cy - em.height / 2))))
