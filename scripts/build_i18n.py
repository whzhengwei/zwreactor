# -*- coding: utf-8 -*-
"""生成 es/index.html、ru/index.html 及两个 thanks 页。"""
import sys, json, re
sys.path.insert(0, r"D:\zw\scripts")
from i18n_lib import wrap, write, P

PHONE = "+86 135 6213 9566"
WA = "https://wa.me/8613562139566"


def form_block(lang):
    if lang == "es":
        L = dict(subject="[es] Landing page enquiry", from_name="zhengweireactor.com /es/",
                 redirect="https://zhengweireactor.com/es/thanks?src=lp-es",
                 page="https://zhengweireactor.com/es/",
                 f=[("name", "Nombre", "Su nombre", True, "text"),
                    ("company", "Empresa", "Nombre de la empresa", True, "text"),
                    ("email", "Correo corporativo", "usted@empresa.com", True, "email"),
                    ("country", "País", "México, España, Argentina…", False, "text"),
                    ("medium", "Medio / proceso", "p. ej. recuperación de disolventes, hidrogenación catalítica", False, "text"),
                    ("volume", "Volumen (L)", "p. ej. 2000", False, "text"),
                    ("pressure_temperature", "Presión / temperatura", "p. ej. 5 MPa / 250 °C", False, "text")],
                 ta=("message", "¿Qué necesita conseguir?", "Tiempo de lote, materiales, certificaciones, puerto de entrega…"),
                 submit="Enviar solicitud", note="Sus datos se utilizan únicamente para responder a esta consulta.")
    else:
        L = dict(subject="[ru] Landing page enquiry", from_name="zhengweireactor.com /ru/",
                 redirect="https://zhengweireactor.com/ru/thanks?src=lp-ru",
                 page="https://zhengweireactor.com/ru/",
                 f=[("name", "Имя", "Ваше имя", True, "text"),
                    ("company", "Компания", "Название компании", True, "text"),
                    ("email", "Рабочий email", "you@company.ru", True, "email"),
                    ("country", "Страна", "Россия, Казахстан, Узбекистан…", False, "text"),
                    ("medium", "Среда / процесс", "напр. гидрирование, этерификация", False, "text"),
                    ("volume", "Объём (л)", "напр. 2000", False, "text"),
                    ("pressure_temperature", "Давление / температура", "напр. 5 МПа / 250 °C", False, "text")],
                 ta=("message", "Какую задачу нужно решить?", "Длительность цикла, материалы, сертификация, порт поставки…"),
                 submit="Отправить запрос", note="Ваши данные используются только для ответа на этот запрос.")

    fields = ""
    for i in range(0, len(L["f"]), 2):
        pair = L["f"][i:i+2]
        cells = "".join(
            f'<div class="form-group"><label for="{n}">{lab}</label><input id="{n}" name="{n}" type="{t}" placeholder="{ph}"{" required" if req else ""}></div>'
            for n, lab, ph, req, t in pair)
        fields += f'        <div class="form-row">{cells}</div>\n'
    tn, tl, tp = L["ta"]
    return f"""      <form class="contact-form" action="https://api.web3forms.com/submit" method="POST">
        <input type="hidden" name="access_key" value="d7322e16-8a80-4989-a825-d3255552a57a">
        <input type="hidden" name="subject" value="{L['subject']}">
        <input type="hidden" name="from_name" value="{L['from_name']}">
        <input type="hidden" name="redirect" value="{L['redirect']}">
        <input type="hidden" name="form_locale" value="{lang}">
        <input type="hidden" name="form_page" value="{L['page']}">
        <input type="checkbox" name="botcheck" class="hidden" tabindex="-1" autocomplete="off" style="display:none">
{fields}        <div class="form-group"><label for="{tn}">{tl}</label><textarea id="{tn}" name="{tn}" rows="4" placeholder="{tp}"></textarea></div>
        <button type="submit" class="btn btn-primary btn-lg">{L['submit']}</button>
        <p style="margin-top:14px;font-size:.82rem;color:var(--steel);">{L['note']}</p>
      </form>"""


