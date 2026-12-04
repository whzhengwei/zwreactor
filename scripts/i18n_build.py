#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Directory-based i18n builder for zhengweireactor.com
  /es/... and /ru/... mirrored directories, self canonicals, 3-way hreflang
  + x-default, absolute asset paths, per-locale forms, localized thanks pages.

Stages (run in order):
  python scripts/i18n_build.py stats                 # page inventory + unit counts
  python scripts/i18n_build.py translate --lang es   # fill scripts/i18n_cache/es.json
  python scripts/i18n_build.py build                 # write es/ ru/ + patch EN heads/nav
  python scripts/i18n_build.py verify                # consistency gate (separate script)
Translation results are cached by sha1(english) in scripts/i18n_cache/<lang>.json,
so re-runs are free and partial progress survives.
"""
import os, re, sys, json, html, time, hashlib, posixpath, threading
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://zhengweireactor.com'
LANGS = ['es', 'ru']
LANGCONF = {
    'es': {'html': 'es', 'label': 'ES', 'aria': 'Selector de idioma', 'name': 'Español',
           'prompt_lang': 'Spanish (Latin-American neutral, B2B industrial)'},
    'ru': {'html': 'ru', 'label': 'RU', 'aria': 'Выбор языка', 'name': 'Русский',
           'prompt_lang': 'Russian (business/technical register, GOST-style terminology)'},
}
SKIP_FILES = {'404.html', 'googled73e7083324f5755.html'}
CACHE_DIR = os.path.join(ROOT, 'scripts', 'i18n_cache')

# ---------------------------------------------------------------- page inventory
def pages():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        rel_dir = os.path.relpath(dirpath, ROOT).replace('\\', '/')
        if rel_dir == '.':
            rel_dir = ''
        # never re-process generated locales
        if rel_dir.split('/')[0] in LANGS:
            continue
        if rel_dir.startswith(('node_modules', '.git', 'scripts', 'images', 'css', 'js')):
            continue
        for f in sorted(filenames):
            if not f.endswith('.html'):
                continue
            rel = (rel_dir + '/' + f).lstrip('/') if rel_dir else f
            if rel in SKIP_FILES or f.endswith('.backup'):
                continue
            out.append(rel)
    return sorted(out)

def url_path(rel):
    """EN url path for a source file: index.html -> '/', products/x.html -> '/products/x'"""
    if rel == 'index.html':
        return '/'
    if rel.endswith('/index.html'):
        return '/' + rel[:-len('index.html')]
    return '/' + rel[:-5]

def locale_url(lang, rel):
    p = url_path(rel)
    if not lang:
        return BASE + p
    return BASE + '/' + lang + p

def out_path(lang, rel):
    return os.path.join(ROOT, lang, rel.replace('/', os.sep))

# ---------------------------------------------------------------- unit extraction
KEEP_VERBATIM = re.compile(
    r'^(weihai\s+zhengwei|zhengwei|zw|-{2,}|\s*)$', re.I)
PROTECT_RE = re.compile(r'(?is)<(script|style|template|code|pre)\b[^>]*>.*?</\1>')
LDJSON_RE = re.compile(r'(?is)(<script[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>)')
META_RE = re.compile(
    r'(<meta\b[^>]*?(?:name|property)\s*=\s*["\']'
    r'(description|keywords|og:title|og:description|og:image:alt|twitter:title|twitter:description|twitter:image:alt)'
    r'["\'][^>]*?content\s*=\s*["\'])(.*?)(["\'])', re.I | re.S)
ALT_RE = re.compile(r'(\balt\s*=\s*["\'])(.*?)(["\'])', re.I | re.S)
PLACEHOLDER_RE = re.compile(r'(\bplaceholder\s*=\s*["\'])(.*?)(["\'])', re.I | re.S)
ARIA_RE = re.compile(r'(\baria-label\s*=\s*["\'])(.*?)(["\'])', re.I | re.S)
SUBMIT_RE = re.compile(r'(<input\b[^>]*type\s*=\s*["\']submit["\'][^>]*value\s*=\s*["\'])(.*?)(["\'])', re.I | re.S)
TEXTRUN_RE = re.compile(r'>([^<>]+)<', re.S)
HAS_LETTER = re.compile(r'[A-Za-zÀ-ÿĀ-žА-яЁё]')

def _clean(s):
    return re.sub(r'&[a-zA-Z]+;|&#\d+;', '', s)

def translatable(s):
    """Should this text run / attribute value be sent to the translator?"""
    if not s:
        return False
    core = _clean(html.unescape(s)).strip()
    if len(core) < 2:
        return False
    if not HAS_LETTER.search(core):
        return False
    if '@' in core and ' ' not in core:      # bare email
        return False
    if core.lower().startswith(('http://', 'https://')):
        return False
    if KEEP_VERBATIM.match(core):
        return False
    return True

BRAND_TOKENS = re.compile(r'(zhengwei|weihai\s+zhengwei)', re.I)

def translate_ldjson(raw, fn, lang=''):
    """fn(english)->translated for whitelisted JSON-LD fields; also localizes internal URLs."""
    def loc(u):
        if not lang or not isinstance(u, str):
            return u
        if not u.startswith(BASE):
            return u
        rest = u[len(BASE):]
        if rest in ('', '/'):
            return BASE + '/' + lang + '/'
        if rest.startswith('/' + lang + '/') or rest == '/' + lang:
            return u
        return BASE + '/' + lang + rest
    def walk(node, ctx_type=None):
        if isinstance(node, dict):
            t = node.get('@type') or ctx_type
            for k, v in list(node.items()):
                if isinstance(v, str):
                    if k in ('url', 'item', '@id', 'mainEntityOfPage'):
                        node[k] = loc(v)
                    elif k in ('description', 'headline', 'text', 'articleBody', 'category') and translatable(v):
                        node[k] = fn(v)
                    elif k == 'name' and t not in ('Organization', 'Corporation', 'Brand', 'Person',
                                                   'PostalAddress', 'ContactPoint', 'WebSite'):
                        if translatable(v) and not BRAND_TOKENS.search(v):
                            node[k] = fn(v)
                else:
                    walk(v, t)
        elif isinstance(node, list):
            for v in node:
                walk(v, ctx_type)
    def _repl(m):
        head, body, tail = m.group(1), m.group(2), m.group(3)
        try:
            data = json.loads(body)
        except Exception:
            return m.group(0)
        walk(data)
        return head + '\n' + json.dumps(data, ensure_ascii=False, indent=2) + '\n' + tail
    return LDJSON_RE.sub(_repl, raw)

def map_units(raw, fn, lang=''):
    """Apply fn() to every translatable unit. fn returns the replacement."""
    raw = translate_ldjson(raw, fn, lang)
    prot = []
    def _prot(m):
        prot.append(m.group(0))
        return '\x00P%d\x00' % (len(prot) - 1)
    raw = PROTECT_RE.sub(_prot, raw)

    def attr_sub(pattern, vg, qg):
        def _r(m):
            v = m.group(vg)
            if not translatable(v):
                return m.group(0)
            new = fn(html.unescape(v))
            new = html.escape(new, quote=False).replace('"', '&quot;')
            return m.group(0)[:m.start(vg) - m.start(0)] + new + m.group(qg)
        return pattern.sub(_r, raw)

    raw = attr_sub(META_RE, 3, 4)
    raw = attr_sub(ALT_RE, 2, 3)
    raw = attr_sub(PLACEHOLDER_RE, 2, 3)
    raw = attr_sub(ARIA_RE, 2, 3)
    raw = attr_sub(SUBMIT_RE, 2, 3)

    def _text(m):
        seg = m.group(1)
        lead = seg[:len(seg) - len(seg.lstrip())]
        trail = seg[len(seg.rstrip()):]
        core = seg.strip()
        if not translatable(core):
            return m.group(0)
        new = fn(html.unescape(core))
        return '>' + lead + html.escape(new, quote=False) + trail + '<'
    raw = TEXTRUN_RE.sub(_text, raw)

    for i, block in enumerate(prot):
        raw = raw.replace('\x00P%d\x00' % i, block)
    return raw

def collect_units(raw, lang=''):
    seen = []
    def rec(s):
        seen.append(s)
        return s
    map_units(raw, rec, lang)
    dedup = {}
    for s in seen:
        dedup.setdefault(hashlib.sha1(s.encode('utf-8')).hexdigest(), s)
    return dedup

# ---------------------------------------------------------------- translation
GLOSSARY = {
    'es': """reactor -> reactor | hydrogenation reactor -> reactor de hidrogenación |
