# -*- coding: utf-8 -*-
"""生成 /markets/middle-east。"""
import sys
sys.path.insert(0, r"D:\zw\scripts")
from markets_lib import (page, faq_schema, cta_block, record_box, related,
                         envelope_table, spec_grid, bullet_list)

faq = [
    ("Can you supply against a Saudi Aramco or ADNOC project?",
     "Not as the code holder. Aramco and ADNOC regulated packages require ASME U-stamp fabrication and vendor pre-qualification through 9COM and ADNOC's supplier registration respectively, and we do not hold those. What is realistic is supply into the non-regulated layer of the same project through a qualified EPC, or supply of atmospheric and low-pressure vessels that fall outside the code scope. We would rather say this on day one than after you have written us into a bid."),
    ("What does a desert site change in the design?",
     "Four things. Cooling: with 45&ndash;52 &deg;C summer ambient and expensive or unavailable cooling water, air-cooled and closed-loop options often beat a water jacket, and the heat balance has to be run on real site data. Materials: exterior coating systems rated for high UV and sand abrasion, plus IP-rated instrument enclosures. Sand ingress: seal and bearing protection on the agitator drive. And thermal cycling between day and night shifts, which is where flange and gasket specification gets decided."),
    ("How does certification work for import into the GCC?",
     "Saudi Arabia requires a SABER certificate of conformity for regulated products, issued through the SASO system, and the importer normally drives that process. The UAE applies ESMA requirements along similar lines. Both are customs gateways, not design approvals &mdash; they sit on top of the ASME design basis rather than replacing it. Build the conformity pathway into the schedule at enquiry stage, because it is not a one-week item."),
    ("Is 5,000&ndash;15,000 L at 3.5&ndash;7 MPa within your range?",
     "Yes, that is standard production work for us: S31603 + Q345R clad or jacket construction, ASME VIII Div.1 design, magnetic coupling or double mechanical seal depending on the medium. What we will not do is quote 20 MPa at that size &mdash; above 10 MPa our production range stops at 30 L."),
    ("What is the lead time from order to site?",
     "Manufacturing is 75&ndash;110 days for a 5,000&ndash;15,000 L jacketed pressure vessel from approved drawings, depending on coil and seal complexity. Sea transit to Jebel Ali or Dammam is typically 18&ndash;25 days. Pre-qualification and documentation review on the client side is usually the longest single item in the chain, and it starts before the purchase order, not after."),
]