def products_section(lang, cards, eyebrow, title, desc):
    items = "".join(
        f"""      <div class="product-card" style="cursor:default;">
        <div class="product-img"><img src="{P}images/prod-{img}.webp" alt="{t}" loading="lazy"></div>
        <div class="product-info"><h3>{t}</h3><p>{d}</p></div>
      </div>
""" for t, d, img in cards)
    return f"""<section class="section" id="products">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{eyebrow}</p>
      <h2 class="section-title">{title}</h2>
      <p class="section-desc">{desc}</p>
    </div>
    <div class="product-grid">
{items}    </div>
  </div>
</section>"""


def why_section(gray, eyebrow, title, cards):
    items = "".join(
        f"""      <div class="app-card">
        <div class="app-icon">{ic}</div>
        <h3>{t}</h3>
        <p>{d}</p>
      </div>
""" for ic, t, d in cards)
    bg = ' style="background:var(--gray-100);"' if gray else ""
    return f"""<section class="section"{bg}>
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{eyebrow}</p>
      <h2 class="section-title">{title}</h2>
    </div>
    <div class="applications-grid">
{items}    </div>
  </div>
</section>"""


def specs_section(eyebrow, title, desc, rows):
    body = "".join(f"          <tr><td><strong>{a}</strong></td><td>{b}</td></tr>\n" for a, b in rows)
    return f"""<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{eyebrow}</p>
      <h2 class="section-title">{title}</h2>
      <p class="section-desc">{desc}</p>
    </div>
    <div class="specs-table-wrapper">
      <table class="specs-table">
        <thead><tr><th>{'Parámetro' if eyebrow.startswith('Capacidad') else 'Параметр'}</th><th>{'Lo que ofrecemos' if eyebrow.startswith('Capacidad') else 'Что мы предлагаем'}</th></tr></thead>
        <tbody>
{body}        </tbody>
      </table>
    </div>
  </div>
</section>"""


def stats_section(items):
    body = "".join(f'      <div class="spec-item"><strong>{a}</strong><span>{b}</span></div>\n' for a, b in items)
    return f"""<section class="section" style="padding-bottom:0;">
  <div class="container">
    <div class="product-specs" style="grid-template-columns:repeat(auto-fit,minmax(200px,1fr));">
{body}    </div>
  </div>
</section>"""


def quote_section(lang, eyebrow, title, desc, bullets):
    bl = "".join(f'      <li><span class="check">&#10003;</span> {b}</li>\n' for b in bullets)
    wa_label = "WhatsApp / WeChat"
    return f"""<section class="section" id="quote" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{eyebrow}</p>
      <h2 class="section-title">{title}</h2>
      <p class="section-desc">{desc}</p>
    </div>
    <div class="contact-grid" style="display:grid;grid-template-columns:1fr 1.15fr;gap:40px;align-items:start;">
      <div>
        <ul class="feature-list feature-list-lg">
{bl}        </ul>
        <p style="margin-top:24px;"><strong>{wa_label}:</strong> <a href="{WA}">{PHONE}</a></p>
        <p><strong>Email:</strong> <a href="mailto:zwxsb-1@whzhengweihj.com">zwxsb-1@whzhengweihj.com</a></p>
      </div>
{form_block(lang)}
    </div>
  </div>
</section>"""


def cta_section(h2, p, btn):
    return f"""<section class="section cta">
  <div class="container">
    <div class="cta-box">
      <h2>{h2}</h2>
      <p>{p}</p>
      <div class="cta-actions">
        <a href="#quote" class="btn btn-primary btn-lg">{btn}</a>
        <a href="{WA}" class="btn btn-outline btn-lg">WhatsApp</a>
      </div>
    </div>
  </div>
</section>"""


