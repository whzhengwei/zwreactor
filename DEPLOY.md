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

That's the entire deploy pipeline. Nothing else to do.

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

Directory-style i18n — no subdomains. One page per locale, generated, never hand-edited:

| URL | File | Role |
|---|---|---|
| `/` | `index.html` | English entry (canonical for the triad) |
| `/es/` | `es/index.html` | Spanish Google-Ads landing page |
| `/ru/` | `ru/index.html` | Russian Google-Ads landing page |
| `/es/thanks`, `/ru/thanks` | `es/thanks.html`, `ru/thanks.html` | localized thank-you + conversion event |

Rebuild after editing copy:

```bash
python scripts/build_lp.py      # regenerates es/ ru/ + refreshes homepage hreflang
python scripts/i18n_sitemap.py  # (only for the full-site variant, not used today)
```

Rules these pages must keep (checked by `scripts/check_lp.py`):

- `<html lang="es|ru">`, absolute asset paths (`/css/`, `/images/`) — relative paths
  break under `/es/...` depth.
- `rel=canonical` points at **itself** (`/es/`), never at the English page.
- Every page of the triad carries the same four `hreflang` links
  (en / es / ru / x-default→English). One-sided hreflang is ignored by Google.
- Nav language switcher (`EN ES RU`) with `aria-current` on the active one.
- Forms post to Web3Forms and redirect to `/es/thanks` / `/ru/thanks`; GTM conversion
  wiring is documented in `docs/GTM-ES-RU-conversion.md`.

Full-site localization (57 pages × 2 locales) is already translated and cached in
`scripts/i18n_cache/{es,ru}.json`; run `python scripts/i18n_build.py build` when the
whole site should go multilingual.

## Post-push self-check

`.github/workflows/site-check.yml` runs after every push: waits for the
Cloudflare deploy, then crawls every sitemap URL and asserts 200.
Watch it in GitHub → Actions; a red run means a page 404'd after deploy.

## 404 handling (known gap)

`404.html` exists in the repo, but unknown paths currently return status 404
with an **empty body** — the custom 404 wiring lives on the Cloudflare side
(Workers static-assets `notFound` response setting), not in this repo.
Until it's wired in the dashboard, missing URLs show a blank 404.

## Forms (Web3Forms)

- `contact.html` and `inquiry.html` POST to `https://api.web3forms.com/submit`.
- Each page carries its own `access_key` in a `<input type="hidden">` —
  don't copy keys into this doc or any other repo file.
- Submissions land in `zwxsb-1@whzhengweihj.com`.

## Analytics

- GTM container `GTM-KPMX873K` + GA4 `G-J3QZHZ6D67` — full standard snippet
  (JS loader **and** noscript iframe) on all 58 content pages.
  When adding a new page, copy the whole `<!-- Google Tag Manager -->` block
  and the GA4 block from any existing page head.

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
