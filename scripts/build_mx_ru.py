# -*- coding: utf-8 -*-
"""生成 /markets/mexico, /markets/russia 与根级 /markets.html 索引页。"""
import sys, io, re, json
sys.path.insert(0, r"D:\zw\scripts")
from markets_lib import (page, faq_schema, cta_block, record_box, related,
                         envelope_table, spec_grid, bullet_list,
                         HEAD_SCRIPTS, NAV, FOOTER, BASE, ORG)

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
    return "\n".join(f'    <div class="faq-item">\n      <h3>{q}</h3>\n      <p>{a}</p>\n    </div>' for q, a in items)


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
# MEXICO
# =====================================================================
mx_faq = [
    ("What is NOM-020-STPS and does it apply to a vessel we import?",
     "NOM-020-STPS is the Mexican official standard covering pressure vessels &mdash; their safe operation, inspection and maintenance under the labour ministry framework. Like Brazil's NR-13, it regulates the equipment in service rather than replacing the design code. The vessel is designed to ASME VIII Div.1; the Mexican user completes the NOM-020 compliance file, and we supply the calculation book, drawings, material certificates and test reports it needs."),
    ("Is nearshoring actually creating demand you can serve?",
     "It is creating demand, and it is also creating a problem for us. Plants relocating to Mexico's northern corridor can buy from US fabricators in weeks, with no ocean freight and no customs friction. Competing on a standard 316L jacketed vessel into that corridor is a losing position. What we can compete on is the alloy and pressure work US job shops do not want &mdash; duplex, C-276, titanium, and 5&ndash;10 MPa vessels at 3,000&ndash;10,000 L."),
    ("Which documents do you issue in Spanish?",
     "Operating and maintenance manuals, nameplate data, packing lists and the certificate index can be issued in Spanish. Design calculations and NDT reports remain in English with code references &mdash; a translated calculation sheet is a transcription error waiting for an inspector to find it."),
    ("What is the delivery route?",
     "Sea to Manzanillo, L&aacute;zaro C&aacute;rdenas or Veracruz in 30&ndash;40 days from Qingdao or Shanghai. There is also an overland option: discharge on the US Gulf coast and transload by truck across Laredo, which is faster to the northern corridor but adds a US customs step for goods of Chinese origin &mdash; check that before you plan on it."),
    ("Any site conditions we should design for?",
     "Three. Seismic zones across central and southern Mexico, so a seismic load case changes support and nozzle detail. Gulf-coast humidity for coating specification. And altitude on the central plateau &mdash; above roughly 2,000&ndash;2,500 m motor cooling derates, which affects the agitator drive selection."),
]

