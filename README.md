# WEIHAI ZHENGWEI MACHINERY CO.,LTD — zhengweireactor.com

Static marketing site for a chemical reactor manufacturer. Hand-written HTML, no framework, no build step.

**Domain:** https://zhengweireactor.com
**Local repo:** `D:\zw`
**Deployment:** Cloudflare **Worker** `zwreactor`, deployed by Cloudflare Workers Builds Git integration on every push to `main`. Push → live in about 1–2 minutes.

> This is **not** Cloudflare Pages. The Worker serves the repository as static assets and parses `_redirects`. The old `.github/workflows/deploy.yml` (cloudflare/pages-action, deleted upstream) is gone.

---

## Two rules that apply to every page

A page is not finished until both are true:

1. **Layout** — reuse the existing components: `.header`, `.page-header`, `section` / `section-header` / `product-grid` / `specs-table` / `faq-item` / `cta`, and the four-column footer. No page gets its own CSS framework.
2. **Tracking** — every page carries the identical GTM and Clarity blocks; every thank-you page fires the same `generate_lead` conversion.

---

## Page inventory (69 HTML pages)

### Top level (16)

| File | Purpose |
|---|---|
| `index.html` | Homepage |
| `about.html` | Company, founder, quality philosophy |
| `services.html` | Services |
| `industries.html` | Industry hub |
| `markets.html` | Market hub — how the site is organised |
| `cases.html` | Case listing (11 real cases; regional pages moved to `/markets/`) |
| `articles.html` | Knowledge base hub |
| `certificates.html` | Certifications and licences |
| `contact.html` | Contact form |
| `inquiry.html` | Technical consultation / quote form (Web3Forms) |
| `thanks.html` | Post-submission page, fires `generate_lead` |
| `privacy-policy.html`, `terms.html` | Legal — footer links only, never in the navigation |
| `404.html` | Not found (noindex) |
| `sustainability.html` | Sustainability |
| `googled73e7083324f5755.html` | Google Search Console verification — do not edit or delete |

### Products (11)

`industrial-reactor`, `hydrogenation-reactor`, `non-ferrous-reactor`, `pilot-reactor`, `lab-reactor`, `lift-flip-reactor`, `reactor-system`, `heat-exchanger`, `storage-tank`, `pressure-vessel`, `nylon66-resin-reactor`

### Industries (6)

`agrochemical`, `chemical`, `ethanol-sugar`, `food`, `petrochemical`, `pharmaceutical`

`industries/ethanol-sugar` was added 2026-12-09 for the distillery, molasses and ethanol-plant ad cluster. It reuses the shared industry template, links to `cases/alcohol-distillation`, and is linked from the `industries.html` grid and `sitemap.xml`.

### Cases (11)

`petrochemical-hydrogenation`, `pesticide-hydrogenation`, `high-temperature-mesophase`, `polymerization`, `polyester-resin`, `hastelloy-reactor`, `high-pressure-tank`, `high-pressure-pipeline`, `pharma-api`, `food-grade`, `alcohol-distillation`

### Articles (11)

`batch-reactor-article`, `jacket-material-seal-guide`, `jacket-vs-coil-heat-transfer`, `magnetic-vs-packing-seal`, `material-selection-guide`, `hydrogenation-reactor-safety`, `hydrogenation-reactor-price`, `reactor-maintenance-guide`, `scale-up-reactor-process`, `stainless-steel-reactor-manufacturer`, `pharma-export-guide`

### Markets (7, English)

| Page | Scope |
|---|---|
| `markets/southeast-asia.html` | ASEAN: oleochemicals, nickel hydrometallurgy support vessels, biodiesel, fine chemicals |
| `markets/middle-east.html` | GCC and the wider Middle East — leads with **GCC**, the term buyers actually use |
| `markets/south-america.html` | Brazil sugar-ethanol, Argentina agrochemicals, Andean mining |
| `markets/kazakhstan.html` | Gas processing, refining support, fertiliser; EAC and the local-content route |
| `markets/russia.html` | Refining, petrochemical, fertiliser, metallurgy; EAC, sub-zero, rail |
| `markets/mexico.html` | Nearshoring corridor; states plainly where a US fabricator wins |
| `markets/vietnam-hydrogenation-reactor.html` | Product × country page for Vietnam |

