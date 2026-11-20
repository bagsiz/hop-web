#!/usr/bin/env python3
"""İç linkleri/görselleri kontrol eder: python3 tools/check_links.py"""
import re, pathlib, sys
from urllib.parse import urlparse
R = pathlib.Path(__file__).resolve().parent.parent
bad = 0
def exists(path):
    p = R / path.lstrip("/")
    return p.is_file() or (p / "index.html").is_file()
for f in R.rglob("*.html"):
    if ".git" in f.parts or "tools" in f.parts: continue
    s = f.read_text()
    ids = set(re.findall(r'\sid="([^"]+)"', s))
    refs = re.findall(r'(?:href|src|srcset)="([^"]+)"', s)
    for r in refs:
        if r.startswith(("mailto:", "http", "data:")) and not r.startswith("https://hopaile.com"): continue
        r = r.replace("https://hopaile.com", "").split()[0]
        u = urlparse(r)
        if r == "#" : continue
        if r.startswith("#"):
            ok = r[1:] in ids
        else:
            ok = exists(u.path or "/")
            if ok and u.fragment and u.path in ("/", "/en/"):
                ok = True
        if not ok: bad += 1; print("KIRIK:", f.relative_to(R), r)
for need in ["CNAME", ".nojekyll", "robots.txt", "sitemap.xml", "404.html", "favicon.ico"]:
    if not (R / need).exists(): bad += 1; print("EKSİK:", need)
print("kırık:", bad); sys.exit(1 if bad else 0)
