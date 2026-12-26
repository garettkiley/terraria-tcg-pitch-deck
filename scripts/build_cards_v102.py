#!/usr/bin/env python3
"""v10.2 card builder: from the clean v9.8 source cards (/tmp/cards_v98_backup) rebuild all 16 base cards with
  - old PWR/GRIT shield + corner badge footprints segmented (GrabCut) so the new ATK/HP shields fully encompass them
    (new shield silhouette = old footprint dilated), and the corner badge either fully covered by the Ore hex or the
    residual sliver exemplar-filled from matching nearby frame/art texture,
  - subtitle ribbon text erased and re-set along the measured ribbon centerline (curved/tilted per card),
  - synced Terraria TCG rules text (same typesetting as v10.0).
Usage: python3 scripts/build_cards_v102.py [names...]
Writes assets/cards_v98/<name>.jpg, v102work/png/<name>.png, v102work/geom.json"""
import sys, os, json, math
import numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import importlib.util
def _load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp)
    sv = sys.argv; sys.argv = [sv[0]]; sp.loader.exec_module(m); sys.argv = sv; return m
rt = _load("rt", os.path.join(HERE, "retouch_cards_v10.py"))
bc = _load("bc", os.path.join(HERE, "build_cards_v101.py"))
from ore_hex_v101 import paste_hex
from ribbon_v101 import replace_ribbon

SRC = "/tmp/cards_v98_backup"
OUT = os.path.join(ROOT, "assets/cards_v98")
WORK = os.path.join(ROOT, "v102work"); os.makedirs(WORK + "/png", exist_ok=True); os.makedirs(WORK + "/masks", exist_ok=True)
G = "/usr/share/fonts/truetype/sand-box/google/"
F_RIB = G + "Barlow Condensed/BarlowCondensed-ExtraBold.ttf"
F_SHIELD = G + "Lilita One/LilitaOne-Regular.ttf"
SS = 4

# ---------- segmentation of old badges ----------
RECT_OVR = {
  "ink-the-guide": {0: [835, 100, 958, 268], 1: [955, 100, 1082, 268], 2: [88, 88, 218, 254]},
  "ink-eye-of-cthulhu": {2: [100, 84, 244, 268]},
  "ink-the-dryad": {2: [116, 112, 270, 286]},
  "ink-skeletron": {2: [104, 104, 250, 318]},
  "ink-the-truffle": {2: [82, 84, 244, 270]},
  "framed-the-guide": {2: [80, 268, 172, 390]},
  "framed-the-dryad": {2: [80, 338, 175, 445]},
  "pixel-the-dryad": {2: [72, 326, 172, 445]},
}
_ovf = os.path.join(WORK, "rect_overrides.json")
if os.path.exists(_ovf):
    for k, v in json.load(open(_ovf)).items():
        RECT_OVR.setdefault(k, {}).update({int(a): b for a, b in v.items()})

def default_rects(name):
    x0, y0, x1, y1 = rt.CARDS[name]["sh"]; mx = (x0 + x1) // 2
    hx, hy, hs = bc.HEX[name]; ink = name.startswith("ink")
    a, b = (100, 120) if ink else (75, 95)
    r = [[x0 - 14, y0 - 14, mx + 2, y1 + 16], [mx - 2, y0 - 14, x1 + 14, y1 + 16], [hx - a, max(2, hy - b), hx + a, hy + b]]
    for k, v in RECT_OVR.get(name, {}).items(): r[k] = v
    return r

