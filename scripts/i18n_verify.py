#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hard gate for the /es/ /ru/ localization. Exits non-zero on any failure.
Checks: file parity, <html lang>, self canonical, 4-way hreflang reciprocity,
absolute asset paths, internal link resolution, GTM presence, language leakage,
translation cache coverage, sitemap annotations.
"""
import os, re, sys, json, hashlib, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n_build as B

EXPECT_LANG = {'': 'en', 'es': 'es', 'ru': 'ru'}
CANON = re.compile(r'<link\s+rel=["\']canonical["\']\s+href=["\']([^"\']+)["\']', re.I)
ALT = re.compile(r'<link\s+rel=["\']alternate["\']\s+hreflang=["\']([^"\']+)["\']\s+href=["\']([^"\']+)["\']', re.I)
HTMLTAG = re.compile(r'<html[^>]*\blang=["\']([^"\']*)["\']', re.I)
LINK = re.compile(r'\b(?:href|src|action)\s*=\s*["\']([^"\']*)["\']', re.I)
URLF = re.compile(r'url\(\s*[\'"]?([^\'")]+)')
VISIBLE = None

def strip_scripts(raw):
    return re.sub(r'(?is)<(script|style|template)\b[^>]*>.*?</\1>', ' ', raw)

def visible_text(raw):
    t = strip_scripts(raw)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', t)

CYR = re.compile(r'[А-Яа-яЁё]')
LAT = re.compile(r'[A-Za-z]')
EN_LEAK = re.compile(r'\b(the|and|with|from|your|this|that|which|our|for the)\b', re.I)

def check_page(rel, lang, fail):
    path = rel if not lang else lang + '/' + rel
    fp = os.path.join(B.ROOT, path.replace('/', os.sep))
    if not os.path.exists(fp):
        fail('MISSING FILE', path)
        return None
    raw = open(fp, encoding='utf-8', errors='replace').read()
    m = HTMLTAG.search(raw)
    if not m or m.group(1).lower() != EXPECT_LANG[lang]:
        fail('HTML LANG', '%s -> %r (want %s)' % (path, m.group(1) if m else None, EXPECT_LANG[lang]))
    c = CANON.search(raw)
    want = B.locale_url(lang, rel)
    if not c:
        fail('CANONICAL MISSING', path)
    elif c.group(1) != want:
        fail('CANONICAL WRONG', '%s: %s != %s' % (path, c.group(1), want))
    alts = dict(ALT.findall(raw))
    want_alts = {'en': B.locale_url('', rel), 'es': B.locale_url('es', rel),
                 'ru': B.locale_url('ru', rel), 'x-default': B.locale_url('', rel)}
    if alts != want_alts:
        fail('HREFLANG', '%s: %s' % (path, {k: v for k, v in alts.items() if want_alts.get(k) != v} or alts))
    if 'GTM-KPMX873K' not in raw:
        fail('GTM MISSING', path)
    if '<title>' not in raw:
        fail('TITLE MISSING', path)
    if lang:
        for v in LINK.findall(raw) + URLF.findall(raw):
            if v and not re.match(r'^(https?:|//|mailto:|tel:|#|javascript:|data:|/)', v, re.I):
                fail('RELATIVE PATH', '%s -> %s' % (path, v))
    return raw

def main():
    fails = []
    def fail(kind, msg):
        fails.append((kind, msg))

    plist = B.pages()
    valid_paths = set()
    for rel in plist:
        valid_paths.add(B.url_path(rel))
    valid_assets_ok = []

    for rel in plist:
        for lang in ['', 'es', 'ru']:
            raw = check_page(rel, lang, fail)
            if raw is None or not lang:
                continue
            # internal link resolution
            for v in LINK.findall(raw):
                if not v.startswith('/'):
                    continue
                p = v.split('?')[0].split('#')[0]
                if p.startswith('/es/') or p.startswith('/ru/'):
                    core = p[3:]
                elif p.startswith('/es') or p.startswith('/ru'):
                    core = p[3:] or '/'
                else:
                    core = p
                core = core.rstrip('/') or '/'
                if core in valid_paths:
                    continue
                fs = os.path.join(B.ROOT, core.lstrip('/').replace('/', os.sep))
                if os.path.isfile(fs):
                    continue
                if os.path.isfile(fs + '.html'):
                    continue
                fail('BROKEN LINK', '%s/%s -> %s' % (lang, rel, v))
            # language leakage
            txt = visible_text(raw)
            if lang == 'ru':
                cy = len(CYR.findall(txt)); la = len(LAT.findall(txt))
                if cy < 200:
                    fail('RU TOO LITTLE CYRILLIC', '%s/ru/%s cyr=%d lat=%d' % ('', rel, cy, la))
                leak = len(EN_LEAK.findall(txt))
                words = len(txt.split()) or 1
                if leak / words > 0.02:
                    fail('RU ENGLISH LEAK', '%s/ru/%s %d/%d words' % ('', rel, leak, words))
            if lang == 'es':
                if len(re.findall(r'\b(el|la|los|las|de|para|con|que|del)\b', txt, re.I)) < 20:
                    fail('ES NOT SPANISH', 'es/%s' % rel)

    # cache coverage
    for lang in B.LANGS:
        cache = B.load_cache(lang)
        miss = 0
        for rel in plist:
            us = B.collect_units(open(os.path.join(B.ROOT, rel.replace('/', os.sep)), encoding='utf-8').read(), '')
            miss += sum(1 for k in us if k not in cache)
        if miss:
            fail('UNTRANSLATED UNITS', '%s: %d' % (lang, miss))

    # sitemap
    sm = open(os.path.join(B.ROOT, 'sitemap.xml'), encoding='utf-8').read()
    urls = re.findall(r'(?s)<url>(.*?)</url>', sm)
    expect = len(plist) * 3
    if len(urls) != expect:
        fail('SITEMAP COUNT', '%d != %d' % (len(urls), expect))
    for block in urls:
        loc = re.search(r'<loc>([^<]+)</loc>', block).group(1)
        al = dict((a, b) for a, b in re.findall(r'hreflang="([^"]+)"\s+href="([^"]+)"', block))
        if set(al) != {'en', 'es', 'ru', 'x-default'}:
            fail('SITEMAP HREFLANG', loc)
        elif loc not in al.values():
            fail('SITEMAP SELF MISSING', loc)
        if loc.endswith('.html'):
            fail('SITEMAP EXTENSION', loc)

    # report
    rep = os.path.join(B.ROOT, 'scripts', 'i18n_report.txt')
    with open(rep, 'w', encoding='utf-8') as f:
        f.write('pages: %d  locales: %d  sitemap urls: %d\n' % (len(plist), len(plist) * 3, len(urls)))
        if not fails:
            f.write('ALL CHECKS PASSED\n')
        for kind, msg in fails:
            f.write('%-22s %s\n' % (kind, msg))
    print('pages=%d  sitemap_urls=%d  failures=%d  (report: scripts/i18n_report.txt)'
          % (len(plist), len(urls), len(fails)))
    for kind, msg in fails[:25]:
        print('  %-20s %s' % (kind, msg))
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
