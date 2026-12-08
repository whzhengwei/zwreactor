# -*- coding: utf-8 -*-
"""生成 /ru/markets/kazakhstan、/ru/markets/russia、/es/markets/mexico。"""
import sys, json, re
sys.path.insert(0, r"D:\zw\scripts")
from i18n_lib import wrap, write, BASE

PRE = "../../"          # 两层目录
WA = "https://wa.me/8613562139566"
PHONE = "+86 135 6213 9566"


def alts(slug):
    return {"en": f"{BASE}/markets/{slug}", "ru": f"{BASE}/ru/markets/{slug}",
            "es": f"{BASE}/es/markets/{slug}"}


def switch_for(slug, lang):
    a = alts(slug)
    return {"en": a["en"],
            "ru": a["ru"] if lang == "ru" else "/ru/",
            "es": a["es"] if lang == "es" else "/es/"}


def app_cards(cards):
    return "      <div class=\"applications-grid\">\n" + "".join(
        f'        <div class="app-card"><div class="app-icon">{i}</div><h3>{t}</h3><p>{d}</p></div>\n'
        for i, t, d in cards) + "      </div>\n"


def bullets(items):
    return "      <ul class=\"feature-list feature-list-lg\">\n" + "".join(
        f'        <li><span class="check">&#10003;</span> {x}</li>\n' for x in items) + "      </ul>\n"


def spec_grid(items):
    return "      <div class=\"product-specs\">\n" + "".join(
        f'        <div class="spec-item"><strong>{a}</strong><span>{b}</span></div>\n'
        for a, b in items) + "      </div>\n"


def cap_table(rows, h1, h2, h3):
    body = "".join(f"          <tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>\n" for a, b, c in rows)
    return f"""      <div class="specs-table-wrapper">
      <table class="specs-table">
        <thead><tr><th>{h1}</th><th>{h2}</th><th>{h3}</th></tr></thead>
        <tbody>
{body}        </tbody>
      </table>
    </div>
"""


def faq(items):
    return "".join(f'    <div class="faq-item">\n      <h3>{q}</h3>\n      <p>{a}</p>\n    </div>\n' for q, a in items)


def record_block(title, desc, table_head, rows, note):
    body = "".join(f"          <tr>{''.join(f'<td>{c}</td>' for c in r)}</tr>\n" for r in rows)
    return f"""<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{title}</p>
      <h2 class="section-title">{table_head}</h2>
      <p class="section-desc">{desc}</p>
    </div>
    <div class="specs-table-wrapper">
      <table class="specs-table">
        <thead><tr><th>#</th><th>Дата</th><th>Оборудование</th><th>Куда</th></tr></thead>
        <tbody>
{body}        </tbody>
      </table>
    </div>
    <p style="margin-top:24px;">{note}</p>
  </div>
</section>"""


def related(items):
    cards = "\n".join(
        f'      <a href="{u}" style="display:block;padding:1rem;border:1px solid var(--copper-light);border-radius:8px;text-decoration:none;color:inherit;"><strong>{t}</strong><span style="display:block;margin-top:.4rem;font-size:.9rem;color:var(--steel);">{d}</span></a>'
        for t, d, u in items)
    return f"""<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <h2 class="section-title">Смотрите также</h2>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1rem;margin-top:1rem;">
{cards}
    </div>
  </div>
</section>"""


def cta(h2, p, btn, alt_btn=None):
    return f"""<section class="section cta">
  <div class="container">
    <div class="cta-box">
      <h2>{h2}</h2>
      <p>{p}</p>
      <div class="cta-actions">
        <a href="{PRE}inquiry.html" class="btn btn-primary btn-lg">{btn}</a>
        <a href="{WA}" class="btn btn-outline btn-lg">{alt_btn or 'WhatsApp'}</a>
      </div>
    </div>
  </div>
</section>"""


def header(h1, lede, crumb):
    return f"""<div class="page-header">
  <div class="container">
    <h1>{h1}</h1>
    <p>{lede}</p>
    <div class="breadcrumb"><a href="{PRE}index.html">Главная</a> &gt; <a href="{PRE}markets.html">Рынки</a> &gt; {crumb}</div>
  </div>
</div>
"""