mx_body = f"""<!-- 1. LANDSCAPE -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Market Landscape</p>
      <h2 class="section-title">Nearshoring Moved the Plants &mdash; It Also Moved the Supplier List</h2>
      <p class="section-desc">Mexico is the one market where our competition is not other Asian fabricators but the US job shop three days away by truck. Knowing that shapes what is worth quoting.</p>
    </div>

    <p>The northern corridor has absorbed a large share of specialty-chemical and API production serving the US market, alongside a mature automotive coatings and adhesives base, agrochemical formulation, silver and copper mining, and a beverage industry that runs continuous heat-transfer duty.</p>

    <p>Geography works against us here. A buyer in Monterrey can get a standard 316L jacketed vessel from a Texas or Ohio fabricator in six to eight weeks with no ocean transit, no customs broker and no currency exposure. On that class of equipment we are not competitive, and pretending otherwise wastes both sides' time.</p>

    <p>Where the position is different: duplex, C-276, titanium and zirconium vessels, and anything in the 5&ndash;10 MPa range at production size. Those are the jobs US job shops quote slowly and expensively, and where an ocean freight lane still leaves room to win.</p>

    <div class="applications-grid" style="margin-top:32px;">
      <div class="app-card">
        <div class="app-icon">&#128138;</div>
        <h3>Specialty Chemicals &amp; API</h3>
        <p>Hydrogenation and reduction vessels, 1,000&ndash;5,000 L, 5&ndash;9 MPa, for plants serving the US pharma market. Jacketed S31603 + Q345R with an external cooling loop, bilingual documentation.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#129514;</div>
        <h3>Agrochemical Synthesis</h3>
        <p>Esterification and ammoniation, 1,000&ndash;8,000 L, multi-product batch. Corrosion allowance matters more than pressure rating in most of these campaigns.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#9935;</div>
        <h3>Mining &amp; Metallurgy</h3>
        <p>Leach and reagent vessels for silver and copper operations. Chloride and cyanide chemistry pushes material selection towards duplex, with corrosion allowance stated explicitly.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#127866;</div>
        <h3>Beverage &amp; Food</h3>
        <p>Heat-transfer and mixing vessels with hygienic finish and full drainability. Largely a domestic-supply market &mdash; we engage only where alloy or temperature duty is unusual.</p>
      </div>
    </div>
  </div>
</section>

<!-- 2. TYPICAL PROJECTS -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Typical Project Types</p>
      <h2 class="section-title">Where a Mexican Project Makes Sense For Both Sides</h2>
      <p class="section-desc">Project types we would pursue &mdash; and, in the same breath, the ones we would walk away from.</p>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "1,000&ndash;5,000 L hydrogenation, 5&ndash;9 MPa, S31603 + Q345R jacketed, for specialty-chemical and API plants along the USMCA corridor",
  "Esterification and ammoniation, 1,000&ndash;8,000 L, for agrochemical producers",
  "Duplex, C-276 or titanium vessels where the medium rules out 316L &mdash; the class US job shops quote slowly",
  "Sour service with NACE MR0175-compatible materials where H&#8322;S is present",
  "Bilingual documentation package, English and Spanish",
  "Not our market: standard low-pressure 316L tanks, where a US or Mexican fabricator will always beat us on freight and lead time",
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
      <p class="section-desc">One boundary, published everywhere. It does not stretch because a tender deadline is close.</p>
    </div>
{CAP}
  </div>
</section>

<!-- 4. CODES -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Codes &amp; Compliance</p>
      <h2 class="section-title">ASME for Design, NOM for Service</h2>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "<strong>Design basis:</strong> ASME VIII Div.1 &mdash; the code Mexican buyers and their insurers expect, and the one we build to as standard.",
  "<strong>NOM-020-STPS:</strong> the Mexican official standard for pressure vessel operation, inspection and maintenance. It applies to the equipment in service; the user and its verification unit complete that file. We supply the calculation book, drawings, material certificates and test reports it requires.",
  "<strong>Documentation language:</strong> manuals, nameplates, packing lists and certificate indexes in Spanish on request; calculations and NDT reports in English with code references intact.",
  "<strong>Seismic:</strong> a seismic load case is specified on much of the central and southern building stock; send the design acceleration and it goes into the support and nozzle detail.",
])}
    </ul>
  </div>
</section>

<!-- 5. LOGISTICS -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Logistics &amp; Site Conditions</p>
      <h2 class="section-title">Two Routes In, One Honest Caveat</h2>
    </div>
{spec_grid([
  ("Sea route", "Qingdao / Shanghai to Manzanillo, L&aacute;zaro C&aacute;rdenas or Veracruz, 30&ndash;40 d"),
  ("Overland route", "Discharge US Gulf coast, transload across Laredo &mdash; adds a US customs step for Chinese-origin goods"),
  ("Packing", "Heavy cradle, VCI film; Gulf humidity demands a real moisture barrier"),
  ("Origin", "No China&ndash;Mexico FTA for most HS 8419 items &mdash; budget MFN duty"),
  ("Electrical", "440 V / 60 Hz standard; 220 V / 60 Hz for smaller equipment"),
  ("Site conditions", "Seismic zones, Gulf humidity, central-plateau altitude above 2,000 m"),
  ("Documentation", "Spanish manuals and nameplates on request"),
  ("Spares", "Two-year spares list quoted with the vessel"),
])}
  </div>
</section>

{record_box("We have no documented delivery in Mexico. The three records above are the complete verifiable export history of the company.")}

{faq_section("Questions From The Market", "Frequently Asked Questions", mx_faq)}

{related([
  ("South America &mdash; Regional Page", "Brazil, Argentina and Andean mining configurations.", "../markets/south-america.html"),
  ("Hydrogenation Reactor", "Configurations, seals and coil options.", "../products/hydrogenation-reactor.html"),
  ("Non-Ferrous Metal Reactor", "Duplex, C276 and titanium for aggressive media.", "../products/non-ferrous-reactor.html"),
  ("Project Cases", "Vessel specifications from delivered orders.", "../cases.html"),
])}"""

