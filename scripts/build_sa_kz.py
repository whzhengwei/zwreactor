# -*- coding: utf-8 -*-
"""生成 /markets/south-america, kazakhstan, mexico, russia 四页。"""
import sys
sys.path.insert(0, r"D:\zw\scripts")
from markets_lib import (page, faq_schema, cta_block, record_box, related,
                         envelope_table, spec_grid, bullet_list)

MK = {"name": "Markets", "abs": "https://zhengweireactor.com/markets", "rel": "../markets.html"}

CAP = envelope_table([
    ("Volume", "50 L &ndash; 20,000 L", "Below 50 L handled as pilot or laboratory units"),
    ("Design pressure", "to 10 MPa above 30 L; to 20 MPa below 10 L", "Above 10 MPa at production size we decline the order"),
    ("Design temperature", "&minus;20 &deg;C to 350 &deg;C", "Above 350 &deg;C reviewed case by case"),
    ("Wetted material", "S30408, S31603, 2205 duplex, 904L, Hastelloy C-276, Monel, Titanium Gr.2, Zirconium", "Clad S31603 + Q345R where pressure governs"),
    ("Design code", "ASME VIII Div.1 (GB150 or GOST-basis on request)", "Chinese Class III pressure vessel manufacturing licence"),
    ("Sealing", "Packing / single mechanical / double mechanical / magnetic coupling", "Magnetic coupling standard for hydrogen service"),
    ("Heat transfer", "Jacket, internal coil (2&ndash;6 layers), half-pipe limpet coil", "Coil count set by your exotherm, not by a catalogue"),
    ("Documentation", "EN 10204 3.1, RT/UT, 1.5&times; hydro test, dimensional report", "Witnessed or video-recorded FAT"),
])


def faq_block(items):
    return "\n".join(
        f'    <div class="faq-item">\n      <h3>{q}</h3>\n      <p>{a}</p>\n    </div>' for q, a in items)


def faq_section(eyebrow, title, items):
    return f"""<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{eyebrow}</p>
      <h2 class="section-title">{title}</h2>
    </div>
{faq_block(items)}
  </div>
</section>"""


# =====================================================================
# SOUTH AMERICA
# =====================================================================
sa_faq = [
    ("Have you supplied reactors to Brazil or Argentina?",
     "No. Our documented exports are two laboratory reactors to Singapore and one 2,000 L food-grade vessel to the Czech Republic in 2020. We have no delivery record in South America, and we are not going to invent one to look bigger in a tender."),
    ("What does NR-13 mean for a vessel we import into Brazil?",
     "NR-13 is the Brazilian regulatory norm for pressure vessels and boilers. It governs inspection, registration and the requirement for a qualified professional to maintain the equipment file. It does not replace the design code &mdash; it sits on top of it. Practically: the vessel is designed to ASME VIII Div.1, and the importer arranges NR-13 compliance and registration locally. We supply the calculation book, drawings and material certificates that the Brazilian engineer needs to complete that file."),
    ("Chilean and Peruvian mining sites are high and dry &mdash; does that matter?",
     "Yes, for the electrics more than for the vessel. Above roughly 3,500&ndash;4,000 m the air is thin enough that standard motor cooling derates, so the drive has to be specified for altitude rather than ordered from a catalogue. Add a seismic load case for Chilean and Peruvian sites and the nozzle and support detail changes. Both are cheap to design in and expensive to discover at commissioning."),
    ("Which documents do you issue in Spanish or Portuguese?",
     "Operating and maintenance manuals, nameplate data, packing lists and the certificate index can be issued in Spanish or Portuguese. Design calculations and NDT reports stay in English with the code references intact, because translating a calculation sheet is a good way to introduce a transcription error into a document an inspector will rely on."),
    ("What is the realistic transit time?",
     "35&ndash;45 days at sea from Qingdao or Shanghai to Santos, Paranaguá, Buenos Aires, San Antonio or Callao, plus inland trucking which in Brazil can be a week on its own. Container stuffing and the wooden cradle design matter more than usual here because the shipment crosses the equator twice in humidity terms."),
]

