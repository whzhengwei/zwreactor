#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds the /es/ and /ru/ Google-Ads landing pages (single page per locale) plus
localized thank-you pages, and wires the hreflang triad with the English homepage.

Directory i18n rules enforced here:
  * <html lang="es|ru">, self-canonical (/es/products/... never points to EN)
  * 4-way hreflang: en / es / ru / x-default  (same set on all three pages)
  * every asset path absolute (/css/, /images/) so nested URLs never break
  * nav language switcher, EN/ES/RU, aria-current on the active one
  * form redirect -> /es/thanks, /ru/thanks + GTM dataLayer carries lead_locale
Run:  python scripts/build_lp.py
"""
import os, sys, json, hashlib, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n_build as B

ROOT = B.ROOT
BASE = B.BASE
CACHE = os.path.join(ROOT, 'scripts', 'i18n_cache', 'lp.json')
WEB3FORMS_KEY = 'd7322e16-8a80-4989-a825-d3255552a57a'   # same key as /inquiry
TODAY = datetime.date.today().isoformat()

EN = {
 # header
 'nav_products': 'Products', 'nav_about': 'About', 'nav_cases': 'Cases', 'nav_contact': 'Contact',
 'whatsapp': 'WhatsApp',
 # hero
 'eyebrow': 'Reactor manufacturer · Weihai, China · since 2004',
 'h1': 'Chemical reactors and pressure vessels built around your process',
 'sub': 'Stainless steel and special-alloy reactors, magnetic-coupling hydrogenation systems, heat exchangers and storage tanks. Designed to ASME VIII Div.1, documented with EN 10204 3.1 certificates, 100% hydrostatic tested and witnessed at FAT.',
 'cta1': 'Request a technical quote',
 'cta2': 'Talk to an engineer',
 'trust1v': '20+', 'trust1l': 'Years manufacturing',
 'trust2v': '500+', 'trust2l': 'Units delivered',
 'trust3v': '60+', 'trust3l': 'Export countries',
 'trust4v': '100%', 'trust4l': 'Hydrostatic tested',
 # products
 'p_eyebrow': 'What we build',
 'p_title': 'Six equipment families, one engineering process',
 'p_desc': 'Every unit is calculated from your medium, your temperature and your pressure — not picked from a catalogue.',
 'c1t': 'Hydrogenation reactor',
 'c1d': 'Magnetic-coupling drive, no shaft penetration, multi-layer cooling coils and explosion-proof motor. Production vessels up to 10 MPa.',
 'c2t': 'Industrial process reactor',
 'c2d': 'Jacket or internal coil, 50–20,000 L, agitator selected for your viscosity and mass-transfer requirement.',
 'c3t': 'Pilot and laboratory reactor',
 'c3d': '5–500 L skid-mounted units for scale-up, with temperature control, dosing and data logging.',
 'c4t': 'Heat exchanger',
 'c4d': 'Shell-and-tube and plate units sized on your duty, LMTD and fouling allowance.',
 'c5t': 'Storage and buffer tank',
 'c5d': 'Atmospheric and low-pressure tanks, mixing nozzles, level instrumentation and insulation.',
 'c6t': 'Complete reactor system',
 'c6d': 'Reactor, condenser, receiver, vacuum and control panel delivered as one tested package.',
 # why
 'w_eyebrow': 'Why buyers work with us',
 'w_title': 'The part that decides whether the reactor runs',
 'w1t': 'Design starts from the medium',
 'w1d': 'Chlorides, pH, temperature range and impurities decide the steel. If 304 will crack under stress corrosion in your service, we say so before you order.',
 'w2t': 'Materials you can trace',
 'w2d': 'EN 10204 3.1 mill certificates for plate, forging and flanges, with heat numbers matched to the vessel.',
 'w3t': 'Inspection you can attend',
 'w3d': 'RT/UT/PT reports, dimensional record, 1.5× design-pressure hydrostatic test and FAT you are invited to witness.',
 'w4t': 'Export packing that survives',
 'w4d': 'Seaworthy cradles, VCI protection, nozzle caps, and shipping documents that clear customs the first time.',
 # specs
 's_eyebrow': 'Capability, stated precisely',
 's_title': 'What we can and cannot do',
 's_desc': 'Numbers below are the limits we hold to in production. We would rather decline an order than ship outside them.',
 's1': 'Volume', 's1v': '5 L – 20,000 L',
 's2': 'Design pressure (production vessels)', 's2v': 'up to 10 MPa',
 's3': 'Higher pressure', 's3v': 'small-volume autoclaves, quoted case by case',
 's4': 'Temperature', 's4v': '-20 °C to 470 °C depending on design',
 's5': 'Materials', 's5v': 'S30408/316L, duplex 2205, 904L, Hastelloy C-276, Monel, titanium, zirconium',
 's6': 'Design code', 's6v': 'ASME VIII Div.1 / GB/T 150, Chinese Class III pressure-vessel licence',
 's7': 'Documentation', 's7v': 'EN 10204 3.1, RT/UT/PT, hydrostatic report, packing list, certificate of conformity',
 # form
 'f_eyebrow': 'Technical quote',
 'f_title': 'Tell us the process — we will size the vessel',
 'f_desc': 'Send medium, volume, pressure and temperature. You get a specification review and a price, usually within two working days. No obligation.',
 'f_name': 'Name', 'f_company': 'Company', 'f_email': 'Business email', 'f_country': 'Country',
 'f_medium': 'Medium / process', 'f_volume': 'Volume (L)', 'f_pressure': 'Pressure / temperature',
 'f_msg': 'What do you need to achieve?',
 'f_submit': 'Send request',
 'f_note': 'Your data is used only to answer this enquiry.',
 'f_b1': '20+ years of reactor manufacturing, founded 2004',
 'f_b2': 'EN 10204 3.1 certificates, RT/UT/PT reports, hydrostatic test record',
 'f_b3': '100% hydrostatic tested at 1.5× design pressure before shipment',
 'f_ph_name': 'Your name', 'f_ph_company': 'Company name', 'f_ph_email': 'you@company.com',
 'f_ph_country': 'Country', 'f_ph_medium': 'e.g. solvent recovery, catalytic hydrogenation',
 'f_ph_volume': 'e.g. 2000', 'f_ph_pressure': 'e.g. 5 MPa / 250 °C',
 'f_ph_msg': 'Batch time, materials required, certifications, delivery port…',
 # footer
 'foot_note': 'Weihai Zhengwei Machinery Co., Ltd. — reactor and pressure-vessel manufacturer, Weihai, Shandong, China.',
 'foot_privacy': 'Privacy policy', 'foot_terms': 'Terms',
 'foot_rights': 'All rights reserved.',
 # thanks
 't_title': 'Request received',
 't_h1': 'Thank you — your request is with our engineering team',
 't_p': 'We reply to technical enquiries within two working days. If it is urgent, message us on WhatsApp and quote your company name.',
 't_back': 'Back to the site',
 't_wa': 'Message us on WhatsApp',
 'lang_aria': 'Language selector',
}

LANGS = {
 'es': {'lang': 'es', 'og': 'es_ES', 'thanks_src': 'lp-es',
        'title': 'Reactores químicos y recipientes a presión a medida | WEIHAI ZHENGWEI MACHINERY CO.,LTD',
        'desc': 'Fabricante chino de reactores químicos y recipientes a presión: acero inoxidable y aleaciones especiales, diseño ASME VIII Div.1, certificados EN 10204 3.1 y prueba hidrostática al 100%. Cotización técnica en 2 días hábiles.',
        't_title_tag': 'Solicitud recibida | WEIHAI ZHENGWEI MACHINERY CO.,LTD'},
 'ru': {'lang': 'ru', 'og': 'ru_RU', 'thanks_src': 'lp-ru',
        'title': 'Химические реакторы и сосуды под давлением на заказ | WEIHAI ZHENGWEI MACHINERY CO.,LTD',
        'desc': 'Китайский производитель химических реакторов и сосудов под давлением: нержавеющая сталь и специальные сплавы, расчёт по ASME VIII Div.1, сертификаты EN 10204 3.1, 100% гидроиспытание. Техническое предложение за 2 рабочих дня.',
        't_title_tag': 'Запрос получен | WEIHAI ZHENGWEI MACHINERY CO.,LTD'},
}

def load_cache():
    if os.path.exists(CACHE):
        return json.load(open(CACHE, encoding='utf-8'))
    return {}

def ensure_translations():
    cache = load_cache()
    for lang in LANGS:
        miss = [(k, v) for k, v in EN.items() if (lang + '|' + k) not in cache]
        if not miss:
            continue
        print('[%s] translating %d strings' % (lang, len(miss)))
        pairs = [('%s|%s' % (lang, k), v) for k, v in miss]
        for i in range(0, len(pairs), 25):
            cache.update(B.call_ds(pairs[i:i + 25], lang))
        json.dump(cache, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    missing = [k for lang in LANGS for k in EN if (lang + '|' + k) not in cache]
    if missing:
        print('!! untranslated:', missing)
    return cache

def T(cache, lang, key):
    return cache.get(lang + '|' + key, EN[key])

# ------------------------------------------------------------------ templates
GTM = """<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-KPMX873K');</script>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-KPMX873K" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager -->
<!-- Google Analytics 4 -->
<script async src='https://www.googletagmanager.com/gtag/js?id=G-J3QZHZ6D67'></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-J3QZHZ6D67', {'send_page_view': true, 'linker': {'domains': ['zhengweireactor.com']}});
</script>
<!-- End Google Analytics 4 -->"""

def hreflang():
    return """<link rel="canonical" href="%s">
