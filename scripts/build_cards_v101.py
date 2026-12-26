"""v10.1 final pass: pill-free v10 cards (lossless PNG from retouch pipeline) -> Depth subtitle ribbons
+ sculpted top-left Ore Cost hex -> single JPEG save into assets/cards_v98/.
Usage: python3 scripts/build_cards_v101.py [SRC_PNG_DIR] [OUT_DIR]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ribbon_v101 import replace_ribbon
from ore_hex_v101 import paste_hex
from PIL import Image

SRC = sys.argv[1] if len(sys.argv) > 1 else "v101work/nopill"
OUT = sys.argv[2] if len(sys.argv) > 2 else "assets/cards_v98"

T = {
 'the-guide': "FOREST \u00b7 TOWN NPC \u00b7 DEPTH 1",
 'eye-of-cthulhu': "NIGHTFALL \u00b7 BOSS \u00b7 DEPTH 2",
 'the-dryad': "FOREST & HALLOW \u00b7 NPC \u00b7 DEPTH 1",
 'skeletron': "DUNGEON \u00b7 CURSED BOSS \u00b7 DEPTH 3",
 'the-truffle': "MUSHROOM \u00b7 HARDMODE \u00b7 DEPTH 2",
}
COST = {'the-guide': 2, 'eye-of-cthulhu': 5, 'the-dryad': 3, 'skeletron': 6, 'the-truffle': 4}

# ribbon: angle, center, box(levelled), fg, mode, fs, thresh
R = {
 'framed-the-guide': (-5.9, (300, 240), (150, 207, 555, 253), (40, 28, 10), 'dark', 27, 40),
 'framed-eye-of-cthulhu': (-10.5, (350, 360), (175, 326, 640, 374), (255, 250, 245), 'light', 27, 35),
 'framed-the-dryad': (-7.5, (400, 320), (170, 278, 540, 322), (60, 40, 10), 'dark', 27, 40),
 'framed-skeletron': (0, (0, 0), (150, 216, 600, 258), (244, 242, 255), 'light', 27, 35),
 'framed-the-truffle': (0, (0, 0), (170, 204, 646, 238), (20, 26, 40), 'dark', 26, 40),
 'fullart-the-guide': (-6.0, (300, 240), (150, 207, 555, 253), (30, 50, 20), 'dark', 27, 30),
 'fullart-eye-of-cthulhu': (-12.2, (350, 360), (175, 326, 640, 374), (255, 250, 245), 'light', 27, 35),
 'fullart-the-dryad': (-9.5, (400, 320), (190, 288, 540, 330), (60, 40, 10), 'dark', 27, 40),
 'fullart-skeletron': (0, (0, 0), (150, 216, 600, 258), (244, 242, 255), 'light', 27, 35),
 'fullart-the-truffle': (0, (0, 0), (163, 204, 629, 244), (250, 253, 255), 'light', 25, 35),
 'ink-the-guide': (0, (0, 0), (240, 226, 690, 262), (16, 22, 28), 'dark', 24, 40),
 'ink-eye-of-cthulhu': (0, (0, 0), (300, 238, 830, 276), (16, 16, 16), 'dark', 26, 40),
 'ink-the-dryad': (0, (0, 0), (300, 256, 800, 296), (16, 22, 28), 'dark', 24, 40),
 'ink-skeletron': (0, (0, 0), (262, 243, 780, 281), (16, 16, 16), 'dark', 24, 40),
 'ink-the-truffle': (0, (0, 0), (278, 233, 818, 275), (16, 22, 28), 'dark', 26, 40),
 'pixel-the-dryad': (-9.5, (400, 320), (190, 288, 540, 330), (60, 40, 10), 'dark', 27, 40),
}
# hex: cx, cy, size (over the native top-left corner icon slot)
HEX = {
 'framed-the-guide': (123, 310, 118), 'framed-eye-of-cthulhu': (78, 392, 116), 'framed-the-dryad': (125, 398, 116),
 'framed-skeletron': (140, 328, 126), 'framed-the-truffle': (108, 238, 116), 'pixel-the-dryad': (125, 398, 116),
 'fullart-the-guide': (125, 322, 118), 'fullart-eye-of-cthulhu': (120, 398, 116), 'fullart-the-dryad': (125, 395, 116),
 'fullart-skeletron': (110, 330, 126), 'fullart-the-truffle': (115, 245, 116),
 'ink-the-guide': (150, 172, 140), 'ink-eye-of-cthulhu': (165, 160, 140), 'ink-the-dryad': (180, 195, 140),
 'ink-skeletron': (177, 177, 140), 'ink-the-truffle': (146, 168, 140),
}
EXTRA = {  # name -> list of (angle, center, box, mode, thresh) cleanup-only passes (old ghost text)
 'framed-eye-of-cthulhu': [(-10.5, (350, 360), (120, 362, 430, 394), 'light', 25)],
}
from retouch_cards_v10 import draw_flat_bar
# Truffle subtitle is a flat v10 bar: redraw it natively with the Depth string (no inpaint needed)
TRUFFLE_BAR = {
  "framed-the-truffle": ((170, 204, 646, 238), (226, 182, 92), (248, 248, 255), 26, (20, 26, 40), 2),
  "fullart-the-truffle": ((163, 204, 629, 244), (84, 158, 214), (250, 253, 255), 24, None, 0),
  "ink-the-truffle": ((278, 233, 818, 275), (243, 236, 218), (16, 22, 28), 26, None, 0),
}

def build(name):
    char = name.split('-', 1)[1]
    im = Image.open(os.path.join(SRC, name + '.png')).convert('RGBA')
    for (ea, ec, eb, em, et) in EXTRA.get(name, []):
        im = replace_ribbon(im, ea, ec, eb, "", (0, 0, 0), mode=em, thresh=et)
    if name in TRUFFLE_BAR:
        bx, bg, fg, fs, stc, sw = TRUFFLE_BAR[name]
        draw_flat_bar(im, *bx, bg, T[char], fg, fs, stc, sw)
    else:
        a, c, b, fg, mode, fs, th = R[name]
        im = replace_ribbon(im, a, c, b, T[char], fg, mode=mode, fs=fs, thresh=th)
    hx, hy, hs = HEX[name]
    ink = name.startswith('ink-')
    paste_hex(im, hx, hy, hs, 'ink' if ink else char, COST[char], ink=ink)
    return im.convert('RGB')

if __name__ == '__main__':
    names = sys.argv[3:] or list(R)
    for n in names:
        build(n).save(os.path.join(OUT, n + '.jpg'), 'JPEG', quality=93, optimize=True)
        print('ok', n)