def faq_section(eyebrow, title, items):
    body = "".join(f'    <div class="faq-item">\n      <h3>{q}</h3>\n      <p>{a}</p>\n    </div>\n' for q, a in items)
    return f"""<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{eyebrow}</p>
      <h2 class="section-title">{title}</h2>
    </div>
{body}  </div>
</section>"""


def faq_schema_script(items):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
                           for q, a in items]}
    return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=1) + '\n</script>'


# ===================== ESPAÑOL =====================
es_org = {"@context": "https://schema.org", "@type": "Organization",
          "name": "WEIHAI ZHENGWEI MACHINERY CO.,LTD", "url": "https://zhengweireactor.com/",
          "logo": "https://zhengweireactor.com/images/zhengwei-logo.jpg", "foundingDate": "2004",
          "description": "Reactores químicos y recipientes a presión diseñados en torno a su proceso",
          "address": {"@type": "PostalAddress", "streetAddress": "Zaobu Industrial Park, Gushan Town",
                      "addressLocality": "Weihai", "addressRegion": "Shandong",
                      "postalCode": "264207", "addressCountry": "CN"},
          "contactPoint": {"@type": "ContactPoint", "telephone": "+86 135 6213 9566",
                           "contactType": "sales", "availableLanguage": ["Spanish", "English"]}}


es_faq_items = [
    ("¿Fabrican ustedes o solo comercializan?",
     "Fabricamos. La planta está en Weihai, provincia de Shandong, con taller propio desde 2004: corte por plasma, rolado, soldadura TIG, banco de prueba hidrostática y mecanizado. Si su proceso lo justifica, puede enviar a un inspector o contratar una inspección de tercera parte en fábrica."),
    ("¿Qué documentación entregan con el equipo?",
     "Certificados de material EN 10204 3.1 de placa, forja, bridas y consumibles de soldadura, con trazabilidad de colada; informes de RT y UT de las costuras principales; protocolo de prueba hidrostática a 1,5 veces la presión de diseño; registro dimensional y orientación de boquillas; y lista de embalaje contrastada contra la placa de características."),
    ("¿Cuál es el plazo de entrega?",
     "Entre 75 y 110 días de fabricación para un recipiente de 5.000 a 15.000 L con camisa desde la aprobación de planos, según la complejidad de serpentines y sellos. El tránsito marítimo a Manzanillo o Veracruz es de 30 a 45 días. La revisión de planos y documentación suele ser el tramo más largo de la cadena, y empieza antes del pedido."),
    ("¿Pueden cumplir con la normativa mexicana?",
     "El diseño se realiza según ASME VIII Div.1. La NOM-020-STPS regula el equipo en servicio: el usuario y su unidad de verificación completan el expediente. Nosotros entregamos el libro de cálculo, los planos, los certificados de material y los protocolos de prueba que ese expediente requiere, y los manuales pueden emitirse en español."),
    ("¿Y si mi proceso queda fuera de su rango?",
     "Se lo decimos en el primer intercambio, no después de la orden de compra. Por encima de 10 MPa en tamaño de producción solo fabricamos unidades de hasta 30 L, y no aceptamos un pedido que no podamos certificar."),
]

