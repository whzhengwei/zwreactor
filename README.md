# WEIHAI ZHENGWEI MACHINERY EQUIPMENT CO.,LTD — zhengweireactor.com

Static marketing site for a chemical reactor manufacturer. Hand-written HTML, no framework, no build step.

**Domain:** https://zhengweireactor.com
**Local repo:** `D:\zw`
**Deployment:** Cloudflare **Worker** `zwreactor`, deployed by Cloudflare Workers Builds Git integration on every push to `main`. Push → live in about 1–2 minutes.

> This is **not** Cloudflare Pages. The Worker serves the repository as static assets and parses `_redirects`. The old `.github/workflows/deploy.yml` (cloudflare/pages-action, deleted upstream) is gone.

See **`DEPLOY.md`** for the full localised-slug map, the retired `_i18n/` history and the content sync rules.

---

## Rules that apply to every page

A page is not finished until all of these are true:

1. **Layout** — reuse the existing components: `.header`, `.page-header`, `section` / `section-header` / `product-grid` / `specs-table` / `faq-item` / `cta`, and the four-column footer. No page gets its own CSS framework. Article pages use `css/articles.css` (`.container > header`, `article`, `.faq-item`, `.formula-box`, `.rule`, `.checklist`, `.decision-tree`, `.forum-quote`, `.source-list`).
2. **Tracking** — every page carries the identical GTM (`GTM-KPMX873K`) and Clarity (`zp4pd57n2j`) blocks plus the HubSpot loader; every thank-you page fires the same `generate_lead` conversion. GA4 lives **inside the GTM container only** — never add a hardcoded `gtag.js` block (0 pages have one).
3. **Language** — every English page that has Spanish/Russian counterparts carries 3-way `hreflang` (`en` / `es` / `ru` / `x-default`) **and** the header language switch (`EN | ES | RU`). All in-body anchors stay inside their own language (EN → EN, ES → ES, RU → RU); the only cross-language references allowed are the `hreflang` tags and the language switch.
4. **Words** — capability boundary and claim wording per "Content conventions" below. No glass-lined.

---

## Page inventory (199 HTML files: 198 content pages + 1 verification file)

### Top level (16)

| File | Purpose |
|---|---|
| `index.html` | Homepage |
| `about.html` | Company, founder, quality philosophy |
| `services.html` | Services |
| `industries.html` | Industry hub |
| `markets.html` | Market hub — how the site is organised |
| `cases.html` | Case listing (11 real cases) |
| `solutions.html` | Solutions hub (6 process lines) — added 2026-12-17 |
| `articles.html` | Knowledge hub: 13 Selection Guides + 13 reference articles |
| `certificates.html` | Certifications and licences |
| `contact.html` | Contact form |
| `inquiry.html` | Technical consultation / quote form (Web3Forms, EN only by design) |
| `thanks.html` | Post-submission page, fires `generate_lead` |
| `privacy-policy.html`, `terms.html` | Legal — footer links only, never in the navigation |
| `404.html` | Not found (noindex) |
| `sustainability.html` | Sustainability |
| `googled73e7083324f5755.html` | Google Search Console verification — do not edit or delete |

### Products (11)

`industrial-reactor`, `hydrogenation-reactor`, `non-ferrous-reactor`, `pilot-reactor`, `lab-reactor`, `lift-flip-reactor`, `reactor-system`, `heat-exchanger`, `storage-tank`, `pressure-vessel`, `nylon66-resin-reactor`

Localised: 10 each under `es/productos/` and `ru/produktsiya/` (no Nylon 66 equivalent).

### Industries (6)

`agrochemical`, `chemical`, `ethanol-sugar`, `food`, `petrochemical`, `pharmaceutical`

### Cases (11)

`petrochemical-hydrogenation`, `pesticide-hydrogenation`, `high-temperature-mesophase`, `polymerization`, `polyester-resin`, `hastelloy-reactor`, `high-pressure-tank`, `high-pressure-pipeline`, `pharma-api`, `food-grade`, `alcohol-distillation`

### Solutions — 6 process lines (added 2026-12-17)

`solutions/hydrogenation`, `polymerization`, `api-intermediates`, `fine-chemical`, `high-temperature`, `solvent-recovery`, plus the hub `solutions.html`. Each page: intro → where it goes wrong → line step by step → scope of supply (incl. "not in scope") → sizing guide table → wrong-fit cards → key parameters → delivery & acceptance → reference record → FAQ (7) → related.

