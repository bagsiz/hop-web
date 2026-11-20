#!/usr/bin/env python3
"""Mobil taşma testi (Playwright + yerel Chrome, mobil emülasyon: is_mobile, DPR 3, viewport meta).
Kullanım: pip install playwright && python3 tools/check_overflow.py [ekran_goruntusu_dizini]
Her sayfada documentElement.scrollWidth <= innerWidth olmalı (360/390 px)."""
import sys, pathlib, threading, http.server, functools
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
if out: out.mkdir(parents=True, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
H = functools.partial(Q, directory=str(R))
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
PAGES = {"tr": "/", "en": "/en/", "tr-privacy": "/privacy", "en-privacy": "/en/privacy", "tr-support": "/support", "en-support": "/en/support", "404": "/404.html"}
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    for w in (360, 390):
        ctx = b.new_context(viewport={"width": w, "height": 800}, device_scale_factor=2, is_mobile=True, has_touch=True)
        pg = ctx.new_page()
        for name, path in PAGES.items():
            pg.goto(f"http://127.0.0.1:{port}{path}", wait_until="networkidle")
            sw, iw = pg.evaluate("[document.documentElement.scrollWidth, innerWidth]")
            # taşan elemanları bul
            wide = pg.evaluate("""()=>[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1&&!e.closest('.rail,table')}).slice(0,5).map(e=>e.tagName+'.'+e.className)""")
            ok = sw <= iw
            bad += not ok
            print(f"{'OK ' if ok else 'TAŞMA'} {w}px {name}: scrollWidth={sw} innerWidth={iw} {wide if wide else ''}")
            if out: pg.screenshot(path=str(out / f"{name}-{w}.png"), full_page=True)
        ctx.close()
    b.close()
sys.exit(1 if bad else 0)