pressure vessel -> recipiente a presión | magnetic coupling/drive -> acoplamiento magnético |
jacket -> camisa (de calentamiento/enfriamiento) | coil -> serpentín | agitator -> agitador |
impeller -> impulsor | baffle -> deflector | mechanical seal -> sello mecánico |
packing seal -> sello de prensaestopas | shaft -> eje | nozzle -> boquilla |
flange -> brida | gasket -> junta | hatch/manhole -> boca de hombre |
pilot scale -> escala piloto | lab/laboratory -> laboratorio | batch -> lote / por lotes |
lead time -> plazo de entrega | quotation -> cotización | inquiry -> consulta técnica |
stainless steel 304/316L -> acero inoxidable 304/316L | duplex -> dúplex |
Hastelloy/titanium/zirconium -> Hastelloy/titanio/circonio | carbon steel -> acero al carbono |
heat exchanger -> intercambiador de calor | storage tank -> tanque de almacenamiento |
turnkey -> llave en mano | after-sales -> posventa | traceability -> trazabilidad""",
    'ru': """reactor -> реактор | hydrogenation reactor -> реактор гидрирования |
pressure vessel -> сосуд под давлением | magnetic coupling/drive -> магнитная муфта |
jacket -> рубашка (обогрева/охлаждения) | coil -> змеевик | agitator -> мешалка |
impeller -> рабочее колесо мешалки | baffle -> отражательная перегородка |
mechanical seal -> торцевое уплотнение | packing seal -> сальниковое уплотнение |
shaft -> вал | nozzle -> штуцер | flange -> фланец | gasket -> прокладка |
manhole -> лаз | pilot scale -> пилотный масштаб | laboratory -> лаборатория |
batch -> партия / периодический | lead time -> срок поставки |
quotation -> коммерческое предложение | inquiry -> технический запрос |
stainless steel 304/316L -> нержавеющая сталь 304/316L | duplex -> дуплексная сталь |
Hastelloy/titanium/zirconium -> хастеллой/титан/цирконий | carbon steel -> углеродистая сталь |
heat exchanger -> теплообменник | storage tank -> резервуар хранения |
turnkey -> под ключ | after-sales -> послепродажное обслуживание |
traceability -> прослеживаемость""",
}

def load_cache(lang):
    p = os.path.join(CACHE_DIR, lang + '.json')
    if os.path.exists(p):
        with open(p, encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_cache(lang, cache):
    os.makedirs(CACHE_DIR, exist_ok=True)
    p = os.path.join(CACHE_DIR, lang + '.json')
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(cache, f, ensure_ascii=False, indent=0, sort_keys=True)
        f.write('\n')
    os.replace(tmp, p)

DS_KEY = None
def ds_key():
    global DS_KEY
    if DS_KEY:
        return DS_KEY
    envp = os.path.join('D:/Hermes', '.env')
    for line in open(envp, encoding='utf-8', errors='ignore'):
        if line.startswith('DEEPSEEK_API_KEY='):
            DS_KEY = line.split('=', 1)[1].strip().strip('"').strip("'")
            break
    if not DS_KEY:
        raise SystemExit('DEEPSEEK_API_KEY not found in D:/Hermes/.env')
    return DS_KEY

def digit_sig(s):
    return sorted(re.findall(r'\d+(?:[.,]\d+)?', s))

SYSTEM = """You are a senior technical translator for a Chinese manufacturer of chemical reactors and pressure vessels that exports worldwide. You translate English B2B website copy (marketing + engineering) into {lang}.