<link rel="alternate" hreflang="en" href="%s/">
<link rel="alternate" hreflang="es" href="%s/es/">
<link rel="alternate" hreflang="ru" href="%s/ru/">
<link rel="alternate" hreflang="x-default" href="%s/">""" % (BASE, BASE, BASE, BASE, BASE)

def switcher(lang):
    aria = 'Selector de idioma' if lang == 'es' else 'Выбор языка'
    items = []
    for code, href in (('en', '/'), ('es', '/es/'), ('ru', '/ru/')):
        cur = ' aria-current="true"' if code == lang else ''
        items.append('<a href="%s" hreflang="%s" lang="%s" class="lang-link"%s>%s</a>'
                     % (href, code, code, cur, code.upper()))
    return '<div class="lang-switch" role="group" aria-label="%s">%s</div>' % (aria, ''.join(items))

def card(t, d):
    return """      <div class="app-card">
        <h3 style="font-size:1.05rem;margin-bottom:.5rem;">%s</h3>
        <p style="color:var(--steel);font-size:.93rem;line-height:1.65;margin:0;">%s</p>
      </div>""" % (t, d)

def why(t, d):
    return """      <div class="highlight-item">
        <div><strong style="display:block;margin-bottom:.35rem;">%s</strong>
        <span style="color:var(--steel);font-size:.92rem;line-height:1.6;">%s</span></div>
      </div>""" % (t, d)

def page(lang, c):
    L = LANGS[lang]
    g = lambda k: T(c, lang, k)
    specs = [(g('s1'), g('s1v')), (g('s2'), g('s2v')), (g('s3'), g('s3v')), (g('s4'), g('s4v')),
             (g('s5'), g('s5v')), (g('s6'), g('s6v')), (g('s7'), g('s7v'))]
    spec_rows = '\n'.join('        <tr><th scope="row">%s</th><td>%s</td></tr>' % (a, b) for a, b in specs)
    cards = '\n'.join(card(g('c%dt' % i), g('c%dd' % i)) for i in range(1, 7))
    whys = '\n'.join(why(g('w%dt' % i), g('w%dd' % i)) for i in range(1, 5))
    return """<!DOCTYPE html>
