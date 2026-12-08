# -*- coding: utf-8 -*-
"""生成 /markets/southeast-asia 与 /markets/middle-east 两页。"""
import sys
sys.path.insert(0, r"D:\zw\scripts")
from markets_lib import (page, faq_schema, cta_block, record_box, related,
                         envelope_table, spec_grid, bullet_list)

# =====================================================================
# 1. SOUTHEAST ASIA — 区域枢纽
# =====================================================================
sea_faq = [
    ("Do you have reactors running in Southeast Asia?",
     "Two laboratory reactors in Singapore — record #220 (November 2020, 2 L S30408 at 12 MPa) and record #229 (May 2021, 2 L S31603 at 1.2 MPa / 200 &deg;C). That is our only documented delivery in the region, and we cite it rather than inflate it. Production-size units for Indonesia, Malaysia, Thailand or Vietnam would be new installations, supplied with the full certificate set and a witnessed hydro test."),
    ("Can you support an HPAL or nickel project in Indonesia?",
     "Partly, and it is important to be precise about which part. The HPAL autoclaves themselves are titanium-lined or titanium-clad pressure vessels of several hundred cubic metres operating around 4&ndash;5 MPa at 250 &deg;C — far outside our envelope, and we will not bid them. What we can supply are the satellite vessels: flash and conditioning tanks, reagent and flocculant preparation vessels, slurry mixing tanks, and the small high-pressure reagent dosing reactors. Those are 2,000&ndash;20,000 L, under 10 MPa, often duplex or 316L."),
    ("What does the tropical climate change in the design?",
     "Three things that are easy to skip and expensive to retrofit. First, the cooling-water calculation uses the real site temperature — 28&ndash;32 &deg;C in most of the region, not the 20&ndash;25 &deg;C a European default assumes, which can cut the jacket duty by a third. Second, exterior coating and fastener specification for permanent high humidity. Third, for coastal sites, salt-fog duty on gaskets and instrument fittings, and a corrosion allowance agreed in writing rather than assumed."),
    ("Which codes and documents apply?",
     "ASME VIII Div.1 design with an EN 10204 3.1 material certificate set is the baseline we work to, and it is what most ASEAN buyers, EPC contractors and inspection agencies in the region accept. Where a project specifies a national regime, tell us at enquiry stage — retrofitting a documentation requirement after fabrication is a rework, not a paperwork exercise."),
    ("How long is delivery to the region?",
     "FOB Qingdao or Shanghai. Port Klang, Singapore and Laem Chabang are typically 10&ndash;16 days at sea; Tanjung Priok 12&ndash;18 days; Ho Chi Minh City 10&ndash;14 days. Manufacturing lead time dominates the schedule, not shipping — a 5,000 L jacketed pressure vessel is 60&ndash;90 days from drawing approval, and monsoon port congestion should be built into the plan rather than discovered at the end."),
]