| EN | ES | RU |
|---|---|---|
| `/solutions/hydrogenation` | `/es/soluciones/hidrogenacion` | `/ru/resheniya/gidrirovanie` |
| `/solutions/polymerization` | `/es/soluciones/polimerizacion` | `/ru/resheniya/polimerizatsiya` |
| `/solutions/api-intermediates` | `/es/soluciones/intermedios-api` | `/ru/resheniya/api-intermediaty` |
| `/solutions/fine-chemical` | `/es/soluciones/quimica-fina` | `/ru/resheniya/tonkaya-khimiya` |
| `/solutions/high-temperature` | `/es/soluciones/alta-temperatura` | `/ru/resheniya/vysokotemperaturnye` |
| `/solutions/solvent-recovery` | `/es/soluciones/recuperacion-disolventes` | `/ru/resheniya/rekuperatsiya-rastvoriteley` |
| `/solutions` | `/es/soluciones` | `/ru/resheniya` |

21 pages, all with hreflang alternates + language switch + FAQPage + BreadcrumbList JSON-LD. Nav label: `Solutions` / `Soluciones` / `Решения`, inserted after Industries in header and footer.

### Articles — 26 EN, 26 ES, 26 RU

**13 Selection Guides** (added 2026-12-17, `Article` + `BreadcrumbList` + `FAQPage` JSON-LD on every one):

| EN `articles/<slug>` | ES `es/articulos/<slug>` | RU `ru/stati/<slug>` |
|---|---|---|
| reactor-type-selection-guide | guia-seleccion-tipo-reactor | gid-vybora-tipa-reaktora |
| agitator-selection-guide | guia-seleccion-agitador | gid-vybora-meshalki |
| reactor-heat-transfer-sizing-guide | guia-dimensionado-transferencia-calor | gid-rascheta-teploobmena-reaktora |
| reactor-seal-selection-guide | guia-seleccion-sellado-eje-reactor | gid-vybora-uplotneniya-vala |
| hydrogenation-reactor-selection-guide | guia-seleccion-reactor-hidrogenacion | gid-vybora-reaktora-gidrirovaniya |
| polymerization-reactor-selection-guide | guia-seleccion-reactor-polimerizacion | gid-vybora-reaktora-polimerizatsii |
| api-reactor-selection-guide | guia-seleccion-reactor-api | gid-vybora-reaktora-api |
| chloride-service-material-selection | seleccion-material-servicio-cloruros | vybor-materiala-dlya-hloridnyh-sred |
| high-temperature-reactor-selection-guide | guia-seleccion-reactor-alta-temperatura | gid-vybora-vysokotemperaturnogo-reaktora |
| solvent-recovery-selection-guide | guia-seleccion-recuperacion-disolventes | gid-vybora-sistemy-rekuperatsii |
| reactor-data-sheet-guide | guia-hoja-datos-reactor | gid-po-oprosnomu-listu-reaktora |
| reactor-volume-sizing-guide | guia-dimensionado-volumen-reactor | gid-rascheta-obyoma-reaktora |
| reactor-inspection-documentation-guide | guia-inspeccion-documentacion-reactor | gid-priyomki-i-dokumentatsii-reaktora |

**13 reference articles** (written 2026-12-14, translated 2026-12-17):

| EN | ES | RU |
|---|---|---|
| batch-reactor-article | guia-reactor-intermitente | gid-po-periodicheskomu-reaktoru |
| hydrogenation-reactor-price | precio-reactor-hidrogenacion | tsena-reaktora-gidrirovaniya |
| hydrogenation-reactor-safety | seguridad-reactor-hidrogenacion | bezopasnost-reaktora-gidrirovaniya |
| jacket-vs-coil-heat-transfer | camisa-vs-serpentin-transferencia-calor | rubashka-protiv-zmeevika-teploobmen |
| magnetic-coupling-vs-mechanical-seal | acoplamiento-magnetico-vs-sello-mecanico | magnitnaya-mufta-protiv-tortsovogo-uplotneniya |
| magnetic-vs-packing-seal | acoplamiento-magnetico-vs-prensaestopas | magnitnaya-mufta-protiv-nabivki |
| material-selection-guide | guia-seleccion-materiales-reactor | gid-po-vyboru-materialov-reaktora |
| pharma-export-guide | guia-exportacion-farmaceutica-reactores | gid-po-postavke-reaktorov-dlya-farmatsevtiki |
| premium-vs-factory-direct-reactors | reactores-premium-vs-fabrica-directa | premium-ili-pryamye-postavki-reaktorov |
| reactor-maintenance-guide | guia-mantenimiento-reactor | gid-po-obsluzhivaniyu-reaktora |
| scale-up-reactor-process | guia-escalado-proceso-reactor | gid-po-masshtabirovaniyu-reaktora |
| stainless-steel-reactor-manufacturer | guia-fabricante-reactor-inoxidable | gid-po-vyboru-izgotovitelya-reaktorov |
| jacket-material-seal-guide | guia-camisa-material-sellado | gid-po-rubashke-materialam-uplotneniyu |