es_body = f"""<div class="page-header">
  <div class="container">
    <h1>Reactores químicos y recipientes a presión a medida</h1>
    <p>Reactores de acero inoxidable y aleaciones especiales, sistemas de hidrogenación con acoplamiento magnético, intercambiadores de calor y tanques de almacenamiento. Diseñados según ASME VIII Div.1, documentados con certificados EN 10204 3.1, probados hidrostáticamente al 100&nbsp;% y con FAT presenciable en fábrica.</p>
    <div class="breadcrumb"><a href="{P}index.html">WEIHAI ZHENGWEI</a> &gt; Reactores</div>
  </div>
</div>

{stats_section([("20+", "años fabricando reactores"), ("500+", "unidades entregadas"),
                ("60+", "países de exportación"), ("100 %", "con prueba hidrostática")])}

{products_section('es', [
    ("Reactor de hidrogenación", "Acoplamiento magnético sin penetración del eje, serpentines de enfriamiento multicapa y motor a prueba de explosión. Recipientes de producción hasta 10 MPa.", "hydrogenation"),
    ("Reactor de proceso industrial", "Camisa o serpentín interno, 50&ndash;20.000 L, agitador seleccionado según la viscosidad y los requisitos de transferencia de masa.", "industrial"),
    ("Reactor piloto y de laboratorio", "Unidades montadas sobre patín de 5&ndash;500 L para escalado, con control de temperatura, dosificación y registro de datos.", "pilot"),
    ("Intercambiador de calor", "Unidades de carcasa y tubos y de placas, dimensionadas según su servicio, con LMTD y margen por incrustación.", "heatex"),
    ("Tanque de almacenamiento y amortiguamiento", "Tanques atmosféricos y de baja presión, boquillas de mezcla, instrumentación de nivel y aislamiento.", "tank"),
    ("Sistema de reactor completo", "Reactor, condensador, receptor, sistema de vacío y panel de control, entregados como un solo paquete probado.", "system"),
], "Lo que fabricamos", "Seis familias de equipos, un mismo proceso de ingeniería",
   "Cada unidad se calcula a partir de su medio, su temperatura y su presión; no se elige de un catálogo.")}

{why_section(True, "Por qué los compradores trabajan con nosotros", "La parte que decide si el reactor funciona", [
    ("&#128300;", "El diseño parte del medio", "Los cloruros, el pH, el rango de temperatura y las impurezas deciden el acero. Si el 304 puede sufrir corrosión bajo tensión en su servicio, se lo decimos antes de que ordene."),
    ("&#128203;", "Materiales que usted puede rastrear", "Certificados de molino EN 10204 3.1 para placa, forja y bridas, con números de colada coincidentes con los del recipiente."),
    ("&#128269;", "Inspección a la que puede asistir", "Informes RT/UT/PT, registro dimensional y prueba hidrostática a 1,5 veces la presión de diseño, con FAT presenciable en fábrica."),
    ("&#128230;", "Embalaje de exportación que resiste", "Bases de madera, protección VCI, tapones en las boquillas y documentos de embarque que pasan la aduana la primera vez."),
])}

{specs_section("Capacidad, declarada con precisión", "Lo que podemos y no podemos hacer",
   "Los valores siguientes son los límites que mantenemos en producción. Preferimos rechazar un pedido antes que enviar fuera de ellos.", [
    ("Volumen", "5&ndash;20.000 L en equipos de producción; por debajo de 50 L, unidades piloto y de laboratorio"),
    ("Presión de diseño (recipientes de producción)", "hasta 10 MPa"),
    ("Presión superior", "autoclaves de pequeño volumen, cotizados caso por caso"),
    ("Temperatura de diseño", "de &minus;20 &deg;C a 350 &deg;C; entre 350 y 470 &deg;C se evalúa caso por caso (hemos entregado unidades a 470 &deg;C)"),
    ("Materiales", "S30408 (AISI 304), S31603 (AISI 316L), dúplex 2205, 904L, Hastelloy C-276, Monel, titanio, circonio"),
    ("Código de diseño", "ASME VIII Div.1 / GB/T 150; licencia china de recipientes a presión Clase III"),
    ("Documentación", "EN 10204 3.1, RT/UT/PT, informe de prueba hidrostática, lista de embalaje, certificado de conformidad"),
])}

{quote_section('es', "Cotización técnica", "Cuéntenos el proceso y dimensionamos el recipiente",
   "Envíe medio, volumen, presión y temperatura. Recibirá una revisión de especificación y un precio, normalmente en dos días hábiles. Sin compromiso.", [
    "Más de 20 años fabricando reactores, empresa fundada en 2004",
    "Certificados EN 10204 3.1, informes RT/UT/PT y registro de la prueba hidrostática",
    "100 % probado hidrostáticamente a 1,5 veces la presión de diseño antes del envío",
])}

{faq_section("Preguntas frecuentes", "Lo que suelen preguntar los compradores", es_faq_items)}

{cta_section("¿Tiene las condiciones del proceso a mano?", "Con medio, volumen, presión y temperatura podemos darle una configuración calculada, o decirle con claridad si queda fuera de nuestro rango.", "Solicitar cotización")}"""