def grab(arr, rect, it=6):
    x0, y0, x1, y1 = rect; pad = 30
    X0, Y0 = max(0, x0 - pad), max(0, y0 - pad); X1, Y1 = min(arr.shape[1], x1 + pad), min(arr.shape[0], y1 + pad)
    sub = arr[Y0:Y1, X0:X1].copy()
    mask = np.zeros(sub.shape[:2], np.uint8)
    bgd = np.zeros((1, 65), np.float64); fgd = np.zeros((1, 65), np.float64)
    cv2.grabCut(cv2.cvtColor(sub, cv2.COLOR_RGB2BGR), mask, (x0 - X0, y0 - Y0, x1 - x0, y1 - y0), bgd, fgd, it, cv2.GC_INIT_WITH_RECT)
    m = ((mask == 1) | (mask == 3)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 1:
        k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); m = (lab == k).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    m = ndi.binary_fill_holes(m).astype(np.uint8)
    full = np.zeros(arr.shape[:2], np.uint8); full[Y0:Y1, X0:X1] = m
    return full

def old_masks(name, arr):
    f = os.path.join(WORK, "masks", name + ".npz")
    rects = default_rects(name)
    if os.path.exists(f):
        z = np.load(f)
        if list(z["rects"].ravel()) == list(np.array(rects).ravel()):
            return [z["m0"], z["m1"], z["m2"]]
    ms = [grab(arr, r) for r in rects]
    np.savez_compressed(f, m0=ms[0], m1=ms[1], m2=ms[2], rects=np.array(rects))
    return ms

def dil(m, r):
    if r <= 0: return m.astype(bool)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    return cv2.dilate(m.astype(np.uint8), k).astype(bool)

# ---------- shields fitted to the old footprint ----------
def vgrad(W, H, top, bot):
    a = np.linspace(0, 1, H)[:, None, None]
    arr = np.array(top)[None, None] * (1 - a) + np.array(bot)[None, None] * a
    return np.repeat(arr, W, axis=1)

