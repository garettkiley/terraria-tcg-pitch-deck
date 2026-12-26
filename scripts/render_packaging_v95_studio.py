import base64, shutil, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path("/workspace/terraria-tcg-pitch-deck")
FACES = Path("/tmp/terraria_pkg_faces")
OUT = ROOT / "assets/packaging_v95"
FACES.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

def data_uri(path: Path) -> str:
    ext = path.suffix.lower().lstrip(".")
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"

LOGO_URI = data_uri(ROOT / "assets/terraria-logo.png")

FONTS_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@700;800;900&family=Space+Grotesk:wght@600;700&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #060b12; overflow: hidden; font-family: 'Space Grotesk', sans-serif; }
"""

def lockup_html(scale=1.0, show_exp=True):
    exp = """<div style="margin-top:5px;font-family:'Outfit',sans-serif;font-size:12px;font-weight:800;letter-spacing:0.32em;color:#8ff5c6;text-transform:uppercase;text-shadow:0 2px 8px rgba(0,0,0,0.9);">BENEATH THE WORLD</div>""" if show_exp else ""
    return f"""
    <div style="display:flex;flex-direction:column;align-items:center;transform:scale({scale});transform-origin:center top;">
      <img src="{LOGO_URI}" style="width:320px;height:auto;filter:drop-shadow(0 6px 16px rgba(0,0,0,0.92));" />
      <div style="margin-top:-5px;padding:4px 20px;border-radius:999px;background:linear-gradient(180deg,#182d25,#091511);border:1.8px solid #f4c84c;box-shadow:0 4px 14px rgba(0,0,0,0.82);font-family:'Outfit',sans-serif;font-size:14.5px;font-weight:900;letter-spacing:0.24em;color:#ffe799;text-transform:uppercase;">
        TRADING CARD GAME
      </div>
      {exp}
    </div>
    """

def render_2d_faces(page):
    # 1. Three Booster Pack Faces (600x920) — ZERO "Set 1", authentic retail callouts
    packs = [
        ("pack-queen-bee.png", "art-queen-bee.jpg", "JUNGLE SOVEREIGN", "#e8a825", "#4c2c04", "center 28%"),
        ("pack-eater.png", "art-eater-of-worlds.jpg", "CORRUPTION CHASM", "#a259ff", "#210c42", "center 25%"),
        ("pack-eye.png", "art-eye-of-cthulhu.jpg", "NIGHTFALL BOSS", "#e84a43", "#3a0a0c", "center 22%"),
    ]
    for fname, art_file, sub, accent, dark_accent, pos in packs:
        art = data_uri(ROOT / "assets" / art_file)
        html = f"""<!doctype html><html><head><style>{FONTS_CSS}
        .wrap {{ position:relative; width:600px; height:920px; overflow:hidden; background:#070d14; }}
        .art {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:{pos}; filter:contrast(1.08) saturate(1.18); }}
        .top-grad {{ position:absolute; left:0; right:0; top:0; height:320px; background:linear-gradient(180deg, rgba(5,10,18,0.86) 0%, rgba(5,10,18,0.42) 55%, transparent 100%); }}
        .bot-grad {{ position:absolute; left:0; right:0; bottom:0; height:280px; background:linear-gradient(0deg, rgba(5,10,18,0.95) 0%, rgba(5,10,18,0.68) 55%, transparent 100%); }}
        .logo-box {{ position:absolute; top:56px; left:0; right:0; display:flex; justify-content:center; }}
        .crimp-top, .crimp-bot {{
          position:absolute; left:0; right:0; height:44px;
          background: repeating-linear-gradient(90deg, rgba(255,255,255,0.26) 0px, rgba(255,255,255,0.26) 3px, rgba(0,0,0,0.30) 3px, rgba(0,0,0,0.30) 6px),
                      linear-gradient(180deg, {accent}, {dark_accent});
          border-bottom: 1.5px solid rgba(255,240,180,0.75);
        }}
        .crimp-top {{ top:0; }}
        .crimp-bot {{ bottom:0; border-bottom:none; border-top:1.5px solid rgba(255,240,180,0.75); }}
        .band {{
          position:absolute; left:0; right:0; bottom:84px; height:60px;
          background:linear-gradient(90deg, {dark_accent}, {accent} 24%, {accent} 76%, {dark_accent});
          border-top:1.5px solid rgba(255,244,200,0.8); border-bottom:1.5px solid rgba(255,244,200,0.8);
          display:flex; align-items:center; justify-content:center;
          font-family:'Outfit',sans-serif; font-size:32px; font-weight:900; letter-spacing:0.14em; color:#fff;
          text-shadow:0 3px 10px rgba(0,0,0,0.65);
        }}
        .foot {{
          position:absolute; left:0; right:0; bottom:44px; height:40px;
          display:flex; align-items:center; justify-content:space-between; padding:0 28px;
          font-family:'Outfit',sans-serif; font-size:14.5px; font-weight:800; letter-spacing:0.12em; color:#f7df94;
          background:#060c14;
        }}
        .age {{ padding:2px 8px; border-radius:4px; border:1px solid rgba(247,223,148,0.55); font-size:12px; color:#fff; }}
        </style></head><body>
          <div class="wrap">
            <img class="art" src="{art}" />
            <div class="top-grad"></div>
            <div class="bot-grad"></div>
            <div class="crimp-top"></div>
            <div class="logo-box">{lockup_html(1.16, True)}</div>
            <div class="band">BOOSTER PACK</div>
            <div class="foot"><span>12 CARDS PER PACK</span><span class="age">AGES 8+</span></div>
            <div class="crimp-bot"></div>
          </div>
        </body></html>"""
        page.set_viewport_size({"width": 600, "height": 920})
        page.set_content(html, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(100)
        page.screenshot(path=str(FACES / fname))

    # 2. Two Starter Deck Fronts (640x940) & Seamless Wrap-Around Sides (220x940) — ZERO thick pasted border, full-bleed edge-to-edge retail finish
    decks = [
        ("solar", "art-hero-solar.jpg", "MELEE CLASS", "MELEE TERRARIAN", "#f5a623", "#4e2005", "#ffe396"),
        ("seeker", "art-hero-seeker.jpg", "RANGED CLASS", "RANGED TERRARIAN", "#9c5cff", "#1c0a3d", "#e2c8ff"),
    ]
    for slug, art_file, tag, title, accent, dark, light in decks:
        art = data_uri(ROOT / "assets" / art_file)
        front_html = f"""<!doctype html><html><head><style>{FONTS_CSS}
        .wrap {{ position:relative; width:640px; height:940px; overflow:hidden; background:#070e17; }}
        .art {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:center 16%; filter:contrast(1.08) saturate(1.18); }}
        .hairline {{ position:absolute; inset:14px; border:1.5px solid rgba(255,228,148,0.52); border-radius:4px; pointer-events:none; }}
        .top-g {{ position:absolute; inset:0 0 auto 0; height:310px; background:linear-gradient(180deg, rgba(5,10,18,0.86), rgba(5,10,18,0.34) 58%, transparent); }}
        .bot-g {{ position:absolute; inset:auto 0 0 0; height:350px; background:linear-gradient(0deg, rgba(5,10,18,0.96) 0%, rgba(5,10,18,0.78) 52%, transparent); }}
        .logo {{ position:absolute; top:26px; left:0; right:0; display:flex; justify-content:center; }}
        .tag {{
          position:absolute; left:50%; bottom:214px; transform:translateX(-50%);
          padding:5px 20px; border-radius:999px; background:linear-gradient(90deg,{dark},{accent},{dark});
          border:1.5px solid {light}; font-family:'Outfit',sans-serif; font-size:15.5px; font-weight:800; letter-spacing:0.20em; color:#fff; white-space:nowrap;
        }}
        .title {{
          position:absolute; left:18px; right:18px; bottom:132px; text-align:center;
          font-family:'Outfit',sans-serif; font-size:52px; font-weight:900; letter-spacing:0.03em; color:#fff; line-height:1.0;
          text-shadow:0 5px 18px rgba(0,0,0,0.95);
        }}
        .foot-strip {{
          position:absolute; left:0; right:0; bottom:0; height:106px;
          background:linear-gradient(180deg, rgba(10,18,28,0.92), rgba(5,10,16,0.98));
          border-top:2px solid #e8bc4c;
          display:flex; flex-direction:column; align-items:center; justify-content:center; gap:6px;
        }}
        .foot-strip b {{ font-family:'Outfit',sans-serif; font-size:21px; font-weight:900; letter-spacing:0.14em; color:#fae28c; }}
        .foot-meta {{ display:flex; align-items:center; gap:14px; font-family:'Outfit',sans-serif; font-size:13px; font-weight:700; letter-spacing:0.12em; color:#d2e4ef; }}
        .age {{ padding:2px 8px; border-radius:4px; border:1px solid rgba(255,255,255,0.45); color:#fff; font-size:11.5px; }}
        </style></head><body>
          <div class="wrap">
            <img class="art" src="{art}" />
            <div class="top-g"></div><div class="bot-g"></div>
            <div class="hairline"></div>
            <div class="logo">{lockup_html(1.16, True)}</div>
            <div class="tag">{tag}</div>
            <div class="title">{title}</div>
            <div class="foot-strip">
              <b>50-CARD READY-TO-PLAY DECK</b>
              <div class="foot-meta"><span>FOIL HERO CARD &middot; PLAYMAT &middot; RULES</span><span class="age">AGES 8+</span></div>
            </div>
          </div>
        </body></html>"""
        page.set_viewport_size({"width": 640, "height": 940})
        page.set_content(front_html, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(100)
        page.screenshot(path=str(FACES / f"deck-{slug}-front.png"))

        # Seamless wrap-around side panel (full-bleed art continuation + clean spine title)
        side_html = f"""<!doctype html><html><head><style>{FONTS_CSS}
        .wrap {{
          position:relative; width:220px; height:940px; overflow:hidden;
          background:#081018; display:flex; align-items:center; justify-content:center;
        }}
        .art {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:left center; filter:brightness(0.55) saturate(1.15); }}
        .g {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(6,12,20,0.5), rgba(6,12,20,0.25) 50%, rgba(6,12,20,0.92)); }}
        .spine {{
          position:relative; z-index:2; writing-mode:vertical-rl; transform:rotate(180deg);
          font-family:'Outfit',sans-serif; font-size:36px; font-weight:900; letter-spacing:0.15em; color:#fff;
          text-shadow:0 4px 14px rgba(0,0,0,0.92);
        }}
        .foot-bar {{
          position:absolute; left:0; right:0; bottom:0; height:106px;
          background:rgba(5,10,16,0.96); border-top:2px solid #e8bc4c;
          display:flex; align-items:center; justify-content:center;
          font-family:'Outfit',sans-serif; font-size:14px; font-weight:800; letter-spacing:0.14em; color:#fae28c;
        }}
        </style></head><body>
          <div class="wrap">
            <img class="art" src="{art}" />
            <div class="g"></div>
            <div class="spine">{title}</div>
            <div class="foot-bar">50 CARDS</div>
          </div>
        </body></html>"""
        page.set_viewport_size({"width": 220, "height": 940})
        page.set_content(side_html, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(80)
        page.screenshot(path=str(FACES / f"deck-{slug}-side.png"))

    # 3. Booster Box Header (1200x760 triptych), Front Fascia (1200x440), Side Panel (800x440) — ZERO "Set 1"
    a_solar = data_uri(ROOT / "assets/art-hero-solar.jpg")
    a_bee = data_uri(ROOT / "assets/art-queen-bee.jpg")
    a_eater = data_uri(ROOT / "assets/art-eater-of-worlds.jpg")
    a_forest = data_uri(ROOT / "assets/art-forest-painted.jpg")
    a_jungle = data_uri(ROOT / "assets/art-jungle-painted.jpg")

    header_html = f"""<!doctype html><html><head><style>{FONTS_CSS}
    .wrap {{ position:relative; width:1200px; height:760px; overflow:hidden; background:#07121b; }}
    .tri {{ position:absolute; inset:0; display:grid; grid-template-columns:1fr 1.15fr 1fr; }}
    .tri img {{ width:100%; height:100%; object-fit:cover; filter:contrast(1.08) saturate(1.18); }}
    .tri img:nth-child(1) {{ object-position:center 20%; }}
    .tri img:nth-child(2) {{ object-position:center 22%; border-left:2px solid rgba(244,200,76,0.85); border-right:2px solid rgba(244,200,76,0.85); }}
    .tri img:nth-child(3) {{ object-position:center 20%; }}
    .vign {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(4,10,18,0.65) 0%, rgba(4,10,18,0.10) 45%, rgba(4,10,18,0.52) 100%); }}
    .logo {{ position:absolute; top:34px; left:0; right:0; display:flex; justify-content:center; }}
    </style></head><body>
      <div class="wrap">
        <div class="tri">
          <img src="{a_solar}" />
          <img src="{a_bee}" />
          <img src="{a_eater}" />
        </div>
        <div class="vign"></div>
        <div class="logo">{lockup_html(1.52, True)}</div>
      </div>
    </body></html>"""
    page.set_viewport_size({"width": 1200, "height": 760})
    page.set_content(header_html, wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(120)
    page.screenshot(path=str(FACES / "box-header.png"))

    front_box_html = f"""<!doctype html><html><head><style>{FONTS_CSS}
    .wrap {{
      position:relative; width:1200px; height:440px; overflow:hidden;
      background:#081620; border-top:4px solid #e8bc4c;
    }}
    .bg-art {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; opacity:0.34; filter:saturate(1.25); }}
    .grad {{ position:absolute; inset:0; background:linear-gradient(100deg, rgba(7,22,28,0.92) 0%, rgba(7,18,28,0.72) 55%, rgba(20,12,42,0.88) 100%); }}
    .main {{ position:relative; z-index:2; height:356px; display:flex; align-items:center; justify-content:space-between; padding:0 54px; }}
    .big-txt {{
      font-family:'Outfit',sans-serif; font-size:74px; font-weight:900; letter-spacing:0.04em; color:#fff;
      text-shadow:0 6px 20px rgba(0,0,0,0.85);
      line-height:0.95; text-align:right;
    }}
    .big-txt span {{ display:block; font-size:22px; font-weight:800; letter-spacing:0.26em; color:#8ff5c6; margin-bottom:8px; }}
    .gold-bar {{
      position:absolute; z-index:2; left:0; right:0; bottom:0; height:84px;
      background:linear-gradient(180deg, #fae28c 0%, #e0ab36 52%, #b98219 100%);
      border-top:2px solid #fff3c2;
      display:flex; align-items:center; justify-content:space-between; padding:0 54px;
      font-family:'Outfit',sans-serif; font-size:24px; font-weight:900; letter-spacing:0.12em; color:#140d02;
    }}
    .age {{ padding:4px 14px; border-radius:6px; border:2px solid #140d02; font-size:18px; }}
    </style></head><body>
      <div class="wrap">
        <img class="bg-art" src="{a_jungle}" />
        <div class="grad"></div>
        <div class="main">
          <div>{lockup_html(1.18, False)}</div>
          <div class="big-txt"><span>BENEATH THE WORLD</span>BOOSTER PACKS</div>
        </div>
        <div class="gold-bar">
          <span>24 BOOSTER PACKS &middot; 12 CARDS PER PACK</span>
          <span class="age">AGES 8+</span>
        </div>
      </div>
    </body></html>"""
    page.set_viewport_size({"width": 1200, "height": 440})
    page.set_content(front_box_html, wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(100)
    page.screenshot(path=str(FACES / "box-front.png"))

    side_box_html = f"""<!doctype html><html><head><style>{FONTS_CSS}
    .wrap {{ position:relative; width:800px; height:440px; overflow:hidden; background:#07131c; border-top:4px solid #e8bc4c; }}
    .art {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; filter:contrast(1.06) saturate(1.18); }}
    .g {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(6,12,20,0.42), rgba(6,12,20,0.68)); }}
    .logo {{ position:absolute; top:42px; left:0; right:0; display:flex; justify-content:center; }}
    .gold-bar {{
      position:absolute; left:0; right:0; bottom:0; height:84px;
      background:linear-gradient(180deg, #fae28c 0%, #e0ab36 52%, #b98219 100%);
      border-top:2px solid #fff3c2;
      display:flex; align-items:center; justify-content:center;
      font-family:'Outfit',sans-serif; font-size:23px; font-weight:900; letter-spacing:0.12em; color:#140d02;
    }}
    </style></head><body>
      <div class="wrap">
        <img class="art" src="{a_forest}" />
        <div class="g"></div>
        <div class="logo">{lockup_html(1.12, True)}</div>
        <div class="gold-bar">24 BOOSTER PACKS &middot; AGES 8+</div>
      </div>
    </body></html>"""
    page.set_viewport_size({"width": 800, "height": 440})
    page.set_content(side_box_html, wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(100)
    page.screenshot(path=str(FACES / "box-side.png"))

    # 4. Collector / Two-Player Launch Box Front (1200x760) & Seamless Wrap-Around Side (280x760) — ZERO "Set 1", full-bleed edge-to-edge art
    a_seeker = data_uri(ROOT / "assets/art-hero-seeker.jpg")
    coll_front_html = f"""<!doctype html><html><head><style>{FONTS_CSS}
    .wrap {{ position:relative; width:1200px; height:760px; overflow:hidden; background:#070e17; }}
    .split {{ position:absolute; inset:0; display:grid; grid-template-columns:1fr 1fr; }}
    .split img {{ width:100%; height:100%; object-fit:cover; filter:contrast(1.08) saturate(1.18); }}
    .split img:first-child {{ object-position:center 16%; }}
    .split img:last-child {{ object-position:center 18%; }}
    .seam {{ position:absolute; top:0; bottom:108px; left:50%; width:4px; margin-left:-2px; background:linear-gradient(180deg, transparent, #ffe694 35%, #ffe694 65%, transparent); box-shadow:0 0 22px #f4c84c; }}
    .hairline {{ position:absolute; inset:14px; border:1.5px solid rgba(255,228,148,0.52); border-radius:4px; pointer-events:none; }}
    .top-g {{ position:absolute; inset:0 0 auto 0; height:270px; background:linear-gradient(180deg, rgba(5,10,18,0.88), rgba(5,10,18,0.34) 58%, transparent); }}
    .bot-g {{ position:absolute; inset:auto 0 108px 0; height:240px; background:linear-gradient(0deg, rgba(5,10,18,0.92), transparent); }}
    .logo {{ position:absolute; top:22px; left:0; right:0; display:flex; justify-content:center; }}
    .pill {{
      position:absolute; left:50%; bottom:212px; transform:translateX(-50%);
      padding:6px 24px; border-radius:999px; background:rgba(7,16,26,0.92); border:1.5px solid #f4c84c;
      font-family:'Outfit',sans-serif; font-size:17px; font-weight:800; letter-spacing:0.20em; color:#ffe694; white-space:nowrap;
    }}
    .title {{
      position:absolute; left:0; right:0; bottom:130px; text-align:center;
      font-family:'Outfit',sans-serif; font-size:66px; font-weight:900; letter-spacing:0.05em; color:#fff;
      text-shadow:0 6px 20px rgba(0,0,0,0.95);
    }}
    .foot-strip {{
      position:absolute; left:0; right:0; bottom:0; height:108px;
      background:linear-gradient(180deg, rgba(10,18,28,0.94), rgba(5,10,16,0.99));
      border-top:2px solid #e8bc4c;
      display:flex; flex-direction:column; align-items:center; justify-content:center; gap:6px;
    }}
    .foot-strip b {{ font-family:'Outfit',sans-serif; font-size:24px; font-weight:900; letter-spacing:0.14em; color:#fae28c; }}
    .foot-meta {{ display:flex; align-items:center; gap:18px; font-family:'Outfit',sans-serif; font-size:15.5px; font-weight:700; letter-spacing:0.12em; color:#d2e4ef; }}
    .age {{ padding:2px 10px; border-radius:4px; border:1px solid rgba(255,255,255,0.45); color:#fff; font-size:13px; }}
    </style></head><body>
      <div class="wrap">
        <div class="split"><img src="{a_solar}" /><img src="{a_seeker}" /></div>
        <div class="seam"></div>
        <div class="top-g"></div><div class="bot-g"></div>
        <div class="hairline"></div>
        <div class="logo">{lockup_html(1.28, True)}</div>
        <div class="pill">MELEE TERRARIAN VS. RANGED TERRARIAN</div>
        <div class="title">COLLECTOR LAUNCH BOX</div>
        <div class="foot-strip">
          <b>TWO-PLAYER COLLECTOR EDITION</b>
          <div class="foot-meta"><span>2 READY-TO-PLAY DECKS &middot; 4 BOOSTER PACKS &middot; PLAYMAT &middot; FOIL PROMO</span><span class="age">AGES 8+</span></div>
        </div>
      </div>
    </body></html>"""
    page.set_viewport_size({"width": 1200, "height": 760})
    page.set_content(coll_front_html, wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(120)
    page.screenshot(path=str(FACES / "collector-front.png"))

    coll_side_html = f"""<!doctype html><html><head><style>{FONTS_CSS}
    .wrap {{
      position:relative; width:280px; height:760px; overflow:hidden;
      background:#081018; display:flex; align-items:center; justify-content:center;
    }}
    .art {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; object-position:left center; filter:brightness(0.50) saturate(1.15); }}
    .g {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(6,12,20,0.48), rgba(6,12,20,0.22) 50%, rgba(6,12,20,0.94)); }}
    .spine {{
      position:relative; z-index:2; writing-mode:vertical-rl; transform:rotate(180deg);
      font-family:'Outfit',sans-serif; font-size:34px; font-weight:900; letter-spacing:0.15em; color:#fff;
      text-shadow:0 4px 14px rgba(0,0,0,0.92);
    }}
    .foot-bar {{
      position:absolute; left:0; right:0; bottom:0; height:108px;
      background:rgba(5,10,16,0.96); border-top:2px solid #e8bc4c;
      display:flex; align-items:center; justify-content:center;
      font-family:'Outfit',sans-serif; font-size:15px; font-weight:800; letter-spacing:0.14em; color:#fae28c;
    }}
    </style></head><body>
      <div class="wrap">
        <img class="art" src="{a_solar}" />
        <div class="g"></div>
        <div class="spine">COLLECTOR LAUNCH BOX</div>
        <div class="foot-bar">2-PLAYER SET</div>
      </div>
    </body></html>"""
    page.set_viewport_size({"width": 280, "height": 760})
    page.set_content(coll_side_html, wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(80)
    page.screenshot(path=str(FACES / "collector-side.png"))
    print("Stage 1 complete: retail-clean print faces rendered (zero 'Set 1')!")

THREE_JS = Path("/tmp/three.min.js").read_text()

STUDIO_HTML = """<!doctype html>
<html>
<head>
<meta charset="utf-8" />
<style>
  html, body { margin:0; padding:0; width:1200px; height:900px; overflow:hidden; background:#08121c; }
  canvas { display:block; width:1200px; height:900px; }
</style>
<script>
""" + THREE_JS + """
</script>
</head>
<body>
<canvas id="c" width="1200" height="900"></canvas>
<script>
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setSize(1200, 900, false);
renderer.setPixelRatio(1);
renderer.outputEncoding = THREE.sRGBEncoding;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.18;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

// Procedural Studio Softbox Environment Map for genuine specular foil & UV-gloss reflections!
function makeStudioEnvMap() {
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envScene = new THREE.Scene();
  envScene.background = new THREE.Color(0x0b1622);
  // Overhead warm softbox
  const box1 = new THREE.Mesh(new THREE.PlaneGeometry(14, 6), new THREE.MeshBasicMaterial({ color: 0xfff5e0, side: THREE.DoubleSide }));
  box1.position.set(2, 8, 4); box1.lookAt(0, 0, 0); envScene.add(box1);
  // Left cool fill strip
  const box2 = new THREE.Mesh(new THREE.PlaneGeometry(4, 10), new THREE.MeshBasicMaterial({ color: 0x7de0ff, side: THREE.DoubleSide }));
  box2.position.set(-9, 3, 4); box2.lookAt(0, 0, 0); envScene.add(box2);
  // Right warm rim strip
  const box3 = new THREE.Mesh(new THREE.PlaneGeometry(3, 9), new THREE.MeshBasicMaterial({ color: 0xffd27a, side: THREE.DoubleSide }));
  box3.position.set(9, 4, -5); box3.lookAt(0, 0, 0); envScene.add(box3);
  const rt = pmrem.fromScene(envScene, 0.04);
  pmrem.dispose();
  return rt.texture;
}
const studioEnv = makeStudioEnvMap();

const loader = new THREE.TextureLoader();
function loadTex(url) {
  return new Promise((res, rej) => {
    loader.load(url, t => {
      t.encoding = THREE.sRGBEncoding;
      t.anisotropy = 16;
      res(t);
    }, undefined, rej);
  });
}

// Realistic metallic foil crimp + subtle soft diagonal foil creasing bump map
function makeCrimpBump() {
  const cv = document.createElement('canvas');
  cv.width = 512; cv.height = 512;
  const ctx = cv.getContext('2d');
  ctx.fillStyle = '#808080';
  ctx.fillRect(0, 0, 512, 512);
  // Soft vertical belly curvature + subtle foil pinch creases near seals
  const g = ctx.createLinearGradient(0, 0, 512, 0);
  g.addColorStop(0, '#626262'); g.addColorStop(0.22, '#8b8b8b'); g.addColorStop(0.5, '#9d9d9d'); g.addColorStop(0.78, '#878787'); g.addColorStop(1, '#626262');
  ctx.fillStyle = g;
  ctx.fillRect(0, 28, 512, 456);
  // Subtle diagonal foil tension creases near top & bottom crimp
  for (let i = 0; i < 14; i++) {
    const x = 36 + i * 34;
    ctx.strokeStyle = (i % 2 === 0) ? 'rgba(255,255,255,0.12)' : 'rgba(0,0,0,0.12)';
    ctx.lineWidth = 4;
    ctx.beginPath(); ctx.moveTo(x, 28); ctx.lineTo(x + (x < 256 ? 18 : -18), 86); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x, 484); ctx.lineTo(x + (x < 256 ? 18 : -18), 426); ctx.stroke();
  }
  // Crisp vertical metallic crimp teeth top & bottom
  for (let x = 0; x < 512; x += 5) {
    ctx.fillStyle = (x % 10 === 0) ? '#ffffff' : '#242424';
    ctx.fillRect(x, 0, 2.5, 28);
    ctx.fillRect(x, 484, 2.5, 28);
  }
  const tex = new THREE.CanvasTexture(cv);
  tex.wrapS = THREE.ClampToEdgeWrapping;
  tex.wrapT = THREE.ClampToEdgeWrapping;
  return tex;
}
const crimpBump = makeCrimpBump();

function makeBackdropTex(c1, c2, glowHex) {
  const cv = document.createElement('canvas');
  cv.width = 1200; cv.height = 900;
  const ctx = cv.getContext('2d');
  const bg = ctx.createLinearGradient(0, 0, 0, 900);
  bg.addColorStop(0, c1);
  bg.addColorStop(0.68, c2);
  bg.addColorStop(1, '#04090f');
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, 1200, 900);
  const rg = ctx.createRadialGradient(600, 410, 40, 600, 430, 520);
  rg.addColorStop(0, glowHex);
  rg.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = rg;
  ctx.fillRect(0, 0, 1200, 900);
  const tex = new THREE.CanvasTexture(cv);
  tex.encoding = THREE.sRGBEncoding;
  return tex;
}

function createPillowedPack(frontTex, w = 2.0, h = 3.15, depth = 0.28) {
  const segX = 32, segY = 44;
  const group = new THREE.Group();

  function buildFace(sign) {
    const geom = new THREE.PlaneGeometry(w, h, segX, segY);
    const pos = geom.attributes.position;
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i);
      const y = pos.getY(i);
      const nx = x / (w / 2);
      const ny = y / (h / 2);
      const absY = Math.abs(ny);
      let z = 0;
      if (absY < 0.87) {
        const ty = absY / 0.87;
        const archX = Math.cos(nx * Math.PI * 0.5);
        const archY = Math.cos(ty * Math.PI * 0.5);
        // Add subtle organic foil wave
        const ripple = Math.sin(nx * 6.0) * 0.008 * (1 - absY);
        z = Math.pow(Math.max(0, archX), 0.52) * Math.pow(Math.max(0, archY), 0.40) * (depth * 0.5) + ripple;
      } else {
        z = 0.010;
      }
      pos.setZ(i, sign * z);
    }
    if (sign < 0) {
      const idx = geom.index;
      for (let i = 0; i < idx.count; i += 3) {
        const b = idx.getX(i + 1), c = idx.getX(i + 2);
        idx.setX(i + 1, c); idx.setX(i + 2, b);
      }
    }
    geom.computeVertexNormals();
    const mat = sign > 0
      ? new THREE.MeshPhysicalMaterial({
          map: frontTex,
          bumpMap: crimpBump,
          bumpScale: 0.022,
          envMap: studioEnv,
          envMapIntensity: 0.85,
          metalness: 0.28,
          roughness: 0.24,
          clearcoat: 0.82,
          clearcoatRoughness: 0.16,
        })
      : new THREE.MeshStandardMaterial({ color: 0x0e1722, metalness: 0.55, roughness: 0.35 });
    const mesh = new THREE.Mesh(geom, mat);
    mesh.castShadow = true;
    mesh.receiveShadow = true;
    return mesh;
  }

  group.add(buildFace(1));
  group.add(buildFace(-1));
  return group;
}

function setupScene(c1, c2, glowHex) {
  const scene = new THREE.Scene();
  scene.background = makeBackdropTex(c1, c2, glowHex);
  scene.environment = studioEnv;

  const camera = new THREE.PerspectiveCamera(31, 1200 / 900, 0.1, 100);

  const hemi = new THREE.HemisphereLight(0xe5f5ff, 0x162432, 0.72);
  scene.add(hemi);

  const key = new THREE.DirectionalLight(0xfff6e5, 1.38);
  key.position.set(5.5, 9.5, 7.5);
  key.castShadow = true;
  key.shadow.mapSize.width = 2048;
  key.shadow.mapSize.height = 2048;
  key.shadow.camera.near = 1; key.shadow.camera.far = 30;
  const d = 7;
  key.shadow.camera.left = -d; key.shadow.camera.right = d;
  key.shadow.camera.top = d; key.shadow.camera.bottom = -d;
  key.shadow.bias = -0.0005;
  key.shadow.radius = 6;
  scene.add(key);

  const fill = new THREE.DirectionalLight(0x7be0ff, 0.48);
  fill.position.set(-7, 4.5, 5);
  scene.add(fill);

  const rim = new THREE.DirectionalLight(0xffd27a, 0.68);
  rim.position.set(-2, 6, -8);
  scene.add(rim);

  // Soft studio ground reflection + contact shadow catcher
  const floorGeo = new THREE.PlaneGeometry(40, 40);
  const floorMat = new THREE.ShadowMaterial({ opacity: 0.56 });
  const floor = new THREE.Mesh(floorGeo, floorMat);
  floor.rotation.x = -Math.PI / 2;
  floor.position.y = 0;
  floor.receiveShadow = true;
  scene.add(floor);

  return { scene, camera };
}

window.renderSKU = async function(sku, baseUrl) {
  if (sku === 'booster_pack') {
    const { scene, camera } = setupScene('#0e202c', '#07111a', 'rgba(64, 212, 152, 0.22)');
    const [tBee, tEater, tEye] = await Promise.all([
      loadTex(baseUrl + '/pack-queen-bee.png'),
      loadTex(baseUrl + '/pack-eater.png'),
      loadTex(baseUrl + '/pack-eye.png'),
    ]);

    const pLeft = createPillowedPack(tEye, 2.05, 3.22, 0.28);
    pLeft.position.set(-1.35, 1.72, -0.35);
    pLeft.rotation.set(-0.04, 0.22, 0.16);
    scene.add(pLeft);

    const pRight = createPillowedPack(tEater, 2.05, 3.22, 0.28);
    pRight.position.set(1.38, 1.72, -0.35);
    pRight.rotation.set(-0.04, -0.22, -0.16);
    scene.add(pRight);

    const pMid = createPillowedPack(tBee, 2.15, 3.38, 0.34);
    pMid.position.set(0, 1.85, 0.28);
    pMid.rotation.set(-0.06, 0.05, 0.0);
    scene.add(pMid);

    camera.position.set(0.0, 2.55, 8.2);
    camera.lookAt(0, 1.75, 0);
    renderer.render(scene, camera);
    return 'ok';
  }

  if (sku === 'booster_box') {
    const { scene, camera } = setupScene('#0e1c2a', '#060e17', 'rgba(244, 200, 76, 0.18)');
    const [tHeader, tFront, tSide, tBee, tEater, tEye] = await Promise.all([
      loadTex(baseUrl + '/box-header.png'),
      loadTex(baseUrl + '/box-front.png'),
      loadTex(baseUrl + '/box-side.png'),
      loadTex(baseUrl + '/pack-queen-bee.png'),
      loadTex(baseUrl + '/pack-eater.png'),
      loadTex(baseUrl + '/pack-eye.png'),
    ]);

    const boxGroup = new THREE.Group();
    const W = 4.6, H = 1.48, D = 3.05, wall = 0.09;

    const goldMat = new THREE.MeshPhysicalMaterial({ color: 0xe3b13c, envMap: studioEnv, envMapIntensity: 0.9, metalness: 0.72, roughness: 0.24, clearcoat: 0.5 });
    const darkCardMat = new THREE.MeshStandardMaterial({ color: 0x0b151e, roughness: 0.65, metalness: 0.15 });
    const frontMat = new THREE.MeshPhysicalMaterial({ map: tFront, envMap: studioEnv, envMapIntensity: 0.55, roughness: 0.26, metalness: 0.12, clearcoat: 0.68, clearcoatRoughness: 0.18 });
    const sideMat = new THREE.MeshPhysicalMaterial({ map: tSide, envMap: studioEnv, envMapIntensity: 0.55, roughness: 0.26, metalness: 0.12, clearcoat: 0.68, clearcoatRoughness: 0.18 });

    const trayFloor = new THREE.Mesh(new THREE.BoxGeometry(W, 0.08, D), darkCardMat);
    trayFloor.position.set(0, 0.04, 0);
    trayFloor.castShadow = true; trayFloor.receiveShadow = true;
    boxGroup.add(trayFloor);

    const frontWall = new THREE.Mesh(new THREE.BoxGeometry(W, H, wall), [goldMat, goldMat, goldMat, goldMat, frontMat, darkCardMat]);
    frontWall.position.set(0, H / 2, D / 2 - wall / 2);
    frontWall.castShadow = true; frontWall.receiveShadow = true;
    boxGroup.add(frontWall);

    const leftWall = new THREE.Mesh(new THREE.BoxGeometry(wall, H, D), [darkCardMat, sideMat, goldMat, goldMat, goldMat, goldMat]);
    leftWall.position.set(-W / 2 + wall / 2, H / 2, 0);
    leftWall.castShadow = true; leftWall.receiveShadow = true;
    boxGroup.add(leftWall);

    const rightWall = new THREE.Mesh(new THREE.BoxGeometry(wall, H, D), [sideMat, darkCardMat, goldMat, goldMat, goldMat, goldMat]);
    rightWall.position.set(W / 2 - wall / 2, H / 2, 0);
    rightWall.castShadow = true; rightWall.receiveShadow = true;
    boxGroup.add(rightWall);

    const backWall = new THREE.Mesh(new THREE.BoxGeometry(W, H, wall), darkCardMat);
    backWall.position.set(0, H / 2, -D / 2 + wall / 2);
    backWall.castShadow = true;
    boxGroup.add(backWall);

    const hW = W, hH = 2.68;
    const shape = new THREE.Shape();
    const hw = hW / 2;
    shape.moveTo(-hw, 0);
    shape.lineTo(-hw, 0.52);
    shape.lineTo(-hw + 0.24, 0.52);
    shape.lineTo(-hw + 0.24, hH - 0.30);
    shape.quadraticCurveTo(-hw + 0.24, hH, -hw + 0.58, hH);
    shape.lineTo(hw - 0.58, hH);
    shape.quadraticCurveTo(hw - 0.24, hH, hw - 0.24, hH - 0.30);
    shape.lineTo(hw - 0.24, 0.52);
    shape.lineTo(hw, 0.52);
    shape.lineTo(hw, 0);
    shape.closePath();

    const extrudeGeom = new THREE.ExtrudeGeometry(shape, { depth: 0.08, bevelEnabled: true, bevelThickness: 0.025, bevelSize: 0.025, bevelSegments: 3 });
    const posAttr = extrudeGeom.attributes.position;
    const uvAttr = extrudeGeom.attributes.uv;
    for (let i = 0; i < posAttr.count; i++) {
      uvAttr.setXY(i, (posAttr.getX(i) + hw) / hW, posAttr.getY(i) / hH);
    }
    const headerFaceMat = new THREE.MeshPhysicalMaterial({ map: tHeader, envMap: studioEnv, envMapIntensity: 0.55, roughness: 0.24, metalness: 0.1, clearcoat: 0.68, clearcoatRoughness: 0.18 });
    const headerMesh = new THREE.Mesh(extrudeGeom, [headerFaceMat, goldMat]);
    headerMesh.position.set(0, H - 0.02, -D / 2);
    headerMesh.castShadow = true; headerMesh.receiveShadow = true;
    boxGroup.add(headerMesh);

    const colTex = [tEye, tBee, tEater];
    const colX = [-1.42, 0.0, 1.42];
    for (let c = 0; c < 3; c++) {
      for (let r = 0; r < 8; r++) {
        const pack = createPillowedPack(colTex[c], 1.32, 2.02, 0.15);
        const zPos = -D / 2 + 0.34 + r * 0.32;
        pack.position.set(colX[c], 1.24, zPos);
        pack.rotation.set(-0.22, 0, 0);
        boxGroup.add(pack);
      }
    }

    boxGroup.rotation.y = 0.44;
    boxGroup.position.set(0.05, 0.0, 0.0);
    scene.add(boxGroup);

    camera.position.set(0.0, 4.15, 10.6);
    camera.lookAt(0.0, 1.85, 0.0);
    renderer.render(scene, camera);
    return 'ok';
  }

  if (sku === 'starter_decks') {
    const { scene, camera } = setupScene('#111b2c', '#070e18', 'rgba(162, 89, 255, 0.20)');
    const [tSolF, tSolS, tSekF, tSekS] = await Promise.all([
      loadTex(baseUrl + '/deck-solar-front.png'),
      loadTex(baseUrl + '/deck-solar-side.png'),
      loadTex(baseUrl + '/deck-seeker-front.png'),
      loadTex(baseUrl + '/deck-seeker-side.png'),
    ]);

    const topMat = new THREE.MeshPhysicalMaterial({ color: 0x162230, envMap: studioEnv, envMapIntensity: 0.7, metalness: 0.25, roughness: 0.25, clearcoat: 0.8 });
    const darkBack = new THREE.MeshStandardMaterial({ color: 0x0b121c, roughness: 0.5 });

    function makeTuckBox(fTex, sTex) {
      const fMat = new THREE.MeshPhysicalMaterial({ map: fTex, envMap: studioEnv, envMapIntensity: 0.62, roughness: 0.20, metalness: 0.12, clearcoat: 0.85, clearcoatRoughness: 0.14 });
      const sMat = new THREE.MeshPhysicalMaterial({ map: sTex, envMap: studioEnv, envMapIntensity: 0.58, roughness: 0.22, metalness: 0.14, clearcoat: 0.78, clearcoatRoughness: 0.16 });
      const geo = new THREE.BoxGeometry(2.22, 3.26, 0.78);
      const mesh = new THREE.Mesh(geo, [sMat, sMat, topMat, darkBack, fMat, darkBack]);
      mesh.castShadow = true; mesh.receiveShadow = true;
      return mesh;
    }

    const dSolar = makeTuckBox(tSolF, tSolS);
    dSolar.position.set(-1.32, 1.63, 0.38);
    dSolar.rotation.y = 0.48;
    scene.add(dSolar);

    const dSeeker = makeTuckBox(tSekF, tSekS);
    dSeeker.position.set(1.28, 1.63, -0.25);
    dSeeker.rotation.y = -0.46;
    scene.add(dSeeker);

    camera.position.set(0.0, 2.35, 8.6);
    camera.lookAt(0, 1.62, 0);
    renderer.render(scene, camera);
    return 'ok';
  }

  if (sku === 'collector_box') {
    const { scene, camera } = setupScene('#0e1f24', '#060d14', 'rgba(244, 200, 76, 0.20)');
    const [tCollF, tCollS, tCardGold, tCardHero] = await Promise.all([
      loadTex(baseUrl + '/collector-front.png'),
      loadTex(baseUrl + '/collector-side.png'),
      loadTex(baseUrl + '/card-gold.png'),
      loadTex(baseUrl + '/card-solar.png'),
    ]);

    const topMat = new THREE.MeshPhysicalMaterial({ color: 0x162230, envMap: studioEnv, envMapIntensity: 0.7, metalness: 0.3, roughness: 0.25, clearcoat: 0.8 });
    const goldEdge = new THREE.MeshPhysicalMaterial({ color: 0xe3b13c, envMap: studioEnv, envMapIntensity: 0.9, metalness: 0.72, roughness: 0.24, clearcoat: 0.6 });
    const darkBack = new THREE.MeshStandardMaterial({ color: 0x0a131c, roughness: 0.5 });
    const fMat = new THREE.MeshPhysicalMaterial({ map: tCollF, envMap: studioEnv, envMapIntensity: 0.62, roughness: 0.20, metalness: 0.12, clearcoat: 0.85, clearcoatRoughness: 0.14 });
    const sMat = new THREE.MeshPhysicalMaterial({ map: tCollS, envMap: studioEnv, envMapIntensity: 0.58, roughness: 0.22, metalness: 0.14, clearcoat: 0.78, clearcoatRoughness: 0.16 });

    const box = new THREE.Mesh(new THREE.BoxGeometry(4.15, 2.65, 1.04), [sMat, sMat, topMat, darkBack, fMat, darkBack]);
    box.position.set(-0.82, 1.325, -0.10);
    box.rotation.y = 0.38;
    box.castShadow = true; box.receiveShadow = true;
    scene.add(box);

    const cMat1 = new THREE.MeshPhysicalMaterial({ map: tCardHero, envMap: studioEnv, envMapIntensity: 0.75, roughness: 0.18, metalness: 0.18, clearcoat: 0.92, transparent: true });
    const c1 = new THREE.Mesh(new THREE.BoxGeometry(1.18, 1.65, 0.03), [goldEdge, goldEdge, goldEdge, goldEdge, cMat1, darkBack]);
    c1.position.set(2.15, 0.86, 0.32);
    c1.rotation.set(-0.08, -0.26, -0.11);
    c1.castShadow = true;
    scene.add(c1);

    const cMat2 = new THREE.MeshPhysicalMaterial({ map: tCardGold, envMap: studioEnv, envMapIntensity: 0.85, roughness: 0.16, metalness: 0.24, clearcoat: 0.95, transparent: true });
    const c2 = new THREE.Mesh(new THREE.BoxGeometry(1.22, 1.71, 0.03), [goldEdge, goldEdge, goldEdge, goldEdge, cMat2, darkBack]);
    c2.position.set(1.62, 0.88, 0.68);
    c2.rotation.set(-0.08, -0.16, 0.05);
    c2.castShadow = true;
    scene.add(c2);

    camera.position.set(0.15, 2.35, 9.4);
    camera.lookAt(0.15, 1.28, 0.05);
    renderer.render(scene, camera);
    return 'ok';
  }
};
</script>
</body>
</html>"""

def main():
    shutil.copy2(ROOT / "assets/cards_v9/tier-4-gold.png", FACES / "card-gold.png")
    shutil.copy2(ROOT / "assets/cards_v9/card-solar-vanguard.png", FACES / "card-solar.png")
    (FACES / "studio.html").write_text(STUDIO_HTML)

    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(FACES), **kwargs)
        def log_message(self, *args):
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=shutil.which("google-chrome"),
            args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"],
        )
        page = browser.new_page(viewport={"width": 1200, "height": 900}, device_scale_factor=1)
        page.on("pageerror", lambda e: print("PAGEERROR:", e))

        render_2d_faces(page)

        page.set_viewport_size({"width": 1200, "height": 900})
        page.goto(f"http://127.0.0.1:{port}/studio.html", wait_until="networkidle")

        for sku, out_name in [
            ("booster_pack", "sku-booster-pack.png"),
            ("booster_box", "sku-booster-box.png"),
            ("starter_decks", "sku-starter-decks.png"),
            ("collector_box", "sku-collector-box.png"),
        ]:
            res = page.evaluate(f"window.renderSKU('{sku}', 'http://127.0.0.1:{port}')")
            page.wait_for_timeout(150)
            page.screenshot(path=str(OUT / out_name))
            print(f"Rendered {out_name}: {res}")

        browser.close()
    srv.shutdown()

if __name__ == "__main__":
    main()
