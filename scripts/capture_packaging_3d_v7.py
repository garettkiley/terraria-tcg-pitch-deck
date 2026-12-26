import os
os.makedirs('/workspace/terraria-tcg-pitch-deck/assets/packaging_v7', exist_ok=True)
import os, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

BASE = "/workspace/terraria-tcg-pitch-deck"
os.chdir(BASE)

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
port = httpd.server_address[1]
t = threading.Thread(target=httpd.serve_forever, daemon=True)
t.start()

out_path = os.path.join(BASE, "assets/packaging_v7/packaging-lineup-3d.png")
with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path="/usr/bin/google-chrome",
        headless=True,
        args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"]
    )
    page = browser.new_page(viewport={"width": 1600, "height": 760}, device_scale_factor=1.5)
    page.on("console", lambda m: print("CONSOLE:", m.type, m.text))
    page.on("pageerror", lambda e: print("PAGEERR:", e))
    page.goto(f"http://127.0.0.1:{port}/scripts/render_packaging_3d_v7.html", wait_until="networkidle", timeout=30000)
    page.wait_for_function("window.__RENDER_DONE__ === true", timeout=20000)
    page.wait_for_timeout(300)
    page.screenshot(path=out_path, omit_background=True)
    browser.close()

httpd.shutdown()
print("Saved 3D studio packaging render to", out_path)