page("mexico",
     dict(
         title="Reactors for Mexico &mdash; Nearshoring, NOM-020-STPS &amp; Alloy Duty | WEIHAI ZHENGWEI",
         desc="Reactor supply for Mexican specialty-chemical, API and mining plants: hydrogenation to 9 MPa, duplex and C-276 construction, ASME VIII Div.1, bilingual documentation. Honest note on where a US fabricator wins.",
         kw="reactor supplier Mexico, pressure vessel Mexico, NOM-020-STPS, hydrogenation reactor Mexico, duplex reactor Monterrey",
         og_title="Reactors for Mexico &mdash; Nearshoring, NOM-020-STPS &amp; Alloy Duty",
         og_desc="Where a Chinese fabricator can and cannot compete in Mexico's nearshoring corridor, plus NOM-020-STPS and logistics reality.",
         og_img="prod-hydrogenation.webp",
         h1="Reactors for Mexico",
         lede="Specialty chemicals and API production along the nearshoring corridor, agrochemical synthesis and mining reagent vessels &mdash; in the alloy and pressure classes where a US fabricator is not the cheaper answer.",
         faq=mx_faq, faq_schema=faq_schema(mx_faq),
     ),
     [MK, {"name": "Mexico", "abs": None, "rel": None}],
     mx_body,
     cta_block("Working on a Mexican Project?",
               "If the medium rules out 316L, or the pressure is above 5 MPa at production size, send the conditions. If it is a standard low-pressure tank, we will tell you to buy locally &mdash; that is also a useful answer."))

# =====================================================================
# RUSSIA
# =====================================================================
ru_faq = [
    ("What certification is required for pressure equipment into Russia?",
     "EAC conformity under the Eurasian Economic Union technical regulations: TR CU 032/2013 for pressure equipment and TR CU 010/2011 for machinery. The certificate is issued through an accredited body in the EAEU and the mark is required at customs. Behind that sits the design code &mdash; ASME VIII Div.1 as our standard, or a GOST-basis design where the client's specification requires it."),
    ("Do you supply a Russian-language document set?",
     "Yes: operating manual and passport-style documentation in Russian, nameplate data in Russian, and the certificate index. Design calculations and NDT reports stay in English with the code references intact, because those are the documents an inspector will trace back to a standard."),
    ("How does payment work?",
     "Settlement is in RMB through Chinese banks, agreed case by case before the contract is signed. It is not a detail to leave until the proforma stage &mdash; the payment structure determines whether a project is executable at all, and it is the first thing we settle on a Russian enquiry."),
    ("How is equipment delivered?",
     "Rail via Zabaikalsk&ndash;Manzhouli or through Kazakhstan, typically 25&ndash;35 days depending on border queues; or sea to Novorossiysk or St Petersburg, 35&ndash;45 days. Rail is usually faster to the Urals and Siberia; sea suits the European side. Oversize diameter is limited by rail loading gauge."),
    ("What about warranty and spare parts at that distance?",
     "Be realistic about it. A site visit from Weihai to western Siberia is a two-week round trip, so the design has to assume the plant will troubleshoot without us. That means a two-year spares list quoted with the vessel, a manual written for a maintenance fitter rather than an engineer, and remote video support as the default first response. We will not promise a 48-hour site response we cannot deliver."),
]

