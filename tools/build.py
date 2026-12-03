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
  dev_h="Çocuğun cihazı", devs=[("iPhone / iPad","Hop Çocuk uygulaması; Apple'ın Ekran Süresi altyapısı ve Aile Paylaşımı ile çalışır."),("Android telefon","Hop Android uygulaması; uygulama limitleri, web filtresi, yeni uygulama onayı."),("Android TV / Google TV","Hop TV uygulaması; televizyonda da aynı kurallar ve ekran süresi.")],
  feat_h="Özellikler", feat_p="Hop'ta gerçekten olan her şey, tek uygulamada.",
  feats=[("clock","Günlük limit ve zaman planı","Günlük toplam süre koy; okul saatinde, ders çalışırken ya da gece cihazı otomatik kısıtla."),
         ("grid","Uygulama grupları","Uygulama, kategori ve web sitelerinden grup yap; her birini izinli, engelli ya da süre limitli ayarla (iPhone)."),
         ("lock","Uzaktan kilit ve ek süre","Tek dokunuşla kilitle veya aç, ek süre ver, kaybolan telefonu çaldır, internetsiz offline kod al."),
         ("bell","Süre ve yükleme istekleri","Çocuk ek süre isterse bildirim al, süreyi seçip onayla. Android'de yeni uygulamalar onayına sunulur."),
         ("pin","Konum ve güvenli bölgeler","İstersen son konumu ve geçmişi gör; okuldan ya da evden çıkış/varış için alarm al."),
         ("sos","SOS","Çocuk acil düğmesine basınca konumuyla birlikte anında acil bildirim gelir."),
         ("checks","Görev ve ödül","Görev tanımla; çocuk “yaptım” der, sen onaylayınca ödül süresi otomatik eklenir."),
         ("screen","Ekran Süresi ekranı","Ailenin bugünkü toplamı ve her cihaz için bugün ile son 7 günün kullanımı, tek bakışta."),
         ("chart","Haftalık özet","Her çocuk için toplam kullanım, önceki haftayla karşılaştırma ve en çok kullanılan uygulamalar."),
         ("check","Süre isteklerini anında onayla","Çocuk süre isteyince özet ekranından +15, +30 ya da +60 dk ile hemen onayla ya da reddet."),
         ("palette","Her çocuğa kendi rengi","Her çocuğa bir kimlik rengi seç; cihazlar ve raporlar uygulamada o renkle tanınır."),
         ("users","Çoklu ebeveyn","Birden fazla ebeveyn aynı aileyi davet koduyla yönetir; birden fazla çocuk cihazı eklenir."),
         ("tv","Android TV / Google TV desteği","Televizyonda da aynı kurallar: ekran süresi, kilit ve ekran görüntüsü görme."),
         ("split","iPad desteği","Ebeveyn uygulaması iPad'de iki panelli düzenle çalışır: liste solda, ayrıntı sağda."),
         ("globe","Tam İngilizce arayüz","Hop Ebeveyn ve Hop Çocuk hem Türkçe hem İngilizce kullanılabilir."),
         ("access","Erişilebilirlik","VoiceOver, büyük yazı boyutu (Dynamic Type) ve daha büyük dokunma alanları desteklenir.")],
  shots_h="Ekranlardan bir bakış", shots_p="Ebeveyn ve çocuk uygulamalarından.", shots_parent="Hop Ebeveyn", shots_child="Hop Çocuk", shots_ipad="iPad", ipad_alt="Hop Ebeveyn iPad",
  priv_h="Gizlilik önce gelir", priv_p="Hop bir ebeveyn kontrol aracıdır; çocuğunun verisi ailenin kendisine aittir.",
  privs=[("Reklam yok","Reklam ve reklam amaçlı izleme yok, üçüncü taraf analiz SDK'sı yok."),("Veri satılmaz","Çocuğa ait veriler satılmaz, kiralanmaz, pazarlama için paylaşılmaz."),("Apple Ekran Süresi","iPhone'da Apple'ın Family Controls altyapısı kullanılır; seçim jetonları yalnızca çocuğun cihazında kalır.")],
  priv_more="Gizlilik politikasının tamamı →",
  faq_h="Sık sorulan sorular",
  faqs=[("Hop ücretsiz mi?","Evet, Hop Ebeveyn ve Hop Çocuk şu an ücretsiz. Hop'ta reklam yoktur."),
        ("Hangi cihazlar destekleniyor?","Çocuğun cihazı olarak iPhone/iPad, Android telefon ve Android TV. Ebeveyn uygulaması iPhone ve iPad için App Store'da. Android sürümü yakında."),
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
  dev_h="Your child's device", devs=[("iPhone / iPad","Hop Child app; works with Apple's Screen Time framework and Family Sharing."),("Android phone","Hop Android app; per-app limits, web filter, new-app approval."),("Android TV / Google TV","Hop TV app; the same rules and screen time on the television.")],
  feat_h="Features", feat_p="Everything Hop really does, in one app.",
  feats=[("clock","Daily limit and schedules","Set a daily total; automatically restrict the device during school hours, homework or at night."),
         ("grid","App groups","Group apps, categories and websites; set each to allowed, blocked or time limited (iPhone)."),
         ("lock","Remote lock and extra time","Lock or unlock with one tap, add time, make a lost phone ring, get offline unlock codes."),
         ("bell","Time and install requests","Get notified when your child asks for time and approve with the amount you choose. On Android, new apps are sent for approval."),
         ("pin","Location and safe zones","See the latest location and history if you wish; get alerts when they leave or reach school or home."),
         ("sos","SOS","When your child presses the emergency button you get an urgent alert with their location."),
         ("checks","Chores and rewards","Define chores; your child taps “done” and reward time is added when you approve."),
         ("screen","Screen Time screen","The family's total for today plus each device's usage for today and the last 7 days, at a glance."),
         ("chart","Weekly summary","Per child: total usage, comparison with the previous week and the most-used apps."),
         ("check","Approve time requests instantly","When your child asks for time, approve with +15, +30 or +60 min straight from the summary, or deny."),
         ("palette","A colour for each child","Pick a signature colour for every child; devices and reports are recognisable by it in the app."),
         ("users","Multiple parents","Several parents manage one family with an invite code; add multiple child devices."),
         ("tv","Android TV / Google TV support","The same rules on the television: screen time, lock and seeing screenshots."),
         ("split","iPad support","The parent app uses a two-pane layout on iPad: list on the left, details on the right."),
         ("globe","Full English interface","Hop Parent and Hop Child are available in both Turkish and English."),
         ("access","Accessibility","VoiceOver, large text (Dynamic Type) and larger tap targets are supported.")],
  shots_h="A look at the screens", shots_p="From the parent and child apps.", shots_parent="Hop Parent", shots_child="Hop Child", shots_ipad="iPad", ipad_alt="Hop Parent iPad",
  priv_h="Privacy comes first", priv_p="Hop is a parental control tool; your child's data belongs to your family.",
  privs=[("No ads","No advertising or ad tracking, no third-party analytics SDKs."),("Data is never sold","Children's data is never sold, rented or shared for marketing."),("Apple Screen Time","On iPhone, Apple's Family Controls framework is used; selection tokens stay on the child's device.")],
  priv_more="Read the full privacy policy →",
  faq_h="Frequently asked questions",
  faqs=[("Is Hop free?","Yes, Hop Parent and Hop Child are currently free. Hop has no ads."),
        ("Which devices are supported?","For the child's device: iPhone/iPad, Android phone and Android TV. The parent app is available on the App Store for iPhone and iPad. The Android version is coming soon."),
        ("Why does iPhone need Family Sharing?","Hop Child uses Apple's Screen Time (Family Controls) framework, which requires the child's Apple ID to be in Family Sharing."),
        ("Can I always see the location?","No. Location is collected only if you turn it on and permission is granted on the child's device. With SOS the current location is sent."),
        ("Can my child ask for more time?","Yes. When time is up they tap “Ask parent for time”; you choose an amount and approve or deny from the notification."),
        ("How do I delete my data?","Removing a device from the family deletes all of its data and lifts restrictions. You can permanently delete your account and all family data in Hop Parent › Family screen › Account section with “Delete account”. You can also request it by email."),
        ("Can several parents use it?","Yes. Several parents manage one family via an invite code, and you can add as many child devices as you need.")],
  foot_privacy="Privacy", foot_support="Support", foot_contact="Contact", skip="Skip to content", menu="Menu",
  alt_logo="Hop app icon",
 ),
}