RU_CAP = [
    ("Объём", "50&ndash;20 000 л", "менее 50 л &mdash; пилотные и лабораторные аппараты"),
    ("Расчётное давление", "до 10 МПа (свыше 30 л); до 20 МПа (до 10 л)", "свыше 10 МПа в производственном исполнении не берём"),
    ("Расчётная температура", "&minus;20 &hellip; 350 &deg;C", "350&ndash;470 &deg;C &mdash; индивидуальный расчёт"),
    ("Материалы", "S30408 (AISI 304), S31603 (AISI 316L), 2205, 904L, C-276, монель, титан, цирконий", "плакировка S31603 + Q345R"),
    ("Нормативная база", "ASME VIII Div.1 (по запросу &mdash; ГОСТ)", "китайская лицензия на сосуды под давлением III класса"),
    ("Уплотнение вала", "сальниковое / одинарное торцевое / двойное торцевое / магнитная муфта", "магнитная муфта &mdash; стандарт для водорода"),
    ("Теплообмен", "рубашка, внутренний змеевик (2&ndash;6 ярусов), полутрубная рубашка", "число ярусов &mdash; по вашему тепловыделению"),
    ("Документация", "EN 10204 3.1, RT/UT, протокол гидроиспытания 1,5&times;, протокол размеров", "приёмка FAT с вашим инспектором или по видео"),
]

# ==================== KAZAKHSTAN ====================
kz_faq = [
    ("Требуется ли сертификация ЕАЭС для оборудования в Казахстан?",
     "Да. Казахстан входит в ЕАЭС: сосуды под давлением попадают под ТР ТС 032/2013, машины и оборудование &mdash; под ТР ТС 010/2011. Знак EAC требуется на таможне, сертификат оформляется через аккредитованный орган ЕАЭС. Это не замена расчётному коду, а надстройка над ним."),
    ("Как местное содержание влияет на схему поставки?",
     "Для крупных операторов &mdash; напрямую. ТШО работает с целевой долей местных товаров, по сообщениям, около 71 %, NCOC ведёт собственную базу поставщиков (ALASH). Кроме того, по сообщениям, казахстанское законодательство ограничивает долю субподряда. Практический вывод: вход в такие проекты обычно идёт через партнёрскую фабрикацию с казахстанским изготовителем или EPC, который берёт на себя местное содержание, а мы несём проектирование, сертификацию материалов и witnessing."),
    ("Можете ли вы изготовить аппарат на &minus;45 °C?",
     "Да, с соответствующей маркой стали: низкотемпературные стали с ударными испытаниями при расчётной температуре и аттестованные WPS/PQR для этой температуры. Мы не берём стандартный аппарат из Q345R и не называем его «зимним»."),
    ("Как оборудование доставляется?",
     "Обычно железной дорогой: через Алашанькоу&ndash;Достык или Хоргос, 20&ndash;30 дней в зависимости от очереди на границе. Альтернатива &mdash; морем до Актау. Габарит ограничен железнодорожным габаритом погрузки, поэтому диаметр проверяется до заморозки чертежей."),
    ("Документация на русском языке?",
     "Руководство, шильдики и перечень сертификатов &mdash; на русском, включая паспорт в стиле ЕСКД. Расчёты и отчёты НК остаются на английском с сохранением ссылок на нормы."),
]

kz_body = header(
    "Реакторы для Казахстана",
    "Газопереработка, поддержка НПЗ и удобрения &mdash; с сертификацией ЕАЭС по ТР ТС 032/2013, партнёрской фабрикацией под требования местного содержания и расчётной температурой до &minus;45 &deg;C.",
    "Казахстан")