ru_body = f"""<!-- 1. LANDSCAPE -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Market Landscape</p>
      <h2 class="section-title">A Large, Technically Serious Market With Three Practical Constraints</h2>
      <p class="section-desc">Refining, petrochemicals, fertiliser and non-ferrous metallurgy &mdash; and a supply chain that has re-oriented towards Chinese equipment. The engineering is the easy part. Certification, payment and distance are not.</p>
    </div>

    <p>Russian refining and petrochemical plants run hydrogenation, hydrotreating and heat-transfer equipment that used to come from European fabricators. Fertiliser producers need reaction and mixing vessels in aggressive media. Norilsk-class metallurgy adds chloride and acid service that only duplex, C-276 or titanium survives.</p>

    <p>Three constraints shape every project. <strong>Certification:</strong> EAC conformity under TR CU 032/2013 and TR CU 010/2011 is mandatory, and the document set is in Russian. <strong>Payment:</strong> settlement in RMB through Chinese banks, agreed before contract. <strong>Distance:</strong> warranty support is a two-week round trip, so the equipment has to be designed to be maintained without us.</p>

    <div class="applications-grid" style="margin-top:32px;">
      <div class="app-card">
        <div class="app-icon">&#128738;</div>
        <h3>Refining Support Equipment</h3>
        <p>Hydrogenation and heat-transfer vessels around the licensed process units: 2,000&ndash;10,000 L, 3&ndash;10 MPa, clad plate construction, with sour-service material selection where H&#8322;S is present.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#10052;</div>
        <h3>Subzero &amp; Siberian Sites</h3>
        <p>Design metal temperature to &minus;50 &deg;C requires impact-tested grades, weld procedures qualified at that temperature, and insulation detail that assumes permafrost movement under the foundation.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#9878;</div>
        <h3>Fertiliser &amp; Chemicals</h3>
        <p>Low-pressure reaction, neutralisation and mixing vessels in 316L or duplex for aggressive service, generally 1,000&ndash;20,000 L.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#9935;</div>
        <h3>Non-Ferrous Metallurgy</h3>
        <p>Chloride and acid duty where 316L will not hold: 2205 duplex as the default entry point, C-276 or titanium where the specific medium demands it.</p>
      </div>
    </div>
  </div>
</section>

<!-- 2. TYPICAL PROJECTS -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Typical Project Types</p>
      <h2 class="section-title">Configurations We Would Design for Russia</h2>
      <p class="section-desc">Project types we target. No deliveries in Russia are claimed anywhere on this page &mdash; see the record section below.</p>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "2,000&ndash;10,000 L hydrogenation and esterification units for oil, gas and fine-chemical plants, 3&ndash;10 MPa",
  "Subzero design to &minus;50 &deg;C with impact-tested low-temperature steels and qualified weld procedures",
  "Sour service with NACE MR0175-compatible material selection where H&#8322;S is present",
  "Clad construction S31603 + Q345R where pressure governs the wall and the medium governs the surface",
  "GOST-basis design available where the client's specification calls for it; ASME VIII Div.1 otherwise",
  "EAC documentation package under TR CU 010/2011 and TR CU 032/2013, with Russian-language manual and passport",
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
      <p class="section-desc">Including the low-temperature and pressure limits that decide most Russian enquiries before any commercial discussion starts.</p>
    </div>
{CAP}
  </div>
</section>

<!-- 4. CODES -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Codes, Certification &amp; Contract Reality</p>
      <h2 class="section-title">Four Items That Have to Be Settled First</h2>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "<strong>EAC conformity:</strong> TR CU 032/2013 (pressure equipment) and TR CU 010/2011 (machinery), certified through an accredited EAEU body. The mark is required at customs; the design code sits behind it.",
  "<strong>Design basis:</strong> ASME VIII Div.1 as standard or GOST-basis where specified. Either way the calculation book ships with the vessel.",
  "<strong>Payment:</strong> RMB settlement through Chinese banks, structure agreed before contract. Not a proforma-stage detail.",
  "<strong>Warranty model:</strong> two-year spares list with the vessel, maintenance-oriented manual, remote video support as first response. No site-response promises we cannot keep from Weihai.",
])}
    </ul>
  </div>
</section>

<!-- 5. LOGISTICS -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Logistics &amp; Site Conditions</p>
      <h2 class="section-title">Rail or Sea &mdash; Both Have a Catch</h2>
    </div>
{spec_grid([
  ("Rail route", "Zabaikalsk&ndash;Manzhouli, or through Kazakhstan; 25&ndash;35 d depending on border queue"),
  ("Sea route", "Novorossiysk or St Petersburg; 35&ndash;45 d, suited to the European side"),
  ("Dimensional limit", "Rail loading gauge constrains diameter &mdash; checked before design freeze"),
  ("Climate", "&minus;40 to &minus;50 &deg;C winter, snow load, permafrost at northern sites"),
  ("Electrical", "380 V / 50 Hz"),
  ("Documentation", "Russian manual and passport documents; calculations and NDT reports in English"),
  ("Packing", "Heavy cradle, VCI film, desiccant; frost-resistant crating for winter transit"),
  ("Spares", "Two-year list quoted with the vessel; slow-moving parts shipped with the main unit"),
])}
  </div>
</section>

{record_box("We have no documented delivery in Russia. The three records above are the entire verifiable export history of the company.")}

{faq_section("Questions From The Market", "Frequently Asked Questions", ru_faq)}

{related([
  ("Kazakhstan &mdash; Country Page", "Same EAEU certification, different logistics and local-content rules.", "../markets/kazakhstan.html"),
  ("Hydrogenation Reactor", "Configurations, seals and coil options.", "../products/hydrogenation-reactor.html"),
  ("Pressure Vessel", "Design and fabrication scope, codes and documentation.", "../products/pressure-vessel.html"),
  ("Project Cases", "Vessel specifications from delivered orders.", "../cases.html"),
])}"""

