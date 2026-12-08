# -*- coding: utf-8 -*-
"""给全站内容页导航加 Markets 入口。"""
import io, os, re

ZW = r"D:\zw"
skip_dirs = {"es", "ru", "markets"}
targets = []
for root, dirs, files in os.walk(ZW):
    rel = os.path.relpath(root, ZW)
    parts = [] if rel == "." else rel.split(os.sep)
    if parts and parts[0] in skip_dirs:
        continue
    if any(p.startswith(".") for p in parts):
        continue
    for f in files:
        if f.endswith(".html") and not f.startswith("googled"):
            targets.append(os.path.join(root, f))

anchors_after = ['class="nav-link">Industries</a>']
anchors_before = ['class="nav-link">Sustainability</a>',
                  'class="nav-link">Services</a>',
                  'class="nav-link">Contact</a>',
                  'class="nav-link nav-cta"']

stats = {"after-industries": 0, "before-sustainability": 0, "before-services": 0,
         "before-contact": 0, "before-cta": 0, "skipped": 0}

for path in sorted(targets):
    depth = 0 if os.path.dirname(os.path.abspath(path)) == ZW else \
        len(os.path.relpath(os.path.dirname(os.path.abspath(path)), ZW).split(os.sep))
    prefix = "../" * depth
    h = io.open(path, encoding="utf-8", newline="").read()
    if 'markets.html" class="nav-link' in h:
        stats["skipped"] += 1
        continue
    link = f'<a href="{prefix}markets.html" class="nav-link">Markets</a>'
    done = False
    for a in anchors_after:
        if a in h:
            h = h.replace(a, a + link, 1)
            stats["after-industries"] += 1
            done = True
            break
    if not done:
        for key, a in zip(["before-sustainability", "before-services", "before-contact", "before-cta"], anchors_before):
            if a in h:
                h = h.replace(a, link + a, 1)
                stats[key] += 1
                done = True
                break
    if not done:
        print("  !! 无锚点:", os.path.relpath(path, ZW))
        continue
    io.open(path, "w", encoding="utf-8", newline="").write(h)

print("插入结果:", stats)
