# -*- coding: utf-8 -*-
"""生成 /markets/ 下的区域市场页。共用外壳 + 每页独立正文。"""
import io, os, re

ROOT = r"D:\zw"
BASE = "https://zhengweireactor.com"
ORG = "WEIHAI ZHENGWEI MACHINERY CO.,LTD"

HEAD_SCRIPTS = """<!-- Google Tag Manager -->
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
  gtag('config', 'G-J3QZHZ6D67', {
    'send_page_view': true,
    'linker': { 'domains': ['zhengweireactor.com'] }
  });
</script>
<!-- End Google Analytics 4 -->
<!-- Microsoft Clarity -->
<script type="text/javascript">
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "zp4pd57n2j");
</script>
<!-- End Microsoft Clarity -->"""

NAV = """<header class="header" id="header">
  <div class="container header-inner">
    <a href="{p}index.html" class="logo"><img class="logo-img" src="{p}images/zhengwei-logo.jpg" alt="WEIHAI ZHENGWEI MACHINERY CO.,LTD"></a>
    <button class="menu-toggle" aria-label="Toggle navigation" aria-expanded="false"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav">
      <a href="{p}index.html" class="nav-link">Home</a>
      <div class="nav-dropdown"><a href="{p}about.html" class="nav-link">About</a><a href="{p}certificates.html" class="nav-link">Certificates</a>
        </div>
      <div class="nav-dropdown">
        <a href="{p}index.html#products" class="nav-link">Products</a>
        <ul class="dropdown-menu">
          <li><a href="{p}products/industrial-reactor.html">Industrial Reactor</a></li>
          <li><a href="{p}products/hydrogenation-reactor.html">Hydrogenation Reactor</a></li>
          <li><a href="{p}products/non-ferrous-reactor.html">Non-Ferrous Metal Reactor</a></li>
          <li><a href="{p}products/pilot-reactor.html">Pilot Scale Reactor</a></li>
          <li><a href="{p}products/lab-reactor.html">Laboratory Reactor</a></li>
          <li><a href="{p}products/lift-flip-reactor.html">Lift &amp; Flip Reactor</a></li>
          <li><a href="{p}products/reactor-system.html">Complete Reactor System</a></li>
          <li><a href="{p}products/heat-exchanger.html">Heat Exchanger</a></li>
          <li><a href="{p}products/storage-tank.html">Storage Tank</a></li>
          <li><a href="{p}products/pressure-vessel.html">Pressure Vessel</a></li>
          <li><a href="{p}products/nylon66-resin-reactor.html">Nylon 66 Resin Reactor</a></li>
        </ul>
      </div>
      <a href="{p}industries.html" class="nav-link">Industries</a>
      <a href="{p}markets.html" class="nav-link active">Markets</a>
      <a href="{p}sustainability.html" class="nav-link">Sustainability</a>
      <a href="{p}services.html" class="nav-link">Services</a>
      <a href="{p}cases.html" class="nav-link">Cases</a>
      <a href="{p}contact.html" class="nav-link">Contact</a>
      <a href="{p}inquiry.html" class="nav-link nav-cta">Get a Quote</a>
    </nav>
<div class="nav-backdrop"></div>
  </div>
</header>"""