Hubs: `articles.html`, `es/articulos.html`, `ru/stati.html` — each lists 26 cards in two grids (Selection Guides + reference articles), and are the footer "Knowledge Base / Base de conocimiento / База знаний" target.

### Markets (7, English)

`southeast-asia`, `middle-east`, `south-america`, `kazakhstan`, `russia`, `mexico`, `vietnam-hydrogenation-reactor` (`markets.html` is the hub).

### Localised trees — `es/` (57 files) and `ru/` (58 files)

Root files (`es/`): `index`, `nosotros`, `certificaciones`, `servicios`, `sectores`, `mercados`, `casos`, `soluciones` (hub), `articulos` (hub), `contacto`, `gracias`, `privacidad`, `terminos`, `sostenibilidad`
Root files (`ru/`): `index`, `o-kompanii`, `sertifikaty`, `uslugi`, `otrasli`, `rynki`, `proekty`, `resheniya` (hub), `stati` (hub), `kontakty`, `spasibo`, `konfidentsialnost`, `usloviya`, `ustoychivoe-razvitie`

Sub-directories:

| Path | Count | Note |
|---|---|---|
| `es/productos/` · `ru/produktsiya/` | 10 · 10 | product pages, localised slugs |
| `es/soluciones/` · `ru/resheniya/` | 6 · 6 | process lines |
| `es/articulos/` · `ru/stati/` | 26 · 26 | articles |
| `es/mercados/` · `ru/rynki/` | 1 (`mexico`) · 2 (`rossiya`, `kazahstan`) | market pages |

Localised pages are written by hand (see DEPLOY.md: the old `_i18n/` generator was retired 2026-12-14; HTML is the source of truth). Each carries the localised contact page as its only conversion target — **one contact page per language, no inquiry page** (`/es/contacto`, `/ru/kontakty`; English keeps both `/contact` and `/inquiry` by design).

---

## Technical setup

### Deployment mechanics

- Cloudflare serves **extensionless URLs**: `/markets/russia` reads `markets/russia.html`. A request to `/foo.html` is 307-redirected to `/foo`, so **canonicals and sitemap entries must never end in `.html`**.
- `_redirects` is parsed by the Worker and pinned to LF by `.gitattributes` (`_redirects -text`).
- `_redirects` currently holds 99 rules: the 18 former regional-case 301s to `/markets/...`, plus the post-i18n slug moves (`/es/products/...` → `/es/productos/...`, `/es/thanks` → `/es/gracias`, `/es/inquiry` → `/es/contacto`, and the RU equivalents), each covering bare / `.html` / trailing-slash forms.

### Analytics and tracking

| Component | Where it lives | Notes |
|---|---|---|
| Google Tag Manager `GTM-KPMX873K` | Hardcoded, all pages | Loader in `<head>`, `<noscript>` iframe immediately after `<body>` |
| GA4 `G-J3QZHZ6D67` | **Inside the GTM container only** | No hardcoded `gtag.js` anywhere; the removed block is snapshotted in `scripts/backup_ga4/ga4_blocks.json` |
| Google Ads `AW-18541590627` | Inside the GTM container | Conversion tracking lives here, not in the pages |
| Microsoft Clarity `zp4pd57n2j` | Hardcoded, all pages | Not in GTM |
| HubSpot | Hardcoded, 198 / 198 content pages | `//js-na2.hs-scripts.com/247663942.js`, `async defer`, placed before `</head>` |
| `generate_lead` | `thanks`, `es/gracias`, `ru/spasibo` | `dataLayer.push`, picked up by the GA4 tag in GTM; carries `form_type` from `?src=` |