page("russia",
     dict(
         title="Reactors for Russia &mdash; EAC Certification, Subzero Design &amp; Rail Logistics | WEIHAI ZHENGWEI",
         desc="Reactor supply for Russian refining, petrochemical, fertiliser and metallurgical plants: TR CU 032/2013 EAC certification, GOST or ASME design, -50 C low-temperature construction, rail or Novorossiysk delivery.",
         kw="reactor supplier Russia, pressure vessel Russia, EAC certification TR CU 032, hydrogenation reactor Russia, GOST pressure vessel",
         og_title="Reactors for Russia &mdash; EAC Certification, Subzero Design &amp; Rail Logistics",
         og_desc="TR CU certification, GOST-basis design, -50 C construction, rail gauge limits and an honest warranty model at that distance.",
         og_img="prod-industrial.webp",
         h1="Reactors for Russia",
         lede="Refining support equipment, fertiliser vessels and metallurgical reactors &mdash; EAC certified under TR CU 032/2013, designed to &minus;50 &deg;C where the site demands it, with a warranty model that assumes we are two weeks away.",
         faq=ru_faq, faq_schema=faq_schema(ru_faq),
     ),
     [MK, {"name": "Russia", "abs": None, "rel": None}],
     ru_body,
     cta_block("Working on a Russian Project?",
               "Send the medium, volume, design pressure, design metal temperature and the settlement structure you need. We will confirm within one exchange whether the project is executable on our side."))

print("mexico + russia done")