FOOTER = """<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-col">
        <a href="{p}index.html" class="footer-logo">
          <img src="{p}images/zhengwei-logo.jpg" alt="WEIHAI ZHENGWEI MACHINERY CO.,LTD" style="height:40px;">
        </a>
        <p>Weihai Zhengwei Machinery Co., Ltd. was founded in 2004. For over 20 years, we have designed and manufactured magnetic coupling reactors and complete chemical process equipment for customers in 60+ countries. Every reactor is calculated for your specific medium, temperature, and pressure &mdash; not a commodity.</p>
      </div>
      <div class="footer-col">
        <h4>Products</h4>
        <ul>
          <li><a href="{p}products/industrial-reactor.html">Industrial Reactor</a></li>
          <li><a href="{p}products/hydrogenation-reactor.html">Hydrogenation Reactor</a></li>
          <li><a href="{p}products/non-ferrous-reactor.html">Non-Ferrous Metal Reactor</a></li>
          <li><a href="{p}products/pilot-reactor.html">Pilot Scale Reactor</a></li>
          <li><a href="{p}products/lab-reactor.html">Laboratory Reactor</a></li>
          <li><a href="{p}products/lift-flip-reactor.html">Lift &amp; Flip Reactor</a></li>
          <li><a href="{p}products/reactor-system.html">Complete Reactor System</a></li>
          <li><a href="{p}products/heat-exchanger.html">Heat Exchanger</a></li>
          <li><a href="{p}products/storage-tank.html">Storage Tank</a></li>
          <li><a href="{p}products/nylon66-resin-reactor.html">Nylon 66 Resin Reactor</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Company</h4>
        <ul>
          <li><a href="{p}about.html">About Us</a></li>
          <li><a href="{p}certificates.html">Certifications</a></li>
          <li><a href="{p}cases.html">Project Cases</a></li>
          <li><a href="{p}industries.html">Industries</a></li>
          <li><a href="{p}markets.html">Markets</a></li>
          <li><a href="{p}services.html">Services</a></li>
          <li><a href="{p}sustainability.html">Sustainability</a></li>
          <li><a href="{p}articles.html">Knowledge Base</a></li>
          <li><a href="{p}contact.html">Contact</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Contact</h4>
        <address>
          <p>Zaobu Industrial Park, Gushan Town,<br>Weihai Economic &amp; Technological Development Zone,<br>Shandong Province, China 264207</p>
          <p>&#128222; +86 135 6213 9566<br>&#128201; Fax: +86-631-5385819</p>
          <p>zwxsb-1@whzhengweihj.com<br>zwfw@whzhengweihj.com (after-sales)</p>
        </address>
      </div>
    </div>
    <div class="footer-bottom">
      <p>&copy; 2004&ndash;2026 WEIHAI ZHENGWEI MACHINERY CO.,LTD All rights reserved. | <a href="{p}privacy-policy.html" style="color:var(--copper-light);text-decoration:none;">Privacy Policy</a> | <a href="{p}terms.html" style="color:var(--copper-light);text-decoration:none;">Terms &amp; Conditions</a></p>
    </div>
  </div>
</footer>

<script src="{p}js/main.js"></script>"""


def page(slug, meta, crumbs, body, cta, prefix="../"):
    """slug: markets 下的文件名（不含 .html）。
    crumbs: [{"name":..,"abs":绝对URL 或 None,"rel":相对路径 或 None}, ...]（不含 Home）"""
    url = f"{BASE}/markets/{slug}"
    import json
    bc = [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"}]
    for c in crumbs:
        item = {"@type": "ListItem", "position": len(bc) + 1, "name": c["name"]}
        if c.get("abs"):
            item["item"] = c["abs"]
        bc.append(item)
    schema_bc = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList",
                            "itemListElement": bc}, ensure_ascii=False, indent=1)
    schema_faq = json.dumps(meta["faq_schema"], ensure_ascii=False, indent=1)
    parts = [f'<a href="{prefix}index.html">Home</a>']
    for c in crumbs:
        if c.get("rel"):
            parts.append(f'<a href="{c["rel"]}">{c["name"]}</a>')
        else:
            parts.append(c["name"])
    crumb_html = " &gt; ".join(parts)
    faq_html = "\n".join(
        f'    <div class="faq-item">\n      <h3>{q}</h3>\n      <p>{a}</p>\n    </div>'
        for q, a in meta["faq"]
    )
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
{HEAD_SCRIPTS}

<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{meta['title']}</title>
<meta name="description" content="{meta['desc']}">
<meta name="keywords" content="{meta['kw']}">
<meta name="author" content="{ORG}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{meta['og_title']}">
<meta property="og:description" content="{meta['og_desc']}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/images/{meta['og_img']}">
<link rel="stylesheet" href="{prefix}css/style.css">
<link rel="stylesheet" href="{prefix}css/pages.css">
<script type="application/ld+json">
{schema_bc}
</script>
<script type="application/ld+json">
{schema_faq}
</script>
</head>
<body>