sa_body = f"""<!-- 1. LANDSCAPE -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Regional Landscape</p>
      <h2 class="section-title">Four Different Chemical Economies, One Long Freight Lane</h2>
      <p class="section-desc">South America is the most distant market we serve and the one where material selection varies the most between neighbouring countries. The vessel that works in Sao Paulo is not the vessel that works in Antofagasta.</p>
    </div>

    <p><strong>Brazil</strong> is the volume market: sugar-ethanol, biodiesel, soy and lauric oleochemicals, and a growing pharma CDMO base. Reactor duty here is dominated by esterification, neutralisation and transesterification &mdash; moderate pressure, high temperature, aggressive organic acids, and a strong preference for 316L with a documented corrosion allowance.</p>

    <p><strong>Argentina</strong> is the agrochemical market: synthesis and formulation of herbicides and fungicides, often in multi-product batch plants where the same vessel runs three campaigns a month. Cleanability and changeover time decide whether the equipment earns its keep.</p>

    <p><strong>Chile and Peru</strong> are the mining markets, and the chemistry is chloride-heavy. Leach circuits, solvent extraction and electrowinning put 316L under stress it was not designed for; 2205 duplex or higher is often the honest answer, and a supplier who quotes 304 to win the price is selling a future failure. Sites are also high &mdash; several major operations sit above 3,500 m, which changes motor derating and seismic load cases.</p>

    <p><strong>Colombia and Ecuador</strong> round out the region with food, beverage and household-chemical production: low pressure, high hygiene, small batch sizes.</p>

    <div class="applications-grid" style="margin-top:32px;">
      <div class="app-card">
        <div class="app-icon">&#127806;</div>
        <h3>Sugar &amp; Ethanol (Brazil)</h3>
        <p>Esterification and neutralisation vessels, 2,000&ndash;8,000 L, 0.6&ndash;1.6 MPa. Organic acid service with a specified corrosion allowance. Heat transfer sized for high-temperature operation with a cooling-water temperature that is genuinely high in summer.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#129514;</div>
        <h3>Agrochemicals (Argentina, Brazil)</h3>
        <p>Multi-product batch reactors with full drainability, mirror finish and fast changeover. The commercial driver is campaign time, and the design driver is that the vessel must be cleanable by people who are in a hurry.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#9935;</div>
        <h3>Mining &amp; Hydrometallurgy (Chile, Peru)</h3>
        <p>Chloride media at elevated temperature: 2205 duplex as the default, with C-276 or titanium reserved for the specific points where even duplex will not hold. Atmospheric and low-pressure vessels rather than code-regulated reactors.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#128138;</div>
        <h3>Pharma &amp; CDMO (Brazil, Argentina)</h3>
        <p>API intermediates with Ra &le;0.4 &micro;m interior, CIP expectations and full traceability. Smaller vessels, longer qualification, higher value per unit.</p>
      </div>
    </div>
  </div>
</section>

<!-- 2. TYPICAL PROJECTS -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Typical Project Types</p>
      <h2 class="section-title">The Reference Split for the Region</h2>
      <p class="section-desc">Project types we would build &mdash; the delivery record that actually exists is stated separately and honestly below.</p>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "2,000&ndash;8,000 L esterification and neutralisation vessels for sugar-ethanol and oleochemical plants (Brazil), 0.6&ndash;1.6 MPa, to 280 &deg;C",
  "1,000&ndash;8,000 L ammoniation and synthesis reactors for agrochemical producers (Argentina, Brazil)",
  "API and intermediate reactors with GMP interior polish, Ra &le;0.4 &micro;m, for CDMO plants",
  "Chloride-service vessels in 2205 duplex or C-276 for Chilean and Peruvian hydrometallurgy, with corrosion allowance stated in writing",
  "Biodiesel and specialty-chemical hydrogenation, 3&ndash;9 MPa, magnetic coupling drive",
  "Altitude and seismic load cases for Andean sites &mdash; motor derating and nozzle/support detail, not assumptions",
])}
    </ul>
  </div>
</section>

<!-- 3. CAPABILITY -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Capability Envelope</p>
      <h2 class="section-title">What We Can and Cannot Build</h2>
      <p class="section-desc">Published once, applied everywhere: the boundary does not move with the customer's expectations.</p>
    </div>
{CAP}
  </div>
</section>

<!-- 4. CODES -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Codes &amp; Compliance</p>
      <h2 class="section-title">Design Code, Local Registration, and the Difference Between Them</h2>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "<strong>Design basis:</strong> ASME VIII Div.1 with EN 10204 3.1 material certification, which is what inspection agencies across the region review against.",
  "<strong>Brazil &mdash; NR-13:</strong> the regulatory norm for pressure vessels and boilers. The vessel is designed to a recognised code; NR-13 governs its local registration, inspection interval and equipment file. The importer and its qualified professional complete that file; we supply the calculation book, drawings and certificates it requires.",
  "<strong>Brazil &mdash; INMETRO:</strong> applies to specified product categories. Where a project states an INMETRO requirement, raise it at enquiry stage &mdash; conformity assessment cannot be retrofitted after fabrication.",
  "<strong>Documentation language:</strong> manuals, nameplates, packing lists and certificate indexes available in Spanish or Portuguese. Calculations and NDT reports remain in English with code references intact.",
  "<strong>Seismic:</strong> Chilean and Peruvian projects routinely specify a seismic load case. Send the design acceleration at enquiry stage, because it changes support and nozzle detail.",
])}
    </ul>
  </div>
</section>

<!-- 5. LOGISTICS -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Logistics &amp; Site Conditions</p>
      <h2 class="section-title">The Longest Lane We Run</h2>
    </div>
{spec_grid([
  ("Loading ports", "Qingdao / Shanghai, FOB or CIF"),
  ("Transit", "Santos and Paranagu&aacute; 38&ndash;45 d; Buenos Aires 35&ndash;42 d; San Antonio and Callao 30&ndash;38 d"),
  ("Packing", "Heavy-duty cradle, VCI film, desiccant, moisture barrier for equatorial crossing"),
  ("Origin", "No FTA with China for Brazil, Argentina or Chile for most HS 8419 items &mdash; budget MFN duty"),
  ("Electrical", "380 V / 50 Hz Brazil; 380&ndash;400 V / 50 Hz Chile, Peru, Argentina; 60 Hz on request"),
  ("Site conditions", "Andean altitude to 4,000 m, seismic zones, high summer humidity in the south"),
  ("Documentation", "Spanish or Portuguese manuals and mark-up on request"),
  ("Spares", "Two-year spares list quoted with the vessel &mdash; a gasket is a slow airfreight from here"),
])}
  </div>
</section>

{record_box("We have never shipped to South America. The records above are the entire documented export history of the company, and none of them are in this region.")}

{faq_section("Questions From The Region", "Frequently Asked Questions", sa_faq)}

{related([
  ("Mexico &mdash; Country Page", "Nearshoring corridor, NOM-020-STPS and overland routes.", "../markets/mexico.html"),
  ("Non-Ferrous Metal Reactor", "Duplex, C276 and titanium for chloride media.", "../products/non-ferrous-reactor.html"),
  ("Hydrogenation Reactor", "Configurations, seals and coil options.", "../products/hydrogenation-reactor.html"),
  ("Project Cases", "Vessel specifications from delivered orders.", "../cases.html"),
])}"""

