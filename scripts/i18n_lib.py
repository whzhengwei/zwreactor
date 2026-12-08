# -*- coding: utf-8 -*-
"""按英文站版式重建 /es/ 与 /ru/ 落地页（含 thanks），并修正单位/牌号/口径错误。"""
import io, os, sys, json, re
sys.path.insert(0, r"D:\zw\scripts")
from markets_lib import HEAD_SCRIPTS, BASE, ORG

ZW = r"D:\zw"
P = "../"
_P = P

EN_NAMES = {
    "industrial-reactor": "Industrial Reactor",
    "hydrogenation-reactor": "Hydrogenation Reactor",
    "non-ferrous-reactor": "Non-Ferrous Metal Reactor",
    "pilot-reactor": "Pilot Scale Reactor",
    "lab-reactor": "Laboratory Reactor",
    "lift-flip-reactor": "Lift &amp; Flip Reactor",
    "reactor-system": "Complete Reactor System",
    "heat-exchanger": "Heat Exchanger",
    "storage-tank": "Storage Tank",
    "pressure-vessel": "Pressure Vessel",
}

PRODUCT_NAMES = {
    "es": {
        "industrial-reactor": "Reactor industrial",
        "hydrogenation-reactor": "Reactor de hidrogenación",
        "non-ferrous-reactor": "Reactor de aleaciones especiales",
        "pilot-reactor": "Reactor piloto",
        "lab-reactor": "Reactor de laboratorio",
        "lift-flip-reactor": "Reactor basculante",
        "reactor-system": "Sistema de reactor completo",
        "heat-exchanger": "Intercambiador de calor",
        "storage-tank": "Tanque de almacenamiento",
        "pressure-vessel": "Recipiente a presión",
    },
    "ru": {
        "industrial-reactor": "Промышленный реактор",
        "hydrogenation-reactor": "Реактор гидрирования",
        "non-ferrous-reactor": "Реактор из специальных сплавов",
        "pilot-reactor": "Пилотный реактор",
        "lab-reactor": "Лабораторный реактор",
        "lift-flip-reactor": "Опрокидывающийся реактор",
        "reactor-system": "Комплектная реакторная система",
        "heat-exchanger": "Теплообменник",
        "storage-tank": "Резервуар хранения",
        "pressure-vessel": "Сосуд под давлением",
    },
}

NAV_LABELS = {
    "es": dict(home="Inicio", about="Nosotros", cert="Certificaciones", products="Productos",
               cases="Casos", industries="Sectores", markets="Mercados", services="Servicios",
               contact="Contacto", cta="Solicitar cotización", active="home"),
    "ru": dict(home="Главная", about="О компании", cert="Сертификаты", products="Продукция",
               cases="Проекты", industries="Отрасли", markets="Рынки", services="Услуги",
               contact="Контакты", cta="Запросить предложение", active="home"),
}

FOOTER_LABELS = {
    "es": dict(products="Productos", company="Empresa", contact="Contacto",
               about="Nosotros", cert="Certificaciones", cases="Casos", industries="Sectores",
               markets="Mercados", services="Servicios", kb="Base de conocimiento",
               privacy="Política de privacidad", terms="Términos"),
    "ru": dict(products="Продукция", company="Компания", contact="Контакты",
               about="О компании", cert="Сертификаты", cases="Проекты", industries="Отрасли",
               markets="Рынки", services="Услуги", kb="База знаний",
               privacy="Политика конфиденциальности", terms="Условия"),
}

PRODUCT_SLUGS = [("products/industrial-reactor.html", "industrial"),
                 ("products/hydrogenation-reactor.html", "hydrogenation"),
                 ("products/non-ferrous-reactor.html", "nonferrous"),
                 ("products/pilot-reactor.html", "pilot"),
                 ("products/lab-reactor.html", "lab"),
                 ("products/reactor-system.html", "system"),
                 ("products/heat-exchanger.html", "heatex"),
                 ("products/storage-tank.html", "tank")]


def build_nav(lang, prefix=None, switch=None, local_products=True):
    L = NAV_LABELS[lang]
    N = PRODUCT_NAMES[lang] if local_products else EN_NAMES
    P = prefix if prefix is not None else _P
    dd_items = "\n".join(
        f'          <li><a href="{P}products/{slug}.html">{N[slug]}</a></li>'
        for slug in ["industrial-reactor", "hydrogenation-reactor", "non-ferrous-reactor",
                     "pilot-reactor", "lab-reactor", "lift-flip-reactor",
                     "reactor-system", "heat-exchanger", "storage-tank", "pressure-vessel"])
    cur = 'aria-current="true"'
    SW = switch or {"en": "/", "es": "/es/", "ru": "/ru/"}
    sw_html = "".join(
        f'<a href="{SW[c]}" hreflang="{c}" lang="{c}" class="lang-link"'
        + (' aria-current="true"' if c == lang else '') + f'>{c.upper()}</a>'
        for c in SW)
    return f"""<header class="header" id="header">
  <div class="container header-inner">
    <a href="{P}index.html" class="logo"><img class="logo-img" src="{P}images/zhengwei-logo.jpg" alt="WEIHAI ZHENGWEI MACHINERY CO.,LTD"></a>
    <button class="menu-toggle" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav">
      <a href="{P}index.html" class="nav-link">{L['home']}</a>
      <div class="nav-dropdown">
        <a href="{P}about.html" class="nav-link">{L['about']}</a>
        <a href="{P}certificates.html" class="nav-link">{L['cert']}</a>
      </div>
      <div class="nav-dropdown">
        <a href="#products" class="nav-link">{L['products']}</a>
        <ul class="dropdown-menu">
{dd_items}
        </ul>
      </div>
      <a href="{P}cases.html" class="nav-link">{L['cases']}</a>
      <a href="{P}industries.html" class="nav-link">{L['industries']}</a>
      <a href="{P}markets.html" class="nav-link">{L['markets']}</a>
      <a href="{P}services.html" class="nav-link">{L['services']}</a>
      <a href="{P}contact.html" class="nav-link">{L['contact']}</a>
      <a href="#quote" class="nav-link nav-cta">{L['cta']}</a>
      <div class="lang-switch" role="group" aria-label="Language selector">{sw_html}</div>
    </nav>
<div class="nav-backdrop"></div>
  </div>
</header>"""