def draw_fitted_shield(im, sil, label, value, pal, ink=False, ink_col=None):
    """sil: bool full-image silhouette (already covers old footprint)."""
    ys, xs = np.nonzero(sil)
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    w, h = x1 - x0, y1 - y0
    crop = sil[y0:y1, x0:x1].astype(np.uint8) * 255
    cs, _ = cv2.findContours(crop, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    c = cv2.convexHull(c)  # convex hull of the (dilated) old footprint: crisp straight bevel edges, still covers 100%
    poly = cv2.approxPolyDP(c, 1.2, True)[:, 0, :].astype(np.float32)
    W, H = w * SS, h * SS
    M0 = Image.new("L", (W, H), 0)
    ImageDraw.Draw(M0).polygon([(float(p[0] * SS + SS / 2), float(p[1] * SS + SS / 2)) for p in poly], fill=255)
    m0 = np.array(M0)
    dt = cv2.distanceTransform((m0 > 127).astype(np.uint8), cv2.DIST_L2, 5)
    def inset(r):
        return np.clip((dt - r * SS) / (SS * 0.9), 0, 1)
    L = np.zeros((H, W, 4), np.float32)
    def put(rgb, a):
        a = a[..., None]
        if np.ndim(rgb) == 1 or isinstance(rgb, tuple): rgb = np.array(rgb, np.float32)[None, None, :]
        L[..., :3] = L[..., :3] * (1 - a) + rgb * a
        L[..., 3:] = np.maximum(L[..., 3:], a * 255)
    yy = np.arange(H)[:, None] / H
    if ink:
        put((14, 12, 14), m0 / 255.0)
        put((250, 246, 234), inset(6))
        put(ink_col, inset(10))
        dots = Image.new("L", (W, H), 0); dd = ImageDraw.Draw(dots); step = 9 * SS
        for y in range(int(H * 0.55), H, step):
            for x in range((y // step % 2) * step // 2, W, step):
                dd.ellipse([x, y, x + 2.4 * SS, y + 2.4 * SS], fill=70)
        put((0, 0, 0), np.array(dots) / 255.0 * inset(10))
    else:
        top, bot, rim = pal
        put((18, 14, 12), m0 / 255.0)
        put(vgrad(W, H, rim, tuple(int(c * 0.55) for c in bot)), inset(6))
        put((26, 20, 16), inset(12.5))
        put(vgrad(W, H, top, bot), inset(15.5))
        gl = inset(18) * (yy < 0.40) * (46 / 255.0)
        put((255, 255, 255), gl)
        # thin bevel highlight just inside the rim on the upper half
        band = (inset(7.5) - inset(9.5)) * np.clip((0.35 - yy) / 0.35, 0, 1) * 0.85
        put(rim, np.clip(band, 0, 1))
    layer = Image.fromarray(np.clip(L, 0, 255).astype(np.uint8), "RGBA").resize((w, h), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(layer)
    fill = (255, 250, 232) if not ink else (255, 255, 255)
    stroke = (22, 16, 12) if not ink else (10, 10, 10)
    # usable width at label/value heights from the silhouette rows
    def roww(fy):
        r = crop[int(min(h - 1, max(0, fy * h)))] > 0
        xs_ = np.nonzero(r)[0]; return (xs_.min(), xs_.max()) if len(xs_) else (0, w)
    fl = ImageFont.truetype(F_SHIELD, int(min(h * 0.19, w * 0.30)))
    bb = d.textbbox((0, 0), label, font=fl, stroke_width=3)
    lx0, lx1 = roww(0.17); lcx = (lx0 + lx1) / 2
    d.text((lcx - (bb[2] - bb[0]) / 2 - bb[0], h * 0.105 - bb[1]), label, font=fl, fill=fill, stroke_width=3, stroke_fill=stroke)
    sval = str(value)
    fs = int(h * (0.46 if len(sval) == 1 else 0.42))
    vx0, vx1 = roww(0.58); vcx = (vx0 + vx1) / 2
    while True:
        fn = ImageFont.truetype(F_SHIELD, fs); bb = d.textbbox((0, 0), sval, font=fn, stroke_width=5)
        if bb[2] - bb[0] <= (vx1 - vx0) * 0.80 or fs < 20: break
        fs -= 2
    cy = h * 0.585
    d.text((vcx - (bb[2] - bb[0]) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]), sval, font=fn, fill=fill, stroke_width=5, stroke_fill=stroke)
    sh = Image.new("RGBA", (w + 24, h + 24), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 120), (12 + 3, 12 + 5), layer.split()[3]); sh = sh.filter(ImageFilter.GaussianBlur(4))
    im.alpha_composite(sh, (int(x0) - 12, int(y0) - 12))
    im.alpha_composite(layer, (int(x0), int(y0)))

# ---------- hex fit ----------
def hex_inside(xs, ys, cx, cy, S, margin=2.0):
    Sm = S - 2 * margin
    R = Sm / math.sqrt(3)
    dx = np.abs(xs - cx); dy = np.abs(ys - cy)
    return (dx <= Sm / 2) & (dy <= R - dx / math.sqrt(3))

def hex_mask(shape, cx, cy, S):
    H, W = shape
    yy, xx = np.mgrid[0:H, 0:W]
    return hex_inside(xx, yy, cx, cy, S, margin=0)

def fit_hex(m, Smin, Smax, xlim=None, ylim_top=None):
    cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    pts = np.concatenate([c[:, 0, :] for c in cs]).astype(np.float32)
    xs, ys = pts[:, 0], pts[:, 1]
    bx, by = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    best = None
    for S in range(Smin, Smax + 1, 2):
        for cx in np.arange(bx - 24, bx + 25, 2):
            if xlim is not None and cx + S / 2 > xlim: continue
            for cy in np.arange(by - 30, by + 31, 2):
                if ylim_top is not None and cy - S / math.sqrt(3) < ylim_top: continue
                out = (~hex_inside(xs, ys, cx, cy, S)).sum()
                key = (out, S)
                if best is None or key < best[0]: best = (key, cx, cy, S)
        if best is not None and best[0][0] == 0: break
    (out, _), cx, cy, S = best
    # refine: among zero/min-uncovered configs at this S, prefer the one closest to bbox center
    return float(cx), float(cy), int(S), int(out)

# ---------- exemplar fill ----------
def exemplar_fill(arr, T, bad, rng=220, step=2):
    """Fill bool region T by copying the best-matching shifted patch (boundary SSD), source avoiding bad."""
    H, W = T.shape
    out = arr.copy()
    lab, n = ndi.label(T)
    for k in range(1, n + 1):
        t = lab == k
        if t.sum() < 3: continue
        ring = dil(t, 8) & ~t & ~bad
        ys, xs = np.nonzero(t); rys, rxs = np.nonzero(ring)
        if len(rys) < 10: rys, rxs = np.nonzero(dil(t, 8) & ~t)
        allys = np.concatenate([ys, rys]); allxs = np.concatenate([xs, rxs])
        tgt = arr[rys, rxs].astype(np.float32)
        badd = dil(bad | t, 3)
        best = None
        for dy in range(-rng, rng + 1, step):
            sy = allys + dy
            if sy.min() < 0 or sy.max() >= H: continue
            for dx in range(-rng, rng + 1, step):
                if abs(dx) < 6 and abs(dy) < 6: continue
                sx = allxs + dx
                if sx.min() < 0 or sx.max() >= W: continue
                if badd[sy, sx].any(): continue
                e = ((arr[rys + dy, rxs + dx].astype(np.float32) - tgt) ** 2).mean()
                if best is None or e < best[0]: best = (e, dx, dy)
        if best is None:
            m8 = (t * 255).astype(np.uint8)
            out = cv2.inpaint(out, m8, 5, cv2.INPAINT_TELEA); continue
        _, dx, dy = best
        tt = dil(t, 2)
        a = np.clip(ndi.distance_transform_edt(tt) / 2.5, 0, 1)
        yy, xx = np.nonzero(tt)
        src = arr[yy + dy, xx + dx].astype(np.float32)
        al = a[yy, xx][:, None]
        out[yy, xx] = (out[yy, xx] * (1 - al) + src * al).astype(np.uint8)
    return out


def erase_text(im, a, cen, box, mode, thr, dil_r=2):
    """Erase old ribbon text in ORIGINAL coords (no resampling): detect text inside the rotated box, TELEA-inpaint only those pixels."""
    base = im.convert("RGB"); arr = np.array(base)
    rm = Image.new("L", base.size, 0); ImageDraw.Draw(rm).rectangle(list(box), fill=255)
    rm = np.array(rm.rotate(-a, resample=Image.Resampling.NEAREST, center=cen)) > 0
    ys, xs = np.nonzero(rm); X0, Y0, X1, Y1 = max(0, xs.min() - 30), max(0, ys.min() - 30), xs.max() + 31, ys.max() + 31
    sub = arr[Y0:Y1, X0:X1]
    gray = cv2.cvtColor(sub, cv2.COLOR_RGB2GRAY).astype(np.int16)
    bg = cv2.medianBlur(gray.astype(np.uint8), 31).astype(np.int16)
    if mode == "dark": m = (bg - gray) > thr
    elif mode == "light": m = (gray - bg) > thr
    else:
        m = cv2.cvtColor(sub, cv2.COLOR_RGB2HSV)[..., 1] > thr
    m = m & rm[Y0:Y1, X0:X1]
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    keep = np.zeros(m.shape, np.uint8)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= 6: keep[lab == i] = 255
    keep = cv2.dilate(keep, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * dil_r + 1, 2 * dil_r + 1)))
    inp = cv2.inpaint(sub.copy(), keep, 6, cv2.INPAINT_TELEA)
    arr[Y0:Y1, X0:X1] = inp
    return Image.fromarray(arr).convert("RGBA")