es_meta = dict(
    title="Reactores químicos y recipientes a presión | WEIHAI ZHENGWEI",
    desc="Fabricante chino de reactores de acero inoxidable y aleaciones especiales: hidrogenación con acoplamiento magnético, 5-20.000 L, hasta 10 MPa, ASME VIII Div.1, certificados EN 10204 3.1.",
    schema=es_org)

# ===================== РУССКИЙ =====================
ru_org = {"@context": "https://schema.org", "@type": "Organization",
          "name": "WEIHAI ZHENGWEI MACHINERY CO.,LTD", "url": "https://zhengweireactor.com/",
          "logo": "https://zhengweireactor.com/images/zhengwei-logo.jpg", "foundingDate": "2004",
          "description": "Химические реакторы и сосуды под давлением под ваш процесс",
          "address": {"@type": "PostalAddress", "streetAddress": "Zaobu Industrial Park, Gushan Town",
                      "addressLocality": "Weihai", "addressRegion": "Shandong",
                      "postalCode": "264207", "addressCountry": "CN"},
          "contactPoint": {"@type": "ContactPoint", "telephone": "+86 135 6213 9566",
                           "contactType": "sales", "availableLanguage": ["Russian", "English"]}}


ru_faq_items = [
    ("Вы производите сами или перепродаёте?",
     "Производим. Завод находится в Вэйхае, провинция Шаньдун, собственный цех с 2004 года: плазменная резка, вальцовка, аргонодуговая сварка, гидроиспытательный стенд и механообработка. Если процесс это оправдывает, вы можете направить инспектора или заказать независимую приёмку на заводе."),
    ("Какие документы вы передаёте вместе с аппаратом?",
     "Сертификаты материала EN 10204 3.1 на лист, поковки, фланцы и сварочные материалы с прослеживаемостью по номеру плавки; отчёты RT и UT по основным швам; протокол гидроиспытания давлением 1,5 от расчётного; протокол размеров и расположения штуцеров; упаковочный лист, сверенный с табличкой аппарата."),
    ("Каковы сроки изготовления и доставки?",
     "75–110 дней изготовления для аппарата 5 000–15 000 л с рубашкой с момента утверждения чертежей, в зависимости от сложности змеевиков и уплотнений. Доставка железной дорогой через Забайкальск или Маньчжурию занимает 25–35 дней; морем до Новороссийска — 35–45 дней. Согласование чертежей и документации обычно занимает больше времени, чем производство, и начинается до заказа."),
    ("Работаете ли вы по ГОСТ и ТР ТС 032/2013?",
     "Проектирование выполняем по ASME VIII Div.1 или по ГОСТ — в зависимости от требований вашего технического задания. При необходимости выпускаем расчёт на прочность по ГОСТ 34233. Сертификация по ТР ТС 032/2013 (марка EAC) оформляется через аккредитованный орган ЕАЭС: это обязательное требование таможни, которое действует поверх расчётного кода."),
    ("Что если параметры выходят за пределы вашей программы?",
     "Мы говорим об этом при первом обмене письмами, а не после заказа. Свыше 10 МПа в производственном исполнении мы изготавливаем только аппараты до 30 л и не берём заказ, который не сможем сертифицировать."),
]