body = f"""<!-- 1. LANDSCAPE -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Regional Landscape</p>
      <h2 class="section-title">The GCC Buys Reactors Inside a Vendor-Qualification System, Not From a Catalogue</h2>
      <p class="section-desc">The GCC and the wider Middle East form the largest reactor market within reach, and the one with the highest entry cost. Understanding who is allowed to supply matters more here than understanding what is being bought.</p>
    </div>

    <p>The demand is real and it is broad. Downstream petrochemical expansion in Saudi Arabia and the UAE, ammonia and urea capacity in Saudi Arabia, Qatar and Oman, lube-oil blending and re-refining, desalination and water-treatment chemical dosing, bitumen and asphalt processing, and now blue-hydrogen and blue-ammonia studies that will convert into vessels in a few years. Every one of those needs reaction, mixing and heat-transfer vessels.</p>

    <p>The same territory is filed as West Asia in the UN geoscheme and as the Middle East in every tendering document you will receive. The procurement language is GCC, and that is where the requirements live.</p>

    <p>What makes the region different is the gate. Large projects are procured through licensed EPC contractors against client-approved vendor lists. Saudi Aramco suppliers go through 9COM registration; ADNOC operates its own supplier qualification plus an In-Country Value programme that rewards local content; Saudi Arabia runs IKTVA along the same principle. An ASME U-stamp is the normal minimum for anything code-regulated. None of that is negotiable by price.</p>

    <div style="margin-top:24px;padding:20px;border-left:3px solid var(--copper);background:var(--gray-100);border-radius:0 var(--radius-lg) var(--radius-lg) 0;">
      <p style="margin:0;font-size:.95rem;"><strong>Where that leaves us, stated plainly:</strong> we do not hold an ASME U-stamp and we are not on the Aramco or ADNOC approved-vendor lists. We cannot be the code holder on a regulated GCC package. What we can be is the fabricator behind a qualified EPC &mdash; or the supplier of the non-regulated vessels inside the same plant: atmospheric storage, mixing and reagent preparation tanks, low-pressure process vessels, and replacement coils and agitators.</p>
    </div>

    <div class="applications-grid" style="margin-top:32px;">
      <div class="app-card">
        <div class="app-icon">&#128736;</div>
        <h3>Downstream Petrochemical</h3>
        <p>Reaction and heat-transfer vessels for lube blending, additives, resins and specialty chemicals. Mostly 316L and clad construction, 1&ndash;4 MPa, with a strong preference for API/ASME documentation and a client-approved inspection agency.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#127793;</div>
        <h3>Ammonia &amp; Urea Support Equipment</h3>
        <p>The synthesis loops belong to the licensor's proprietary equipment. Around them sit reagent preparation, condensate and mixing vessels &mdash; smaller, lower pressure, and open to competitive supply.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#128167;</div>
        <h3>Water, Desalination &amp; Dosing</h3>
        <p>Chemical dosing and mixing vessels, hypochlorite and coagulant preparation tanks. Low pressure but aggressive media and high ambient: the design drivers are material selection and exterior durability, not wall thickness.</p>
      </div>
      <div class="app-card">
        <div class="app-icon">&#9889;</div>
        <h3>Hydrogen &amp; Blue Ammonia Studies</h3>
        <p>Mostly FEED-stage today. Worth tracking, because the vessels convert to purchase orders two to three years after the study, and pre-qualification has to be done before then if we want to be on the list at all.</p>
      </div>
    </div>
  </div>
</section>

<!-- 2. TYPICAL PROJECTS -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Typical Project Types</p>
      <h2 class="section-title">What We Would Build in the Region</h2>
      <p class="section-desc">Project types we target &mdash; not installations we claim. Our documented delivery record is listed separately below, and it is short.</p>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "5,000&ndash;15,000 L hydrogenation and gas&ndash;liquid reactors, 3.5&ndash;7 MPa, below 300 &deg;C, S31603 + Q345R, jacketed or with internal coil",
  "Atmospheric and low-pressure process, mixing and reagent preparation vessels, 2,000&ndash;20,000 L, where code scope does not apply and delivery can move faster",
  "Heat-transfer equipment below 300 &deg;C with matched jacket or coil duty calculated against actual site cooling conditions",
  "Sour service with NACE MR0175-compatible material selection where H&#8322;S is present",
  "Desert-site package: blast and epoxy exterior system, UV-stable coatings, IP-rated instrument enclosures, sand-protected drive sealing",
  "Replacement parts: limpet coils, agitator assemblies, mechanical and magnetic seals for vessels already installed",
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
      <p class="section-desc">The same boundary we publish everywhere, because a supplier whose stated range changes with the customer is not one you can put in a schedule.</p>
    </div>
{envelope_table([
  ("Volume", "50 L &ndash; 20,000 L", "Above 20,000 L we decline unless it is a design-only scope"),
  ("Design pressure", "to 10 MPa above 30 L; to 20 MPa below 10 L", "Above 10 MPa at production size we decline"),
  ("Design temperature", "&minus;20 &deg;C to 350 &deg;C", "Above 350 &deg;C reviewed case by case"),
  ("Wetted material", "S30408, S31603, 2205 duplex, 904L, Hastelloy C-276, Monel, Titanium Gr.2, Zirconium", "Clad S31603 + Q345R where pressure governs"),
  ("Design code", "ASME VIII Div.1 (GB150 on request)", "No ASME U-stamp &mdash; we cannot be the code holder"),
  ("Sealing", "Packing / single mechanical / double mechanical / magnetic coupling", "Double mechanical with barrier fluid for toxic or volatile media"),
  ("Heat transfer", "Jacket, internal coil (2&ndash;6 layers), half-pipe limpet coil", "Air-cooled alternatives assessed for water-scarce sites"),
  ("Documentation", "EN 10204 3.1, RT/UT, 1.5&times; hydro test, dimensional report", "Third-party inspection by SGS / BV / T&Uuml;V on request"),
])}
  </div>
</section>

<!-- 4. CODES -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Codes &amp; Compliance</p>
      <h2 class="section-title">Three Separate Hurdles &mdash; Do Not Confuse Them</h2>
    </div>
    <ul class="feature-list feature-list-lg">
{bullet_list([
  "<strong>Design approval:</strong> ASME VIII Div.1 is the regional default. On regulated packages the stamp is held by the fabricator of record; if that is not us, our design can still sit behind a qualified code holder as an OEM supply.",
  "<strong>Customs conformity:</strong> Saudi Arabia requires a SABER certificate of conformity for regulated products through the SASO system; the UAE applies ESMA requirements. These are import gateways handled by the importer or its agent, and they run in parallel with &mdash; not instead of &mdash; the design approval.",
  "<strong>Vendor pre-qualification:</strong> the real barrier. Aramco 9COM, ADNOC supplier registration, IKTVA and ICV scoring. Getting on these lists is a months-long process that has to start before a project exists, not when an enquiry arrives.",
  "<strong>Inspection:</strong> client-nominated third-party inspection is normal. We host SGS, Bureau Veritas or T&Uuml;V at the works for witness of hydro test and dimensional checks, and issue the report set with the vessel.",
])}
    </ul>
  </div>
</section>

<!-- 5. LOGISTICS -->
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Logistics &amp; Site Conditions</p>
      <h2 class="section-title">Desert Delivery Realities</h2>
    </div>
{spec_grid([
  ("Loading ports", "Qingdao / Shanghai, FOB or CIF"),
  ("Transit", "Jebel Ali and Dammam 18&ndash;25 d; Hamad, Shuwaikh, Sohar 20&ndash;28 d"),
  ("Packing", "Wooden cradle, VCI film, sealed desiccant; sand and dust protection on open connections"),
  ("Origin", "China&ndash;GCC: no FTA with Saudi or UAE &mdash; budget the MFN duty"),
  ("Electrical", "380&ndash;415 V / 50 Hz; 60 Hz on request for specific clients"),
  ("Site climate", "45&ndash;52 &deg;C summer ambient, high UV, sand-laden air, scarce cooling water"),
  ("Construction calendar", "Summer midday work restrictions and Ramadan scheduling both extend site programmes"),
  ("Interior finish", "To Ra &le;0.4 &micro;m where process or client QA requires it"),
])}
  </div>
</section>

{record_box("We have no documented delivery in the GCC. The three records below are our entire verifiable export history, and we would rather show three real ones than imply a regional track record we do not have.")}

<!-- 7. FAQ -->
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Questions From The Region</p>
      <h2 class="section-title">Frequently Asked Questions</h2>
    </div>
    <div class="faq-item">
      <h3>{faq[0][0]}</h3>
      <p>{faq[0][1]}</p>
    </div>
    <div class="faq-item">
      <h3>{faq[1][0]}</h3>
      <p>{faq[1][1]}</p>
    </div>
    <div class="faq-item">
      <h3>{faq[2][0]}</h3>
      <p>{faq[2][1]}</p>
    </div>
    <div class="faq-item">
      <h3>{faq[3][0]}</h3>
      <p>{faq[3][1]}</p>
    </div>
    <div class="faq-item">
      <h3>{faq[4][0]}</h3>
      <p>{faq[4][1]}</p>
    </div>
  </div>
</section>

{related([
  ("Southeast Asia &mdash; Regional Page", "Oleochemicals, hydrometallurgy and biodiesel configurations.", "../markets/southeast-asia.html"),
  ("Hydrogenation Reactor", "Configurations, seals and coil options.", "../products/hydrogenation-reactor.html"),
  ("Pressure Vessel", "Design and fabrication scope, codes and documentation.", "../products/pressure-vessel.html"),
  ("Project Cases", "Vessel specifications from delivered orders.", "../cases.html"),
])}"""