# ---------- ribbon text along measured centerline ----------
def measure_ribbon(clean, tmask, thr=60, maxh=70):
    """clean: RGB array with old text erased. tmask: bool old text pixels (orig coords). Returns fit dict."""
    ys, xs = np.nonzero(tmask)
    A = np.polyfit(xs, ys, 1)
    xa, xb = xs.min(), xs.max()
    # ribbon fill color = median of cleaned pixels under the old text
    fillc = np.median(clean[ys, xs].astype(np.float32), axis=0)
    cols, tops, bots = [], [], []
    H = clean.shape[0]
    for x in range(int(xa) - 120, int(xb) + 121, 2):
        if x < 0 or x >= clean.shape[1]: continue
        yc = int(round(np.polyval(A, x)))
        col = clean[max(0, yc - maxh):min(H, yc + maxh), x].astype(np.float32)
        c0 = yc - max(0, yc - maxh)
        if c0 >= len(col): continue
        lf = np.median(col[max(0, c0 - 3):c0 + 4], axis=0)
        if np.sqrt(((lf - fillc) ** 2).sum()) > 2.2 * thr: continue
        dist = np.sqrt(((col - lf) ** 2).sum(axis=1))
        up = c0
        while up > 0 and dist[up - 1] <= thr: up -= 1
        dn = c0
        while dn < len(dist) - 1 and dist[dn + 1] <= thr: dn += 1
        if up == 0 or dn == len(dist) - 1: continue
        cols.append(x); tops.append(yc - c0 + up); bots.append(yc - c0 + dn)
    cols = np.array(cols, float); tops = np.array(tops, float); bots = np.array(bots, float)
    th = bots - tops
    med = np.median(th[(cols >= xa) & (cols <= xb)]) if ((cols >= xa) & (cols <= xb)).any() else np.median(th)
    ok = np.abs(th - med) < 0.18 * med
    # keep the contiguous run around the text center
    xc = (xa + xb) / 2
    idx = np.nonzero(ok)[0]
    run = []
    if len(idx):
        ci = np.argmin(np.abs(cols - xc) + (~ok) * 1e6)
        lo = hi = ci
        while lo - 1 >= 0 and (ok[lo - 1] or (lo - 2 >= 0 and ok[lo - 2])): lo -= 1
        while hi + 1 < len(cols) and (ok[hi + 1] or (hi + 2 < len(cols) and ok[hi + 2])): hi += 1
        sel = np.arange(lo, hi + 1); sel = sel[ok[sel]]
    cx_, mid = cols[sel], (tops[sel] + bots[sel]) / 2
    deg = 2 if (np.ptp(cx_) > 150) else 1
    P = np.polyfit(cx_, mid, deg)
    res = mid - np.polyval(P, cx_)
    keep = np.abs(res) < 3.0
    P = np.polyfit(cx_[keep], mid[keep], deg)
    P1 = np.polyfit(cx_[keep], mid[keep], 1)
    # prefer straight fit when curvature is negligible
    if deg == 2 and np.abs(np.polyval(P, cx_[keep]) - np.polyval(P1, cx_[keep])).max() < 1.2: P = P1
    Th = np.polyfit(cx_[keep], (bots[sel] - tops[sel])[keep], 1)
    return dict(P=P.tolist(), T=Th.tolist(), x0=float(cx_[keep].min()), x1=float(cx_[keep].max()), med=float(med),
                fill=fillc.tolist(), text_x0=float(xa), text_x1=float(xb), cols=cols[sel].tolist(),
                tops=tops[sel].tolist(), bots=bots[sel].tolist())

