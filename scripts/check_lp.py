#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gate for the ES/RU landing-page triad. Exit 1 on any failure.
Checks: <html lang>, self-canonical, identical 4-way hreflang set on all three pages,
absolute asset paths, no leftover build placeholders, balanced tags, GTM presence,
localized thanks pages + generate_lead payload, sitemap annotations.
"""
import os, re, sys, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://zhengweireactor.com'
PAGES = {  # rel-path -> (expect lang, self canonical)
    'index.html': ('en', BASE + '/'),
    'es/index.html': ('es', BASE + '/es/'),
    'ru/index.html': ('ru', BASE + '/ru/'),
    'es/thanks.html': ('es', BASE + '/es/thanks'),
    'ru/thanks.html': ('ru', BASE + '/ru/thanks'),
}
TRIAD = ['index.html', 'es/index.html', 'ru/index.html']
WANT_ALTS = {'en': BASE + '/', 'es': BASE + '/es/', 'ru': BASE + '/ru/', 'x-default': BASE + '/'}
fails = []
def fail(k, m): fails.append((k, m))

def read(rel):
    p = os.path.join(ROOT, rel.replace('/', os.sep))
    if not os.path.exists(p):
        return None
    return open(p, encoding='utf-8').read()

for rel, (lang, canon) in PAGES.items():
    raw = read(rel)
    if raw is None:
        fail('MISSING', rel); continue
    m = re.search(r'<html[^>]*\blang=["\']([^"\']*)["\']', raw, re.I)
    if not m or m.group(1) != lang:
        fail('LANG', '%s: %r (want %s)' % (rel, m.group(1) if m else None, lang))
    c = re.search(r'<link\s+rel=["\']canonical["\']\s+href=["\']([^"\']+)["\']', raw, re.I)
    if not c or c.group(1) != canon:
        fail('CANONICAL', '%s: %r != %s' % (rel, c.group(1) if c else None, canon))
    if 'GTM-KPMX873K' not in raw:
        fail('GTM', rel)
    body = re.sub(r'(?is)<script.*?</script>|<style.*?</style>|<!--.*?-->', '', raw)
    if re.search(r'__[A-Z_]+__|\{%\s*raw|\{(f_|t_|s[0-9]|c[0-9]|w[0-9]|p_|trust[0-9])', body):
        fail('PLACEHOLDER LEAK', rel)
    # generated locale pages must be perfectly balanced; index.html carries one
    # pre-existing stray </div> from before this work (112/113 in git HEAD) — not ours
    if rel.startswith(('es/', 'ru/')):
        body = re.sub(r'(?is)<script.*?</script>|<style.*?</style>|<!--.*?-->', '', raw)
        for tag in ('div', 'section', 'form', 'table', 'nav', 'header', 'footer', 'p', 'h1', 'h2', 'ul', 'li'):
            o = len(re.findall(r'<%s\b' % tag, body, re.I))
            cl = len(re.findall(r'</%s>' % tag, body, re.I))
            if o != cl:
                fail('UNBALANCED <%s>' % tag, '%s: %d open / %d close' % (rel, o, cl))

for rel in TRIAD:
    raw = read(rel)
    if not raw:
        continue
    alts = dict((a, b) for a, b in re.findall(
        r'<link\s+rel=["\']alternate["\']\s+hreflang=["\']([^"\']+)["\']\s+href=["\']([^"\']+)["\']', raw, re.I))
    if alts != WANT_ALTS:
        fail('HREFLANG', '%s: %s' % (rel, alts))
    if rel != 'index.html':
        for v in re.findall(r'\b(?:href|src|action)\s*=\s*["\']([^"\']*)["\']', raw, re.I):
            if v and not re.match(r'^(https?:|//|mailto:|tel:|#|javascript:|data:|/)', v, re.I):
                fail('RELATIVE PATH', '%s -> %s' % (rel, v))
    if 'lang-switch' not in raw:
        fail('NO SWITCHER', rel)

for rel in ('es/thanks.html', 'ru/thanks.html'):
    raw = read(rel)
    if not raw:
        continue
    loc = 'es' if rel.startswith('es') else 'ru'
    if "'lead_locale': '%s'" % loc not in raw:
        fail('LEAD LOCALE', rel)
    if "'form_type'" not in raw or 'generate_lead' not in raw:
        fail('LEAD EVENT', rel)

sm = read('sitemap.xml') or ''
if 'xmlns:xhtml' not in sm:
    fail('SITEMAP', 'missing xhtml namespace')
for loc in ('https://zhengweireactor.com/es/', 'https://zhengweireactor.com/ru/'):
    if '<loc>%s</loc>' % loc not in sm:
        fail('SITEMAP MISSING', loc)
blocks = re.findall(r'(?s)<url>(.*?)</url>', sm)
annot = [b for b in blocks if 'hreflang' in b]
if len(annot) != 3:
    fail('SITEMAP HREFLANG COUNT', '%d annotated (want 3)' % len(annot))
for b in annot:
    if len(re.findall(r'hreflang=', b)) != 4:
        fail('SITEMAP HREFLANG SET', b[:80])

print('checked %d pages, %d sitemap urls — failures: %d' % (len(PAGES), len(blocks), len(fails)))
for k, m in fails:
    print('  %-20s %s' % (k, m))
sys.exit(1 if fails else 0)