cta = cta_block(
    "Working on a GCC Package?",
    "If your scope is non-regulated, or if a qualified EPC wants a fabricator behind it, send the medium, volume, design pressure and temperature. We will tell you within one exchange whether it is inside our range.")

page("middle-east",
     dict(
         title="Reactors for the GCC &amp; Middle East | WEIHAI ZHENGWEI",
         desc="Reactor supply for the GCC and the wider Middle East: downstream petrochemical, ammonia and urea support equipment, water treatment and hydrogen studies. 50L-20,000L, to 10 MPa, ASME VIII Div.1 design. Honest note on U-stamp and vendor pre-qualification.",
         kw="reactor supplier GCC, reactor supplier Middle East, reactor supplier West Asia, GCC approved vendor reactor, chemical reactor Saudi Arabia, pressure vessel UAE, hydrogenation reactor GCC, reactor manufacturer Gulf, ASME reactor supplier",
         og_title="Reactors for the GCC and the Middle East &mdash; Projects, Codes &amp; Vendor Qualification",
         og_desc="GCC and Middle East reactor configurations, the three compliance hurdles (design approval, customs conformity, vendor pre-qualification), and an honest capability boundary.",
         og_img="prod-industrial.webp",
         h1="Reactors for the GCC and the Middle East",
         lede="Downstream petrochemical, ammonia and urea support equipment, water treatment and hydrogen studies across the Gulf and the wider Middle East. Regional configurations, the compliance path that actually gates supply, and the boundary of what we can certify.",
         faq=faq, faq_schema=faq_schema(faq),
     ),
     [{"name": "Markets", "abs": "https://zhengweireactor.com/markets", "rel": "../markets.html"},
      {"name": "Middle East", "abs": None, "rel": None}],
     body, cta)

print("middle-east done")