def old_cap_height(tmask, P):
    ys, xs = np.nonzero(tmask)
    ang = math.atan(np.polyval(np.polyder(np.poly1d(P)), xs.mean()))
    yc = np.polyval(P, xs)
    off = (ys - yc) * math.cos(ang)
    return float(np.percentile(off, 98) - np.percentile(off, 2))

def set_ribbon_text(im, geo, text, fg, cap, blocked=None, stroke=None, sw=0, pad=0, font=F_RIB):
    P = np.poly1d(geo["P"]); dP = np.polyder(P)
    x0, x1 = geo["x0"] + pad, geo["x1"] - pad
    if blocked is not None:
        # columns where an emblem covers the ribbon band are not allowed for text
        xs_ok = []
        for x in range(int(x0), int(x1) + 1):
            yc = int(round(P(x))); t = int(np.polyval(geo["T"], x) / 2)
            xs_ok.append(not blocked[max(0, yc - t):yc + t + 1, max(0, x - 10):x + 11].any())
        xs_ok = np.array(xs_ok)
        # longest allowed run
        best = (0, 0, 0); s = None
        for i, v in enumerate(list(xs_ok) + [False]):
            if v and s is None: s = i
            if not v and s is not None:
                if i - s > best[0]: best = (i - s, s, i - 1)
                s = None
        x0, x1 = x0 + best[1], x0 + best[2]
    def arclen(xa, xb):
        xx = np.linspace(xa, xb, 400); return np.trapezoid(np.sqrt(1 + dP(xx) ** 2), xx)
    avail = arclen(x0, x1)
    # font size from target cap height
    probe = ImageFont.truetype(font, 100); bbH = probe.getbbox("H"); capr = (bbH[3] - bbH[1]) / 100.0
    fs = max(12, int(round(cap / capr)))
    DOT = "\u00b7"
    def layout(fs):
        f = ImageFont.truetype(font, fs * SS)
        adv = []
        for ch in text:
            adv.append(f.getlength("\u2022" if ch == DOT else ch) / SS + 0.6)
        return f, adv
    while True:
        f, adv = layout(fs)
        if sum(adv) <= avail or fs <= 12: break
        fs -= 1
    total = sum(adv)
    # center text on the arc between x0..x1 (centered in available span)
    xx = np.linspace(x0, x1, 2000); sl = np.concatenate([[0], np.cumsum(np.sqrt(1 + dP(xx[1:]) ** 2) * np.diff(xx))])
    s = (avail - total) / 2
    bbH = f.getbbox("H"); cap_top, cap_bot = bbH[1], bbH[3]
    for ch, a in zip(text, adv):
        sc = s + a / 2
        xc = float(np.interp(sc, sl, xx)); yc = float(P(xc)); ang = math.degrees(math.atan(dP(xc)))
        s += a
        if ch == " ": continue
        gw = int(a * SS + 40 * SS); gh = int(fs * SS * 2.2)
        g = Image.new("RGBA", (gw, gh), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        if ch == DOT:
            r = cap * 0.16 * SS
            gd.ellipse([gw / 2 - r, gh / 2 - r, gw / 2 + r, gh / 2 + r], fill=fg + (255,), outline=(stroke + (255,)) if sw else None, width=sw * SS if sw else 0)
        else:
            cw = f.getlength(ch)
            gd.text((gw / 2 - cw / 2, gh / 2 - (cap_top + cap_bot) / 2), ch, font=f, fill=fg + (255,),
                    stroke_width=sw * SS, stroke_fill=(stroke + (255,)) if sw else None)
        g = g.rotate(-ang, resample=Image.Resampling.BICUBIC, expand=False)
        g = g.resize((gw // SS, gh // SS), Image.Resampling.LANCZOS)
        im.alpha_composite(g, (int(round(xc - g.width / 2)), int(round(yc - g.height / 2))))
    return dict(fs=fs, x0=x0, x1=x1, total=total, avail=avail)


def text_geometry(tmask):
    ys, xs = np.nonzero(tmask)
    A = np.polyfit(xs, ys, 1)
    for _ in range(3):
        ang = math.atan(A[0]); off = (ys - np.polyval(A, xs)) * math.cos(ang)
        k = np.abs(off - np.median(off)) < 15
        ys, xs = ys[k], xs[k]
        A = np.polyfit(xs, ys, 1)
    ang = math.atan(A[0]); off = (ys - np.polyval(A, xs)) * math.cos(ang)
    cap = float(np.percentile(off, 97) - np.percentile(off, 3))
    xa, xb = float(np.percentile(xs, 0.3)), float(np.percentile(xs, 99.7))
    # per-column vertical centre of the old lettering -> quadratic centreline (captures arched ribbons)
    bins = np.arange(xa, xb + 1, 12); cx_, cy_ = [], []
    for b0 in bins:
        sel = (xs >= b0) & (xs < b0 + 12)
        if sel.sum() > 25:
            cx_.append(xs[sel].mean()); cy_.append((np.percentile(ys[sel], 97) + np.percentile(ys[sel], 3)) / 2)
    cx_, cy_ = np.array(cx_), np.array(cy_)
    P2 = np.polyfit(cx_, cy_, 2) if len(cx_) > 6 else np.array([0, *A])
    P1 = np.polyfit(cx_, cy_, 1) if len(cx_) > 3 else A
    xx = np.linspace(xa, xb, 50)
    curved = np.abs(np.polyval(P2, xx) - np.polyval(P1, xx)).max() > 1.5
    P = P2 if curved else P1
    return dict(P=P.tolist(), x0=xa + 4, x1=xb - 4, T=[0, cap * 2.2], cap=cap, curved=bool(curved), A=A.tolist())

# ---------- per-card config ----------
COST = bc.COST; TEXT = bc.T
# extra ghost-text cleanup passes (levelled boxes) from v10.1
EXTRA = dict(bc.EXTRA)
EXTRA.update(json.load(open(os.path.join(WORK, "extra.json")))) if os.path.exists(os.path.join(WORK, "extra.json")) else None
RIB_OVR = json.load(open(os.path.join(WORK, "rib_ovr.json"))) if os.path.exists(os.path.join(WORK, "rib_ovr.json")) else {}
HEX_LIM = {  # Smin, Smax, x limit (title), top limit
  "ink-the-guide": (150, 172, 236, 60), "ink-eye-of-cthulhu": (150, 172, 262, 58), "ink-the-dryad": (150, 172, 290, 84),
  "ink-skeletron": (150, 172, 256, 84), "ink-the-truffle": (150, 172, 262, 58),
}

def build(name, ribbon_text=None, pal_override=None, src=None):
    char = name.split("-", 1)[1]
    st = rt.CARDS[name]["st"]; c = rt.CHARS[char]; ink = st == "ink"
    im = Image.open(src or os.path.join(SRC, name + ".jpg")).convert("RGBA")
    arr0 = np.array(im.convert("RGB"))
    ms = old_masks(name, arr0)
    # 1) ability text (same as v10.0)
    tr = rt.CARDS[name]["tr"]
    im = rt.clean_fullart(im, tr) if st == "fullart" else (rt.clean_ink(im, tr) if st == "ink" else rt.clean_parchment(im, tr))
    rt.typeset(im, tr, c["abil"], char, st)
    # 2) erase old ribbon text (and ghost text)
    a, cen, box, fg, mode, fs, th = bc.R[name]
    ro = RIB_OVR.get(name, {})
    a = ro.get("a", a); cen = tuple(ro.get("c", cen)); box = tuple(ro.get("box", box)); th = ro.get("th", th); mode = ro.get("mode", mode)
    before = np.array(im.convert("RGB")).astype(np.int16)
    for (ea, ec, eb, em, et) in EXTRA.get(name, []):
        im = erase_text(im, ea, tuple(ec), tuple(eb), em, et)
    mid = np.array(im.convert("RGB")).astype(np.int16)
    im = erase_text(im, a, cen, box, mode, th, ro.get("dil", 2))
    after = np.array(im.convert("RGB"))
    tmask = np.abs(after.astype(np.int16) - mid).max(axis=2) > 18
    tmask = cv2.morphologyEx(tmask.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool)
    geo = text_geometry(tmask)
    if "dryad" not in name or not geo["curved"]:
        geo["P"] = list(np.polyfit(*np.nonzero(tmask)[::-1], 1)) if False else geo["A"]; geo["curved"] = False
    if "P" in ro: geo["P"] = ro["P"]
    if "x0" in ro: geo["x0"] = ro["x0"]
    if "x1" in ro: geo["x1"] = ro["x1"]
    cap = ro.get("cap", geo["cap"] * 0.97)
    # 3) shields: silhouette = old footprint dilated (zero old border can peek out)
    for k, (lab, val, pal, icol) in enumerate([("ATK", c["atk"], rt.ATK_PAL, (30, 28, 32)), ("HP", c["hp"], rt.HP_PAL[char], rt.INK_ACC[char])]):
        sil = dil(ms[k], 6)
        draw_fitted_shield(im, sil, lab, val, pal, ink=ink, ink_col=icol)
    # 4) corner badge -> Ore hex (cover fully; exemplar-fill any residual sliver)
    cm = dil(ms[2], 4)
    smin, smax, xl, yt = HEX_LIM.get(name, (124, 150, None, None))
    hcx, hcy, hS, unc = fit_hex(cm, smin, smax, xl, yt)
    hm = hex_mask(cm.shape, hcx, hcy, hS - 4)
    resid = cm & ~hm
    if resid.any():
        bad = cm | dil(hm, 0) | dil(ms[0] | ms[1], 8)
        arr = np.array(im.convert("RGB"))
        arr = exemplar_fill(arr, resid, bad)
        im = Image.fromarray(arr).convert("RGBA")
    paste_hex(im, hcx, hcy, hS, pal_override or ("ink" if ink else char), COST[char], ink=ink)
    # 5) ribbon text along the measured centerline (never under the hex)
    blocked = dil(hex_mask(cm.shape, hcx, hcy, hS + 6), 2)
    rtxt = ribbon_text or TEXT[char]
    info = set_ribbon_text(im, geo, rtxt, tuple(ro.get("fg", fg)), cap, blocked=blocked,
                           stroke=tuple(ro["stroke"]) if "stroke" in ro else None, sw=ro.get("sw", 0))
    g = dict(hex=[hcx, hcy, hS], hex_uncovered=unc, resid_px=int(resid.sum()), ribbon=geo, rib_cap=cap, rib_info=info,
             shields=[[int(v) for v in (np.nonzero(dil(m, 6))[1].min(), np.nonzero(dil(m, 6))[0].min(), np.nonzero(dil(m, 6))[1].max(), np.nonzero(dil(m, 6))[0].max())] for m in ms[:2]],
             extra=EXTRA.get(name, []), rib_params=dict(a=a, c=cen, box=box, mode=mode, th=th, fg=list(ro.get("fg", fg))))
    return im, g

if __name__ == "__main__":
    names = sys.argv[1:] or list(rt.CARDS)
    gf = os.path.join(WORK, "geom.json")
    geom = json.load(open(gf)) if os.path.exists(gf) else {}
    for n in names:
        im, g = build(n)
        im.convert("RGB").save(os.path.join(WORK, "png", n + ".png"))
        im.convert("RGB").save(os.path.join(OUT, n + ".jpg"), "JPEG", quality=93, optimize=True)
        geom[n] = g
        print("ok", n, "hex", [round(v) for v in g["hex"]], "unc", g["hex_uncovered"], "resid", g["resid_px"],
              "rib fs", g["rib_info"]["fs"], "P", [round(v, 5) for v in g["ribbon"]["P"]], "span", round(g["ribbon"]["x0"]), round(g["ribbon"]["x1"]), "cap", round(g["rib_cap"], 1))
    json.dump(geom, open(gf, "w"))