<html lang="{lang}">
<head>
{gtm}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{base}/{lang}/">
<link rel="alternate" hreflang="en" href="{base}/">
<link rel="alternate" hreflang="es" href="{base}/es/">
<link rel="alternate" hreflang="ru" href="{base}/ru/">
<link rel="alternate" hreflang="x-default" href="{base}/">
<meta property="og:title" content="{h1}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{base}/{lang}/">
<meta property="og:locale" content="{og}">
<meta property="og:image" content="{base}/images/hero.jpg">
<meta property="og:site_name" content="WEIHAI ZHENGWEI MACHINERY CO.,LTD">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/css/style.css">
<link rel="stylesheet" href="/css/pages.css">
<link rel="icon" type="image/jpeg" href="/images/zhengwei-logo.jpg">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "WEIHAI ZHENGWEI MACHINERY CO.,LTD",
  "url": "{base}/",
  "logo": "{base}/images/zhengwei-logo.jpg",
  "foundingDate": "2004",
  "description": "{h1}",
  "address": {{
    "@type": "PostalAddress",
    "streetAddress": "Zaobu Industrial Park, Gushan Town",
    "addressLocality": "Weihai",
    "addressRegion": "Shandong",
    "postalCode": "264207",
    "addressCountry": "CN"
  }},
  "contactPoint": {{
    "@type": "ContactPoint",
    "telephone": "+86 135 6213 9566",
    "contactType": "sales",
    "availableLanguage": ["English", "Spanish", "Russian"]
  }}
}}
</script>
<style>
  .lp-hero {{ background: linear-gradient(180deg, rgba(10,22,40,.92), rgba(10,22,40,.78)), url('/images/hero.jpg') center/cover no-repeat; color: #fff; padding: 84px 0 64px; }}
  .lp-hero h1 {{ color: #fff; font-size: clamp(1.9rem, 4vw, 3rem); line-height: 1.12; max-width: 20em; margin: 0 0 1rem; }}
  .lp-hero p.lead {{ color: rgba(255,255,255,.86); font-size: 1.05rem; max-width: 46em; line-height: 1.7; }}
  .lp-hero .eyebrow {{ color: var(--copper-light); text-transform: uppercase; letter-spacing: .14em; font-size: .78rem; font-weight: 700; }}
  .lp-trust {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 1px; background: rgba(255,255,255,.14); border-radius: 8px; overflow: hidden; margin-top: 2.2rem; }}
  .lp-trust div {{ background: rgba(10,22,40,.55); padding: 16px 12px; text-align: center; }}
  .lp-trust b {{ display: block; font-size: 1.4rem; color: #fff; }}
  .lp-trust span {{ font-size: .78rem; color: rgba(255,255,255,.7); }}
  .lp-head {{ position: sticky; top: 0; z-index: 900; background: #fff; border-bottom: 1px solid #eef1f4; }}
  .lp-head .inner {{ display: flex; align-items: center; justify-content: space-between; gap: 16px; min-height: 64px; }}
  .lp-head img {{ height: 36px; display: block; }}
  .lp-head nav {{ display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }}
  .lp-head a.txt {{ font-size: .85rem; color: var(--steel); text-decoration: none; padding: 6px 8px; }}
  .lp-specs th {{ text-align: left; padding: 12px 16px; font-size: .88rem; color: var(--hull); width: 42%; background: var(--gray-50); border-bottom: 1px solid #eef1f4; vertical-align: top; }}
  .lp-specs td {{ padding: 12px 16px; font-size: .88rem; color: var(--steel); border-bottom: 1px solid #eef1f4; }}
  .lp-cta-row {{ display: flex; gap: 12px; flex-wrap: wrap; margin-top: 1.8rem; }}
  .lp-form .form-group input, .lp-form .form-group textarea, .lp-form .form-group select {{ background: #fff; }}
  @media (max-width: 860px) {{
    .lp-trust {{ grid-template-columns: repeat(2, 1fr); }}
    .applications-grid {{ grid-template-columns: 1fr; }}
    .form-row {{ grid-template-columns: 1fr; }}
    #quote .contact-grid {{ grid-template-columns: 1fr !important; gap: 24px !important; }}
    #why .safety-grid {{ grid-template-columns: 1fr !important; }}
    .lp-specs th {{ width: 44%; }}
    .lp-head nav {{ gap: 2px; }}
    .lp-head a.txt {{ padding: 6px 4px; font-size: .8rem; }}
    .lang-switch {{ border-left: 0; padding-left: 0; margin-left: 0; }}
  }}
</style>
</head>
<body>
<a href="#quote" class="skip-link" style="position:absolute;left:-9999px;">{cta1}</a>

<header class="lp-head">
  <div class="container inner">
    <a href="{base}/" aria-label="WEIHAI ZHENGWEI MACHINERY CO.,LTD"><img src="/images/zhengwei-logo.jpg" alt="WEIHAI ZHENGWEI MACHINERY CO.,LTD"></a>
    <nav>
      <a class="txt" href="#products">{nav_products}</a>
      <a class="txt" href="#why">{nav_about}</a>
      <a class="txt" href="#quote">{nav_contact}</a>
      <a class="txt" href="https://wa.me/8613562139566" rel="noopener" target="_blank">{whatsapp}</a>
      {switcher}
    </nav>
  </div>
</header>

<section class="lp-hero">
  <div class="container">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lead">{sub}</p>
    <div class="lp-cta-row">
      <a class="btn btn-primary" href="#quote">{cta1}</a>
      <a class="btn btn-outline" href="https://wa.me/8613562139566" target="_blank" rel="noopener" style="color:#fff;border-color:rgba(255,255,255,.5);">{cta2}</a>
    </div>
    <div class="lp-trust">
      <div><b>{trust1v}</b><span>{trust1l}</span></div>
      <div><b>{trust2v}</b><span>{trust2l}</span></div>
      <div><b>{trust3v}</b><span>{trust3l}</span></div>
      <div><b>{trust4v}</b><span>{trust4l}</span></div>
    </div>
  </div>
</section>

<section class="section" id="products">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{p_eyebrow}</p>
      <h2 class="section-title">{p_title}</h2>
      <p class="section-desc">{p_desc}</p>
    </div>
    <div class="applications-grid">
{cards}
    </div>
  </div>
</section>

<section class="section" id="why" style="background:var(--surface);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{w_eyebrow}</p>
      <h2 class="section-title">{w_title}</h2>
    </div>
    <div class="safety-grid" style="display:grid;gap:16px;grid-template-columns:repeat(2,1fr);">
{whys}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{s_eyebrow}</p>
      <h2 class="section-title">{s_title}</h2>
      <p class="section-desc">{s_desc}</p>
    </div>
    <div class="specs-table-wrapper" style="max-width:900px;">
      <table class="lp-specs" style="width:100%;border-collapse:collapse;background:#fff;">
{spec_rows}
      </table>
    </div>
  </div>
</section>

<section class="section" id="quote" style="background:var(--surface);">
  <div class="container">
    <div class="contact-grid" style="display:grid;grid-template-columns:1fr 1.1fr;gap:40px;align-items:start;">
      <div>
        <p class="section-eyebrow">{f_eyebrow}</p>
        <h2 class="section-title" style="text-align:left;">{f_title}</h2>
        <p class="section-desc" style="text-align:left;">{f_desc}</p>
        <ul class="feature-list-lg" style="list-style:none;padding:0;margin-top:1.4rem;">
          <li style="display:flex;gap:10px;align-items:flex-start;"><span class="check" style="flex:0 0 auto;">✓</span><span>{f_b1}</span></li>
          <li style="display:flex;gap:10px;align-items:flex-start;"><span class="check" style="flex:0 0 auto;">✓</span><span>{f_b2}</span></li>
          <li style="display:flex;gap:10px;align-items:flex-start;"><span class="check" style="flex:0 0 auto;">✓</span><span>{f_b3}</span></li>
        </ul>
        <p style="margin-top:1.6rem;font-size:.92rem;color:var(--steel);">WhatsApp / WeChat: <a href="https://wa.me/8613562139566" style="color:var(--copper-dark);">+86 135 6213 9566</a></p>
      </div>
      <form class="contact-form lp-form" action="https://api.web3forms.com/submit" method="POST">
        <input type="hidden" name="access_key" value="{w3f}">
        <input type="hidden" name="subject" value="[{lang}] Landing page enquiry">
        <input type="hidden" name="from_name" value="zhengweireactor.com /{lang}/">
        <input type="hidden" name="redirect" value="{base}/{lang}/thanks?src={src}">
        <input type="hidden" name="form_locale" value="{lang}">
        <input type="hidden" name="form_page" value="{base}/{lang}/">
        <input type="checkbox" name="botcheck" class="hidden" style="display:none" tabindex="-1" autocomplete="off">
        <div class="form-row">
          <div class="form-group"><label for="name">{f_name}</label><input id="name" name="name" type="text" required placeholder="{f_ph_name}"></div>
          <div class="form-group"><label for="company">{f_company}</label><input id="company" name="company" type="text" required placeholder="{f_ph_company}"></div>
        </div>
        <div class="form-row">
          <div class="form-group"><label for="email">{f_email}</label><input id="email" name="email" type="email" required placeholder="{f_ph_email}"></div>
          <div class="form-group"><label for="country">{f_country}</label><input id="country" name="country" type="text" placeholder="{f_ph_country}"></div>
        </div>
        <div class="form-group"><label for="medium">{f_medium}</label><input id="medium" name="medium" type="text" placeholder="{f_ph_medium}"></div>
        <div class="form-row">
          <div class="form-group"><label for="volume">{f_volume}</label><input id="volume" name="volume" type="text" placeholder="{f_ph_volume}"></div>
          <div class="form-group"><label for="pt">{f_pressure}</label><input id="pt" name="pressure_temperature" type="text" placeholder="{f_ph_pressure}"></div>
        </div>
        <div class="form-group"><label for="message">{f_msg}</label><textarea id="message" name="message" rows="4" placeholder="{f_ph_msg}"></textarea></div>
        <button type="submit" class="btn btn-primary" style="width:100%;">{f_submit}</button>
        <p style="font-size:.78rem;color:var(--steel);margin:.9rem 0 0;">{f_note}</p>
      </form>
    </div>
  </div>
</section>

<footer style="background:var(--hull);color:rgba(255,255,255,.72);padding:32px 0;font-size:.85rem;">
  <div class="container" style="display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;align-items:center;">
    <p style="margin:0;">© 2026 WEIHAI ZHENGWEI MACHINERY CO.,LTD. {foot_rights}</p>
    <p style="margin:0;">
      <a href="/privacy-policy" style="color:rgba(255,255,255,.72);">{foot_privacy}</a> ·
      <a href="/terms" style="color:rgba(255,255,255,.72);">{foot_terms}</a> ·
      <a href="/" style="color:rgba(255,255,255,.72);">EN</a>
    </p>
  </div>
</footer>
</body>
</html>
""".format(lang=L['lang'], gtm=GTM, title=L['title'], desc=L['desc'], og=L['og'], base=BASE,
           src=L['thanks_src'], w3f=WEB3FORMS_KEY, switcher=switcher(L['lang']),
           cards=cards, whys=whys, spec_rows=spec_rows,
           **{k: g(k) for k in EN})

def thanks_page(lang, c):
    L = LANGS[lang]
    g = lambda k: T(c, lang, k)
    html = """<!DOCTYPE html>
<html lang="__LANG__">
<head>
__GTM__
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TTITLE__</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="__BASE__/__LANG__/thanks">
<link rel="alternate" hreflang="es" href="__BASE__/es/thanks">
<link rel="alternate" hreflang="ru" href="__BASE__/ru/thanks">
<link rel="alternate" hreflang="x-default" href="__BASE__/">
<link rel="stylesheet" href="/css/style.css">
<style>
  body { background: var(--hull); color: #fff; display: flex; align-items: center; justify-content: center; min-height: 100vh; padding: 24px; }
  .box { max-width: 620px; text-align: center; }
  .box img { height: 42px; margin-bottom: 28px; }
  .box h1 { color: #fff; font-size: clamp(1.5rem, 3.4vw, 2.1rem); line-height: 1.25; margin: 0 0 1rem; }
  .box p { color: rgba(255,255,255,.82); line-height: 1.75; font-size: 1rem; }
  .box a.btn { margin-top: 1.6rem; display: inline-block; }
</style>
</head>
<body>
<script>
  var __p = new URLSearchParams(location.search);
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({
    'event': 'generate_lead',
    'lead_locale': '__LANG__',
    'form_type': __p.get('src') || 'unknown',
    'conversion_page': location.pathname,
    'page_path': location.pathname
  });
  gtag('event', 'generate_lead', {
    'page_location': location.href,
    'page_title': document.title,
    'form_locale': '__LANG__',
    'form_type': __p.get('src') || 'unknown'
  });
</script>
<div class="box">
  <img src="/images/zhengwei-logo.jpg" alt="WEIHAI ZHENGWEI MACHINERY CO.,LTD">
  <h1>__T_H1__</h1>
  <p>__T_P__</p>
  <p><a class="btn btn-primary" href="https://wa.me/8613562139566" target="_blank" rel="noopener">__T_WA__</a></p>
  <p style="margin-top:1.2rem;"><a href="/__LANG__/" style="color:rgba(255,255,255,.6);font-size:.88rem;">__T_BACK__</a></p>
</div>
</body>
</html>
"""
    reps = {
        '__LANG__': L['lang'], '__GTM__': GTM, '__TTITLE__': L['t_title_tag'], '__BASE__': BASE,
        '__T_H1__': g('t_h1'), '__T_P__': g('t_p'), '__T_WA__': g('t_wa'), '__T_BACK__': g('t_back'),
    }
    for k, v in reps.items():
        html = html.replace(k, v)
    return html

def write(path, text):
    full = os.path.join(ROOT, path.replace('/', os.sep))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    return full

def main():
    c = ensure_translations()
    for lang in LANGS:
        p = write('%s/index.html' % lang, page(lang, c))
        write('%s/thanks.html' % lang, thanks_page(lang, c))
        print('wrote', p, os.path.getsize(p), 'bytes')
    # English homepage: register the alternate set + switcher so the triad is reciprocal
    idx = os.path.join(ROOT, 'index.html')
    raw = open(idx, encoding='utf-8', newline='').read()
    crlf = '\r\n' in raw
    raw = raw.replace('\r\n', '\n')
    raw = B.patch_head(raw, 'index.html', '')
    raw = B.patch_nav(raw, 'index.html', '')
    raw = raw.replace('\n', '\r\n') if crlf else raw
    open(idx, 'w', encoding='utf-8', newline='').write(raw)
    print('patched index.html (hreflang triad + switcher)')

if __name__ == '__main__':
    main()
