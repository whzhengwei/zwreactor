#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sitemap with hreflang annotations for the 3-locale site.
Writes sitemap.xml : every logical page appears 3x (en, es, ru) and each <url>
carries the full alternate set (self included) + x-default -> English.
Usage: python scripts/i18n_sitemap.py [--dry]
"""
import os, re, sys, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n_build as B

def main():
    dry = '--dry' in sys.argv
    plist = B.pages()
    sm_path = os.path.join(B.ROOT, 'sitemap.xml')
    old = {}
    if os.path.exists(sm_path):
        src = open(sm_path, encoding='utf-8').read()
        for m in re.finditer(r'<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>', src):
            old[m.group(1).rstrip('/')] = m.group(2)
    today = datetime.date.today().isoformat()
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
           '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    n = 0
    for rel in plist:
        en = B.locale_url('', rel).rstrip('/') or B.BASE
        es = B.locale_url('es', rel)
        ru = B.locale_url('ru', rel)
        alts = [('en', en), ('es', es), ('ru', ru), ('x-default', en)]
        # keep original lastmod for the English URL, today for the new locales
        lm_en = old.get(en.rstrip('/'), today)
        priority = '0.9' if rel == 'index.html' else ('0.7' if rel.startswith('articles/') else '0.8')
        for loc, lm in ((en, lm_en), (es, today), (ru, today)):
            out.append('  <url>')
            out.append('    <loc>%s</loc>' % loc)
            out.append('    <lastmod>%s</lastmod>' % lm)
            out.append('    <changefreq>monthly</changefreq>')
            out.append('    <priority>%s</priority>' % priority)
            for code, href in alts:
                out.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (code, href))
            out.append('  </url>')
            n += 1
    out.append('</urlset>')
    xml = '\n'.join(out) + '\n'
    if dry:
        print(xml[:1200])
        print('... total urls:', n)
        return
    open(sm_path, 'w', encoding='utf-8', newline='\n').write(xml)
    print('sitemap.xml written: %d urls (%d logical pages x 3 locales)' % (n, len(plist)))

if __name__ == '__main__':
    main()