Regional pages were migrated out of `cases/` on 2026-12-08 and replaced by 301s.

### Localised pages (7)

| Path | Language | Mirrors |
|---|---|---|
| `es/index.html`, `es/thanks.html` | Spanish | Homepage, thanks |
| `ru/index.html`, `ru/thanks.html` | Russian | Homepage, thanks |
| `es/markets/mexico.html` | Spanish | `markets/mexico` |
| `ru/markets/kazakhstan.html` | Russian | `markets/kazakhstan` |
| `ru/markets/russia.html` | Russian | `markets/russia` |

`es/` and `ru/` are Google Ads landing pages: self-contained, localised form labels, local-language thank-you page. Every localised page carries reciprocal `hreflang` with `x-default` pointing at the English version.

Product names in the nav and footer are deliberately **English** on the `es/` and `ru/` landing pages, and **localised** on the localised market pages.

---

## Technical setup

### Deployment mechanics

- Cloudflare serves **extensionless URLs**: `/markets/russia` reads `markets/russia.html`. A request to `/foo.html` is 307-redirected to `/foo`, so **canonicals and sitemap entries must never end in `.html`**.
- `_redirects` is parsed by the Worker and pinned to LF by `.gitattributes` (`_redirects -text`).
- 18 redirect rules: the six former regional case pages (`southeast-asia`, `middle-east`, `south-america`, `kazakhstan`, `mexico`, `russia`) 301 to `/markets/...`, covering the bare, `.html` and trailing-slash variants.

### Analytics and tracking

| Component | Where it lives | Notes |
|---|---|---|
| Google Tag Manager `GTM-KPMX873K` | Hardcoded, all 69 pages | Loader in `<head>`, `<noscript>` iframe in `<body>` |
| GA4 `G-J3QZHZ6D67` | **Inside the GTM container only** | The hardcoded `gtag.js` block was removed on 2026-12-08 — it was counting every page view twice |
| Google Ads `AW-18541590627` | Inside the GTM container | Conversion tracking lives here, not in the pages |
| Microsoft Clarity `zp4pd57n2j` | Hardcoded, all 69 pages | Not in GTM |
| `generate_lead` | `thanks`, `es/thanks`, `ru/thanks` | `dataLayer.push`, picked up by the GA4 tag in GTM; carries `form_type` from `?src=` |

Change tracking in **one** place. Do not re-add a hardcoded GA4 block. The removed block is snapshotted in `scripts/backup_ga4/ga4_blocks.json` if it ever has to be restored.

### SEO baseline

- Unique title and meta description on every page; titles kept under roughly 60 characters
- Self-referencing canonical everywhere; reciprocal `hreflang` for localised pairs
- JSON-LD: `Organization`, `Product`, `FAQPage`, `BreadcrumbList` as appropriate — validated on every page
- `<meta charset="utf-8">` is the **first child of `<head>`**; a charset declaration past the browser's 1,024-byte prescan window renders pages as mojibake when no charset header is sent
- `sitemap.xml`: 64 URLs, all extensionless
- Thank-you pages are `noindex`
- Privacy Policy and Terms & Conditions appear in the footer only

### File layout

```
D:\zw\
├── index.html … terms.html         top-level pages
├── markets.html                    market hub
├── sitemap.xml                     64 URLs, extensionless
├── robots.txt
├── _redirects                      18 rules, LF only
├── .gitattributes                  keeps _redirects LF
├── css/    style.css · pages.css · articles.css
├── js/     main.js
├── images/                         65 files, incl. images/cases/
├── products/ industries/ cases/ articles/ markets/
├── es/     index · thanks · markets/mexico
├── ru/     index · thanks · markets/{kazakhstan,russia}
└── scripts/                        page generators
```

