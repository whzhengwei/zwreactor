# -*- coding: utf-8 -*-
"""生成根级 /markets.html 索引页。"""
import sys, io, re, json
sys.path.insert(0, r"D:\zw\scripts")
from markets_lib import HEAD_SCRIPTS, NAV, FOOTER, BASE, ORG

url = f"{BASE}/markets"
crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"},
          {"@type": "ListItem", "position": 2, "name": "Markets"}]
schema_bc = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList",
                        "itemListElement": crumbs}, ensure_ascii=False, indent=1)

title = "Markets We Serve &mdash; Reactor Supply by Region and Country | WEIHAI ZHENGWEI"
desc = ("Reactor supply organised by market: Southeast Asia, Middle East, South America, Kazakhstan, Mexico and Russia. "
        "Regional industry structure, certification routes (EAC, SASO, NR-13, NOM-020), logistics and the honest boundary of our capability.")

hubs = [
    ("Southeast Asia",
     "Palm and lauric oleochemicals, nickel hydrometallurgy support vessels, biodiesel, dye and agro intermediates, food and pharma.",
     "markets/southeast-asia.html", "prod-industrial.webp",
     "Indonesia &middot; Malaysia &middot; Thailand &middot; Vietnam &middot; Philippines"),
    ("Middle East",
     "Downstream petrochemical, ammonia and urea support equipment, water treatment and hydrogen studies &mdash; inside a vendor-qualification system.",
     "markets/middle-east.html", "prod-pilot.webp",
     "Saudi Arabia &middot; UAE &middot; Qatar &middot; Oman &middot; Kuwait"),
    ("South America",
     "Sugar-ethanol and oleochemicals in Brazil, agrochemical batch plants in Argentina, chloride-service vessels for Andean mining.",
     "markets/south-america.html", "prod-nonferrous.webp",
     "Brazil &middot; Argentina &middot; Chile &middot; Peru &middot; Colombia"),
]

countries = [
    ("Vietnam &mdash; Hydrogenation Reactor",
     "Edible oil hardening, turpentine and fragrance intermediates, fine chemicals. Product-level page for the Vietnamese market.",
     "markets/vietnam-hydrogenation-reactor.html", "prod-hydrogenation.webp"),
    ("Kazakhstan",
     "Gas processing, refining support equipment and fertiliser vessels. EAC certification and the local-content route through partner-fabrication.",
     "markets/kazakhstan.html", "prod-industrial.webp"),
    ("Mexico",
     "Specialty chemicals, API and mining vessels along the nearshoring corridor &mdash; and where a US fabricator will always win.",
     "markets/mexico.html", "prod-hydrogenation.webp"),
    ("Russia",
     "Refining, petrochemical, fertiliser and metallurgical plant equipment. EAC certification, subzero design and rail logistics.",
     "markets/russia.html", "prod-industrial.webp"),
]

cards = "\n".join(f"""      <a href="{u}" class="product-card">
        <div class="product-img"><img src="images/{img}" alt="{n}" loading="lazy"></div>
        <div class="product-info"><h3>{n}</h3><p>{d}</p><p style="margin-top:.5rem;font-size:.8rem;letter-spacing:.04em;text-transform:uppercase;color:var(--copper);">{c}</p></div>
      </a>""" for n, d, u, img, c in hubs)

ccards = "\n".join(f"""      <a href="{u}" class="product-card">
        <div class="product-img"><img src="images/{img}" alt="{n}" loading="lazy"></div>
        <div class="product-info"><h3>{n}</h3><p>{d}</p></div>
      </a>""" for n, d, u, img in countries)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
{HEAD_SCRIPTS}

<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="reactor supplier by country, chemical reactor Southeast Asia, pressure vessel Middle East, GCC approved vendor, reactor Kazakhstan, reactor Mexico, reactor Russia">
<meta name="author" content="{ORG}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<meta property="og:title" content="Markets We Serve &mdash; Reactor Supply by Region and Country">
<meta property="og:description" content="Regional industry structure, certification routes and logistics for the markets we serve &mdash; with an honest statement of where we have and have not delivered.">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/images/prod-industrial.webp">
<link rel="stylesheet" href="css/style.css">
<link rel="stylesheet" href="css/pages.css">
<script type="application/ld+json">
{schema_bc}
</script>
</head>
<body>

{NAV.format(p="")}

<div class="page-header">
  <div class="container">
    <h1>Markets We Serve</h1>
    <p>Reactors are not a catalogue product &mdash; what a palm-oleochemical plant in Johor needs, a refinery in Atyrau does not. This section is organised by market: the industry structure that drives demand, the certification route that gates supply, and the logistics that decide the schedule.</p>
    <div class="breadcrumb"><a href="index.html">Home</a> &gt; Markets</div>
  </div>
</div>

<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">How This Site Is Organised</p>
      <h2 class="section-title">Four Ways Through the Same Factory</h2>
    </div>
    <div class="product-specs">
      <div class="spec-item"><strong>Products</strong><span>What we build &mdash; 11 vessel types with full technical parameters</span></div>
      <div class="spec-item"><strong>Industries</strong><span>Who uses them &mdash; agrochemical, chemical, food, petrochemical, pharmaceutical</span></div>
      <div class="spec-item"><strong>Markets</strong><span>Where they go &mdash; regional structure, certification and logistics</span></div>
      <div class="spec-item"><strong>Cases</strong><span>The evidence &mdash; delivered vessel specifications with dates and parameters</span></div>
    </div>
  </div>
</section>

