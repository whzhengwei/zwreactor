# Deployment Guide — zhengweireactor.com

**Repo:** `github.com/whzhengwei/zwreactor` (branch `main`) · **Local root:** `D:\zw`
**Platform:** Cloudflare **Workers** (worker name `zwreactor`, account `Whzwmac@hotmail.com`)
**Domain:** https://zhengweireactor.com

---

## How deploy works (current, 2026-12)

There is **no manual upload and no Pages project**. Cloudflare **Workers Builds**
is Git-integrated to this repo:

```
git push origin main  →  Cloudflare Workers Builds runs  →  live in ~1–2 min
```

That's the entire deploy pipeline. Nothing else to do. The Worker's runtime
configuration (assets directory, 404 handling) lives in `wrangler.jsonc` at the
repo root — Workers Builds reads it on every build.

> History note: an older setup (Cloudflare Pages + manual zip upload, and a
> GitHub Actions job using `cloudflare/pages-action@v1`) was abandoned.
> `pages-action@v1` was deleted upstream and no Pages project was ever active.
> Do not recreate either path — if this doc and the dashboard ever disagree,
> the dashboard's Workers Builds Git integration is the truth.

## URL conventions

- Cloudflare serves the site **extensionless**: `/foo.html` → 307 → `/foo`.
- All `<link rel="canonical">`, sitemap URLs, and JSON-LD `@url` values are
  therefore **extensionless** (e.g. `https://zhengweireactor.com/cases/russia`).
  Keep it that way when adding pages.
- `sitemap.xml` lists all live pages; update it when adding/removing pages.
- `googled73e7083324f5755.html` = Google Search Console verification file —
  keep at site root; never add tracking code to it.

## Localized landing pages (`/es/`, `/ru/`)

Directory-style i18n — no subdomains. Spanish and Russian URLs use **localized
slugs**, never English ones (`/es/nosotros`, not `/es/about`):

| English | Spanish | Russian |
|---|---|---|
| `/about` | `/es/nosotros` | `/ru/o-kompanii` |
| `/certificates` | `/es/certificaciones` | `/ru/sertifikaty` |
| `/services` | `/es/servicios` | `/ru/uslugi` |
| `/industries` | `/es/sectores` | `/ru/otrasli` |
| `/markets` | `/es/mercados` | `/ru/rynki` |
| `/cases` | `/es/casos` | `/ru/proekty` |
| `/contact` | `/es/contacto` | `/ru/kontakty` |
| `/thanks` | `/es/gracias` | `/ru/spasibo` |
| `/privacy-policy` | `/es/privacidad` | `/ru/konfidentsialnost` |
| `/terms` | `/es/terminos` | `/ru/usloviya` |
| `/sustainability` | `/es/sostenibilidad` | `/ru/ustoychivoe-razvitie` |
| `/products/<en-slug>` | `/es/productos/<es-slug>` | `/ru/produktsiya/<ru-slug>` |
| `/solutions`, `/solutions/<en-slug>` | `/es/soluciones`, `/es/soluciones/<es-slug>` | `/ru/resheniya`, `/ru/resheniya/<ru-slug>` |
| `/articles`, `/articles/<en-slug>` | `/es/articulos`, `/es/articulos/<es-slug>` | `/ru/stati`, `/ru/stati/<ru-slug>` |
| `/markets/mexico` | `/es/mercados/mexico` | — |
| `/markets/russia`, `/markets/kazakhstan` | — | `/ru/rynki/rossiya`, `/ru/rynki/kazahstan` |

Page files and URL path match one-to-one (`es/nosotros.html` ↔ `/es/nosotros`).

### /solutions section (added 2026-12-17)

7 EN pages (`solutions.html` + 6 under `solutions/`) with full ES/RU sets:

| EN | ES | RU |
|---|---|---|
| `/solutions/hydrogenation` | `/es/soluciones/hidrogenacion` | `/ru/resheniya/gidrirovanie` |
| `/solutions/polymerization` | `/es/soluciones/polimerizacion` | `/ru/resheniya/polimerizatsiya` |
| `/solutions/api-intermediates` | `/es/soluciones/intermedios-api` | `/ru/resheniya/api-intermediaty` |
| `/solutions/fine-chemical` | `/es/soluciones/quimica-fina` | `/ru/resheniya/tonkaya-khimiya` |
| `/solutions/high-temperature` | `/es/soluciones/alta-temperatura` | `/ru/resheniya/vysokotemperaturnye` |
| `/solutions/solvent-recovery` | `/es/soluciones/recuperacion-disolventes` | `/ru/resheniya/rekuperatsiya-rastvoriteley` |