### Generator scripts

Market and localised pages are generated — rerun the script instead of hand-editing the HTML:

| Script | Produces |
|---|---|
| `markets_lib.py` | Shared shell for the English `/markets/` pages |
| `build_sea.py`, `build_me.py`, `build_sa_kz.py`, `build_mx_ru.py`, `build_markets_index.py` | English market pages and `/markets.html` |
| `i18n_lib.py` | Shell for localised pages (path prefix, per-page language switch, product-name map) |
| `build_i18n.py` | `es/` and `ru/` landing pages + thanks |
| `build_markets_ru1.py`, `build_markets_ru2.py`, `build_markets_es.py` | Localised market pages |
| `migrate_markets.py`, `add_markets_nav.py` | One-off migration that created `/markets/` |
| `backup_ga4/ga4_blocks.json` | Snapshot of the removed hardcoded GA4 block, for rollback |

---

## Content conventions

- **The capability boundary is published, not implied.** 50–20,000 L; up to 10 MPa at production size, above that only lab and pilot units up to 30 L. Design temperature −20…350 °C, with 350–470 °C reviewed case by case (units have been delivered at 470 °C). No ASME U-stamp — the site never claims to hold a code on a regulated package.
- **Never write "certified" next to a code we are not certified to.** The only permitted forms are `ASME VIII Div.1 design basis`, `accepted under IBR Regulation 3(4)` (Indian projects, on `products/pressure-vessel` only) and `EN 10204 3.1` for material certificates. `ASME certified`, `IBR certified`, `IBR approved` and `PED`/`CE` are wrong and were removed site-wide on 2026-12-09. Keep ad copy, page copy and quotations on the same wording — a mismatch is caught in the customer's technical review.
- **Only documented deliveries are cited.** The verifiable export record is three shipments: `#220` and `#229` (2 L laboratory reactors, Singapore, 2020 and 2021) and `#203` (2,000 L food-grade vessel, Czech Republic, September 2020). Market pages say plainly when there has been no delivery in that market.
- **No fabricated structured data.** No `aggregateRating` without visible reviews behind it.
- Material grades are stated in both systems where it matters: `S30408 (AISI 304)`, `S31603 (AISI 316L)`, `09Г2С (≈Q345R)`.
- Brand logo is `zhengwei-logo.jpg` at 40 px in header and footer.

---

## Ad landing pages

Product and industry pages double as Google Ads landing pages, so each one has to actually contain what the ad copy promises. Since 2026-12-09 those pages carry, below the fold:

- a capacity table giving litres, m³ and **KL** side by side (buyers quote in all three)
- a drive / seal / agitator / bottom-outlet block including flameproof motor wording
- a standards and inspection block: ASME VIII Div.1 design basis, EN 10204 3.1, NDT extent, 1.5× hydrotest, witnessed FAT, third-party inspection
- for `/products/heat-exchanger`, the exchanger types actually built: shell and tube (fixed / U-tube / floating head), gasketed plate, double pipe, finned air-cooled, semi-coil, internal coil — plus a plain statement that graphite block units are **not** made here

Before a keyword list is written for a market, run the message-match audit: for every keyword, check that its own head terms appear on its assigned page. The script lives in the `reactor-cpc-keyword-table` skill (`scripts/lp_message_match.py`). India went from 28/85 matched to 82/85 by fixing pages, not by rewriting keywords.

Additions must stay **country-neutral in English** on shared pages — country-specific regulation wording belongs on the industry pages, which are ~85–100% single-market traffic.

---

## Working on the site

```bash
cd /d/zw
# edit, then
git add -A && git commit -m "…"
git push origin main          # triggers the Cloudflare deploy; live in 1–2 minutes
```

Push goes over HTTPS with the credential already stored in Windows Credential Manager. If a push returns `Recv failure: Connection was reset`, simply retry — the connection to github.com is intermittently reset from this network and it is **not** an authentication problem.
