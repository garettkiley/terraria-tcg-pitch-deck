import os, threading, http.server, socketserver, shutil
from PIL import Image
from playwright.sync_api import sync_playwright

BASE = "/workspace/terraria-tcg-pitch-deck"
QA_DIR = os.path.join(BASE, "qa_renders")
DELIV = "/workspace/tcg-venture/deliverables"
os.makedirs(QA_DIR, exist_ok=True)
os.makedirs(DELIV, exist_ok=True)
os.chdir(BASE)

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
port = httpd.server_address[1]
t = threading.Thread(target=httpd.serve_forever, daemon=True)
t.start()

pngs = []
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True)
    page = browser.new_page(viewport={"width": 1600, "height": 900}, device_scale_factor=1.5)
    for n in range(1, 16):
        url = f"http://127.0.0.1:{port}/index.html?print=1&slide={n}"
        page.goto(url, wait_until="networkidle", timeout=30000)
        page.evaluate("() => document.fonts.ready")
        page.wait_for_timeout(150)
        broken = page.evaluate("""() => {
            const active = document.querySelector('.slide.active');
            const imgs = Array.from(active.querySelectorAll('img'));
            return imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src'));
        }""")
        if broken:
            raise RuntimeError(f"Slide {n} has broken images: {broken}")
        out = os.path.join(QA_DIR, f"v7-slide-{n:02d}.png")
        page.screenshot(path=out)
        pngs.append(out)
        print(f"Rendered {out}")
    browser.close()

httpd.shutdown()

# Build crisp, compressed multi-page 16:9 PDF from the 15 print-locked high-res renders (zero HUD, 100% locked positions)
pdf_v6 = os.path.join(DELIV, "Terraria_TCG_Licensor_Pitch_Deck_v7.pdf")
pdf_final = os.path.join(DELIV, "Terraria_TCG_Licensor_Pitch_Deck_Final.pdf")

pages = []
for pth in pngs:
    im = Image.open(pth).convert("RGB")
    # Downscale to crisp 1920x1080 (16:9 Full HD) for sharp text & compact PDF size
    im = im.resize((1920, 1080), Image.Resampling.LANCZOS)
    pages.append(im)

pages[0].save(pdf_v6, "PDF", resolution=150.0, save_all=True, append_images=pages[1:], quality=86, optimize=True)
shutil.copy2(pdf_v6, pdf_final)
sz_mb = os.path.getsize(pdf_v6) / (1024 * 1024)
print(f"Exported PDF ({len(pages)} pages): {pdf_v6} ({sz_mb:.2f} MB)")
print(f"Copied to: {pdf_final}")