{NAV.format(p=prefix)}

<div class="page-header">
  <div class="container">
    <h1>{meta['h1']}</h1>
    <p>{meta['lede']}</p>
    <div class="breadcrumb">{crumb_html}</div>
  </div>
</div>

{body}

{cta}

{FOOTER.format(p=prefix)}
</body>
</html>
"""
    out = os.path.join(ROOT, "markets", slug + ".html")
    with io.open(out, "w", encoding="utf-8", newline="\r\n") as f:
        f.write(html)
    words = len(re.sub(r"<[^>]+>", " ", html.split("<body>")[1]).split())
    print(f"  -> {out}  ({len(html)} bytes, ~{words} words)")
    return out


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
                           for q, a in items]}


def cta_block(h2, p):
    return f"""<section class="section cta">
  <div class="container">
    <div class="cta-box">
      <h2>{h2}</h2>
      <p>{p}</p>
      <div class="cta-actions">
        <a href="../inquiry.html" class="btn btn-primary btn-lg">Request a Quote</a>
        <a href="../contact.html" class="btn btn-outline btn-lg">Talk to an Engineer</a>
      </div>
    </div>
  </div>
</section>"""


def record_box(region_line):
    """统一的'可核验记录'区块——诚实口径"""
    return f"""<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Verifiable Record</p>
      <h2 class="section-title">What We Can Actually Document</h2>
      <p class="section-desc">{region_line}</p>
    </div>
    <div class="specs-table-wrapper">
      <table class="specs-table">
        <thead><tr><th>Record</th><th>Date</th><th>Unit</th><th>Destination</th></tr></thead>
        <tbody>
          <tr><td>#220</td><td>Nov 2020</td><td>2 L S30408 laboratory reactor, 12 MPa</td><td>Singapore</td></tr>
          <tr><td>#229</td><td>May 2021</td><td>2 L S31603, 1.2 MPa / 200 &deg;C</td><td>Singapore</td></tr>
          <tr><td>#203</td><td>Sep 2020</td><td>2,000 L S31603 food-grade anchor-agitated reactor, 1 MPa / 150 &deg;C</td><td>Czech Republic</td></tr>
        </tbody>
      </table>
    </div>
    <p style="margin-top:24px;">That is the entire export record we can point to with dates and specifications. It is small. What we put in its place on a first order is the paper and the witness: EN 10204 3.1 material certificates for plate, forging and welding consumables, RT/UT reports on main seams, a 1.5&times; design pressure hydrostatic test report, and a FAT you or your engineer can attend in Weihai or watch on video before the container is sealed.</p>
  </div>
</section>"""


def related(cards):
    items = "\n".join(
        f'      <a href="{u}" style="display:block;padding:1rem;border:1px solid var(--copper-light);border-radius:8px;text-decoration:none;color:inherit;"><strong>{t}</strong><span style="display:block;margin-top:.4rem;font-size:.9rem;color:var(--steel);">{d}</span></a>'
        for t, d, u in cards)
    return f"""<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <h2 class="section-title">Related Content</h2>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1rem;margin-top:1rem;">
{items}
    </div>
  </div>
</section>"""


def envelope_table(rows):
    """能力边界表"""
    body = "\n".join(f"          <tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return f"""    <div class="specs-table-wrapper">
      <table class="specs-table">
        <thead>
          <tr><th>Parameter</th><th>What we build</th><th>Boundary / note</th></tr>
        </thead>
        <tbody>
{body}
        </tbody>
      </table>
    </div>"""


def spec_grid(items):
    body = "\n".join(f'      <div class="spec-item"><strong>{a}</strong><span>{b}</span></div>' for a, b in items)
    return f"""    <div class="product-specs">
{body}
    </div>"""


def bullet_list(items):
    return "\n".join(f'      <li><span class="check">&#10003;</span> {x}</li>' for x in items)