sea_body = f"""<!-- 1. MARKET -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Regional Landscape</p>
      <h2 class="section-title">Six Industries Drive Reactor Demand in ASEAN &mdash; and They Want Different Vessels</h2>
      <p class="section-desc">Southeast Asia is not one market. A palm-oleochemical plant in Johor, a nickel HPAL circuit in Morowali and a dye-intermediate plant outside Ho Chi Minh City need three different reactors built to three different sets of assumptions. Treating the region as a single sales territory is the fastest way to quote the wrong vessel.</p>
    </div>

    <div class="applications-grid">
      <div class="app-card">
        <div class="app-icon">&#127808;</div>
        <h3>Palm &amp; Lauric Oleochemicals</h3>
        <p>Indonesia and Malaysia refine the majority of the world's palm and kernel oil into fatty acids, fatty alcohols, methyl esters and glycerine. The reactor duty is esterification, neutralisation and transesterification: 0.6&ndash;1.6 MPa, up to 280 &deg;C, S31603 wetted parts, and a heat-transfer problem dominated by the need to pull water of reaction out fast enough to drive conversion.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#9935;</div>
        <h3>Nickel HPAL &amp; Battery Precursors</h3>
        <p>Indonesia's laterite processing build-out is the single largest equipment market in the region, and the least accessible to us. HPAL autoclaves are 100&ndash;1,000 m&sup3; titanium-clad vessels we do not build. The realistic entry is the surrounding circuit: flash vessels, slurry and reagent preparation tanks, and small high-pressure dosing reactors in duplex or 316L.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#128738;</div>
        <h3>Biodiesel &amp; Biofuel</h3>
        <p>Indonesia's palm-based biodiesel mandate keeps transesterification capacity expanding. These are 5,000&ndash;20,000 L vessels at low pressure but high temperature with methanol present — the design driver is gasket and seal compatibility plus reliable agitation in a two-phase system, not pressure rating.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#129514;</div>
        <h3>Dye &amp; Agrochemical Intermediates</h3>
        <p>Vietnam and Thailand host a dense layer of textile-dye and agrochemical formulators and intermediate producers. Small batch reactors, 1,000&ndash;10,000 L, multi-product campaigns, aggressive media — 2205 duplex often earns its price here where 316L pits.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#127860;</div>
        <h3>Food, Flavour &amp; Beverage</h3>
        <p>Thailand and Vietnam are large food-processing bases. Hydrogenation for confectionery fats and sugar alcohols, plus sanitary mixing vessels to Ra &le;0.8 &micro;m with full drainability — where the specification that matters is cleanability, not pressure.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#128138;</div>
        <h3>Pharma &amp; API Intermediates</h3>
        <p>Indonesia and Vietnam are shifting selected API steps in-house. Small hydrogenation and reduction vessels, 50&ndash;500 L, Ra &le;0.4 &micro;m, with the traceability package borrowed from the GMP side of the plant. Higher margin per kilogram, much longer qualification cycle.</p>
      </div>
    </div>
  </div>
</section>

<!-- 2. TYPICAL PROJECTS -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Typical Project Types</p>
      <h2 class="section-title">What We Would Build for an ASEAN Plant</h2>
      <p class="section-desc">These are the configurations that come up repeatedly in regional enquiries. They describe what we would design and build — not installations we claim to have completed, which are listed separately below.</p>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "2,000&ndash;5,000 L catalytic hydrogenation, 3&ndash;7 MPa, 150&ndash;250 &deg;C for fine-chemical and API intermediate plants (S31603 + Q345R, jacketed)",
  "3,000 L esterification / condensation for palm and lauric oleochemicals, 0.6&ndash;1.6 MPa, to 280 &deg;C, with a condensate-removal duty sized for the reaction, not the vessel",
  "5,000&ndash;20,000 L transesterification and neutralisation vessels for biodiesel and soapstock processing, low pressure, methanol-compatible seals",
  "2,000&ndash;20,000 L reagent, slurry and conditioning vessels in 316L or 2205 duplex for hydrometallurgical circuits",
  "50&ndash;500 L laboratory and pilot units for in-house R&amp;D — the class we have actually exported to Singapore",
  "Coastal, high-humidity sites: 316L or duplex wetted parts, epoxy exterior system, salt-fog-rated fasteners and gaskets",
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
      <p class="section-desc">A reactor quotation is only useful if the supplier will still be able to certify it at the end. This is our production range, stated as a boundary rather than a boast.</p>
    </div>
{envelope_table([
  ("Volume", "50 L &ndash; 20,000 L", "Below 50 L handled as pilot or laboratory units"),
  ("Design pressure", "to 10 MPa above 30 L; to 20 MPa below 10 L", "Above 10 MPa at production size we decline the order"),
  ("Design temperature", "&minus;20 &deg;C to 350 &deg;C", "Above 350 &deg;C reviewed case by case"),
  ("Wetted material", "S30408, S31603, 2205 duplex, 904L, Hastelloy C-276, Monel, Titanium Gr.2, Zirconium", "Clad construction S31603 + Q345R where pressure governs"),
  ("Design code", "ASME VIII Div.1 (GB150 on request)", "Chinese Class III pressure vessel manufacturing licence"),
  ("Sealing", "Packing / single mechanical / double mechanical / magnetic coupling", "Magnetic coupling is standard for hydrogen and methanol service"),
  ("Heat transfer", "Jacket, internal coil (2&ndash;6 layers), half-pipe limpet coil", "Coil count set by your exotherm, not by a catalogue"),
  ("Documentation", "EN 10204 3.1, RT/UT reports, 1.5&times; hydro test, dimensional report", "Witnessed or video-recorded FAT"),
])}
  </div>
</section>

<!-- 4. CODES -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Codes &amp; Compliance</p>
      <h2 class="section-title">The Regulatory Layer Most Quotations Miss</h2>
    </div>
    <p>ASEAN has no single harmonised pressure-equipment regime, so what an inspector will ask for depends on the country and, often, on the client's own insurance underwriter. The pattern we work with:</p>
    <ul class="feature-list feature-list-lg" style="margin-top:16px;">
{bullet_list([
  "<strong>Design basis:</strong> ASME VIII Div.1 is the working lingua franca in the region and is what most third-party inspection agencies here review against. GB150 is available where a Chinese EPC's specification calls for it.",
  "<strong>Material certificates:</strong> EN 10204 3.1 for plate, forging, flanges and welding consumables, with heat numbers traceable to the mill certificate — not a generic compliance statement.",
  "<strong>Weld examination:</strong> RT on main seams as standard; UT where plate thickness or nozzle geometry makes radiography impractical. Reports issued with the vessel, not months later.",
  "<strong>Pressure test:</strong> 1.5&times; design pressure hydrostatic, with test water chloride controlled and dried after the test — a hydro test left wet in a tropical warehouse is how a 316L vessel starts pitting before it is installed.",
  "<strong>Local regimes:</strong> where a project names a national requirement, raise it at enquiry stage. Documentation regimes cannot be retrofitted after fabrication without rework.",
])}
    </ul>
  </div>
</section>

<!-- 5. LOGISTICS -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Logistics &amp; Site Conditions</p>
      <h2 class="section-title">Getting It There Without Breaking It</h2>
    </div>
{spec_grid([
  ("Loading ports", "Qingdao / Shanghai, FOB or CIF"),
  ("Transit", "Port Klang, Singapore, Laem Chabang 10&ndash;16 d; Tanjung Priok 12&ndash;18 d; HCMC 10&ndash;14 d"),
  ("Packing", "Wooden cradle, VCI film, lashing to container floor; oversize split across two containers"),
  ("Origin", "China&ndash;ASEAN FTA Form E — 0% preferential rate on most HS 8419 items"),
  ("Electrical", "380 V / 50 Hz three-phase; 415 V / 50 Hz for parts of Malaysia and Singapore on request"),
  ("Site climate", "28&ndash;32 &deg;C cooling water, permanent high humidity, coastal salt fog"),
  ("Interior finish", "To Ra &le;0.4 &micro;m where the process or the client's QA demands it"),
  ("Spares", "Two-year spares list quoted with the vessel, not after it lands"),
])}
  </div>
</section>

{record_box("We have not delivered a production-size reactor anywhere in Southeast Asia. Two laboratory units to Singapore are the whole of our documented regional record, and it is small enough to state precisely.")}

<!-- 7. COUNTRY PAGES -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">By Country</p>
      <h2 class="section-title">Where to Go Next</h2>
      <p class="section-desc">Country pages go deeper on local industry structure, logistics and inspection practice.</p>
    </div>
    <div class="product-grid">
      <a href="../markets/vietnam-hydrogenation-reactor.html" class="product-card">
        <div class="product-img"><img src="../images/prod-hydrogenation.webp" alt="Hydrogenation reactor for Vietnam" loading="lazy"></div>
        <div class="product-info"><h3>Vietnam &mdash; Hydrogenation Reactor</h3><p>Edible oil hardening, turpentine and fragrance intermediates, fine chemicals. 50&ndash;20,000 L, to 10 MPa.</p></div>
      </a>
      <a href="../inquiry.html" class="product-card">
        <div class="product-img"><img src="../images/prod-industrial.webp" alt="Industrial reactor for Indonesia" loading="lazy"></div>
        <div class="product-info"><h3>Indonesia &mdash; Enquire</h3><p>Oleochemicals, hydrometallurgy support vessels, biodiesel. Country page in preparation.</p></div>
      </a>
      <a href="../inquiry.html" class="product-card">
        <div class="product-img"><img src="../images/prod-tank.webp" alt="Storage and process tanks for Thailand" loading="lazy"></div>
        <div class="product-info"><h3>Thailand &mdash; Enquire</h3><p>Food, flavour and fine-chemical vessels. Country page in preparation.</p></div>
      </a>
    </div>
  </div>
</section>

<!-- 8. FAQ -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Questions From The Region</p>
      <h2 class="section-title">Frequently Asked Questions</h2>
    </div>
    <div class="faq-item">
      <h3>{sea_faq[0][0]}</h3>
      <p>{sea_faq[0][1]}</p>
    </div>
    <div class="faq-item">
      <h3>{sea_faq[1][0]}</h3>
      <p>{sea_faq[1][1]}</p>
    </div>
    <div class="faq-item">
      <h3>{sea_faq[2][0]}</h3>
      <p>{sea_faq[2][1]}</p>
    </div>
    <div class="faq-item">
      <h3>{sea_faq[3][0]}</h3>
      <p>{sea_faq[3][1]}</p>
    </div>
    <div class="faq-item">
      <h3>{sea_faq[4][0]}</h3>
      <p>{sea_faq[4][1]}</p>
    </div>
  </div>
</section>

{related([
  ("Vietnam &mdash; Hydrogenation Reactor", "Edible oil, fragrance intermediates, fine chemicals.", "../markets/vietnam-hydrogenation-reactor.html"),
  ("Hydrogenation Reactor", "Configurations, seals and coil options.", "../products/hydrogenation-reactor.html"),
  ("Non-Ferrous Metal Reactor", "Duplex, C-276, titanium for chloride media.", "../products/non-ferrous-reactor.html"),
  ("Project Cases", "Vessel specifications from delivered orders.", "../cases.html"),
])}"""