All 21 pages carry hreflang alternates, a lang-switch, a FAQPage + BreadcrumbList
JSON-LD block, and the standard GTM/Clarity blocks. Nav label is
`Solutions` / `Soluciones` / `Решения` (inserted after Industries in every page's
header and footer).



### Content sync rules (Vincent, 2026-12-17)

1. **EN → ES/RU is mandatory.** Any change to an English page (copy, numbers, links,
   structured data) is mirrored to the Spanish and Russian counterparts in the same
   commit. Never ask whether to sync — just do it.
2. **ES/RU → EN is NOT required.** Spanish and Russian may carry content that has no
   English counterpart (market-specific pages, local news, regional offers). Do not
   back-fill the English site because an ES/RU page has something new.
3. **Anchors stay inside their language.** EN pages link only to EN pages, ES to ES,
   RU to RU. The only cross-language references allowed are the
   `<link rel="alternate" hreflang=...>` tags and the header language switcher. Programmatic check: no `href` on an
   `es/` or `ru/` page may resolve to `articles/`, `products/`, `solutions/`, `cases/`
   or `industries/` (root-level English trees).
4. **No internal drawings on the public site** (Vincent, 2026-12-22). Cross-section
   diagrams of the magnetic drive, vessel structure drawings and PFD/P&ID samples
   stay off the website: they are production know-how and are not for external
   distribution. Pages describe the construction in words and parameter tables
   only. Do not add such a diagram to a page, a case study or an `images/` folder.
5. **We do not build glass-lined (MSGL) reactors.** Where a textbook decision flow lands on
   glass, point to what we do make: 316L / duplex 2205 / 904L / Hastelloy B2 & C-276 (solid
   or explosion-bonded clad on Q345R/316L) / Monel / titanium / zirconium. Say plainly that
   glass is outside our range — never recommend a glass-lined vessel as ours. (PTFE-lined
   mentions stay as they are — Vincent, 2026-12-17.)

**One contact page per language — no enquiry page in any localization.**
Rule (Vincent, 2026-12-12): every non-English language gets exactly one contact
page and nothing else. Its nav CTA may still be labelled "Cotización" / "Запрос"
/ "お問い合わせ", but it must resolve to that contact page.

| language | contact page | form key |
|---|---|---|
| en | `/contact` (+ the legacy 49-field `/inquiry`, kept intentionally) | own |
| es | `/es/contacto` | own |
| ru | `/ru/kontakty` | own |

When adding a language: copy the `es/` tree, create `<lang>/<contact-slug>` from
the contact body, point the nav CTA and every CTA at it, add the 301s for the
old enquiry URLs, and never publish a separate inquiry page. The English pair
`/contact` + `/inquiry` is a deliberate exception — leave it alone.

### How the ES / RU corporate pages are built

**The HTML files are the only source of truth.** There is no generator any more:
the `_i18n/` build folder was retired on 2026-12-14 and archived to
`E:/工作/zw_备份/_i18n_20261214.zip` (outside the repo). It had become a
liability — its `TRACK` regex stopped at `<!-- End Microsoft Clarity -->`, so a
re-run would have silently stripped anything placed after that marker.

When a nav, footer, tracking or body change has to reach all localized pages,
edit them with a script that rewrites the HTML in place (that is how the
enquiry→contact relink was done), then verify the block count per tree:

```bash
grep -lc 'G-J3QZHZ6D67' $(find . -name '*.html' -not -path './.git/*')  # one per page
grep -rc 'hs-script-loader' --include=*.html . | grep -v ':0' || echo 'no HubSpot tag left'
```

The HubSpot embed snippet was removed from every page on 2026-12-22 by
Vincent's instruction; the CRM is driven through the HubSpot API, not through a
site script. Do not re-add `hs-script-loader`.
### URL migrations must carry 301s