Hard rules:
1. Return ONLY a JSON object mapping the input key to the translated string. No commentary.
2. Numbers, units, grades and standards are SACRED: never alter digits, "MPa", "bar", "L", "m3", "°C", "kW", "rpm", "Ra", "ASME VIII Div.1", "ISO 9001", "EN 10204 3.1", "GB/T", "316L", "304", "S31603", "Q345R", "Hastelloy C-276", "PTFE", "FDA", "GMP", "CE", "PED", "BIS", "IBR", "EAC". Keep them byte-identical.
3. Never translate the company name "WEIHAI ZHENGWEI MACHINERY CO.,LTD" / "Weihai Zhengwei", the domain, emails, phone numbers, or product model codes.
4. HTML entities must not be produced; output plain Unicode text (use real characters: °, →, —, ×, ·).
5. Translate the MEANING, not word-for-word. Keep the confident, specific, non-hyperbolic B2B tone. Do not invent claims, certifications, capacities or numbers that are not in the source.
6. Short UI labels (nav items, buttons, table headers) stay short — they must fit the same layout. Do not add periods.
7. If a string is a pure product/model code or has no translatable words, return it unchanged.

Terminology to follow:
{glossary}
"""

def call_ds(items, lang, attempt=1):
    """items: list of (key, english). Returns dict key->translation."""
    payload = {k: v for k, v in items}
    body = json.dumps({
        'model': 'deepseek-chat',
        'messages': [
            {'role': 'system', 'content': SYSTEM.format(
                lang=LANGCONF[lang]['prompt_lang'], glossary=GLOSSARY[lang])},
            {'role': 'user', 'content': json.dumps(payload, ensure_ascii=False, indent=0)},
        ],
        'temperature': 0.2,
        'response_format': {'type': 'json_object'},
        'max_tokens': 8000,
    }).encode('utf-8')
    req = urllib.request.Request('https://api.deepseek.com/v1/chat/completions', data=body,
                                 headers={'Content-Type': 'application/json',
                                          'Authorization': 'Bearer ' + ds_key()})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            data = json.loads(r.read().decode('utf-8'))
        out = json.loads(data['choices'][0]['message']['content'])
    except Exception as e:
        if attempt >= 4:
            print('  !! call failed permanently:', e)
            return {}
        time.sleep(2 * attempt)
        return call_ds(items, lang, attempt + 1)
    res = {}
    for k, src in items:
        v = out.get(k)
        if isinstance(v, str) and v.strip():
            res[k] = v.strip()
    return res

def validate(src, dst):
    """Cheap QA: digits preserved, brand preserved, not empty, not identical gibberish."""
    if not dst:
        return 'empty'
    if digit_sig(src) != digit_sig(dst):
        return 'digits'
    if BRAND_TOKENS.search(src) and not BRAND_TOKENS.search(dst):
        return 'brand'
    if dst.strip() == src.strip() and re.search(r'[a-z]{3}', src) and len(src.split()) > 2:
        return 'untranslated'
    return None

def translate_all(lang, page_list=None, workers=4, limit=None):
    cache = load_cache(lang)
    plist = page_list or pages()
    units = {}
    for rel in plist:
        with open(os.path.join(ROOT, rel.replace('/', os.sep)), encoding='utf-8') as f:
            units.update(collect_units(f.read()))
    todo = [(k, v) for k, v in units.items() if k not in cache]
    if limit:
        todo = todo[:limit]
    print('[%s] units=%d cached=%d todo=%d' % (lang, len(units), len(units) - len(todo), len(todo)))
    # batch by size
    batches, cur, size = [], [], 0
    for k, v in todo:
        if cur and (size + len(v) > 3500 or len(cur) >= 30):
            batches.append(cur); cur, size = [], 0
        cur.append((k, v)); size += len(v)
    if cur:
        batches.append(cur)
    lock = threading.Lock()
    bad = []
    done = [0]
    def work(b):
        r = call_ds(b, lang)
        problems = {}
        for k, src in b:
            if k not in r:
                problems[k] = src
                continue
            err = validate(src, r[k])
            if err:
                if err == 'digits':
                    r2 = call_ds([(k, src + '\n(keep every number and unit exactly as written)')], lang)
                    cand = r2.get(k)
                    if cand and not validate(src, cand):
                        r[k] = cand
                    else:
                        problems[k] = src
                else:
                    problems[k] = src
        with lock:
            cache.update(r)
            bad.extend((k, s) for k, s in problems.items() if k not in r or problems[k] != r.get(k))
            done[0] += 1
            if done[0] % 5 == 0:
                save_cache(lang, cache)
                print('  [%s] batch %d/%d' % (lang, done[0], len(batches)))
    with ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(work, batches))
    save_cache(lang, cache)
    # retry pass for leftovers, individually
    missing = {k: v for k, v in units.items() if k not in cache}
    print('[%s] leftover after pass1: %d' % (lang, len(missing)))
    for k, v in list(missing.items()):
        r = call_ds([(k, v)], lang, attempt=1)
        if k in r and not validate(v, r[k]):
            cache[k] = r[k]
            save_cache(lang, cache)
    missing = {k: v for k, v in units.items() if k not in cache}
    print('[%s] unresolved: %d' % (lang, len(missing)))
    if missing:
        with open(os.path.join(CACHE_DIR, 'unresolved_%s.json' % lang), 'w', encoding='utf-8') as f:
            json.dump(missing, f, ensure_ascii=False, indent=1)
        for k, v in list(missing.items())[:15]:
            print('   -', v[:90])
    return cache

# ---------------------------------------------------------------- structural rewrite
HREF_RE = re.compile(r'(\b(?:href|src|action)\s*=\s*["\'])([^"\']*)(["\'])', re.I)
URLFUNC_RE = re.compile(r'(url\(\s*[\'"]?)([^\'")]+)')
EXTERNAL = re.compile(r'^(https?:|//|mailto:|tel:|#|javascript:|data:|/)', re.I)

def rewrite_url(v, rel, lang):
    if not v or EXTERNAL.match(v):
        return v
    path, _, frag = v.partition('#')
    path, _, query = path.partition('?')
    if not path:
        return v
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(rel), path))
    suffix = ('?' + query if query else '') + ('#' + frag if frag else '')
    if resolved.endswith('.html'):
        target = url_path(resolved)
        base = '/' + lang if lang else ''
        if target == '/':
            return base + '/' + suffix
        return base + target + suffix
    if resolved.endswith('/'):
        return '/' + resolved.lstrip('./') + suffix
    return '/' + resolved + suffix

def rewrite_links(raw, rel, lang):
    def _h(m):
        return m.group(1) + rewrite_url(m.group(2), rel, lang) + m.group(3)
    raw = HREF_RE.sub(_h, raw)
    def _u(m):
        return m.group(1) + rewrite_url(m.group(2), rel, lang)
    raw = URLFUNC_RE.sub(_u, raw)
    return raw

def build_head(rel, lang):
    p = url_path(rel)
    en = BASE + p
    es = BASE + '/es' + p
    ru = BASE + '/ru' + p
    self_url = {'': en, 'es': es, 'ru': ru}[lang]
    lines = [
        '<link rel="canonical" href="%s">' % self_url,
        '<link rel="alternate" hreflang="en" href="%s">' % en,
        '<link rel="alternate" hreflang="es" href="%s">' % es,
        '<link rel="alternate" hreflang="ru" href="%s">' % ru,
        '<link rel="alternate" hreflang="x-default" href="%s">' % en,
    ]
    return '\n'.join(lines)

CANON_RE = re.compile(r'(?im)^[ \t]*<link\s+rel=["\']canonical["\'][^>]*>\s*$')
ALT_RE_ALL = re.compile(r'(?im)^[ \t]*<link\s+rel=["\']alternate["\'][^>]*hreflang=[^>]*>\s*$')

OGURL_RE = re.compile(r'(<meta\s+property=["\']og:url["\']\s+content=["\'])([^"\']*)(["\'])', re.I)

def patch_head(raw, rel, lang):
    raw = ALT_RE_ALL.sub('', raw)
    block = build_head(rel, lang)
    self_url = locale_url(lang, rel)
    raw = OGURL_RE.sub(lambda m: m.group(1) + self_url + m.group(3), raw, count=1)
    if CANON_RE.search(raw):
        return CANON_RE.sub(lambda m: block, raw, count=1)
    # no canonical: insert before </head>
    return raw.replace('</head>', block + '\n</head>', 1)

def patch_html_lang(raw, lang):
    return re.sub(r'(?i)<html\s+lang=["\'][^"\']*["\']', '<html lang="%s"' % lang, raw, count=1)

def switcher(rel, lang):
    p = url_path(rel)
    cfg = LANGCONF.get(lang, {})
    aria = cfg.get('aria', 'Language selector')
    items = []
    for code, href, label in (('en', '/' + ('' if p == '/' else p.lstrip('/')), 'EN'),
                              ('es', '/es' + p, 'ES'),
                              ('ru', '/ru' + p, 'RU')):
        if p == '/':
            href = '/' if code == 'en' else '/' + code + '/'
        cur = ' aria-current="true"' if code == (lang or 'en') else ''
        items.append('<a href="%s" hreflang="%s" lang="%s" class="lang-link"%s>%s</a>'
                     % (href, code, code, cur, label))
    return ('<div class="lang-switch" role="group" aria-label="%s">%s</div>'
            % (aria, ''.join(items)))

SWITCH_RE = re.compile(r'(?is)<div class="lang-switch".*?</div>\s*')

def patch_nav(raw, rel, lang):
    raw = SWITCH_RE.sub('', raw)
    return raw.replace('</nav>', '      ' + switcher(rel, lang) + '\n    </nav>', 1)

FORM_REDIRECT_RE = re.compile(r'(<input\b[^>]*name=["\']redirect["\'][^>]*value=["\'])([^"\']*)(["\'])', re.I)

def patch_form(raw, rel, lang):
    prefix = '/' + lang if lang else ''
    def _r(m):
        return m.group(1) + prefix + '/' + 'thanks' + ('?' + m.group(2).split('?', 1)[1] if '?' in m.group(2) else '') + m.group(3)
    raw = FORM_REDIRECT_RE.sub(_r, raw)
    # add hidden locale/page fields right after the redirect input (once)
    if 'name="form_locale"' not in raw:
        raw = re.sub(r'(<input\b[^>]*name=["\']redirect["\'][^>]*>\s*)',
                     lambda m: m.group(1) +
                     '<input type="hidden" name="form_locale" value="%s">\n  ' % (lang or 'en') +
                     '<input type="hidden" name="form_page" value="%s">\n  ' % (BASE + url_path(rel)),
                     raw, count=1)
    return raw

THANKS_EVENT_OLD = """  gtag('event', 'generate_lead', {
    'page_location': location.pathname,
    'page_title': document.title,
    'form_type': new URLSearchParams(location.search).get('src') || 'unknown'
  });"""

def patch_thanks(raw, rel, lang):
    langval = lang or 'en'
    new = """  var __params = new URLSearchParams(location.search);
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({
    'event': 'generate_lead',
    'lead_locale': '%s',
    'form_type': __params.get('src') || 'unknown',
    'conversion_page': location.pathname,
    'page_path': location.pathname
  });
  gtag('event', 'generate_lead', {
    'page_location': location.href,
    'page_title': document.title,
    'form_locale': '%s',
    'form_type': __params.get('src') || 'unknown'
  });""" % (langval, langval)
    if THANKS_EVENT_OLD in raw:
        return raw.replace(THANKS_EVENT_OLD, new)
    return raw

# ---------------------------------------------------------------- build
def build_page(rel, lang, cache):
    src = os.path.join(ROOT, rel.replace('/', os.sep))
    with open(src, encoding='utf-8', newline='') as f:
        raw = f.read()
    crlf = '\r\n' in raw
    raw = raw.replace('\r\n', '\n')
    if lang:
        def tr(s):
            h = hashlib.sha1(s.encode('utf-8')).hexdigest()
            return cache.get(h, s)
        raw = map_units(raw, tr, lang)
        raw = patch_html_lang(raw, LANGCONF[lang]['html'])
        raw = patch_thanks(raw, rel, lang)
        raw = rewrite_links(raw, rel, lang)
        raw = patch_form(raw, rel, lang)
    else:
        raw = patch_thanks(raw, rel, '')
    raw = patch_head(raw, rel, lang)
    raw = patch_nav(raw, rel, lang)
    if lang:
        dst = out_path(lang, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'w', encoding='utf-8', newline='\n') as f:
            f.write(raw)
    else:
        out = raw.replace('\n', '\r\n') if crlf else raw
        with open(src, 'w', encoding='utf-8', newline='') as f:
            f.write(out)

def cmd_build(only=None):
    plist = pages()
    caches = {l: load_cache(l) for l in LANGS}
    for l in LANGS:
        missing = 0
        for rel in plist:
            with open(os.path.join(ROOT, rel.replace('/', os.sep)), encoding='utf-8') as f:
                us = collect_units(f.read())
            missing += sum(1 for k in us if k not in caches[l])
        print('[%s] untranslated units still missing: %d' % (l, missing))
    for rel in plist:
        for lang in [''] + LANGS:
            build_page(rel, lang, caches.get(lang, {}))
        print('  built', rel)

def cmd_stats():
    plist = pages()
    print('source pages:', len(plist))
    allu = {}
    for rel in plist:
        with open(os.path.join(ROOT, rel.replace('/', os.sep)), encoding='utf-8') as f:
            us = collect_units(f.read())
        allu.update(us)
    words = sum(len(v.split()) for v in allu.values())
    print('unique translatable units:', len(allu), 'words:', words)
    print('projected pages:', len(plist) * 3)

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'stats'
    if cmd == 'stats':
        cmd_stats()
    elif cmd == 'translate':
        lang = sys.argv[sys.argv.index('--lang') + 1] if '--lang' in sys.argv else 'es'
        lim = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
        translate_all(lang, limit=lim)
    elif cmd == 'build':
        cmd_build()
    else:
        print(__doc__)