kz_body += f"""
<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Рынок</p>
      <h2 class="section-title">В Казахстане оборудование покупают через структуры местного содержания, а не напрямую</h2>
      <p class="section-desc">Тенгиз, Карачаганак и Кашаган, три НПЗ, удобрения и уран. Спрос большой и технически требовательный. Маршрут закупки решает, сможет ли иностранный изготовитель вообще участвовать.</p>
    </div>
    <p>Доминирует нефтегазопереработка: подготовка газа, сероводородная среда, расчётная температура до &minus;40 &deg;C и ниже в степи. НПЗ в Атырау, Павлодаре и Шымкенте добавляют водородные и теплообменные аппараты. Удобрения и уран &mdash; низконапорные химические ёмкости с агрессивными средами.</p>
    <p>Ключевой барьер &mdash; местное содержание. Крупные операторы устанавливают целевые доли местных товаров и ведут собственные реестры поставщиков; NCOC работает с базой ALASH. Иностранный изготовитель, выходящий напрямую против этих правил, конкурирует со структурным ограничением.</p>
    <div style="margin-top:24px;padding:20px;border-left:3px solid var(--copper);background:var(--gray-100);border-radius:0 var(--radius-lg) var(--radius-lg) 0;">
      <p style="margin:0;font-size:.95rem;"><strong>Наша схема:</strong> партнёрская фабрикация. Казахстанский изготовитель или EPC берёт местное содержание и монтаж; мы несём проектирование, сертификацию материалов, аттестацию сварки и witnessing приёмочных испытаний.</p>
    </div>
{app_cards([
    ("&#128738;", "Подготовка газа и кислая среда", "Аппараты сепарации и подготовки газа, реакционное оборудование при наличии H&#8322;S. Выбор материалов по NACE MR0175 &mdash; отправная точка, а не опция."),
    ("&#127981;", "Оборудование для НПЗ", "Реакторы гидрирования и теплообменные аппараты вокруг лицензируемых установок: 2 000&ndash;10 000 л, 3&ndash;10 МПа, плакированный лист, документация на русском."),
    ("&#10052;", "Низкотемпературное исполнение", "&minus;35 &hellip; &minus;45 &deg;C требуют сталей с ударными испытаниями и аттестованных WPS. «Зимний» вариант из стандартного аппарата &mdash; это другое."),
    ("&#9878;", "Удобрения и химия", "Низконапорные реакционные аппараты с мешалкой и ёмкости для удобрений и промышленной химии, как правило 316L или дуплекс."),
])}  </div>
</section>

<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Типовые проекты</p>
      <h2 class="section-title">Что мы проектируем для Казахстана</h2>
      <p class="section-desc">Типы проектов, которые мы берём. Фактические поставки перечислены отдельно ниже, и Казахстана среди них нет.</p>
    </div>
{bullets([
    "3 000&ndash;8 000 л реакторы гидрирования и аппараты подготовки газа, 3,5&ndash;7 МПа",
    "Расчётная температура металла до &minus;45 &deg;C, низкотемпературные стали, аттестованные WPS/PQR",
    "Кислая среда: выбор материалов по NACE MR0175 при наличии H&#8322;S",
    "Плакировка S31603 + Q345R там, где давление определяет толщину стенки",
    "Партнёрская фабрикация: мы выдаём чертежи, сертификацию материалов, WPS/PQR и программу witnessing; изготавливает местный партнёр",
    "Проверка железнодорожного габарита до заморозки чертежей для аппаратов диаметром более 3 м",
])}  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Возможности</p>
      <h2 class="section-title">Что мы можем и чего не можем</h2>
      <p class="section-desc">Границы программы, включая низкотемпературные и нормативные пределы, которые в этом рынке решают больше всего.</p>
    </div>
{cap_table(RU_CAP, "Параметр", "Что мы делаем", "Граница / примечание")}  </div>
</section>

<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Нормы и сертификация</p>
      <h2 class="section-title">Три слоя, из которых только один про технику</h2>
    </div>
{bullets([
    "<strong>Расчётная база:</strong> ASME VIII Div.1 как стандарт, по требованию ТЗ &mdash; расчёт по ГОСТ. Расчётный паспорт идёт с аппаратом.",
    "<strong>Соответствие ЕАЭС:</strong> ТР ТС 032/2013 (сосуды под давлением) и ТР ТС 010/2011 (машины). Знак EAC обязателен на таможне, сертификат &mdash; через аккредитованный орган ЕАЭС.",
    "<strong>Прочность:</strong> по запросу выпускаем расчёт по ГОСТ 34233 &mdash; именно его смотрит технический надзор, а не расчёт по ASME.",
    "<strong>Местное содержание:</strong> целевые доли операторов, реестр ALASH и ограничения на субподряд. Реальная схема &mdash; партнёрская фабрикация.",
    "<strong>Язык:</strong> руководство и паспорт на русском; расчёты и отчёты НК &mdash; на английском со ссылками на нормы.",
])}  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Логистика и условия площадки</p>
      <h2 class="section-title">Железная дорога, габарит и настоящая зима</h2>
    </div>
{spec_grid([
    ("Маршрут", "ж/д через Алашанькоу&ndash;Достык или Хоргос; альтернатива &mdash; море до Актау"),
    ("Срок", "20&ndash;30 дней, зависит от очереди на границе"),
    ("Габарит", "габарит погрузки ограничивает диаметр &mdash; проверка до заморозки чертежей"),
    ("Климат", "&minus;40 &deg;C зимой, +40 &deg;C летом, пыль и ветер"),
    ("Сейсмика", "зоны в районе Алматы &mdash; сейсмический расчёт по требованию"),
    ("Электропитание", "380 В / 50 Гц"),
    ("Документы", "руководство и паспорт на русском по запросу"),
    ("Сезонность", "весенние ограничения на дорогах влияют на окно доставки"),
])}  </div>
</section>

""" + record_block("Проверяемая история", "&laquo;Что мы можем подтвердить документально&raquo;",
                    "Три реальные поставки &mdash; это вся наша проверяемая экспортная история",
                    [("#220", "ноя 2020", "2 л, S30408, 12 МПа, лабораторный", "Сингапур"),
                     ("#229", "май 2021", "2 л, S31603, 1,2 МПа / 200 &deg;C", "Сингапур"),
                     ("#203", "сен 2020", "2 000 л, S31603, пищевое исполнение, 1 МПа / 150 &deg;C", "Чехия")],
                    "Поставок в Казахстан у нас не было. Вместо вымышленной истории мы предлагаем документы и свидетеля: сертификаты EN 10204 3.1, отчёты RT/UT, протокол гидроиспытания 1,5&times; и приёмку FAT, на которую вы или ваш инженер можете приехать или присутствовать по видео.")