ru_body = f"""<div class="page-header">
  <div class="container">
    <h1>Химические реакторы и сосуды под давлением под ваш процесс</h1>
    <p>Реакторы из нержавеющей стали и специальных сплавов, системы гидрирования с магнитной муфтой, теплообменники и резервуары хранения. Проектирование по ASME VIII Div.1, документация с сертификатами EN 10204 3.1, 100&nbsp;% гидроиспытание и приёмка на заводе (FAT).</p>
    <div class="breadcrumb"><a href="{P}index.html">WEIHAI ZHENGWEI</a> &gt; Реакторы</div>
  </div>
</div>

{stats_section([("20+", "лет производства"), ("500+", "поставленных единиц"),
                ("60+", "стран экспорта"), ("100 %", "гидроиспытание")])}

{products_section('ru', [
    ("Реактор гидрирования", "Привод с магнитной муфтой без проникновения вала, многослойные змеевики охлаждения и взрывозащищённый двигатель. Производственные аппараты &mdash; до 10 МПа.", "hydrogenation"),
    ("Промышленный аппарат с мешалкой", "Рубашка или внутренний змеевик, 50&ndash;20 000 л, мешалка подбирается под вязкость и требования массопередачи.", "industrial"),
    ("Пилотный и лабораторный реактор", "Установки на раме объёмом 5&ndash;500 л для масштабирования, с контролем температуры, дозированием и регистрацией данных.", "pilot"),
    ("Теплообменник", "Кожухотрубные и пластинчатые аппараты, рассчитанные на вашу нагрузку, с учётом LMTD и запаса на загрязнение.", "heatex"),
    ("Резервуар хранения и буферная ёмкость", "Атмосферные и низконапорные резервуары, перемешивающие штуцеры, приборы контроля уровня и изоляция.", "tank"),
    ("Комплектная реакторная система", "Реактор, конденсатор, приёмник, вакуумная система и панель управления поставляются одним испытанным комплектом.", "system"),
], "Что мы производим", "Шесть семейств оборудования, единый инженерный процесс",
   "Каждая единица рассчитывается под вашу среду, температуру и давление, а не выбирается из каталога.")}

{why_section(True, "Почему покупатели работают с нами", "То, что определяет, будет ли реактор работать", [
    ("&#128300;", "Проектирование начинается со среды", "Хлориды, pH, диапазон температур и примеси определяют марку стали. Если сталь 304 склонна к коррозионному растрескиванию под напряжением в ваших условиях, мы скажем об этом до заказа."),
    ("&#128203;", "Материалы с прослеживаемостью", "Сертификаты EN 10204 3.1 на лист, поковки и фланцы с номерами плавок, соответствующими номеру сосуда."),
    ("&#128269;", "Инспекция, которую вы можете посетить", "Отчёты RT/UT/PT, протокол размеров и гидроиспытание давлением 1,5 от расчётного, с приёмкой FAT на заводе."),
    ("&#128230;", "Экспортная упаковка, которая выдерживает", "Деревянные ложементы, защита VCI, заглушки на штуцерах и отгрузочные документы, которые проходят таможню с первого раза."),
])}

{specs_section("Возможности, изложенные точно", "Что мы можем и чего не можем",
   "Приведённые ниже значения &mdash; пределы, которых мы придерживаемся в производстве. Мы скорее откажемся от заказа, чем поставим оборудование за их пределами.", [
    ("Объём", "5&ndash;20 000 л в производственном исполнении; менее 50 л &mdash; пилотные и лабораторные аппараты"),
    ("Расчётное давление (производственные сосуды)", "до 10 МПа"),
    ("Более высокое давление", "автоклавы малого объёма, цена рассчитывается индивидуально"),
    ("Расчётная температура", "от &minus;20 &deg;C до 350 &deg;C; от 350 до 470 &deg;C рассматривается индивидуально (поставляли аппараты на 470 &deg;C)"),
    ("Материалы", "S30408 (AISI 304), S31603 (AISI 316L), дуплексная сталь 2205, 904L, Hastelloy C-276, монель, титан, цирконий"),
    ("Нормативная база", "ASME VIII Div.1 / GB/T 150; китайская лицензия на сосуды под давлением III класса"),
    ("Документация", "EN 10204 3.1, RT/UT/PT, протокол гидроиспытания, упаковочный лист, сертификат соответствия"),
])}

{quote_section('ru', "Техническое предложение", "Опишите процесс — мы подберём размер сосуда",
   "Укажите среду, объём, давление и температуру. Вы получите проверку спецификации и цену, обычно в течение двух рабочих дней. Без обязательств.", [
    "Более 20 лет производства реакторов, компания основана в 2004 году",
    "Сертификаты EN 10204 3.1, протоколы RT/UT/PT и акт гидроиспытания",
    "100 % гидроиспытание давлением 1,5 от расчётного перед отгрузкой",
])}

{faq_section("Частые вопросы", "Что обычно спрашивают покупатели", ru_faq_items)}

{cta_section("Есть параметры процесса?", "Пришлите среду, объём, давление и температуру &mdash; мы вернёмся с рассчитанной конфигурацией или прямо скажем, если аппарат выходит за пределы нашей программы.", "Запросить предложение")}"""

