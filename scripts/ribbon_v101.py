"""Replace subtitle ribbon text on Terraria cards (v10.1), preserving ribbon geometry."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

G = "/usr/share/fonts/truetype/sand-box/google/"
F_RIB = G + "Barlow Condensed/BarlowCondensed-Bold.ttf"

def _rot(im, ang, center, resample=Image.Resampling.BICUBIC):
    return im.rotate(ang, resample=resample, center=center)

def replace_ribbon(im, angle, center, box, text, fg, mode="dark", fs=26, stroke=None, sw=0,
                   text_x0=None, text_x1=None, thresh=40, spacing=0, font=F_RIB, dilate=5):
    """angle: PIL rotation (CCW deg) that levels the ribbon.
    box: (x0,y0,x1,y1) interior of ribbon in the LEVELLED image containing old text.
    mode: 'dark' old text darker than ribbon, 'light' old text lighter, 'color' saturated text.
    text_x0/text_x1: horizontal span (levelled coords) in which new text is centered."""
    base = im.convert("RGB")
    lev = _rot(base, angle, center)
    arr = np.array(lev)
    x0, y0, x1, y1 = box
    sub = arr[y0:y1, x0:x1].astype(np.int16)
    gray = cv2.cvtColor(sub.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.int16)
    k = 31
    bg = cv2.medianBlur(gray.astype(np.uint8), k).astype(np.int16)
    if mode == "dark":
        m = (bg - gray) > thresh
    elif mode == "light":
        m = (gray - bg) > thresh
    else:
        hsv = cv2.cvtColor(sub.astype(np.uint8), cv2.COLOR_RGB2HSV)
        m = hsv[..., 1] > thresh
    m = m.astype(np.uint8) * 255
    # drop tiny noise
    n, lab, stats, _ = cv2.connectedComponentsWithStats((m > 0).astype(np.uint8), 8)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= 6:
            keep[lab == i] = 255
    keep = cv2.dilate(keep, np.ones((dilate, dilate), np.uint8))
    pad = 20
    big = arr[y0 - pad:y1 + pad, x0 - pad:x1 + pad].copy()
    bm = np.zeros(big.shape[:2], np.uint8)
    bm[pad:pad + (y1 - y0), pad:pad + (x1 - x0)] = keep
    inp = cv2.inpaint(big, bm, 5, cv2.INPAINT_TELEA)
    arr[y0:y1, x0:x1] = inp[pad:pad + (y1 - y0), pad:pad + (x1 - x0)]
    lev2 = Image.fromarray(arr).convert("RGBA")
    d = ImageDraw.Draw(lev2)
    tx0 = text_x0 if text_x0 is not None else x0
    tx1 = text_x1 if text_x1 is not None else x1
    size = fs
    while size > 12:
        f = ImageFont.truetype(font, size)
        w = d.textlength(text, font=f) + spacing * max(0, len(text) - 1)
        if w <= (tx1 - tx0):
            break
        size -= 1
    f = ImageFont.truetype(font, size)
    bb = d.textbbox((0, 0), text, font=f, stroke_width=sw)
    th = bb[3] - bb[1]
    cy = (y0 + y1) / 2
    cx = (tx0 + tx1) / 2
    if spacing:
        widths = [d.textlength(ch, font=f) for ch in text]
        total = sum(widths) + spacing * (len(text) - 1)
        x = cx - total / 2
        for ch, wch in zip(text, widths):
            d.text((x, cy - th / 2 - bb[1]), ch, font=f, fill=fg, stroke_width=sw, stroke_fill=stroke)
            x += wch + spacing
    else:
        w = bb[2] - bb[0]
        d.text((cx - w / 2 - bb[0], cy - th / 2 - bb[1]), text, font=f, fill=fg, stroke_width=sw, stroke_fill=stroke)
    back = _rot(lev2, -angle, center)
    # composite only edited box, rotated back
    msk = Image.new("L", base.size, 0)
    ImageDraw.Draw(msk).rectangle([x0, y0, x1 - 1, y1 - 1], fill=255)
    msk = _rot(msk, -angle, center, Image.Resampling.BICUBIC)
    out = im.convert("RGBA")
    out.paste(back, (0, 0), msk)
    return out