kz_body += f"""
<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">Вопросы рынка</p>
      <h2 class="section-title">Частые вопросы</h2>
    </div>
{faq(kz_faq)}  </div>
</section>

{related([
    ("Россия &mdash; страница рынка", "Тот же ЕАЭС, другая логистика.", f"{PRE}ru/markets/russia.html"),
    ("Реактор гидрирования", "Конфигурации, уплотнения, змеевики.", f"{PRE}products/hydrogenation-reactor.html"),
    ("Сосуд под давлением", "Объём работ, нормы и документация.", f"{PRE}products/pressure-vessel.html"),
    ("Проекты", "Спецификации поставленного оборудования.", f"{PRE}cases.html"),
])}

{cta("Работаете над казахстанским проектом?", "Пришлите среду, объём, расчётное давление, расчётную температуру и требования по местному содержанию. Ответим, реалистична ли партнёрская фабрикация для этого объёма.", "Запросить предложение")}"""

kz_meta = dict(
    title="Реакторы для Казахстана | WEIHAI ZHENGWEI",
    desc="Реакторы и сосуды под давлением для нефтегаза, НПЗ и удобрений Казахстана: сертификация ЕАЭС ТР ТС 032/2013, партнёрская фабрикация под местное содержание, расчётная температура до -45 C.",
    path="markets/kazakhstan",
    schema={"@context": "https://schema.org", "@type": "Organization",
            "name": "WEIHAI ZHENGWEI MACHINERY CO.,LTD", "url": f"{BASE}/",
            "logo": f"{BASE}/images/zhengwei-logo.jpg", "foundingDate": "2004",
            "contactPoint": {"@type": "ContactPoint", "telephone": "+86 135 6213 9566",
                             "contactType": "sales", "availableLanguage": ["Russian", "English"]}})

print("KAZAKHSTAN:")
faq_js = '<script type="application/ld+json">\n' + json.dumps(
    {"@context": "https://schema.org", "@type": "FAQPage",
     "mainEntity": [{"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
                    for q, a in kz_faq]}, ensure_ascii=False, indent=1) + '\n</script>'
write("ru/markets/kazakhstan.html",
      wrap("ru", kz_meta, kz_body, faq_js, prefix=PRE, switch=switch_for("kazakhstan", "ru")))
