"""v10.1 QA audit renders: 3 close-up 5-up sheets + desktop/mobile #cards renders with overflow/broken-image/JS-error checks."""
import os, threading, http.server, socketserver, json
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

BASE = "/workspace/terraria-tcg-pitch-deck"
QA = os.path.join(BASE, "qa_renders"); os.makedirs(QA, exist_ok=True)
C = os.path.join(BASE, "assets/cards_v98")
os.chdir(BASE)
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def sheet(items, out, cw=380, q=77):
    ims = [Image.open(os.path.join(C, f + ".jpg")).convert("RGB") for f, _ in items]
    ch = int(ims[0].height * cw / ims[0].width)
    pad, lab = 18, 40
    W = pad + len(ims) * (cw + pad); H = pad + ch + lab + pad
    sh = Image.new("RGB", (W, H), (22, 16, 34)); d = ImageDraw.Draw(sh)
    fnt = ImageFont.truetype(F, 17)
    for i, (im, (f, l)) in enumerate(zip(ims, items)):
        x = pad + i * (cw + pad)
        sh.paste(im.resize((cw, ch), Image.LANCZOS), (x, pad))
        tw = d.textlength(l, font=fnt)
        d.text((x + (cw - tw) / 2, pad + ch + 10), l, fill=(255, 214, 90), font=fnt)
    sh.save(out, "JPEG", quality=q, optimize=True, progressive=True)

sheet([("framed-the-guide", "Guide 001 \u00b7 Cost 2"), ("framed-eye-of-cthulhu", "Eye 014 \u00b7 Cost 5"),
       ("framed-the-dryad", "Dryad 022 \u00b7 Cost 3"), ("framed-skeletron", "Skeletron 068 \u00b7 Cost 6"),
       ("framed-the-truffle", "Truffle 095 \u00b7 Cost 4")], os.path.join(QA, "v101-closeup-framed-5.jpg"))
sheet([("framed-eye-of-cthulhu", "Tier 01 Normal Eye"), ("foil-eye-of-cthulhu", "Tier 02 Holo Foil Eye"),
       ("bloodmoon-eye-of-cthulhu", "Tier 04 Blood Moon Eye"), ("ink-skeletron", "Tier 05 Ink Skeletron"),
       ("pixel-the-dryad", "Tier 06 Pixel Dryad")], os.path.join(QA, "v101-closeup-variants-5.jpg"))
sheet([("fullart-the-guide", "Full Art Guide"), ("fullart-eye-of-cthulhu", "Full Art Eye"),
       ("fullart-the-dryad", "Full Art Dryad"), ("fullart-skeletron", "Full Art Skeletron"),
       ("fullart-the-truffle", "Full Art Truffle")], os.path.join(QA, "v101-closeup-fullart-5.jpg"))

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
httpd = socketserver.TCPServer(("127.0.0.1", 0), Q); port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()
res = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True)
    for tag, vp, dpr in [("desktop", (1440, 900), 1), ("mobile", (393, 852), 2)]:
        pg = b.new_page(viewport={"width": vp[0], "height": vp[1]}, device_scale_factor=dpr)
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(f"http://127.0.0.1:{port}/index.html", wait_until="networkidle", timeout=60000)
        pg.evaluate("() => document.fonts.ready")
        # force reveal animations + eager-load all images
        pg.add_style_tag(content=".rv{opacity:1!important;transform:none!important}")
        pg.evaluate("() => { document.querySelectorAll('img').forEach(i => { i.loading='eager'; }); }")
        h = pg.evaluate("() => document.body.scrollHeight")
        for y in range(0, h, 600):
            pg.evaluate(f"() => window.scrollTo(0,{y})"); pg.wait_for_timeout(40)
        pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(600)
        info = pg.evaluate("""() => { const imgs=[...document.images];
          return {total: imgs.length, ok: imgs.filter(i=>i.complete && i.naturalWidth>0).length,
            broken: imgs.filter(i=>!(i.complete && i.naturalWidth>0)).map(i=>i.getAttribute('src')),
            overflow: document.documentElement.scrollWidth - window.innerWidth,
            pwrgrit: (document.body.innerText.match(/\\b(PWR|GRIT)\\b/g)||[]).length,
            pill: (document.body.innerText.match(/\\d ORE \u00b7 D\\d/g)||[]).length}; }""")
        info["js_errors"] = errs
        res[tag] = info
        pg.evaluate("() => window.scrollTo(0,0)")
        pg.evaluate("() => document.querySelectorAll('body *').forEach(e => { const p = getComputedStyle(e).position; if (p === 'fixed' || p === 'sticky') e.style.visibility = 'hidden'; })")
        el = pg.query_selector("#cards")
        png = os.path.join(QA, f"_tmp_{tag}.png")
        el.screenshot(path=png)
        im = Image.open(png).convert("RGB")
        if tag == "mobile": im = im.resize((im.width * 3 // 4, im.height * 3 // 4), Image.LANCZOS)
        im.save(os.path.join(QA, f"v101-{tag}-cards.jpg"), "JPEG", quality=(66 if tag=="mobile" else 80), optimize=True, progressive=True)
        os.remove(png); pg.close()
    b.close()
httpd.shutdown()
print(json.dumps(res, indent=1))
tot = 0
for f in ["v101-closeup-framed-5.jpg", "v101-closeup-variants-5.jpg", "v101-closeup-fullart-5.jpg", "v101-desktop-cards.jpg", "v101-mobile-cards.jpg"]:
    s = os.path.getsize(os.path.join(QA, f)); tot += s
    print(f, s, Image.open(os.path.join(QA, f)).size)
print("TOTAL", tot)
