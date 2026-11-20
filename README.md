# hop-web — hopaile.com

Hop uygulamasının statik tanıtım sitesi (TR + EN). Düz HTML/CSS, deploy için build yok; GitHub Pages "Deploy from branch: main / root".

## Yapı
```
index.html, en/index.html            ana sayfa (TR / EN)
privacy/, support/ (+ en/…)          gizlilik ve destek — App Store'da kayıtlı URL'ler:
                                     /privacy  /support  /en/privacy  /en/support
404.html  CNAME  .nojekyll  robots.txt  sitemap.xml
style.css  favicon.ico favicon-*.png apple-touch-icon.png
img/                                 WebP + PNG fallback, og-*.jpg (1200x675)
tools/build.py                       HTML'i üretir (metinler burada); çıktı repoda commit'li
tools/content/                       gizlilik/destek gövdeleri (hop reposu build_hosting.py'den)
tools/check_links.py                 iç link/görsel kontrolü
tools/check_overflow.py              mobil taşma testi (Playwright + Chrome, 360/390px, scrollWidth <= innerWidth)
```

## Düzenleme
Metin/yerleşim: `tools/build.py` → `python3 tools/build.py` → üretilen dosyaları commit'le. Sonra `python3 tools/check_links.py`.

**App Store linkleri**: `index.html` ve `en/index.html` altındaki `STORE_LINKS` sabiti (`tools/build.py` içindeki `SCRIPT`). Gerçek URL yazınca "Yakında" rozeti otomatik kalkar.

## Yerel önizleme
```
python3 -m http.server 8000   # http://localhost:8000
```
(Linkler kök-göreli olduğundan kökten servis edin.)

## GitHub Pages + DNS
1. Repo Settings → Pages → Source: *Deploy from a branch*, `main` / `/ (root)`. Custom domain: `hopaile.com` (`CNAME` dosyası zaten var). "Enforce HTTPS"i açın (sertifika birkaç dakika–saat sürebilir).
2. DNS (apex `hopaile.com`) — A kayıtları:
   `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
3. `www` → CNAME `bagsiz.github.io`
4. İsteğe bağlı AAAA: `2606:50c0:8000::153`, `8001::153`, `8002::153`, `8003::153`.

## Görseller
Kaynak: hop reposu `store/screenshots/raw`, `store/creative`, uygulama ikonları. 420 px WebP + PNG; OG görseli store header'ından.