ru_meta = dict(
    title="Химические реакторы на заказ | WEIHAI ZHENGWEI",
    desc="Китайский производитель реакторов из нержавеющей стали и специальных сплавов: гидрирование с магнитной муфтой, 5-20 000 л, до 10 МПа, ASME VIII Div.1, сертификаты EN 10204 3.1.",
    schema=ru_org)

# ===================== THANKS =====================
def thanks_body(lang):
    if lang == "es":
        t, d, back, again = ("Solicitud recibida", "Hemos recibido su consulta. Un ingeniero revisará las condiciones del proceso y le responderá normalmente en dos días hábiles.",
                             "Volver al inicio", "Enviar otra consulta")
    else:
        t, d, back, again = ("Запрос получен", "Мы получили вашу заявку. Инженер проверит параметры процесса и ответит, как правило, в течение двух рабочих дней.",
                             "На главную", "Отправить ещё один запрос")
    return f"""<div class="page-header">
  <div class="container">
    <h1>{t}</h1>
    <p>{d}</p>
    <div class="breadcrumb"><a href="./">{back}</a></div>
  </div>
</div>

<section class="section">
  <div class="container" style="max-width:720px;">
    <p><strong>WhatsApp / WeChat:</strong> <a href="{WA}">{PHONE}</a><br><strong>Email:</strong> <a href="mailto:zwxsb-1@whzhengweihj.com">zwxsb-1@whzhengweihj.com</a></p>
    <div style="margin-top:28px;">
      <a href="./" class="btn btn-primary">{back}</a>
      <a href="./#quote" class="btn btn-outline" style="margin-left:12px;">{again}</a>
    </div>
  </div>
</section>"""


if __name__ == "__main__":
    print("ES:")
    write("es/index.html", wrap("es", es_meta, es_body, faq_schema_script(es_faq_items), local_products=False))
    write("es/thanks.html", wrap("es", dict(
        title="Solicitud recibida | WEIHAI ZHENGWEI",
        desc="Su consulta ha sido recibida. Un ingeniero revisará las condiciones del proceso y responderá en dos días hábiles.",
        schema=es_org, noindex=True, path="thanks"), thanks_body("es"), local_products=False))
    print("RU:")
    write("ru/index.html", wrap("ru", ru_meta, ru_body, faq_schema_script(ru_faq_items), local_products=False))
    write("ru/thanks.html", wrap("ru", dict(
        title="Запрос получен | WEIHAI ZHENGWEI",
        desc="Заявка получена. Инженер проверит параметры процесса и ответит в течение двух рабочих дней.",
        schema=ru_org, noindex=True, path="thanks"), thanks_body("ru"), local_products=False))