Cloudflare Workers static assets read `/ _redirects` from the site root (301/302/307/308,
splats, ≤2,100 rules). Every slug change so far is recorded there — when renaming a
localized page, append the old URL (extensionless, `.html` and trailing-slash forms)
before pushing, otherwise the indexed URL 404s.

### Two older mechanisms — do not run them

- `scripts/build_lp.py` / `scripts/build_i18n.py` would regenerate `es/index.html`,
  `es/thanks.html` and the product pages with the **old English slugs** and put the
  landing-page form back. The ES/RU tree is hand-maintained now; treat those scripts
  as history only.
- `scripts/check_lp.py` asserts the old absolute-asset-path/`/es/products/...` rules —
  it will fail against the current tree.

## Post-push self-check

`.github/workflows/site-check.yml` runs after every push: waits for the
Cloudflare deploy, then crawls every sitemap URL and asserts 200.
Watch it in GitHub → Actions; a red run means a page 404'd after deploy.

## 404 handling

`404.html` is wired through **`wrangler.jsonc`** (added 2026-12-22):

```jsonc
{
  "name": "zwreactor",
  "compatibility_date": "2026-12-22",
  "assets": { "directory": ".", "not_found_handling": "404-page" }
}
```

`not_found_handling: "404-page"` makes Static Assets answer any unmatched path
with the nearest `404.html` **and HTTP status 404** (before this, unknown URLs
returned 404 with an empty body). `html_handling` is deliberately left at its
default (`auto-trailing-slash`): `/foo.html` keeps 307-redirecting to `/foo`,
which is what canonicals and the sitemap depend on. Do not set
`single-page-application` — that would answer unknown URLs with `200` +
`index.html` and create soft-404s across the whole site.

`.assetsignore` (same syntax as `.gitignore`) keeps repository-only files out of
the public asset tree: `scripts/`, `docs/`, `README.md`, `DEPLOY.md`,
`PRODUCTION_SUMMARY.md`, `.github/`, `wrangler.jsonc`. Before it existed the
whole repo root was public (`/README.md`, `/DEPLOY.md`,
`/scripts/build_markets_index.py` all returned 200). Never list `_redirects`
there — it has to be read at build time or the redirect rules stop working.

Both files are validated locally with `npx wrangler deploy --dry-run` before a
push; a Workers Builds failure never takes the live site down (the previous
version keeps serving), and the fix is a `git revert` + push.

## Forms (Web3Forms)

- `contact.html` and `inquiry.html` POST to `https://api.web3forms.com/submit`.
- Each page carries its own `access_key` in a `<input type="hidden">` —
  don't copy keys into this doc or any other repo file.
- Submissions land in `zwxsb-1@whzhengweihj.com`.

## Analytics

- GTM container `GTM-KPMX873K` + GA4 `G-J3QZHZ6D67` — full standard snippet
  (JS loader **and** noscript iframe) on every content page.
  When adding a new page, copy the whole `<!-- Google Tag Manager -->` block
  and the GA4 block from any existing page head.
- `js/events.js` is loaded right after `js/main.js` on every page. It fires the
  interaction events — `click_whatsapp`, `click_email`, `click_phone`,
  `download_catalog`, `upload_drawing` — straight to GA4 with
  `send_page_view: false` (so pageviews are not double-counted) and mirrors each
  one into the GTM `dataLayer` as `event`. Add GTM triggers for those names if
  they should also reach Ads; no per-page code is needed.
- Outbound links that are meant to be measured: `https://wa.me/8613562139566`
  (contact pages + home CTA), `mailto:` addresses, `tel:+8613562139566`.
  Never write the phone number as `tel:+8613562139566` — a masked number in an
  href is a dead link.

## Local dev / QA

```bash
cd D:\zw && python -m http.server 8765
```

- `articles/*.html` use LF line endings; root-level pages use CRLF — when
  editing article pages in bulk, preserve each file's own line endings.
- Pushes from this machine need the Windows credential-manager prompt:
  run `git push` in a foreground terminal (background / no-TTY fails).

## Related files

- `README.md` — site overview and file structure
- `.github/workflows/site-check.yml` — post-push sitemap crawler