Change tracking in **one** place. Do not re-add a hardcoded GA4 block.

### SEO baseline

- Unique title and meta description on every page; one `<h1>` per page; one `<main id="main">` per page; canonical in `<head>`
- **`hreflang` alternates on 175 pages** (3-way `en`/`es`/`ru`/`x-default` on the 168 trilingual pages — homepages, corporate pages, products, solutions, industries, articles (26 EN + 26 ES + 26 RU + 3 hubs), cases, cases hub, articles hub; 2-way on the MX/KZ/RU market pairs; `inquiry` has 2)
- Header **language switch** on 153 pages (all pages that have translations)
- JSON-LD: `Organization`, `Product`, `FAQPage`, `BreadcrumbList`, `Article`, `CollectionPage` as appropriate — validated on every page
- `<meta charset="utf-8">` is the **first child of `<head>`**; a charset declaration past the browser's 1,024-byte prescan window renders pages as mojibake
- `<meta name="description">` / `twitter:description` closed cleanly, no stray `>`
- **`sitemap.xml`: 194 URLs** (all extensionless; 198 content pages minus the 4 noindex pages: `404`, `thanks`, `es/gracias`, `ru/spasibo`), with **573 `xhtml:link` alternate entries**; guide/article/hub/solution groups carry the full `en`/`es`/`ru`/`x-default` set. `lastmod` refreshed 2026-12-17 for pages changed that day
- **`llms.txt`** (132 lines, 82 internal links): key facts, Products, Industries, Solutions, Case Studies, Technical Articles, Selection Guides, Markets, Company, Languages (ES/RU hubs), Optional
- Thank-you pages, 404 are `noindex`
- Privacy Policy and Terms & Conditions appear in the footer only

### File layout

```
D:\zw\
├── index.html … terms.html         top-level pages (16 incl. solutions.html, articles.html, 404.html)
├── sitemap.xml                     194 URLs, 573 xhtml:link alternates
├── robots.txt
├── llms.txt                        132 lines, 82 links
├── _redirects                      99 rules, LF only
├── .gitattributes                  keeps _redirects LF
├── css/    style.css · pages.css · articles.css
├── js/     main.js
├── images/                         75 files, incl. images/cases/
├── products/ industries/ cases/ markets/ solutions/ articles/
├── es/     index·nosotros·certificaciones·servicios·sectores·mercados·casos·soluciones·articulos·contacto·gracias·privacidad·terminos·sostenibilidad
│           productos/ (10) · soluciones/ (6) · articulos/ (26) · mercados/mexico
├── ru/     index·o-kompanii·sertifikaty·uslugi·otrasli·rynki·proekty·resheniya·stati·kontakty·spasibo·konfidentsialnost·usloviya·ustoychivoe-razvitie
│           produktsiya/ (10) · resheniya/ (6) · stati/ (26) · rynki/{rossiya,kazahstan}
└── scripts/                        legacy generators (see below)
```

### Generator scripts

The `/markets/` pages are generated — rerun the script instead of hand-editing:

| Script | Produces |
|---|---|
| `markets_lib.py` | Shared shell for the English `/markets/` pages |
| `build_sea.py`, `build_me.py`, `build_sa_kz.py`, `build_mx_ru.py`, `build_markets_index.py` | English market pages and `/markets.html` |
| `build_markets_es.py`, `build_markets_ru1.py`, `build_markets_ru2.py` | Localised market pages |

Everything under `es/`, `ru/`, `solutions/`, `articles/` was produced by one-off scripts (kept in the Hermes scratch folder, `D:/Hermes/cache/scratch/zw_guides/` and `.../zw_solutions/`) or written by hand; after landing, **the HTML files are the source of truth**. `scripts/build_i18n*.py`, `i18n_lib.py`, `i18n_sitemap.py` are historical — do not re-run them over current pages. `check_lp.py` / `build_lp.py` are the landing-page message-match helpers.

A site-wide audit script (`site_audit.py`, same scratch folder) checks: html5lib parse, one `<main>` / one `<h1>`, canonical in head, JSON-LD parse, relative links, `html lang`, hreflang reciprocity, language switch presence, hub card counts, sitemap ↔ canonical mapping, duplicate titles/descriptions, `og:image` presence. Re-run it after structural edits.

---