page("south-america",
     dict(
         title="Reactors for South America &mdash; Brazil, Argentina, Chile &amp; Peru | WEIHAI ZHENGWEI",
         desc="Reactor supply for South American plants: sugar-ethanol and oleochemicals in Brazil, agrochemicals in Argentina, chloride-service vessels for Chilean and Peruvian mining. 50L-20,000L, to 10 MPa, ASME VIII Div.1.",
         kw="reactor supplier Brazil, chemical reactor South America, pressure vessel Chile, duplex reactor Peru, oleochemical reactor Argentina",
         og_title="Reactors for South America &mdash; Brazil, Argentina, Chile &amp; Peru",
         og_desc="Regional configurations, NR-13 and INMETRO context, Andean altitude and seismic load cases, and an honest export record.",
         og_img="prod-nonferrous.webp",
         h1="Reactors for South America",
         lede="Sugar-ethanol and oleochemicals in Brazil, agrochemical batch plants in Argentina, chloride-service vessels for Andean mining. Regional configurations, the registration layer, and a deliberately honest record.",
         faq=sa_faq, faq_schema=faq_schema(sa_faq),
     ),
     [MK, {"name": "South America", "abs": None, "rel": None}],
     sa_body,
     cta_block("Working on a South American Project?",
               "Send the medium, volume, design pressure and design temperature &mdash; and the site elevation if it is in the Andes. You will get a configuration calculated for those conditions."))

# =====================================================================
# KAZAKHSTAN
# =====================================================================
kz_faq = [
    ("Does equipment entering Kazakhstan need EAC certification?",
     "Yes. Kazakhstan is in the Eurasian Economic Union, and pressure equipment falls under TR CU 032/2013 (with machinery under TR CU 010/2011). The EAC conformity mark is a customs requirement, and the certificate is obtained through an accredited body in the EAEU. It is a certification and paperwork process, not a design approval &mdash; you still need a design code behind it."),
    ("What is the local-content rule that affects us?",
     "For the major operators it is explicit. TCO has worked to a local-goods target reported around 71%, and NCOC operates its own supplier database (ALASH) with a comparable emphasis on local content. Kazakh construction legislation is also reported to cap subcontracting at a share of contract value. The practical consequence: the route into those projects is usually partner-fabrication with a Kazakh fabricator or EPC holding the local-content credit, with us carrying design responsibility, material certification and FAT witnessing."),
    ("Can you build for &minus;45 &deg;C?",
     "Yes, with the material selection that goes with it: low-temperature impact-tested steel grades, impact testing at the specified minimum design metal temperature, and weld procedure qualification for that temperature. What we will not do is take a standard Q345R vessel and call it winterised."),
    ("How does the equipment get there?",
     "Rail is the normal route from China: via Alashankou&ndash;Dostyk or Khorgos into Kazakhstan, roughly 20&ndash;30 days depending on border queuing, which is variable. The alternative is sea to Aktau. Oversize vessels are dimensionally limited by rail loading gauge, which has to be checked before the design is frozen rather than after."),
    ("Do you supply documentation in Russian?",
     "Manuals, nameplates and the certificate index can be issued in Russian, including a passport-style document set. Design calculations and NDT reports stay in English with the code references intact."),
]

