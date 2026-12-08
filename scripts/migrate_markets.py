# -*- coding: utf-8 -*-
"""B 方案收尾：_redirects、cases.html 去 6 张市场卡、旧页删除、sitemap 更新。"""
import io, os, re, subprocess

ZW = r"D:\zw"
MIGRATED = ["southeast-asia", "middle-east", "south-america", "kazakhstan", "mexico", "russia"]

# ---------- 1. _redirects ----------
lines = ["# 旧地区市场页 -> /markets/ （2026-12-08 迁移）"]
for s in MIGRATED:
    lines.append(f"/cases/{s} /markets/{s} 301")
    lines.append(f"/cases/{s}.html /markets/{s} 301")
    lines.append(f"/cases/{s}/ /markets/{s} 301")
open(os.path.join(ZW, "_redirects"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
print(f"_redirects: {len(lines)-1} 条规则")

# ---------- 2. cases.html —— 整段"Solutions by Market"换成横幅 ----------
p = os.path.join(ZW, "cases.html")
h = io.open(p, encoding="utf-8", newline="").read()
anchor = '<section class="section" style="background:var(--gray-100);">\r\n  <div class="container">\r\n    <h2 class="section-title">Solutions by Market</h2>'
i = h.find(anchor)
assert i > 0, "未找到 Solutions by Market 段"
j = h.find("</section>", i) + len("</section>")
old = h[i:j]
assert all(f"cases/{s}.html" in old for s in MIGRATED), "段内未包含全部 6 个链接，终止"

new = """<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <h2 class="section-title">Solutions by Market</h2>
    <p style="max-width:760px;margin:0 auto;color:var(--steel);font-size:.95rem;">Reference configurations, certification routes and delivery logistics for the regions we serve &mdash; Southeast Asia, Middle East, South America, Kazakhstan, Mexico and Russia &mdash; now live in a dedicated section. Each market page states what we would build, to which code, how it ships, and exactly which delivery records we can verify.</p>
    <div class="text-center" style="margin-top:28px;">
      <a href="markets.html" class="btn btn-primary">Browse Markets &rarr;</a>
    </div>
  </div>
</section>"""
h = h[:i] + new + h[j:]
io.open(p, "w", encoding="utf-8", newline="").write(h)
print(f"cases.html: 移除 {len(old)} 字节的市场卡段，替换为横幅")

# ---------- 3. 删除旧页（git 跟踪则 git rm） ----------
tracked = subprocess.run(["git", "-C", ZW, "ls-files", "cases/"], capture_output=True, text=True).stdout.split()
for s in MIGRATED:
    rel = f"cases/{s}.html"
    if rel in tracked:
        subprocess.run(["git", "-C", ZW, "rm", "-q", rel], check=True)
        print(f"  git rm {rel}")
    else:
        os.remove(os.path.join(ZW, "cases", s + ".html"))
        print(f"  rm {rel}")

# ---------- 4. sitemap ----------
sp = os.path.join(ZW, "sitemap.xml")
x = io.open(sp, encoding="utf-8", newline="").read()
for s in MIGRATED:
    x = re.sub(r"\s*<url>\s*<loc>https://zhengweireactor\.com/cases/" + s + r"</loc>.*?</url>", "", x, flags=re.S)
    print(f"  sitemap 移除 cases/{s}")

entry = []
entry.append("""  <url>
    <loc>https://zhengweireactor.com/markets</loc>
    <lastmod>2026-12-08</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
  </url>""")
for s in MIGRATED:
    pri = "0.9" if s == "southeast-asia" else "0.8"
    entry.append(f"""  <url>
    <loc>https://zhengweireactor.com/markets/{s}</loc>
    <lastmod>2026-12-08</lastmod>
    <changefreq>monthly</changefreq>
    <priority>{pri}</priority>
  </url>""")
x = x.replace("</urlset>", "\r\n".join(entry) + "\r\n</urlset>")
io.open(sp, "w", encoding="utf-8", newline="").write(x)
print(f"sitemap: 加入 /markets 索引 + {len(MIGRATED)} 个区域页；当前 URL 数 {x.count('<loc>')}")