<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">By Region</p>
      <h2 class="section-title">Regional Market Pages</h2>
      <p class="section-desc">Start here if you are assessing a region rather than a single country.</p>
    </div>
    <div class="product-grid">
{cards}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">By Country</p>
      <h2 class="section-title">Country and Product Pages</h2>
      <p class="section-desc">Each of these goes deeper on one market: the industry segments that actually buy reactors, the local certification layer, and the delivery route.</p>
    </div>
    <div class="product-grid">
{ccards}
    </div>
  </div>
</section>

<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">What Every Page Here Says the Same Way</p>
      <h2 class="section-title">One Capability Boundary, One Honest Record</h2>
    </div>
    <p>Whichever market page you open, two things do not change.</p>
    <p><strong>The boundary.</strong> 50 L to 20,000 L. Up to 10 MPa at production size, and above that only small laboratory and pilot units up to 30 L. No ASME U-stamp, so we cannot be the code holder on a regulated package &mdash; we can be the fabricator or the OEM behind one. If your process falls outside that range, we say so before quoting rather than after.</p>
    <p><strong>The record.</strong> Our documented export history is three shipments: two laboratory reactors to Singapore (records #220 and #229) and one 2,000 L food-grade vessel to the Czech Republic in September 2020. That is all of it. We do not claim installations in countries where we have never shipped, and if that makes us look smaller than a competitor's website, it is still the number you can verify.</p>
    <div style="margin-top:32px;">
      <a href="cases.html" class="btn btn-outline">See the project cases</a>
      <a href="inquiry.html" class="btn btn-primary" style="margin-left:12px;">Send your process conditions</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Working With Us From Abroad</p>
      <h2 class="section-title">How an International Project Runs</h2>
      <p class="section-desc">The same sequence for a 500 L pilot unit and a 30,000 L production vessel. What changes is the review time, not the steps.</p>
    </div>
    <div class="process-steps">
      <div class="process-step">
        <div class="step-num">1</div>
        <div class="step-content">
          <h3>Enquiry</h3>
          <p>Medium, volume, pressure, temperature, agitation, material and the design code you want &mdash; a data sheet is more useful than an RFQ, and a drawing or P&amp;ID is better still.</p>
        </div>
      </div>
      <div class="process-step">
        <div class="step-num">2</div>
        <div class="step-content">
          <h3>Engineering review before the quotation</h3>
          <p>We check material against your chloride level and temperature, seal against pressure and torque, agitator against gas dispersion or viscosity, and heat-transfer area against your exotherm. If something in the specification will not work, you hear it here &mdash; not after the first batch.</p>
        </div>
      </div>
      <div class="process-step">
        <div class="step-num">3</div>
        <div class="step-content">
          <h3>Quotation with the boundary stated</h3>
          <p>Price, scope, exclusions, design pressure and temperature, hold points. The price quoted is the price after fabrication: no renegotiation once the steel is cut.</p>
        </div>
      </div>
      <div class="process-step">
        <div class="step-num">4</div>
        <div class="step-content">
          <h3>Drawings for approval</h3>
          <p>GA drawing with dimensions, nozzle schedule and nameplate data. Nothing is cut until you approve it.</p>
        </div>
      </div>
      <div class="process-step">
        <div class="step-num">5</div>
        <div class="step-content">
          <h3>Fabrication, inspection and FAT</h3>
          <p>EN 10204 3.1 material certificates, WPS and welder qualification, RT/UT/PT/MT, 1.5&times; hydrostatic test, dimensional check and agitator run-in. You or your engineer can attend in Weihai, or follow the FAT by video.</p>
        </div>
      </div>
      <div class="process-step">
        <div class="step-num">6</div>
        <div class="step-content">
          <h3>Documentation package</h3>
          <p>Material certificates, NDT reports, hydrotest report, nameplate data, packing list and certificate of conformity &mdash; issued before shipment, not after.</p>
        </div>
      </div>
      <div class="process-step">
        <div class="step-num">7</div>
        <div class="step-content">
          <h3>Export packing, shipping and after-sales</h3>
          <p>Seaworthy packing, lashing plan and marking; FOB Qingdao or CIF/CFR to your port; export declaration and certificate of origin handled by us. Then commissioning support, a spare-parts list and one named contact.</p>
        </div>
      </div>
    </div>
    <p style="max-width:820px;color:var(--steel);line-height:1.8;margin-top:1.5rem;">Where a project asks for a certificate we do not hold &mdash; an ASME U Stamp, an EAC/TR CU declaration, a NOM mark &mdash; we say so at quotation and, where it is possible, quote the unit through a certified partner. We will not imply that someone else&rsquo;s certificate is ours.</p>
  </div>
</section>

<section class="section cta">
  <div class="container">
    <div class="cta-box">
      <h2>Not Sure Where Your Project Sits?</h2>
      <p>Send the medium, volume, design pressure, design temperature and destination country. We will tell you whether it is inside our range, and which certification route applies.</p>
      <div class="cta-actions">
        <a href="inquiry.html" class="btn btn-primary btn-lg">Request a Quote</a>
        <a href="contact.html" class="btn btn-outline btn-lg">Talk to an Engineer</a>
      </div>
    </div>
  </div>
</section>

{FOOTER.format(p="")}
</body>
</html>
"""

out = r"D:\zw\markets.html"
with io.open(out, "w", encoding="utf-8", newline="\r\n") as f:
    f.write(html)
words = len(re.sub(r"<[^>]+>", " ", html.split("<body>")[1]).split())
print(f"-> {out}  ({len(html)} bytes, ~{words} words)")