cta_sea = cta_block(
    "Working on an ASEAN Project?",
    "Send the medium, volume, design pressure, design temperature and operating hours. You will get a configuration calculated for those conditions &mdash; or a straight answer that it sits outside our range.")

page("southeast-asia",
     dict(
         title="Reactors for Southeast Asia &mdash; Typical Projects, Codes &amp; Delivery | WEIHAI ZHENGWEI",
         desc="Reactor supply for ASEAN plants: palm oleochemicals, nickel HPAL support vessels, biodiesel and fine chemicals. 50L-20,000L, to 10 MPa, ASME VIII Div.1, EN 10204 3.1 documentation, FOB Qingdao.",
         kw="reactor supplier Southeast Asia, chemical reactor Indonesia, reactor manufacturer Malaysia, oleochemical reactor, hydrogenation reactor Thailand, pressure vessel Vietnam",
         og_title="Reactors for Southeast Asia &mdash; Typical Projects, Codes &amp; Delivery",
         og_desc="Regional reactor configurations for ASEAN: oleochemicals, hydrometallurgy support vessels, biodiesel, fine chemicals. Honest capability boundary and a documented export record.",
         og_img="prod-industrial.webp",
         h1="Reactors for Southeast Asia",
         lede="Oleochemicals in Indonesia and Malaysia, hydrometallurgy in Sulawesi, dye and agro intermediates in Vietnam and Thailand. Regional configurations, the codes inspectors actually ask for, and the small export record we can document.",
         faq=sea_faq,
         faq_schema=faq_schema(sea_faq),
     ),
     [{"name": "Markets", "abs": "https://zhengweireactor.com/markets", "rel": "../markets.html"},
      {"name": "Southeast Asia", "abs": None, "rel": None}],
     sea_body, cta_sea)

print("southeast-asia done")
