import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = [sys.argv[0]]
import build_cards_v102 as b
im, g = b.build("fullart-eye-of-cthulhu", ribbon_text="BLOOD MOON CHASE \u00b7 DEPTH 2")
im.convert("RGB").save(os.path.join(b.WORK, "png", "fullart-eye-bloodmoon-base.png"))
print("bm base", g["rib_info"])