kz_body = f"""<!-- 1. LANDSCAPE -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Market Landscape</p>
      <h2 class="section-title">Kazakhstan Buys Vessels Through Local-Content Structures, Not Directly</h2>
      <p class="section-desc">Tengiz, Karachaganak and Kashagan, three refineries, fertiliser and uranium. The demand is large and technically demanding. The procurement route is the part that decides whether a foreign fabricator can participate at all.</p>
    </div>

    <p>Oil and gas processing dominates: gas treatment, sour service with H&#8322;S present, and a design ambient that reaches &minus;40 &deg;C and below on the steppe. Refining at Atyrau, Pavlodar and Shymkent brings hydrogenation, hydrotreating support equipment and heat-transfer vessels. Fertiliser and uranium add low-pressure chemical vessels with aggressive media.</p>

    <p>The gate is local content. Major operators set local-goods targets &mdash; the TCO figure is reported around 71% &mdash; and maintain their own supplier registries; NCOC operates the ALASH database. Kazakh construction legislation is reported to limit subcontracting to a share of contract value. A foreign manufacturer bidding directly against those rules is competing with a structural handicap.</p>

    <div style="margin-top:24px;padding:20px;border-left:3px solid var(--copper);background:var(--gray-100);border-radius:0 var(--radius-lg) var(--radius-lg) 0;">
      <p style="margin:0;font-size:.95rem;"><strong>The route we work:</strong> partner-fabrication. A Kazakh fabricator or EPC carries the local-content credit and the site scope; we carry design responsibility, material certification, weld procedure qualification and FAT witnessing. The vessel is built where the rules say it should be built, and the engineering is ours.</p>
    </div>

    <div class="applications-grid" style="margin-top:32px;">
      <div class="app-card">
        <div class="app-icon">&#128738;</div>
        <h3>Gas Processing &amp; Sour Service</h3>
        <p>Flash-gas treatment, amine and sulphur recovery support vessels, and reaction equipment where H&#8322;S is present. NACE MR0175-compatible material selection is the starting point, not an option.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#127981;</div>
        <h3>Refining Support Equipment</h3>
        <p>Hydrogenation and heat-transfer vessels around the licensed process units: 2,000&ndash;10,000 L, 3&ndash;10 MPa, clad plate construction, with Russian-language documentation.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#10052;</div>
        <h3>Low-Temperature Duty</h3>
        <p>&minus;35 to &minus;45 &deg;C design metal temperature requires impact-tested grades and weld procedures qualified at that temperature. Winterising a standard vessel is not the same thing.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#9878;</div>
        <h3>Fertiliser &amp; Chemicals</h3>
        <p>Low-pressure reaction and mixing vessels for fertiliser and industrial chemical production, generally 316L or duplex in aggressive service.</p>
      </div>
    </div>
  </div>
</section>

<!-- 2. TYPICAL PROJECTS -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Typical Project Types</p>
      <h2 class="section-title">Configurations We Would Design for Kazakhstan</h2>
      <p class="section-desc">Project types we target. The delivery record that exists is stated below it, and it does not include Kazakhstan.</p>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "3,000&ndash;8,000 L hydrogenation and flash-gas treatment vessels for gas-processing complexes, 3.5&ndash;7 MPa",
  "Subzero design: design metal temperature to &minus;45 &deg;C with impact-tested low-temperature steels and qualified weld procedures",
  "Sour-gas service: NACE MR0175-compatible material selection where H&#8322;S is present",
  "Clad construction S31603 + Q345R where pressure governs the wall thickness, so the corrosion resistance sits where the medium is",
  "Partner-fabrication scope: we issue drawings, material certification, WPS/PQR and FAT witnessing programme; the local fabricator executes",
  "Rail-loading-gauge check before design freeze on any vessel above 3 m diameter",
])}
    </ul>
  </div>
</section>

<!-- 3. CAPABILITY -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Capability Envelope</p>
      <h2 class="section-title">What We Can and Cannot Build</h2>
      <p class="section-desc">The same published boundary, including the low-temperature and code limits that matter most in this market.</p>
    </div>
{CAP}
  </div>
</section>

<!-- 4. CODES -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Codes, Certification &amp; Local Content</p>
      <h2 class="section-title">Three Layers, Only One of Which Is About Engineering</h2>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "<strong>Design basis:</strong> ASME VIII Div.1 as our standard, with GOST-basis design available where the client's specification calls for it. The calculation book travels with the vessel.",
  "<strong>EAEU conformity:</strong> pressure equipment falls under TR CU 032/2013 and machinery under TR CU 010/2011. The EAC mark is required at customs and is obtained through an accredited EAEU body &mdash; a certification process that sits on top of the design code, not a substitute for it.",
  "<strong>Local content:</strong> the actual gate for operator projects. TCO local-goods targets, the NCOC / ALASH supplier registry, and reported statutory limits on subcontracting share. Partner-fabrication with a Kazakh entity is the route that satisfies it.",
  "<strong>Language:</strong> Russian-language manual and passport-style documentation available; calculations and NDT reports in English with code references intact.",
])}
    </ul>
  </div>
</section>

<!-- 5. LOGISTICS -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Logistics &amp; Site Conditions</p>
      <h2 class="section-title">Rail, Gauge Limits and a Real Winter</h2>
    </div>
{spec_grid([
  ("Route", "Rail via Alashankou&ndash;Dostyk or Khorgos; sea to Aktau as alternative"),
  ("Transit", "20&ndash;30 d by rail depending on border queuing; plan for variability, not an average"),
  ("Dimensional limit", "Rail loading gauge constrains diameter &mdash; checked before design freeze"),
  ("Climate", "&minus;40 &deg;C and below in winter, +40 &deg;C in summer, dust and steppe wind"),
  ("Seismic", "Zones in the Almaty region &mdash; seismic load case where specified"),
  ("Electrical", "380 V / 50 Hz"),
  ("Documentation", "Russian manual and passport documents on request"),
  ("Seasonal", "Spring road and rail restrictions affect inland delivery windows"),
])}
  </div>
</section>

{record_box("We have no documented delivery in Kazakhstan. Every enquiry we have had there has ended at the local-content or vendor-registration stage, and we will say so rather than imply a track record.")}

{faq_section("Questions From The Market", "Frequently Asked Questions", kz_faq)}

{related([
  ("Russia &mdash; Country Page", "Same EAEU certification, different logistics.", "../markets/russia.html"),
  ("Hydrogenation Reactor", "Configurations, seals and coil options.", "../products/hydrogenation-reactor.html"),
  ("Non-Ferrous Metal Reactor", "Duplex, C276 and titanium for aggressive media.", "../products/non-ferrous-reactor.html"),
  ("Project Cases", "Vessel specifications from delivered orders.", "../cases.html"),
])}"""

