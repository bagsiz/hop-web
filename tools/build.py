#!/usr/bin/env python3
"""Statik siteyi üretir (deploy için build GEREKMEZ; üretilen HTML repoda durur).
Kullanım: python3 tools/build.py   (repo kökünden)
Metinler burada; gizlilik/destek gövdeleri tools/content/*.html."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://hopaile.com"
EMAIL = "mbagsiz@gmail.com"
CAP = json.load(open(R / "tools/captions.json"))

T = {
 "tr": dict(
  lang="tr", p="", alt="/en/", altlabel="EN", altname="English", cap="tr", loc="tr_TR",
  title="Hop – Ekran süresi, ailece dengede", desc="Hop, çocuğunun TV, Android ve iPhone'daki ekran süresini tek yerden yönetmeni sağlar: limitler, uzaktan kilit, konum, SOS, görev ve ödül. Reklam yok, izleme yok.",
  nav=[("#nasil","Nasıl çalışır"),("#ozellikler","Özellikler"),("#ekranlar","Ekranlar"),("#sss","SSS")],
  tag="Ekran süresi, ailece dengede",
  lead="Çocuğunun televizyon, Android telefon ve iPhone'undaki ekran süresini tek bir uygulamadan yönet: limit koy, uzaktan kilitle, süre ekle, konumunu gör.",
  soon="Yakında App Store'da", dl_parent="Hop Ebeveyn", dl_child="Hop Çocuk", dl_on="App Store'dan indir", dl_for_parent="Ebeveyn uygulaması", dl_for_child="iPhone çocuk uygulaması",
  how_h="Nasıl çalışır", how_p="Üç adımda kurulum. Kurallar kısa bir kodla eşleşen cihaza anında ulaşır.",
  steps=[("1","Ebeveyn uygulamasını kur","Hop Ebeveyn'de e-posta veya Google ile giriş yap. Limitleri, grupları ve zaman planını buradan yönet."),
         ("2","Çocuğun cihazını eşleştir","Çocuğun cihazında uygulamayı aç, ekrandaki kodu Hop Ebeveyn'de “Cihaz ekle”ye gir."),
         ("3","Dengeyi birlikte kurun","Kurallar anında cihaza ulaşır. Süre biterse çocuk nazikçe ek süre ister, sen onaylarsın.")],
  dev_h="Çocuğun cihazı", devs=[("iPhone / iPad","Hop Çocuk uygulaması; Apple'ın Ekran Süresi altyapısı ve Aile Paylaşımı ile çalışır."),("Android telefon","Hop Android uygulaması; uygulama limitleri, web filtresi, yeni uygulama onayı."),("Android TV","Hop TV uygulaması; televizyonda da aynı kurallar ve ekran süresi.")],
  feat_h="Özellikler", feat_p="Hop'ta gerçekten olan her şey, tek uygulamada.",
  feats=[("⏱","Günlük limit ve zaman planı","Günlük toplam süre koy; okul saatinde, ders çalışırken ya da gece cihazı otomatik kısıtla."),
         ("🧩","Uygulama grupları","Uygulama, kategori ve web sitelerinden grup yap; her birini izinli, engelli ya da süre limitli ayarla (iPhone)."),
         ("🔒","Uzaktan kilit ve ek süre","Tek dokunuşla kilitle veya aç, ek süre ver, kaybolan telefonu çaldır, internetsiz offline kod al."),
         ("🙋","Süre ve yükleme istekleri","Çocuk ek süre isterse bildirim al, süreyi seçip onayla. Android'de yeni uygulamalar onayına sunulur."),
         ("📍","Konum ve güvenli bölgeler","İstersen son konumu ve geçmişi gör; okuldan ya da evden çıkış/varış için alarm al."),
         ("🆘","SOS","Çocuk acil düğmesine basınca konumuyla birlikte anında acil bildirim gelir."),
         ("⭐","Görev ve ödül","Görev tanımla; çocuk “yaptım” der, sen onaylayınca ödül süresi otomatik eklenir."),
         ("📊","Haftalık özet","Toplam kullanım, önceki haftayla karşılaştırma ve en çok kullanılan uygulamalar."),
         ("👨‍👩‍👧","Çoklu ebeveyn","Birden fazla ebeveyn aynı aileyi davet koduyla yönetir; birden fazla çocuk cihazı eklenir."),
         ("📺","TV desteği","Android TV'de de aynı kurallar: ekran süresi, kilit ve ekran görüntüsü görme.")],
  shots_h="Ekranlardan bir bakış", shots_p="Ebeveyn ve çocuk uygulamalarından.", shots_parent="Hop Ebeveyn", shots_child="Hop Çocuk",
  priv_h="Gizlilik önce gelir", priv_p="Hop bir ebeveyn kontrol aracıdır; çocuğunun verisi ailenin kendisine aittir.",
  privs=[("Reklam yok","Reklam ve reklam amaçlı izleme yok, üçüncü taraf analiz SDK'sı yok."),("Veri satılmaz","Çocuğa ait veriler satılmaz, kiralanmaz, pazarlama için paylaşılmaz."),("Apple Ekran Süresi","iPhone'da Apple'ın Family Controls altyapısı kullanılır; seçim jetonları yalnızca çocuğun cihazında kalır.")],
  priv_more="Gizlilik politikasının tamamı →",
  faq_h="Sık sorulan sorular",
  faqs=[("Hop ücretsiz mi?","Fiyatlandırma ve sürüm bilgisi App Store'da yayınlandığında mağaza sayfasında yer alacak. Hop'ta reklam yoktur."),
        ("Hangi cihazlar destekleniyor?","Çocuğun cihazı olarak iPhone/iPad, Android telefon ve Android TV. Ebeveyn uygulaması iPhone için; App Store'da yayınlandığında indirilebilir. Android sürümü yakında."),
        ("iPhone'da neden Aile Paylaşımı gerekiyor?","Hop Çocuk, Apple'ın Ekran Süresi (Family Controls) altyapısını kullanır; bunun için çocuğun Apple Kimliği Aile Paylaşımı'nda olmalıdır."),
        ("Konumu her zaman görebilir miyim?","Hayır. Konum yalnızca sen açarsan ve çocuğun cihazında izin verilirse toplanır. SOS'ta o anki konum gönderilir."),
        ("Çocuğum ek süre isteyebilir mi?","Evet. Süre dolunca “Ebeveynden süre iste”ye basar; sen bildirimden süreyi seçip onaylar ya da reddedersin."),
        ("Verilerimi nasıl silebilirim?","Cihazı aileden kaldırınca o cihazın tüm verileri silinir ve kısıtlamalar kalkar. Hesabınızı ve aileye ait tüm verileri Hop Ebeveyn › Aile ekranı › Hesap bölümündeki “Hesabı sil” ile kalıcı olarak silebilirsiniz. İstersen e-postayla da talep edebilirsiniz."),
        ("Birden fazla ebeveyn kullanabilir mi?","Evet. Davet koduyla birden fazla ebeveyn aynı aileyi yönetir; istediğin kadar çocuk cihazı ekleyebilirsin.")],
  foot_privacy="Gizlilik", foot_support="Destek", foot_contact="İletişim", skip="İçeriğe geç", menu="Menü",
  alt_logo="Hop uygulama simgesi",
 ),
 "en": dict(
  lang="en", p="/en", alt="/", altlabel="TR", altname="Türkçe", cap="en-US", loc="en_US",
  title="Hop – Screen time, balanced as a family", desc="Hop lets you manage your child's screen time on TV, Android and iPhone in one place: limits, remote lock, location, SOS, chores and rewards. No ads, no tracking.",
  nav=[("#how","How it works"),("#features","Features"),("#screens","Screens"),("#faq","FAQ")],
  tag="Screen time, balanced as a family",
  lead="Manage your child's screen time on TV, Android phone and iPhone from one app: set limits, lock remotely, add time, see their location.",
  soon="Coming soon to the App Store", dl_parent="Hop Parent", dl_child="Hop Child", dl_on="Download on the App Store", dl_for_parent="Parent app", dl_for_child="iPhone child app",
  how_h="How it works", how_p="Set up in three steps. Rules reach the paired device instantly with a short code.",
  steps=[("1","Install the parent app","Sign in to Hop Parent with email or Google. Manage limits, groups and schedules from here."),
         ("2","Pair your child's device","Open the app on your child's device and enter the on-screen code in Hop Parent under “Add device”."),
         ("3","Find balance together","Rules reach the device right away. When time runs out, your child asks politely and you approve.")],
  dev_h="Your child's device", devs=[("iPhone / iPad","Hop Child app; works with Apple's Screen Time framework and Family Sharing."),("Android phone","Hop Android app; per-app limits, web filter, new-app approval."),("Android TV","Hop TV app; the same rules and screen time on the television.")],
  feat_h="Features", feat_p="Everything Hop really does, in one app.",
  feats=[("⏱","Daily limit and schedules","Set a daily total; automatically restrict the device during school hours, homework or at night."),
         ("🧩","App groups","Group apps, categories and websites; set each to allowed, blocked or time limited (iPhone)."),
         ("🔒","Remote lock and extra time","Lock or unlock with one tap, add time, make a lost phone ring, get offline unlock codes."),
         ("🙋","Time and install requests","Get notified when your child asks for time and approve with the amount you choose. On Android, new apps are sent for approval."),
         ("📍","Location and safe zones","See the latest location and history if you wish; get alerts when they leave or reach school or home."),
         ("🆘","SOS","When your child presses the emergency button you get an urgent alert with their location."),
         ("⭐","Chores and rewards","Define chores; your child taps “done” and reward time is added when you approve."),
         ("📊","Weekly summary","Total usage, comparison with the previous week and the most-used apps."),
         ("👨‍👩‍👧","Multiple parents","Several parents manage one family with an invite code; add multiple child devices."),
         ("📺","TV support","The same rules on Android TV: screen time, lock and seeing screenshots.")],
  shots_h="A look at the screens", shots_p="From the parent and child apps.", shots_parent="Hop Parent", shots_child="Hop Child",
  priv_h="Privacy comes first", priv_p="Hop is a parental control tool; your child's data belongs to your family.",
  privs=[("No ads","No advertising or ad tracking, no third-party analytics SDKs."),("Data is never sold","Children's data is never sold, rented or shared for marketing."),("Apple Screen Time","On iPhone, Apple's Family Controls framework is used; selection tokens stay on the child's device.")],
  priv_more="Read the full privacy policy →",
  faq_h="Frequently asked questions",
  faqs=[("Is Hop free?","Pricing will appear on the App Store page once published. Hop has no ads."),
        ("Which devices are supported?","For the child's device: iPhone/iPad, Android phone and Android TV. The parent app is for iPhone and will be downloadable from the App Store when released. The Android version is coming soon."),
        ("Why does iPhone need Family Sharing?","Hop Child uses Apple's Screen Time (Family Controls) framework, which requires the child's Apple ID to be in Family Sharing."),
        ("Can I always see the location?","No. Location is collected only if you turn it on and permission is granted on the child's device. With SOS the current location is sent."),
        ("Can my child ask for more time?","Yes. When time is up they tap “Ask parent for time”; you choose an amount and approve or deny from the notification."),
        ("How do I delete my data?","Removing a device from the family deletes all of its data and lifts restrictions. You can permanently delete your account and all family data in Hop Parent › Family screen › Account section with “Hesabı sil” (the app interface is currently available in Turkish). You can also request it by email."),
        ("Can several parents use it?","Yes. Several parents manage one family via an invite code, and you can add as many child devices as you need.")],
  foot_privacy="Privacy", foot_support="Support", foot_contact="Contact", skip="Skip to content", menu="Menu",
  alt_logo="Hop app icon",
 ),
}

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;800&display=swap" rel="stylesheet">'

CSS = r"""
:root{--coral:#FF6B4A;--coral-d:#B93514;--cream:#FFF6F1;--bg1:#3A261E;--bg2:#1E1613;--ink:#2A1A14;--mut:#6B5148;--card:#fff;--line:#EBD9D0;--rust:#6b2a1c}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;font:16px/1.6 "Plus Jakarta Sans",-apple-system,system-ui,"Segoe UI",sans-serif;color:var(--ink);background:var(--cream);overflow-x:hidden}
img{max-width:100%;height:auto;display:block}a{color:var(--coral-d)}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:#000;padding:8px 12px;border-radius:8px;z-index:100}.skip:focus{left:8px}
:focus-visible{outline:3px solid var(--coral);outline-offset:3px;border-radius:6px}
header.top{background:linear-gradient(135deg,var(--bg1),var(--rust));color:var(--cream);position:sticky;top:0;z-index:50}
header.top .wrap{display:flex;align-items:center;gap:12px;min-height:60px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:var(--cream);text-decoration:none;font-weight:800;font-size:22px;margin-right:auto}
.brand img{width:36px;height:36px;border-radius:9px}
nav.main{display:none;gap:20px}nav.main a,.lang{color:var(--cream);text-decoration:none;font-weight:600;font-size:15px}
nav.main a:hover,.lang:hover{text-decoration:underline}
.lang{border:1.5px solid rgba(255,246,241,.5);border-radius:999px;padding:4px 12px}
.hero{background:radial-gradient(900px 500px at 85% 20%,rgba(255,107,74,.35),transparent 60%),linear-gradient(160deg,var(--bg1) 0%,var(--bg2) 100%);color:var(--cream);padding:40px 0 56px;overflow:hidden}
.hero .wrap{display:grid;gap:36px;grid-template-columns:minmax(0,1fr)}.hero .wrap>*{min-width:0}
.hero h1{font-size:clamp(34px,9vw,60px);line-height:1.08;margin:0 0 16px;font-weight:800;letter-spacing:-.02em}
.hero p.lead{font-size:18px;color:#F3DDD2;margin:0 0 24px;max-width:540px}
.appicons{display:flex;gap:12px;margin-bottom:20px}.appicons img{width:64px;height:64px;border-radius:15px}
.stores{display:flex;gap:12px;flex-wrap:wrap}
.store{display:flex;flex-direction:column;background:#000;color:#fff;text-decoration:none;border:1.5px solid #8a7a73;border-radius:14px;padding:10px 18px;min-width:170px;position:relative}
.store small{font-size:12px;opacity:.85}.store b{font-size:18px;line-height:1.2}
.store .badge{position:absolute;top:-10px;right:-6px;background:var(--coral);color:#2A1A14;font-size:11px;font-weight:800;border-radius:999px;padding:2px 9px}
.store:hover{border-color:var(--coral)}
.phones{display:flex;justify-content:center;align-items:flex-end;gap:0;padding-top:8px}
.phone{border:6px solid #1a1210;border-radius:30px;overflow:hidden;background:#000;box-shadow:0 20px 50px rgba(0,0,0,.45);flex:0 0 auto}
.phone img{width:100%}
.phones{max-width:100%}.phones .phone{width:min(30vw,200px)}.phones .phone:nth-child(2){width:min(40vw,235px);margin:0 -14px;position:relative;z-index:2;margin-bottom:18px}
section.s{padding:56px 0}section.s h2{font-size:clamp(26px,6vw,38px);line-height:1.15;margin:0 0 8px;letter-spacing:-.01em;font-weight:800}
.sub{color:var(--mut);margin:0 0 32px;max-width:620px}
.steps{display:grid;grid-template-columns:minmax(0,1fr);gap:16px;counter-reset:s;list-style:none;padding:0;margin:0 0 32px}
.step{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:20px}
.step .n{width:36px;height:36px;border-radius:50%;background:var(--coral);color:#2A1A14;font-weight:800;display:grid;place-items:center;margin-bottom:10px}
.step h3,.dev h3,.feat h3,.pv h3{margin:0 0 6px;font-size:18px}.step p,.dev p,.feat p,.pv p{margin:0;color:var(--mut)}
.devs{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}.dev{border-left:4px solid var(--coral);padding:4px 0 4px 14px}
.dev-h{font-size:20px;margin:0 0 14px}
.grid{display:grid;gap:14px;grid-template-columns:minmax(0,1fr)}
.feat{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:20px}
.feat .ic{font-size:28px;line-height:1;margin-bottom:10px}
.alt{background:#fff}
.shots-h{font-size:20px;margin:24px 0 12px}
.rail{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 16px;-webkit-overflow-scrolling:touch}
.rail figure{margin:0;flex:0 0 200px;scroll-snap-align:start}
.rail .phone{width:200px;box-shadow:0 8px 24px rgba(42,26,20,.2)}
.rail figcaption{font-size:14px;font-weight:600;margin-top:10px;color:var(--ink)}
.dark{background:linear-gradient(160deg,var(--bg1),var(--bg2));color:var(--cream)}
.dark .sub,.dark .pv p{color:#EBD3C7}.dark a{color:#FFB09B}
.pvs{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin-bottom:24px}.pv{border:1px solid rgba(255,246,241,.22);border-radius:20px;padding:20px;background:rgba(255,246,241,.05)}
details{background:var(--card);border:1px solid var(--line);border-radius:16px;margin-bottom:10px}
summary{cursor:pointer;font-weight:700;padding:16px 18px;list-style:none;display:flex;justify-content:space-between;gap:12px}
summary::-webkit-details-marker{display:none}summary::after{content:"+";font-size:22px;line-height:1;color:var(--coral-d)}
details[open] summary::after{content:"–"}details p{margin:0;padding:0 18px 16px;color:var(--mut)}
footer{background:var(--bg2);color:#EBD3C7;padding:36px 0;font-size:15px}
footer .wrap{display:flex;gap:16px 28px;flex-wrap:wrap;align-items:center}footer a{color:#FFB09B}footer .c{margin-left:0;flex-basis:100%}
/* alt sayfalar */
main.doc{max-width:760px;margin:0 auto;padding:32px 16px 72px}main.doc h1{font-size:30px;margin-top:0}main.doc h2{margin-top:32px;font-size:21px}
table{border-collapse:collapse;width:100%;display:block;overflow-x:auto}td,th{border:1px solid var(--line);padding:8px 10px;text-align:left;font-size:15px;vertical-align:top;min-width:140px}
code{background:#f1e2da;padding:1px 5px;border-radius:5px;font-size:.9em}
@media(min-width:760px){nav.main{display:flex}.hero .wrap{grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);align-items:center}.steps,.devs,.pvs{grid-template-columns:repeat(3,minmax(0,1fr))}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}footer .c{margin-left:auto;flex-basis:auto}.phones .phone{width:170px}.phones .phone:nth-child(2){width:200px}header.top .wrap{flex-wrap:nowrap}}
@media(min-width:1000px){.rail{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));overflow:visible}.rail figure{flex:none}.rail .phone{width:100%}.phones .phone{width:200px}.phones .phone:nth-child(2){width:235px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media(max-width:759px){header.top .wrap{padding-top:8px;padding-bottom:8px}}
"""

def pic(name, alt, w, h, cls="", lazy=True):
    return (f'<picture><source srcset="/img/{name}.webp" type="image/webp">'
            f'<img src="/img/{name}.png" alt="{alt}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}{" class=\""+cls+"\"" if cls else ""}></picture>')

def head(t, path, title, desc, alt_path, canonical=True, og_img=True):
    lang = t["lang"]
    other_lang = "en" if lang == "tr" else "tr"
    hl = ""
    if alt_path:
        trp, enp = (path, alt_path) if lang == "tr" else (alt_path, path)
        hl = (f'<link rel="alternate" hreflang="tr" href="{SITE}{trp}"><link rel="alternate" hreflang="en" href="{SITE}{enp}">'
              f'<link rel="alternate" hreflang="x-default" href="{SITE}{trp}">')
    can = f'<link rel="canonical" href="{SITE}{path}">' if canonical else '<meta name="robots" content="noindex">'
    og = (f'<meta property="og:type" content="website"><meta property="og:site_name" content="Hop"><meta property="og:title" content="{title}">'
          f'<meta property="og:description" content="{desc}"><meta property="og:url" content="{SITE}{path}"><meta property="og:locale" content="{t["loc"]}">'
          f'<meta property="og:image" content="{SITE}/img/og-{lang}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="675">'
          f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}">'
          f'<meta name="twitter:image" content="{SITE}/img/og-{lang}.jpg">') if canonical else ""
    return (f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#3A261E">{can}{hl}{og}'
            f'<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">'
            f'<link rel="apple-touch-icon" href="/apple-touch-icon.png">{FONTS}<link rel="stylesheet" href="/style.css"></head><body>')

def topbar(t, alt_path, home=False):
    p = t["p"]
    base = f"{p}/" if p else "/"
    nav = "".join(f'<a href="{base}{h}">{l}</a>' for h, l in t["nav"])
    return (f'<a class="skip" href="#main">{t["skip"]}</a><header class="top"><div class="wrap"><a class="brand" href="{base}">'
            f'<img src="/img/logo-parent.png" alt="" width="36" height="36">Hop</a><nav class="main" aria-label="{t["menu"]}">{nav}</nav>'
            f'<a class="lang" href="{alt_path}" hreflang="{"en" if t["lang"]=="tr" else "tr"}" lang="{"en" if t["lang"]=="tr" else "tr"}" title="{t["altname"]}">{t["altlabel"]}</a></div></header>')

def footer(t):
    p = t["p"]
    return (f'<footer><div class="wrap"><a href="{p}/privacy">{t["foot_privacy"]}</a><a href="{p}/support">{t["foot_support"]}</a>'
            f'<a href="mailto:{EMAIL}">{t["foot_contact"]}: {EMAIL}</a><span class="c">© 2026 Murat Bağsız</span></div></footer>')

SCRIPT = """<script>
// App Store linkleri TEK YERDE: yayına çıkınca "#" yerine gerçek URL'yi yaz (rozet otomatik kalkar).
const STORE_LINKS = { parent: "#", child: "#" };
document.querySelectorAll("[data-store]").forEach(function (a) {
  var u = STORE_LINKS[a.dataset.store];
  if (u && u !== "#") { a.href = u; a.removeAttribute("aria-disabled"); var b = a.querySelector(".badge"); if (b) b.remove(); }
});
document.querySelectorAll('a[href="#"]').forEach(function (a) { a.addEventListener("click", function (e) { e.preventDefault(); }); });
</script>"""

def home(t, path):
    L = t; ph = lambda n, a: f'<div class="phone">{pic(n, a, 420, 912, lazy=False)}</div>'
    l = "tr" if t["lang"] == "tr" else "en"
    HA = {"tr": ["Hop Ebeveyn: tüm cihazlar tek ekranda", "Hop Ebeveyn: uygulama grupları", "Hop Ebeveyn: çocuğun konumu haritada"],
          "en": ["Hop Parent: all devices on one screen", "Hop Parent: app groups", "Hop Parent: your child's location on a map"]}[l]
    store = lambda key, name, sub: (f'<a class="store" href="#" data-store="{key}" aria-disabled="true"><span class="badge">{L["soon"]}</span>'
                                    f'<small>{L["dl_on"]}</small><b>{name}</b><small>{sub}</small></a>')
    ids = ("nasil", "ozellikler", "ekranlar", "sss") if l == "tr" else ("how", "features", "screens", "faq")
    h = head(t, path, L["title"], L["desc"], t["alt"])
    h += topbar(t, t["alt"], True)
    h += f'<main id="main"><section class="hero"><div class="wrap"><div><div class="appicons">{pic("logo-parent", L["alt_logo"], 64, 64, lazy=False)}</div>'
    h += f'<h1>{L["tag"]}</h1><p class="lead">{L["lead"]}</p><div class="stores">{store("parent", L["dl_parent"], L["dl_for_parent"])}{store("child", L["dl_child"], L["dl_for_child"])}</div></div>'
    h += f'<div class="phones">{ph(f"p-devices-{l}", HA[0])}{ph(f"p-groups-{l}", HA[1])}{ph(f"p-location-{l}", HA[2])}</div></div></section>'
    # how
    h += f'<section class="s" id="{ids[0]}"><div class="wrap"><h2>{L["how_h"]}</h2><p class="sub">{L["how_p"]}</p><ol class="steps">'
    h += "".join(f'<li class="step"><div class="n" aria-hidden="true">{n}</div><h3>{a}</h3><p>{b}</p></li>' for n, a, b in L["steps"]) + '</ol>'
    h += f'<h3 class="dev-h">{L["dev_h"]}</h3><div class="devs">' + "".join(f'<div class="dev"><h3>{a}</h3><p>{b}</p></div>' for a, b in L["devs"]) + '</div></div></section>'
    # features
    h += f'<section class="s alt" id="{ids[1]}"><div class="wrap"><h2>{L["feat_h"]}</h2><p class="sub">{L["feat_p"]}</p><div class="grid">'
    h += "".join(f'<div class="feat"><div class="ic" aria-hidden="true">{i}</div><h3>{a}</h3><p>{b}</p></div>' for i, a, b in L["feats"]) + '</div></div></section>'
    # gallery
    def rail(app, files, prefix, alt_prefix):
        out = '<div class="rail" tabindex="0" role="group" aria-label="%s">' % alt_prefix
        for f in files:
            cap = CAP[app][f][L["cap"]]
            out += f'<figure><div class="phone">{pic(prefix + f[3:] + "-" + l, alt_prefix + ": " + cap, 420, 912)}</div><figcaption>{cap}</figcaption></figure>'
        return out + '</div>'
    pf = ["01_devices", "03_groups", "04_rules", "05_location", "06_zones", "07_chores"]
    cf = ["01_home", "02_chores", "03_sos"]
    h += f'<section class="s" id="{ids[2]}"><div class="wrap"><h2>{L["shots_h"]}</h2><p class="sub">{L["shots_p"]}</p>'
    h += f'<h3 class="shots-h">{L["shots_parent"]}</h3>{rail("parent", pf, "p-", L["shots_parent"])}<h3 class="shots-h">{L["shots_child"]}</h3>{rail("child", cf, "c-", L["shots_child"])}</div></section>'
    # privacy
    h += f'<section class="s dark" id="privacy-i"><div class="wrap"><h2>{L["priv_h"]}</h2><p class="sub">{L["priv_p"]}</p><div class="pvs">'
    h += "".join(f'<div class="pv"><h3>{a}</h3><p>{b}</p></div>' for a, b in L["privs"]) + f'</div><a href="{t["p"]}/privacy">{L["priv_more"]}</a></div></section>'
    # faq
    h += f'<section class="s" id="{ids[3]}"><div class="wrap"><h2>{L["faq_h"]}</h2><div style="margin-top:24px">'
    h += "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in L["faqs"]) + '</div></div></section></main>'
    h += footer(t) + SCRIPT + '</body></html>\n'
    return h

def doc(t, path, alt_path, key, title):
    body = (R / f"tools/content/{key}.{t['lang']}.html").read_text()
    h = head(t, path, f"{title} – Hop", f"{title} – Hop", alt_path) + topbar(t, alt_path) + f'<main id="main" class="doc">{body}</main>' + footer(t) + '</body></html>\n'
    return h

def w(rel, s):
    p = R / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s)

tr, en = T["tr"], T["en"]
w("index.html", home(tr, "/")); w("en/index.html", home(en, "/en/"))
w("privacy/index.html", doc(tr, "/privacy", "/en/privacy", "privacy", "Gizlilik Politikası"))
w("en/privacy/index.html", doc(en, "/en/privacy", "/privacy", "privacy", "Privacy Policy"))
w("support/index.html", doc(tr, "/support", "/en/support", "support", "Destek"))
w("en/support/index.html", doc(en, "/en/support", "/support", "support", "Support"))
nf = head(tr, "/404", "Sayfa bulunamadı – Hop", "Sayfa bulunamadı", None, canonical=False) + topbar(tr, "/en/") + \
     '<main id="main" class="doc"><h1>404</h1><p>Sayfa bulunamadı / Page not found.</p><p><a href="/">Hop (TR)</a> · <a href="/en/">Hop (EN)</a></p></main>' + footer(tr) + '</body></html>\n'
w("404.html", nf)
w("style.css", CSS.strip() + "\n")
urls = "".join(f'  <url><loc>{SITE}{a}</loc><xhtml:link rel="alternate" hreflang="tr" href="{SITE}{a}"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}{b}"/></url>\n  <url><loc>{SITE}{b}</loc><xhtml:link rel="alternate" hreflang="tr" href="{SITE}{a}"/><xhtml:link rel="alternate" hreflang="en" href="{SITE}{b}"/></url>\n'
               for a, b in [("/", "/en/"), ("/privacy", "/en/privacy"), ("/support", "/en/support")])
w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
w("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
w("CNAME", "hopaile.com\n"); w(".nojekyll", "")
print("ok")