def build_footer(lang, prefix=None, local_products=True):
    L = FOOTER_LABELS[lang]
    N = PRODUCT_NAMES[lang] if local_products else EN_NAMES
    P = prefix if prefix is not None else _P
    ft_items = "\n".join(
        f'          <li><a href="{P}products/{slug}.html">{N[slug]}</a></li>'
        for slug in ["industrial-reactor", "hydrogenation-reactor", "non-ferrous-reactor",
                     "pilot-reactor", "lab-reactor", "reactor-system",
                     "heat-exchanger", "storage-tank"])
    return f"""<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-col">
        <a href="{P}index.html" class="footer-logo"><img src="{P}images/zhengwei-logo.jpg" alt="WEIHAI ZHENGWEI MACHINERY CO.,LTD" style="height:40px;"></a>
        <p>{"Weihai Zhengwei Machinery Co., Ltd. se fundó en 2004. Durante más de 20 años hemos diseñado y fabricado reactores con acoplamiento magnético y equipos de proceso completos. Cada equipo se calcula para su medio, temperatura y presión, no es un producto de catálogo." if lang=='es' else "Weihai Zhengwei Machinery Co., Ltd. основана в 2004 году. Более 20 лет мы проектируем и изготавливаем реакторы с магнитной муфтой и комплектное технологическое оборудование. Каждый аппарат рассчитывается под вашу среду, температуру и давление, а не берётся из каталога."}</p>
      </div>
      <div class="footer-col">
        <h4>{L['products']}</h4>
        <ul>
{ft_items}
        </ul>
      </div>
      <div class="footer-col">
        <h4>{L['company']}</h4>
        <ul>
          <li><a href="{P}about.html">{L['about']}</a></li>
          <li><a href="{P}certificates.html">{L['cert']}</a></li>
          <li><a href="{P}cases.html">{L['cases']}</a></li>
          <li><a href="{P}industries.html">{L['industries']}</a></li>
          <li><a href="{P}markets.html">{L['markets']}</a></li>
          <li><a href="{P}services.html">{L['services']}</a></li>
          <li><a href="{P}articles.html">{L['kb']}</a></li>
          <li><a href="{P}contact.html">{L['contact']}</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>{L['contact']}</h4>
        <address>
          <p>Zaobu Industrial Park, Gushan Town,<br>Weihai Economic &amp; Technological Development Zone,<br>Shandong Province, China 264207</p>
          <p>&#128222; +86 135 6213 9566<br>&#128201; Fax: +86-631-5385819</p>
          <p>zwxsb-1@whzhengweihj.com<br>zwfw@whzhengweihj.com</p>
        </address>
      </div>
    </div>
    <div class="footer-bottom">
      <p>&copy; 2004&ndash;2026 WEIHAI ZHENGWEI MACHINERY CO.,LTD. {"Todos los derechos reservados." if lang=='es' else "Все права защищены."} | <a href="{P}privacy-policy.html" style="color:var(--copper-light);text-decoration:none;">{L['privacy']}</a> | <a href="{P}terms.html" style="color:var(--copper-light);text-decoration:none;">{L['terms']}</a></p>
    </div>
  </div>
</footer>

<script src="{P}js/main.js"></script>"""


def wrap(lang, meta, body, schema_extra="", prefix=None, switch=None, local_products=True):
    path = meta.get("path", "")
    sfx = ("/" + path) if path else "/"
    en_url = BASE + sfx
    alt = [("en", en_url), ("es", f"{BASE}/es" + sfx), ("ru", f"{BASE}/ru" + sfx)]
    alt_html = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{u}">' for c, u in alt)
    alt_html += f'\n<link rel="alternate" hreflang="x-default" href="{en_url}">'
    canon = (f"{BASE}/es" + sfx) if lang == "es" else (f"{BASE}/ru" + sfx)
    robots = 'noindex, follow' if meta.get("noindex") else 'index, follow'
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
{HEAD_SCRIPTS}

<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{meta['title']}</title>
<meta name="description" content="{meta['desc']}">
<meta name="author" content="{ORG}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
{alt_html}
<meta property="og:title" content="{meta['title']}">
<meta property="og:description" content="{meta['desc']}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/images/hero.jpg">
<meta property="og:locale" content="{'es_ES' if lang=='es' else 'ru_RU'}">
<link rel="stylesheet" href="{prefix if prefix is not None else _P}css/style.css">
<link rel="stylesheet" href="{prefix if prefix is not None else _P}css/pages.css">
<script type="application/ld+json">
{json.dumps(meta['schema'], ensure_ascii=False, indent=1)}
</script>
{schema_extra}
</head>
<body>

{build_nav(lang, prefix, switch, local_products)}

{body}

{build_footer(lang, prefix, local_products)}
</body>
</html>
"""


def write(rel, html):
    p = os.path.join(ZW, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    io.open(p, "w", encoding="utf-8", newline="\r\n").write(html)
    body = html.split("<body>")[1]
    print(f"  -> {rel}  {len(html)}B  ~{len(re.sub(r'<[^>]+>',' ',body).split())} words")