## Content conventions

- **The capability boundary is published, not implied.** 1 L – 50,000 L; up to 10 MPa at production size, above that only lab and pilot autoclaves up to 30 L. Design temperature −20…350 °C, with 350–470 °C reviewed case by case (units have been delivered at 470 °C). **No ASME U-stamp.**
- **Never write "certified" next to a code we are not certified to.** Permitted forms: `ASME VIII Div.1 design basis`, `accepted under IBR Regulation 3(4)` (Indian projects, `products/pressure-vessel` only), `EN 10204 3.1` for material certificates. `ASME certified`, `IBR certified`, `IBR approved`, `PED`/`CE` are wrong. Also the only permitted certification line is `Pressure Vessel Manufacturing License Class I, II & III (China, since 2013)`.
- **No glass-lined (MSGL) reactors.** Where a comparison or decision tree lands on glass, point to what we build: 316L / duplex 2205 / 904L / Hastelloy B2 & C-276 (solid or explosion-bonded clad on Q345R/316L) / Monel / titanium / zirconium — state plainly that glass is outside our range. (PTFE-lined mentions stay — they are deliberate.)
- **Only documented deliveries are cited** (2,000 L API India; 2,000 L × 5 MPa petrochemical hydrogenation; 5,000 L × 2 at 7 MPa pesticide hydrogenation; 15,000 L × 4 at 470 °C/2.5 MPa mesophase; 10,000 L epoxy resin; Hastelloy C-276/B2; polyester line; alcohol distillation; etc. per the case pages). No invented customer names.
- **No fabricated structured data.** No `aggregateRating` without visible reviews behind it.
- Material grades stated in both systems where it matters: `S30408 (AISI 304)`, `S31603 (AISI 316L)`, `09Г2С (≈Q345R)`.
- Brand logo is `zhengwei-logo.jpg`, 40 px in header and footer.
- Hydrostatic test wording: **1.5× design pressure** (witnessed); NDT per code; `EN 10204 3.1` traceability.

---

## Content sync rules (Vincent, 2026-12-17 — also in DEPLOY.md)

1. **EN → ES/RU is mandatory.** Any change to an English page (copy, numbers, links, structured data) is mirrored to the Spanish and Russian counterparts in the same commit. Never ask whether to sync.
2. **ES/RU → EN is not required.** Spanish/Russian may carry content that has no English counterpart; do not back-fill English because an ES/RU page has something new.
3. **Anchors stay inside their language.** EN → EN, ES → ES, RU → RU. Only `hreflang` alternates and the header language switch cross languages.
4. **No glass-lined claims** (see Content conventions).

Compliance check: no `href` on an `es/` or `ru/` page may resolve to the English trees (`articles/`, `products/`, `solutions/`, `cases/`, `industries/`) other than the language switch, and vice versa.

---

## Ad landing pages

Product and industry pages double as Google Ads landing pages, so each one actually contains what the ad copy promises: a capacity table (litres / m³ / KL), a drive / seal / agitator / bottom-outlet block with flameproof wording, a standards and inspection block (ASME VIII Div.1 design basis, EN 10204 3.1, NDT extent, 1.5× hydrotest, witnessed FAT, third-party inspection); `/products/heat-exchanger` lists the exchanger types actually built and states that graphite block units are not made here.

Before a keyword list is written for a market, run the message-match audit: for every keyword, check that its head terms appear on its assigned page (script in the `reactor-cpc-keyword-table` skill, `scripts/lp_message_match.py`). Additions must stay **country-neutral in English** on shared pages; country-specific regulation wording belongs on the industry pages.

---

## Working on the site

```bash
cd /d/zw
# edit, then
git add -A && git commit -m "…"
GCM_INTERACTIVE=never git -c credential.helper= -c credential.helper=manager push origin main
# triggers the Cloudflare deploy; live in 1–2 minutes
```

Push goes over HTTPS with the credential already stored in Windows Credential Manager. **The repo sets `credential.helper=helper-selector` locally**, which hangs on push — always pass `-c credential.helper= -c credential.helper=manager` (clear the list first, then manager). If a push still returns `Recv failure: Connection was reset`, retry — the connection to github.com is intermittently reset from this network and it is **not** an authentication problem.

After a structural change, re-run the audit (see Generator scripts) and confirm the live page (`curl -s https://zhengweireactor.com/...`) before calling it done.