page("kazakhstan",
     dict(
         title="Reactors for Kazakhstan &mdash; EAC Certification, Local Content &amp; Subzero Design | WEIHAI ZHENGWEI",
         desc="Reactor supply for Kazakh oil, gas and refining projects: TR CU 032/2013 EAC certification, partner-fabrication for local-content targets, design metal temperature to -45 C. 50L-20,000L, to 10 MPa.",
         kw="reactor supplier Kazakhstan, pressure vessel Kazakhstan, EAC certification TR CU 032, hydrogenation reactor Kazakhstan, subzero pressure vessel",
         og_title="Reactors for Kazakhstan &mdash; EAC Certification, Local Content &amp; Subzero Design",
         og_desc="TR CU 032/2013 EAC compliance, the local-content route through partner-fabrication, -45 C design and rail gauge limits.",
         og_img="prod-industrial.webp",
         h1="Reactors for Kazakhstan",
         lede="Gas processing, refining support equipment and fertiliser vessels &mdash; with EAC certification under TR CU 032/2013, partner-fabrication to satisfy local-content rules, and subzero design down to &minus;45 &deg;C.",
         faq=kz_faq, faq_schema=faq_schema(kz_faq),
     ),
     [MK, {"name": "Kazakhstan", "abs": None, "rel": None}],
     kz_body,
     cta_block("Working on a Kazakh Project?",
               "Send the medium, volume, design pressure, design metal temperature and, if you have it, the required local-content structure. We will tell you whether partner-fabrication is realistic for the scope."))

print("south-america + kazakhstan done")