GTM = ('<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-PLGPBLS3"></script>'
       '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());</script>')
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600..800&family=Plus+Jakarta+Sans:wght@400..800&display=swap" rel="stylesheet">'

# Çizgi ikonlar (Lucide, ISC lisansı) — inline, harici script yok.
ICONS = {
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "grid": '<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>',
 "lock": '<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
 "sos": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10"/><path d="M12 8v4"/><path d="M12 16h.01"/>',
 "checks": '<path d="m3 17 2 2 4-4"/><path d="m3 7 2 2 4-4"/><path d="M13 6h8"/><path d="M13 12h8"/><path d="M13 18h8"/>',
 "chart": '<path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 "tv": '<rect width="20" height="15" x="2" y="7" rx="2"/><path d="m17 2-5 5-5-5"/>',
 "phone": '<rect width="14" height="20" x="5" y="2" rx="2"/><path d="M12 18h.01"/>',
 "tablet": '<rect width="10" height="14" x="3" y="8" rx="2"/><path d="M5 4a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2h-2.4"/><path d="M8 18h.01"/>',
 "ban": '<circle cx="12" cy="12" r="10"/><path d="m4.9 4.9 14.2 14.2"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10"/><path d="m9 12 2 2 4-4"/>',
 "hourglass": '<path d="M5 22h14"/><path d="M5 2h14"/><path d="M17 22v-4.172a2 2 0 0 0-.586-1.414L12 12l-4.414 4.414A2 2 0 0 0 7 17.828V22"/><path d="M7 2v4.172a2 2 0 0 0 .586 1.414L12 12l4.414-4.414A2 2 0 0 0 17 6.172V2"/>',
 "screen": '<rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/><path d="M6 12l3-3 3 2 5-5"/>',
 "palette": '<circle cx="13.5" cy="6.5" r=".5"/><circle cx="17.5" cy="10.5" r=".5"/><circle cx="8.5" cy="7.5" r=".5"/><circle cx="6.5" cy="12.5" r=".5"/><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.926 0 1.648-.746 1.648-1.688 0-.437-.18-.835-.437-1.125-.29-.289-.438-.652-.438-1.125a1.64 1.64 0 0 1 1.668-1.668h1.996c3.051 0 5.555-2.503 5.555-5.554C21.965 6.012 17.461 2 12 2z"/>',
 "check": '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
 "split": '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M10 3v18"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 "access": '<circle cx="16" cy="4" r="1"/><path d="m18 19 1-7-6 1"/><path d="m5 8 3-3 5.5 3-2.36 3.5"/><path d="M4.24 14.5a5 5 0 0 0 6.88 6"/><path d="M13.76 17.5a5 5 0 0 0-6.88-6"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
}
def icon(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.75" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>')
APPLE = ('<svg class="apple" viewBox="0 0 24 24" width="24" height="24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>')
DEV_IC = ["tablet", "phone", "tv"]
PRIV_IC = ["ban", "shield", "hourglass"]

CSS = r"""
:root{--accent:#FF6B4A;--accent-ink:#D2432A;--ink:#2A1A14;--ink2:#4A423C;--mut:#6E655E;--line:#EFE4DA;--bg:#FBF6F0;--card:#fff;--soft:#F5EDE5;--panel:#F3ECE5;--dark:#2A1A14;--head:"Baloo 2","Plus Jakarta Sans",-apple-system,system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%;scroll-padding-top:72px}
body{margin:0;font:16px/1.6 "Plus Jakarta Sans",-apple-system,system-ui,"Segoe UI",sans-serif;color:var(--ink);background:var(--bg);overflow-x:hidden;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}a{color:var(--accent-ink);text-underline-offset:3px}
h1,h2,h3{color:var(--ink);text-wrap:balance}h1,h2{font-family:var(--head)}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:#000;padding:8px 12px;border-radius:8px;z-index:100}.skip:focus{left:8px}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:6px}
/* üst bar */
header.top{background:rgba(251,246,240,.9);-webkit-backdrop-filter:saturate(180%) blur(12px);backdrop-filter:saturate(180%) blur(12px);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:50}
header.top .wrap{display:flex;align-items:center;gap:28px;height:60px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-family:var(--head);font-weight:700;font-size:24px;letter-spacing:-.01em;margin-right:auto}
.brand img{width:28px;height:28px;border-radius:7px}
nav.main{display:none;gap:28px}nav.main a{color:var(--ink2);text-decoration:none;font-weight:500;font-size:14.5px}
nav.main a:hover{color:var(--ink)}
.lang{color:var(--ink2);text-decoration:none;font-weight:500;font-size:13.5px;border:1px solid var(--line);border-radius:8px;padding:5px 10px;line-height:1.2}
.lang:hover{border-color:#E5DACF;color:var(--ink)}
/* hero */
.hero{padding:48px 0 64px}
.hero .wrap{display:grid;gap:40px;grid-template-columns:minmax(0,1fr)}.hero .wrap>*{min-width:0}
.appicon img{width:56px;height:56px;border-radius:13px;box-shadow:0 0 0 1px rgba(0,0,0,.06)}
.appicon{margin-bottom:24px}
.hero h1{font-size:clamp(38px,9vw,64px);line-height:1.04;margin:0 0 20px;font-weight:800;letter-spacing:-.02em}
.hero p.lead{font-size:clamp(17px,2.2vw,19px);line-height:1.55;color:var(--mut);margin:0 0 32px;max-width:520px}
.stores{display:flex;gap:16px 20px;flex-wrap:wrap}
.store-i{display:flex;flex-direction:column;gap:8px}
.store{display:inline-flex;align-items:center;gap:10px;background:var(--ink);color:#fff;text-decoration:none;border-radius:10px;padding:9px 18px 9px 14px;min-width:176px;transition:background .15s}
.store:hover{background:#4A2F24}
.store .apple{width:24px;height:24px;flex:none}
.store span{display:flex;flex-direction:column;line-height:1.15}
.store small{font-size:11px;font-weight:500;letter-spacing:.01em;opacity:.85}.store b{font-size:18px;font-weight:600;letter-spacing:-.01em}
.store-c{font-size:13px;color:var(--mut);padding-left:2px}
.store-c{line-height:1.45}.store-c .badge{display:block;color:var(--ink2)}.store-c .badge::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--accent);margin:0 7px 1px 0;vertical-align:middle}
.stage{background:linear-gradient(160deg,#FFE9DF,#FBF6F0 70%);border-radius:28px;height:min(108vw,440px);overflow:hidden;display:flex;justify-content:center;align-items:center;position:relative}
.stage .phone{flex:none;width:44%}
.stage .phone.s{width:35%}
.stage .phone.l{margin-right:-8%}.stage .phone.r{margin-left:-8%}.stage .phone.m{position:relative;z-index:2}
.phone{border:6px solid #0F0F10;border-radius:32px;overflow:hidden;background:#0F0F10;box-shadow:0 1px 2px rgba(0,0,0,.08),0 16px 32px -16px rgba(0,0,0,.22)}
.phone img{width:100%;border-radius:26px}
.tablet{border:8px solid #0F0F10;border-radius:22px;overflow:hidden;background:#0F0F10;box-shadow:0 1px 2px rgba(0,0,0,.08),0 16px 32px -16px rgba(0,0,0,.22)}
.tablet img{width:100%;height:auto;border-radius:14px;display:block}
.rail.ipad figure{flex:0 0 300px}.rail.ipad .shot .tablet{width:228px;flex:none;height:max-content}
/* bölümler */
section.s{padding:72px 0;border-top:1px solid var(--line)}
section.s.soft{background:var(--soft)}
section.s h2{font-size:clamp(32px,5.5vw,46px);line-height:1.1;margin:0 0 12px;letter-spacing:-.01em;font-weight:700}
.sub{color:var(--mut);font-size:17px;margin:0 0 40px;max-width:600px}
h3{font-weight:700;letter-spacing:-.005em}
.steps{display:grid;grid-template-columns:minmax(0,1fr);gap:0 32px;list-style:none;padding:0;margin:0 0 56px}
.step{border-top:1px solid var(--line);padding:20px 0 24px}
.step .n{font-family:var(--head);font-size:18px;font-weight:700;color:var(--accent-ink);font-variant-numeric:tabular-nums;letter-spacing:.02em;margin-bottom:12px}
.step h3,.dev h3,.feat h3,.pv h3{margin:0 0 6px;font-size:17px;line-height:1.35}.step p,.dev p,.feat p,.pv p{margin:0;color:var(--mut);font-size:15.5px}
.dev-h{font-size:13px;font-weight:600;color:var(--mut);text-transform:uppercase;letter-spacing:.08em;margin:0 0 16px}
.devs{display:grid;grid-template-columns:minmax(0,1fr);border:1px solid var(--line);border-radius:20px;background:var(--card)}
.dev{padding:24px;display:flex;gap:16px;align-items:flex-start}.dev+.dev{border-top:1px solid var(--line)}
.ic{width:22px;height:22px;flex:none;color:var(--accent-ink)}
.dev .ic{margin-top:2px}
.grid{display:grid;grid-template-columns:minmax(0,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:20px;overflow:hidden}
.feat{background:var(--card);padding:20px;display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:16px;align-items:start}
.feat .ib{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:#FFEDE6;grid-row:1/3}
.feat .ic{width:20px;height:20px}
.shots-h{font-size:13px;font-weight:600;color:var(--mut);text-transform:uppercase;letter-spacing:.08em;margin:0 0 16px}
.shots-h+.rail{margin-bottom:48px}.shots-h+.rail:last-child{margin-bottom:0}
.rail{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 0 12px;-webkit-overflow-scrolling:touch}
.rail figure{margin:0;flex:0 0 248px;scroll-snap-align:start}
.shot{background:#FFEDE6;border-radius:24px;height:380px;overflow:hidden;display:flex;justify-content:center;padding-top:32px}
.shot .phone{width:196px;flex:none;height:max-content}
.rail figcaption{font-size:14.5px;font-weight:500;margin-top:12px;color:var(--ink2)}
.dark{background:var(--dark);color:#FBF6F0;border-top:0!important}
.dark h2,.dark h3{color:#fff}.dark .sub,.dark .pv p{color:#CDBFB5}.dark a{color:#fff}
.pvs{display:grid;grid-template-columns:minmax(0,1fr);gap:32px;margin-bottom:40px}
.pv{border-top:1px solid #4A3329;padding-top:24px}.pv .ic{color:var(--accent);margin-bottom:16px}
.more{font-weight:500;text-decoration:underline;text-decoration-color:rgba(255,255,255,.35)}.more:hover{text-decoration-color:#fff}
.faq{border-top:1px solid var(--line);max-width:800px}
details{border-bottom:1px solid var(--line)}
summary{cursor:pointer;font-weight:500;font-size:17px;padding:20px 0;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px}
summary::-webkit-details-marker{display:none}summary .ic{width:20px;height:20px;color:var(--mut);transition:transform .2s}
details[open] summary .ic{transform:rotate(180deg)}details p{margin:-6px 0 0;padding:0 36px 22px 0;color:var(--mut)}
footer{border-top:1px solid var(--line);background:var(--soft);color:var(--mut);padding:32px 0;font-size:14px}
footer .wrap{display:flex;gap:12px 28px;flex-wrap:wrap;align-items:center}footer a{color:var(--ink2);text-decoration:none}footer a:hover{color:var(--ink);text-decoration:underline}footer .c{margin-left:0;flex-basis:100%}
/* alt sayfalar */
main.doc{max-width:720px;margin:0 auto;padding:48px 16px 96px;color:var(--ink2)}
main.doc h1{font-size:clamp(32px,6vw,44px);line-height:1.1;letter-spacing:-.01em;font-weight:700;margin:0 0 12px}
main.doc h1+p{color:var(--mut);margin-top:0}
main.doc h2{margin:40px 0 12px;font-size:21px;font-weight:600;letter-spacing:-.015em;padding-top:24px;border-top:1px solid var(--line)}
main.doc h3{margin:28px 0 6px;font-size:17px}main.doc h3+p{margin-top:0}
main.doc li{margin-bottom:6px}
table{border-collapse:collapse;width:100%;display:block;overflow-x:auto;margin:16px 0}td,th{border-bottom:1px solid var(--line);padding:12px 16px 12px 0;text-align:left;font-size:14.5px;vertical-align:top;min-width:140px}
th{font-size:12.5px;font-weight:600;color:var(--mut);text-transform:uppercase;letter-spacing:.06em;border-bottom-color:#E5DACF}
code{background:var(--soft);border:1px solid var(--line);padding:1px 5px;border-radius:5px;font-size:.88em}
@media(min-width:760px){
nav.main{display:flex}.wrap{padding:0 32px}main.doc{padding:72px 32px 112px}
.hero{padding:80px 0 96px}.hero .wrap{grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr);align-items:center;gap:56px}
.stage{height:580px;border-radius:32px}
section.s{padding:104px 0}
.steps{grid-template-columns:repeat(3,minmax(0,1fr))}
.devs{grid-template-columns:repeat(3,minmax(0,1fr))}.dev+.dev{border-top:0;border-left:1px solid var(--line)}.dev{flex-direction:column}
.pvs{grid-template-columns:repeat(3,minmax(0,1fr))}
.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.feat{display:block;padding:28px 24px}.feat .ib{margin-bottom:18px}
footer .c{margin-left:auto;flex-basis:auto}}
@media(min-width:1000px){.rail{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;overflow:visible}.shots-h+.rail{row-gap:32px}.rail figure{flex:none}.shot{height:460px;padding-top:44px}.shot .phone{width:236px}.rail.ipad{grid-template-columns:repeat(2,minmax(0,1fr))}.rail.ipad .shot{height:540px}.rail.ipad .shot .tablet{width:340px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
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
            f'<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#FBF6F0">{can}{hl}{og}'
            f'<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">'
            f'<link rel="apple-touch-icon" href="/apple-touch-icon.png">{GTM}{FONTS}<link rel="stylesheet" href="/style.css"></head><body>')

def topbar(t, alt_path, home=False):
    p = t["p"]
    base = f"{p}/" if p else "/"
    nav = "".join(f'<a href="{base}{h}">{l}</a>' for h, l in t["nav"])
    return (f'<a class="skip" href="#main">{t["skip"]}</a><header class="top"><div class="wrap"><a class="brand" href="{base}">'
            f'<img src="/img/logo-parent.png" alt="" width="28" height="28">Hop</a><nav class="main" aria-label="{t["menu"]}">{nav}</nav>'
            f'<a class="lang" href="{alt_path}" hreflang="{"en" if t["lang"]=="tr" else "tr"}" lang="{"en" if t["lang"]=="tr" else "tr"}" title="{t["altname"]}">{t["altlabel"]}</a></div></header>')

def footer(t):
    p = t["p"]
    return (f'<footer><div class="wrap"><a href="{p}/privacy">{t["foot_privacy"]}</a><a href="{p}/support">{t["foot_support"]}</a>'
            f'<a href="mailto:{EMAIL}">{t["foot_contact"]}: {EMAIL}</a><span class="c">© 2026 Murat Bağsız</span></div></footer>')

SCRIPT = """<script>
// App Store linkleri TEK YERDE: yayına çıkınca "#" yerine gerçek URL'yi yaz ("Yakında" notu otomatik kalkar).
const STORE_LINKS = { parent: "https://apps.apple.com/app/id6835566334", child: "https://apps.apple.com/app/id6835560383" };
document.querySelectorAll("[data-store]").forEach(function (a) {
  var u = STORE_LINKS[a.dataset.store];
  if (u && u !== "#") { a.href = u; a.removeAttribute("aria-disabled"); var b = a.parentNode.querySelector(".badge"); if (b) b.remove(); }
});
document.querySelectorAll('a[href="#"]').forEach(function (a) { a.addEventListener("click", function (e) { e.preventDefault(); }); });
</script>"""

def home(t, path):
    L = t; ph = lambda n, a, c: f'<div class="phone {c}">{pic(n, a, 420, 912, lazy=False)}</div>'
    l = "tr" if t["lang"] == "tr" else "en"
    HA = {"tr": ["Hop Ebeveyn: tüm cihazlar tek ekranda", "Hop Ebeveyn: uygulama grupları", "Hop Ebeveyn: çocuğun konumu haritada"],
          "en": ["Hop Parent: all devices on one screen", "Hop Parent: app groups", "Hop Parent: your child's location on a map"]}[l]
    store = lambda key, name, sub: (f'<div class="store-i"><a class="store" href="#" data-store="{key}" aria-disabled="true">{APPLE}'
                                    f'<span><small>{L["dl_on"]}</small><b>{name}</b></span></a>'
                                    f'<div class="store-c">{sub}<span class="badge">{L["soon"]}</span></div></div>')
    ids = ("nasil", "ozellikler", "ekranlar", "sss") if l == "tr" else ("how", "features", "screens", "faq")
    h = head(t, path, L["title"], L["desc"], t["alt"])
    h += topbar(t, t["alt"], True)
    h += f'<main id="main"><section class="hero"><div class="wrap"><div><div class="appicon">{pic("logo-parent", L["alt_logo"], 56, 56, lazy=False)}</div>'
    h += f'<h1>{L["tag"]}</h1><p class="lead">{L["lead"]}</p><div class="stores">{store("parent", L["dl_parent"], L["dl_for_parent"])}{store("child", L["dl_child"], L["dl_for_child"])}</div></div>'
    h += f'<div class="stage">{ph(f"p-groups-{l}", HA[1], "s l")}{ph(f"p-devices-{l}", HA[0], "m")}{ph(f"p-location-{l}", HA[2], "s r")}</div></div></section>'
    # how
    h += f'<section class="s" id="{ids[0]}"><div class="wrap"><h2>{L["how_h"]}</h2><p class="sub">{L["how_p"]}</p><ol class="steps">'
    h += "".join(f'<li class="step"><div class="n" aria-hidden="true">0{n}</div><h3>{a}</h3><p>{b}</p></li>' for n, a, b in L["steps"]) + '</ol>'
    h += f'<h3 class="dev-h">{L["dev_h"]}</h3><div class="devs">' + "".join(f'<div class="dev">{icon(DEV_IC[i])}<div><h3>{a}</h3><p>{b}</p></div></div>' for i, (a, b) in enumerate(L["devs"])) + '</div></div></section>'
    # features
    h += f'<section class="s soft" id="{ids[1]}"><div class="wrap"><h2>{L["feat_h"]}</h2><p class="sub">{L["feat_p"]}</p><div class="grid">'
    h += "".join(f'<div class="feat"><div class="ib">{icon(i)}</div><h3>{a}</h3><p>{b}</p></div>' for i, a, b in L["feats"]) + '</div></div></section>'
    # gallery
    def rail(app, files, prefix, alt_prefix):
        out = '<div class="rail" tabindex="0" role="group" aria-label="%s">' % alt_prefix
        for f in files:
            cap = CAP[app][f][L["cap"]]
            out += f'<figure><div class="shot"><div class="phone">{pic(prefix + f[3:] + "-" + l, alt_prefix + ": " + cap, 420, 912)}</div></div><figcaption>{cap}</figcaption></figure>'
        return out + '</div>'
    def ipad_rail():
        out = '<div class="rail ipad" tabindex="0" role="group" aria-label="%s">' % L["ipad_alt"]
        for f in IPAD:
            cap = CAP["ipad"][f][L["cap"]]
            out += f'<figure><div class="shot"><div class="tablet">{pic("ip-" + f + "-" + l, L["ipad_alt"] + ": " + cap, 900, 1200)}</div></div><figcaption>{cap}</figcaption></figure>'
        return out + '</div>'
    IPAD = ["devices", "rules", "location", "weekly"]
    pf = ["01_devices", "02_summary", "03_groups", "04_rules", "05_location", "06_zones", "07_chores", "08_weekly"]
    cf = ["01_home", "02_chores", "03_sos", "04_time", "05_locked", "06_pairing"]
    h += f'<section class="s" id="{ids[2]}"><div class="wrap"><h2>{L["shots_h"]}</h2><p class="sub">{L["shots_p"]}</p>'
    h += f'<h3 class="shots-h">{L["shots_parent"]}</h3>{rail("parent", pf, "p-", L["shots_parent"])}<h3 class="shots-h">{L["shots_child"]}</h3>{rail("child", cf, "c-", L["shots_child"])}<h3 class="shots-h">{L["shots_ipad"]}</h3>{ipad_rail()}</div></section>'
    # privacy
    h += f'<section class="s dark" id="privacy-i"><div class="wrap"><h2>{L["priv_h"]}</h2><p class="sub">{L["priv_p"]}</p><div class="pvs">'
    h += "".join(f'<div class="pv">{icon(PRIV_IC[i])}<h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(L["privs"])) + f'</div><a class="more" href="{t["p"]}/privacy">{L["priv_more"]}</a></div></section>'
    # faq
    h += f'<section class="s" id="{ids[3]}"><div class="wrap"><h2>{L["faq_h"]}</h2><div class="faq" style="margin-top:32px">'
    h += "".join(f'<details><summary>{q}{icon("chev")}</summary><p>{a}</p></details>' for q, a in L["faqs"]) + '</div></div></section></main>'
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
