# -*- coding: utf-8 -*-
"""Build localised product landing pages: es/products/* and ru/products/* for
industrial-reactor, hydrogenation-reactor and heat-exchanger.

Uses the existing i18n shell (scripts/i18n_lib.wrap) so the header, footer,
language switcher, hreflang set and tracking blocks are identical to the rest of
the /es/ and /ru/ subsites. Content is written by hand, not machine translated:
the spec wording has to stay identical to the English pages (ASME VIII Div.1
design basis, EN 10204 3.1, 1.5x hydrotest, <=10 MPa at production size).
"""
import os, re, sys
sys.path.insert(0, r"D:\zw\scripts")
from i18n_lib import wrap, write

BASE = "https://zhengweireactor.com"
ORG = "WEIHAI ZHENGWEI MACHINERY CO.,LTD"
P = "../../"          # pages live one directory deeper than /es/ itself

PRODUCTS = {
 "es": {
  "industrial-reactor": dict(
    apps="Las aplicaciones que más nos llegan son resina epoxi, resina poliéster, biodiésel, intermedios farmacéuticos, colorantes y auxiliares textiles. También fabricamos fermentadores de acería para destilería y planta de etanol cuando el servicio es fermentación y no síntesis química: cambia el agitador y el acabado interior, no la disciplina de cálculo. Si su consulta es por reactores químicos industriales en general, díganos el medio y el volumen y le decimos si el equipo correcto es un reactor con camisa o un simple tanque agitado.",
    title="Reactor químico industrial de acero inoxidable | WEIHAI ZHENGWEI",
    desc="Fabricamos reactores químicos con camisa o serpentín de 100 a 50.000 L, acero inoxidable 304/316L, dúplex, Hastelloy y titanio. Diseño ASME VIII Div.1, certificados EN 10204 3.1 y prueba hidrostática.",
    eyebrow="Reactores químicos a medida, calculados para su proceso",
    h1="Reactor industrial de tanque agitado",
    sub="Reactores químicos de acero inoxidable con camisa, serpentín interno o circuito externo, de 100 L a 50.000 L",
    overview=[
      "Un reactor químico industrial no se elige por catálogo. La misma capacidad de 5.000 L puede necesitar una camisa semicilíndrica, un serpentín interno o un intercambiador externo, y la diferencia la decide el calor que hay que retirar por hora, no el volumen. Cuando la consulta llega como un reactor de tanque agitado de 5.000 L, la superficie de intercambio y el tipo de sellado deciden el diseño mucho antes que el volumen.",
      "Diseñamos y fabricamos reactores de tanque agitado para síntesis química, intermedios farmacéuticos, colorantes, agroquímicos y resinas. Antes de cotizar revisamos el medio, la concentración, la temperatura de trabajo, la presión máxima y la limpieza entre lotes. Si la selección de material no resiste el medio, lo decimos antes de fabricar, no después.",
      "Nuestra línea incluye reactores de acero inoxidable 304 y 316L, y también tanques con agitador cuando la operación es solo mezcla o disolución sin reacción: en ese caso lo cotizamos como tanque de agitación, con el agitador y la camisa que la operación pide, no con la especificación de un reactor. Un tanque agitado bien dimensionado es más barato que un reactor sobredimensionado, y para disolver o mantener en suspensión no necesita más.",
    ],
    capacity_rows=[
      ("Capacidad nominal", "100 L – 50.000 L (0,1 – 50 m³; 0,1 – 50 KL)"),
      ("Presión de diseño", "Hasta 10 MPa en tamaño de producción; por encima de 10 MPa solo recipientes de menos de 30 L"),
      ("Temperatura de diseño", "−20 a 350 °C; 350–470 °C se revisa caso por caso"),
      ("Materiales", "304, 316L, dúplex 2205/2507, 904L, Hastelloy C-276 / C-22, Monel 400, titanio Gr.2"),
      ("Transferencia de calor", "Camisa simple, media caña, camisa con canales, serpentín interno, circuito externo"),
      ("Agitación", "Ancla, turbina de palas inclinadas, hidroala, disco Rushton, cinta helicoidal, combinación ancla + dispersor"),
      ("Sellado del eje", "Acoplamiento magnético de serie; sello mecánico simple o doble; prensaestopas de PTFE"),
      ("Accionamiento", "Motor antideflagrante (Ex d IIB T4 o la clase que exija su área), variador de frecuencia opcional"),
      ("Descarga", "Válvula de fondo rasante, válvula de bola o válvula de pistón; sin volumen muerto"),
      ("Acabado interior", "Decapado y pasivado; esmerilado interior según la exigencia de contacto del producto"),
    ],
    table_title="Tipos de agitador y para qué sirve cada uno",
    table_head=("Agitador", "Cuándo se elige"),
    table_rows=[
      ("Ancla o cinta helicoidal", "Medios viscosos o con sólidos que tienden a depositarse en la pared; el ancla barre la superficie y evita zonas muertas"),
      ("Turbina de palas inclinadas / hidroala", "Mezcla de líquidos de baja viscosidad y suspensión suave; bajo consumo, buen bombeo axial"),
      ("Disco Rushton", "Dispersión de gas y transferencia de materia; se usa en hidrogenación y oxidación"),
      ("Ancla + dispersor de alta cizalla", "Reacción con cambio de viscosidad dentro del mismo lote, o formulación de suspensiones"),
    ],
    highlights=[
      ("&#128290;", "Capacidad en L, m³ y KL", "La misma cifra expresada en las tres unidades, para que su hoja de proceso y nuestra cotización se comparen sin errores de conversión"),
      ("&#128274;", "Estanqueidad en el eje", "Acoplamiento magnético: no hay paso de eje, por lo que no hay camino de fuga de vapor al ambiente de trabajo"),
      ("&#9878;&#65039;", "Superficie calculada", "Camisa o serpentín dimensionados con el calor de reacción, no con la superficie de pared disponible"),
      ("&#128203;", "Expediente completo", "Certificados de material, informes de END, registro de prueba hidrostática y FAT presenciada"),
    ],
    standards_title="Base de diseño e inspección",
    standards=[
      "Diseño mecánico según ASME VIII Div.1 y GB150; el código aplicable se indica en el plano, no se sobreentiende",
      "Certificados de material EN 10204 3.1 para chapa, forja, brida y consumibles de soldadura, con número de colada trazable en el plano y en la placa de características",
      "END en la extensión acordada: RT, UT, PT o MT según la categoría de soldadura que especifique",
      "Prueba hidrostática a 1,5 × la presión de diseño, con registro firmado",
      "FAT presenciada por su ingeniero o por la agencia de inspección de tercera parte que usted designe",
    ],
    faq=[
      ("¿Cuál es la capacidad mínima?", "Fabricamos desde 100 L en escala piloto; para laboratorio y kilo lab trabajamos desde 100 mL en recipientes de presión."),
      ("¿Trabajan con acero inoxidable 316L o necesito otro grado?", "El 316L es el estándar. Si hay cloruros, el grado sube a dúplex, 904L, titanio o Hastelloy según la concentración y la temperatura; pedimos ambos datos antes de cotizar."),
      ("¿Entregan certificados de material?", "Sí: EN 10204 3.1 como estándar, con trazabilidad de colada al plano y a la placa de características."),
    ],
  ),
  "hydrogenation-reactor": dict(
    title="Reactor de hidrogenación y reactor a presión | WEIHAI ZHENGWEI",
    desc="Reactores de hidrogenación con acoplamiento magnético y reactor de alta presión hasta 20 MPa en tamaño pequeño y 10 MPa en producción. Hastelloy C-276, 316L, disco de ruptura y certificados EN 10204 3.1.",
    eyebrow="Hidrogenación catalítica con acoplamiento magnético",
    h1="Reactor de hidrogenación y reactor a presión",
    sub="Reactor a presión con agitador de disco para dispersión de gas, de 100 mL a 50.000 L, hasta 20 MPa en tamaño pequeño",
    overview=[
      "La hidrogenación tiene dos problemas, y el segundo casi nunca aparece en la cotización: la dispersión del gas en el líquido y la estanqueidad del eje. Un reactor a presión mal sellado no falla en la prueba, falla en el turno de noche con hidrógeno en el ambiente.",
      "Un reactor de alta presión para hidrogenación se especifica por la presión parcial de hidrógeno, no por la presión total del manómetro, y esa diferencia decide el espesor de la pared y el tipo de cierre. Por eso el acoplamiento magnético es el estándar en esta línea: no hay paso de eje, no hay prensaestopas que se desgaste y no hay camino de fuga de vapor. El agitador se elige para dispersar gas (disco Rushton o hélice de bombeo descendente), no para mezclar líquidos.",
    ],
    capacity_rows=[
      ("Capacidad", "100 mL – 10 L (laboratorio) / 30 L – 50.000 L (piloto y producción)"),
      ("Presión de diseño", "Hasta 20 MPa en recipientes pequeños; hasta 10 MPa en tamaño de producción"),
      ("Temperatura", "−20 a 350 °C"),
      ("Materiales", "316L, Hastelloy C-276 / C-22, dúplex, titanio; opción de revestimiento interior"),
      ("Sello", "Acoplamiento magnético; sello mecánico doble con fluido de barrera cuando el proceso lo exige"),
      ("Seguridad", "Disco de ruptura y válvula de alivio dimensionados con el proceso, no como opción posterior"),
      ("Entradas de cabeza", "Gas, muestreo, termopar, manómetro, válvula de seguridad, disco de ruptura"),
      ("Documentación", "EN 10204 3.1, informes de END, prueba hidrostática, FAT presenciada"),
    ],
    table_title="Qué cambia cuando el reactor es de hidrogenación",
    table_head=("Elemento", "Diferencia frente a un reactor estándar"),
    table_rows=[
      ("Agitador", "Diseñado para dispersar gas: disco Rushton o hélice de bombeo descendente, con velocidad periférica calculada para el kLa objetivo"),
      ("Sello", "Acoplamiento magnético o doble sello mecánico con barrera; nunca prensaestopas simple en servicio de hidrógeno"),
      ("Cabeza", "Entrada de gas, válvula de muestreo, disco de ruptura y alivio en el mismo cabezal, con el caudal de alivio calculado"),
      ("Material", "Hastelloy cuando hay cloruros o medios que atacan al 316L; el grado se decide con la concentración y la temperatura"),
    ],
    highlights=[
      ("&#128274;", "Sin paso de eje", "Acoplamiento magnético: el vapor del proceso no tiene camino hacia la sala"),
      ("&#9888;&#65039;", "Alivio calculado", "Disco de ruptura y válvula de alivio forman parte de la especificación desde el inicio"),
      ("&#128202;", "Presión por proceso", "20 MPa en tamaño pequeño, 10 MPa en producción: la cifra la fija su química"),
      ("&#128203;", "Expediente auditable", "EN 10204 3.1, END, hidrostática y FAT presenciada por usted o por una TPI"),
    ],
    standards_title="Base de diseño e inspección",
    standards=[
      "Diseño mecánico según ASME VIII Div.1 y GB150, indicado en el juego de planos",
      "Certificados de material EN 10204 3.1 con trazabilidad de colada",
      "END (RT, UT, PT, MT) en la extensión acordada en el acuerdo técnico",
      "Prueba hidrostática a 1,5 × la presión de diseño; prueba neumática solo cuando la hidrostática no es practicable",
      "FAT presenciada; agencia de inspección de tercera parte bienvenida",
    ],
    faq=[
      ("¿Qué presión máxima pueden ofrecer?", "Hasta 20 MPa en recipientes pequeños (por debajo de 30 L) y hasta 10 MPa en tamaño de producción. Por encima de 10 MPa en gran volumen no es un rango que fabriquemos."),
      ("¿Por qué acoplamiento magnético y no sello mecánico?", "Porque en hidrogenación la fuga no es una pérdida de producto, es un riesgo de incendio o explosión. El acoplamiento elimina el paso de eje; el sello doble con barrera es la alternativa cuando el par es alto."),
      ("¿Se puede convertir un reactor existente?", "Se evalúa caso por caso: cambio de sello, de agitador y de cabeza. Necesitamos el plano del recipiente y las condiciones de servicio."),
    ],
  ),
  "heat-exchanger": dict(
    apps="Los equipos se instalan en refinería, petroquímica, alimentos y bebidas, ingenio azucarero y cervecería: condensadores, enfriadores de mosto y de masa de reacción, calentadores con vapor. El cuerpo de intercambio tubular de un evaporador se fabrica aquí; un evaporador de placas completo con separador y bombeo, no. Tampoco fabricamos intercambiadores de cobre ni paquetes de placas soldadas o brazadas, y no somos distribuidores de Alfa Laval: lo que cotizamos sale de nuestra planta.",
    title="Intercambiador de calor de carcasa y tubos y de placas | WEIHAI ZHENGWEI",
    desc="Fabricante de intercambiadores de calor de carcasa y tubos, placas, doble tubo, tubo concéntrico y serpentín. Acero inoxidable 316L, dúplex, titanio y Hastelloy. Carcasa y tubos con haz extraíble.",
    eyebrow="Intercambiadores de calor para reactores y plantas de proceso",
    h1="Intercambiador de calor de carcasa y tubos y de placas",
    sub="Intercambiador de calor tubular, de placas, de doble tubo, de tubo concéntrico, de serpentín y de camisa, en el mismo material que las partes en contacto",
    overview=[
      "En una planta química la transferencia de calor se reparte entre dos equipos: la superficie que va montada sobre el reactor (camisa o serpentín) y el intercambiador que está al lado, en el circuito de enfriamiento o en el condensador. Fabricamos los dos, en el mismo grado de material, para que el deber térmico no quede partido entre dos proveedores que no se hablan.",
      "El criterio de selección no es la superficie, es el ensuciamiento. Un intercambiador de placas es compacto y eficiente, pero si el fluido deposita sólidos el paquete se atasca y se limpia mal; en ese caso la solución es carcasa y tubos con haz en U o cabezal flotante, que se extrae para limpiar y para taponar tubos.",
    ],
    capacity_rows=[
      ("Tipos", "Carcasa y tubos (tubo fijo, haz en U, cabezal flotante), placas con juntas, doble tubo, tubo concéntrico, tubo aleteado, camisa media caña, serpentín interno"),
      ("Materiales", "304, 316L, dúplex, titanio, Hastelloy C-276; placas en 316L"),
      ("Diseño mecánico", "ASME VIII Div.1 como base de diseño; TEMA como referencia de construcción cuando el proyecto lo pide"),
      ("Documentación", "EN 10204 3.1, informes de END, prueba hidrostática"),
      ("Mantenimiento", "Haz extraíble en U y cabezal flotante; placas que se abren sin desmontar la tubería de proceso"),
      ("Aplicaciones", "Condensadores de cabeza de columna, enfriamiento de masa de reacción, calentamiento con vapor, circuitos de agua de enfriamiento con cloruros"),
    ],
    table_title="Tipos de intercambiador y cuándo conviene cada uno",
    table_head=("Tipo", "Servicio típico"),
    table_rows=[
      ("Carcasa y tubos — tubo fijo", "Servicio limpio, sin ensuciamiento apreciable; la opción más económica"),
      ("Carcasa y tubos — haz en U", "Un fluido sucio o con tendencia a depositar; el haz se extrae y se limpia por fuera"),
      ("Carcasa y tubos — cabezal flotante", "Diferencia térmica alta entre carcasa y tubos, o limpieza mecánica por el interior de los tubos"),
      ("Placas con juntas", "Salto térmico pequeño, circuitos limpios, espacio reducido; se abre para inspección"),
      ("Doble tubo / tubo concéntrico", "Caudal pequeño, presión alta, fluido viscoso"),
      ("Tubo aleteado / enfriado por aire", "Donde no hay agua de enfriamiento fiable o su coste domina la operación"),
      ("Camisa media caña o serpentín interno", "Calefacción o refrigeración sobre la pared del reactor, con coeficiente superior al de una camisa simple"),
    ],
    highlights=[
      ("&#128295;", "Haz extraíble", "En U y cabezal flotante el haz sale para limpiar y para taponar tubos sin cortar la planta"),
      ("&#128167;", "Serpentín y camisa", "La superficie montada en el reactor y el intercambiador externo se calculan juntos"),
      ("&#9878;&#65039;", "Material honesto", "Dúplex o titanio cuando el agua de enfriamiento trae cloruros; no vendemos 316L donde va a picarse"),
      ("&#128203;", "Sin sorpresas", "EN 10204 3.1, END y prueba hidrostática en el mismo expediente que el recipiente"),
    ],
    standards_title="Lo que no fabricamos, y por qué importa decirlo",
    standards=[
      "Los intercambiadores de grafito en bloque son habituales en ácido clorhídrico y sulfúrico; no los fabricamos, y cuando el grafito es realmente la respuesta lo decimos en lugar de cotizar una aleación que no va a durar",
      "Las placas soldadas y brazadas (sin juntas) no forman parte de nuestra línea; ofrecemos placas con juntas y carcasa y tubos",
      "Cuando una aleación sí resiste el servicio, cotizamos la aleación: 316L, dúplex 2205/2507, titanio Gr.2 o Hastelloy C-276",
      "Diseño mecánico según ASME VIII Div.1; certificados de material EN 10204 3.1 e informes de END",
    ],
    faq=[
      ("¿Fabricante de intercambiadores de calor o solo distribuidor?", "Fabricante: cortamos, rolados y soldamos en nuestra planta, y el expediente de material e inspección sale con el equipo."),
      ("¿Pueden darme el precio de un intercambiador de placas?", "Con medio, caudales, temperaturas de entrada y salida y pérdida de carga admisible. Sin esos cinco datos cualquier precio es una adivinanza."),
      ("¿Trabajan con agua de enfriamiento con cloruros?", "Sí, y es la razón por la que preguntamos por la calidad del agua: con cloruros el 316L puede picarse y el grado sube a dúplex o titanio."),
    ],
  ),
 },
 "ru": {
  "industrial-reactor": dict(
    apps="Чаще всего к нам приходят за реакторами для эпоксидных и полиэфирных смол, биодизеля, фармацевтических полупродуктов, красителей и удобрений. Промышленные химические реакторы и реактор нержавеющий (в разговорной формулировке заказчика) — это один и тот же аппарат с рубашкой и мешалкой; отличаются только требования к отделке и комплекту документов. Для реагентов и бытовой химии обычно достаточно аппарата без высокого давления: мы говорим об этом до расчёта цены, чтобы не продавать рубашку высокого давления там, где она не нужна.",
    title="Промышленный химический реактор из нержавеющей стали | WEIHAI ZHENGWEI",
    desc="Изготовление реакторов с рубашкой или змеевиком от 100 до 50 000 л: нержавеющая сталь 304/316L, дуплекс, хастеллой, титан. Расчёт по ASME VIII Div.1, сертификаты EN 10204 3.1, гидроиспытание.",
    eyebrow="Химические реакторы под ваш процесс",
    h1="Промышленный химический реактор с мешалкой",
    sub="Реакторы из нержавеющей стали с рубашкой, внутренним змеевиком или внешним контуром, от 100 до 50 000 л",
    overview=[
      "Промышленный реактор не выбирают по каталогу. Один и тот же объём 5 000 л может требовать полую рубашку, внутренний змеевик или выносной теплообменник, и разницу определяет количество тепла, которое нужно снять за час, а не литраж.",
      "Мы проектируем и изготавливаем реакторы с мешалкой для химического синтеза, фармацевтических полупродуктов, красителей, агрохимии и смол. До расчёта цены мы разбираем среду, концентрацию, рабочую температуру, давление и межоперационную мойку. Если выбранный материал не держит среду, мы говорим об этом до изготовления, а не после.",
      "Изготовление реакторов на заказ идёт от технологической карты, а не от каталожного размера: реактор непрерывного действия (реактор идеального смешения непрерывного действия, CSTR) и периодический аппарат одного объёма имеют разную рубашку, разную мешалку и разную обвязку. Цена зависит от марки стали, давления, типа уплотнения и объёма комплекта документов — поэтому мы называем стоимость после того, как эти четыре пункта зафиксированы, а не до.",
    ],
    capacity_rows=[
      ("Номинальный объём", "100 – 50 000 л (0,1 – 50 м³; 0,1 – 50 KL)"),
      ("Расчётное давление", "До 10 МПа в производственном исполнении; свыше 10 МПа только аппараты объёмом менее 30 л"),
      ("Расчётная температура", "−20 … 350 °C; 350–470 °C рассматривается отдельно"),
      ("Материалы", "304, 316L, дуплекс 2205/2507, 904L, хастеллой C-276 / C-22, монель 400, титан Gr.2"),
      ("Теплообмен", "Простая рубашка, полутрубная рубашка, рубашка с каналами, внутренний змеевик, выносной контур"),
      ("Перемешивание", "Якорная, лопастная, гидрокрыло, дисковая (Раштона), ленточная, комбинированная якорь + диссольвер"),
      ("Уплотнение вала", "Магнитная муфта в базовом исполнении; одинарное или двойное торцевое уплотнение; сальник из ПТФЭ"),
      ("Привод", "Взрывозащищённый двигатель (Ex d IIB T4 или класс, требуемый вашей зоной), частотное регулирование опционально"),
      ("Разгрузка", "Заподлицо с днищем клапан, шаровой клапан или поршневой клапан; без «мёртвого» объёма"),
      ("Отделка", "Травление и пассивация; шлифовка внутренней поверхности по требованию к контакту с продуктом"),
    ],
    table_title="Тип мешалки и когда он нужен",
    table_head=("Мешалка", "Когда выбирается"),
    table_rows=[
      ("Якорная или ленточная", "Вязкие среды и склонные к осаждению твёрдые фазы; якорь снимает слой со стенки и убирает застойные зоны"),
      ("Лопастная / гидрокрыло", "Смешение маловязких жидкостей и мягкое поддержание во взвеси; низкое энергопотребление, хороший осевой поток"),
      ("Дисковая (Раштона)", "Диспергирование газа и массопередача; применяется в гидрировании и окислении"),
      ("Якорь + высокосдвиговый диссольвер", "Реакция с изменением вязкости внутри одной загрузки или получение суспензий"),
    ],
    highlights=[
      ("&#128290;", "Объём в л, м³ и KL", "Одна и та же величина в трёх единицах, чтобы технологическая карта и наше предложение сравнивались без ошибок пересчёта"),
      ("&#128274;", "Герметичность по валу", "Магнитная муфта: вала в аппарат нет, значит нет и пути выхода паров в помещение"),
      ("&#9878;&#65039;", "Рассчитанная поверхность", "Рубашка или змеевик считаются по теплоте реакции, а не по располагаемой площади стенки"),
      ("&#128203;", "Полный комплект документов", "Сертификаты на материал, протоколы НК, запись гидроиспытания и FAT с вашим участием"),
    ],
    standards_title="Основание расчёта и контроль",
    standards=[
      "Механический расчёт по ASME VIII Div.1 и GB150; применяемый код указан на чертеже, а не подразумевается",
      "Сертификаты EN 10204 3.1 на лист, поковку, фланец и сварочные материалы с прослеживаемостью номера плавки до чертежа и шильдика",
      "Неразрушающий контроль в согласованном объёме: RT, UT, PT или MT по указанной вами категории швов",
      "Гидроиспытание при 1,5 × расчётного давления с подписанным протоколом",
      "FAT с вашим инженером или с назначенной вами независимой инспекцией (TPI)",
    ],
    faq=[
      ("Какой минимальный объём вы делаете?", "От 100 л в пилотном исполнении; для лаборатории и kilo lab — от 100 мл в аппаратах под давлением."),
      ("Нужен ли 316L или можно другой сплав?", "316L — базовый вариант. При наличии хлоридов марка поднимается до дуплекса, 904L, титана или хастеллоя в зависимости от концентрации и температуры; оба параметра мы запрашиваем до расчёта цены."),
      ("Вы даёте сертификаты на материал?", "Да: EN 10204 3.1 в стандартном исполнении, с прослеживаемостью плавки до чертежа и шильдика."),
    ],
  ),
  "hydrogenation-reactor": dict(
    title="Реактор гидрирования и аппарат высокого давления | WEIHAI ZHENGWEI",
    desc="Реакторы гидрирования с магнитной муфтой и аппараты высокого давления: до 20 МПа в малом объёме и до 10 МПа в производственном исполнении. Хастеллой C-276, разрывная мембрана, EN 10204 3.1.",
    eyebrow="Каталитическое гидрирование с магнитной муфтой",
    h1="Реактор гидрирования и аппарат высокого давления",
    sub="Аппарат под давлением с дисковой мешалкой для диспергирования газа, от 100 мл до 50 000 л, до 20 МПа в малом объёме",
    overview=[
      "У гидрирования две проблемы, и вторая почти никогда не попадает в предложение: диспергирование газа в жидкости и герметичность вала. Плохо уплотнённый аппарат под давлением отказывает не на испытании, а в ночную смену, когда водород оказывается в помещении.",
      "Поэтому магнитная муфта в этой линейке — стандарт: вала в аппарат нет, сальника, который изнашивается, нет, пути выхода паров нет. Мешалку подбирают под диспергирование газа (дисковая или винтовая с нисходящим потоком), а не под перемешивание жидкостей.",
    ],
    capacity_rows=[
      ("Объём", "100 мл – 10 л (лаборатория) / 30 – 50 000 л (пилот и производство)"),
      ("Расчётное давление", "До 20 МПа в малых аппаратах; до 10 МПа в производственном исполнении"),
      ("Температура", "−20 … 350 °C"),
      ("Материалы", "316L, хастеллой C-276 / C-22, дуплекс, титан; опция внутренней облицовки"),
      ("Уплотнение", "Магнитная муфта; двойное торцевое уплотнение с запирающей жидкостью, когда требует процесс"),
      ("Безопасность", "Разрывная мембрана и предохранительный клапан рассчитаны под процесс, а не добавляются после"),
      ("Штуцеры на крышке", "Газ, отбор пробы, термопара, манометр, предохранительный клапан, разрывная мембрана"),
      ("Документация", "EN 10204 3.1, протоколы НК, гидроиспытание, FAT с вашим участием"),
    ],
    table_title="Что меняется, когда аппарат работает на гидрировании",
    table_head=("Элемент", "Отличие от обычного реактора"),
    table_rows=[
      ("Мешалка", "Рассчитана на диспергирование газа: дисковая или винтовая с нисходящим потоком, окружная скорость под целевой kLa"),
      ("Уплотнение", "Магнитная муфта или двойное торцевое с запирающей жидкостью; одинарный сальник в водородной среде не применяется"),
      ("Крышка", "Подвод газа, пробоотбор, разрывная мембрана и клапан на одной крышке, с расчётом расхода сброса"),
      ("Материал", "Хастеллой при хлоридах и средах, которые не держит 316L; марка определяется концентрацией и температурой"),
    ],
    highlights=[
      ("&#128274;", "Вала в аппарат нет", "Магнитная муфта: пары процесса не имеют пути в помещение"),
      ("&#9888;&#65039;", "Сброс рассчитан", "Разрывная мембрана и предохранительный клапан входят в спецификацию сразу"),
      ("&#128202;", "Давление от процесса", "20 МПа в малом объёме, 10 МПа в производстве — цифру задаёт ваша химия"),
      ("&#128203;", "Проверяемый комплект", "EN 10204 3.1, НК, гидроиспытание и FAT с вами или с TPI"),
    ],
    standards_title="Основание расчёта и контроль",
    standards=[
      "Механический расчёт по ASME VIII Div.1 и GB150, указан в комплекте чертежей",
      "Сертификаты EN 10204 3.1 с прослеживаемостью плавки",
      "НК (RT, UT, PT, MT) в объёме, согласованном в техническом соглашении",
      "Гидроиспытание при 1,5 × расчётного давления; пневмоиспытание только когда гидроиспытание невыполнимо",
      "FAT с вашим участием; независимая инспекция приветствуется",
    ],
    faq=[
      ("Какое максимальное давление вы делаете?", "До 20 МПа в малых аппаратах (менее 30 л) и до 10 МПа в производственном исполнении. Выше 10 МПа при большом объёме — не наш диапазон."),
      ("Почему магнитная муфта, а не торцевое уплотнение?", "Потому что в гидрировании утечка — это не потеря продукта, а риск пожара или взрыва. Муфта убирает вал; двойное уплотнение с запирающей жидкостью — альтернатива при высоком моменте."),
      ("Можно ли переделать существующий аппарат?", "Рассматривается индивидуально: замена уплотнения, мешалки и крышки. Нужны чертёж аппарата и параметры службы."),
    ],
  ),
  "heat-exchanger": dict(
    apps="Изготовление кожухотрубных и пластинчатых теплообменников ведётся на нашей площадке; воздушный теплообменник и аппараты для НПЗ собираются по тому же циклу — расчёт, вальцовка, сварка, НК, гидроиспытание. Медные и паяные теплообменники мы не делаем, и это не позиция поставщика, а отсутствие линии: если по расчёту нужен именно паяный пакет, лучше сказать сразу. Альфа Лаваль — не мы: мы не дистрибьютор, всё, что мы предлагаем, изготовлено у нас.",
    title="Кожухотрубный и пластинчатый теплообменник | WEIHAI ZHENGWEI",
    desc="Изготовление кожухотрубных теплообменников, пластинчатых, «труба в трубе», битермических и змеевиковых. Нержавеющая сталь 316L, дуплекс, титан, хастеллой. Съёмный трубный пучок.",
    eyebrow="Теплообменники для реакторов и технологических линий",
    h1="Кожухотрубный и пластинчатый теплообменник",
    sub="Кожухотрубный, пластинчатый, «труба в трубе», битермический, змеевиковый и рубашечный теплообменник в том же материале, что и контактирующие части",
    overview=[
      "На химическом производстве теплообмен делится между двумя аппаратами: поверхностью на самом реакторе (рубашка или змеевик) и теплообменником рядом — в контуре охлаждения или в конденсаторе. Мы делаем оба, в одной марке материала, чтобы тепловая нагрузка не оказалась разделена между двумя поставщиками, которые не разговаривают друг с другом.",
      "Изготовление теплообменников на заказ охватывает и нефтепереработку: теплообменник для нефтепереработки обычно требует съёмного пучка и запаса по загрязнению, потому что чистка планируется заранее, а не после остановки. Критерий выбора — не площадь, а загрязнение. Пластинчатый аппарат компактен и эффективен, но если среда откладывает твёрдую фазу, пакет забивается и плохо моется; в этом случае решение — кожухотрубный с U-образным пучком или с плавающей головкой, который вынимается для чистки и глушения труб.",
    ],
    capacity_rows=[
      ("Типы", "Кожухотрубный (с неподвижной трубной решёткой, U-образный, с плавающей головкой), пластинчатый разборный, «труба в трубе», битермический, оребрённый, полутрубная рубашка, внутренний змеевик"),
      ("Материалы", "304, 316L, дуплекс, титан, хастеллой C-276; пластины 316L"),
      ("Механический расчёт", "ASME VIII Div.1 как основание расчёта; TEMA как ориентир по конструкции, если требует проект"),
      ("Документация", "EN 10204 3.1, протоколы НК, гидроиспытание"),
      ("Обслуживание", "Съёмный U-образный пучок и плавающая головка; разборный пакет пластин без демонтажа технологического трубопровода"),
      ("Применение", "Конденсаторы верха колонны, охлаждение реакционной массы, нагрев паром, контуры оборотной воды с хлоридами"),
    ],
    table_title="Типы теплообменников и когда какой нужен",
    table_head=("Тип", "Типовое назначение"),
    table_rows=[
      ("Кожухотрубный — неподвижная решётка", "Чистый поток без заметного загрязнения; самый экономичный вариант"),
      ("Кожухотрубный — U-образный пучок", "Одна из сред грязная или склонна к отложениям; пучок вынимается и чистится снаружи"),
      ("Кожухотрубный — плавающая головка", "Большой перепад температур между кожухом и трубами либо механическая чистка изнутри труб"),
      ("Пластинчатый разборный", "Малый температурный напор, чистые контуры, стеснённые габариты; открывается для осмотра"),
      ("«Труба в трубе» / битермический", "Малый расход, высокое давление, вязкая среда"),
      ("Оребрённый / воздушного охлаждения", "Там, где нет надёжной воды или её стоимость определяет эксплуатацию"),
      ("Полутрубная рубашка или внутренний змеевик", "Нагрев или охлаждение по стенке реактора, с коэффициентом выше простой рубашки"),
    ],
    highlights=[
      ("&#128295;", "Съёмный пучок", "U-образный и с плавающей головкой пучок вынимается для чистки и глушения труб без остановки линии"),
      ("&#128167;", "Змеевик и рубашка", "Поверхность на реакторе и выносной теплообменник считаются вместе"),
      ("&#9878;&#65039;", "Честный материал", "Дуплекс или титан, когда в оборотной воде хлориды; мы не продаём 316L туда, где он будет питтинговать"),
      ("&#128203;", "Без сюрпризов", "EN 10204 3.1, НК и гидроиспытание в одном комплекте с аппаратом"),
    ],
    standards_title="Чего мы не делаем — и почему об этом нужно сказать",
    standards=[
      "Блочные графитовые теплообменники распространены в соляной и серной кислоте; мы их не изготавливаем и говорим об этом прямо, вместо того чтобы предлагать сплав, который не выдержит",
      "Паяные и сварные пластинчатые пакеты (без прокладок) не входят в нашу линейку; предлагаем разборные пластинчатые и кожухотрубные",
      "Когда сплав действительно держит среду, предлагаем сплав: 316L, дуплекс 2205/2507, титан Gr.2 или хастеллой C-276",
      "Механический расчёт по ASME VIII Div.1; сертификаты EN 10204 3.1 и протоколы НК",
    ],
    faq=[
      ("Вы производитель теплообменников или посредник?", "Производитель: резка, вальцовка и сварка выполняются на нашей площадке, комплект документов по материалу и контролю идёт с аппаратом."),
      ("Можете дать цену пластинчатого теплообменника?", "По среде, расходам, температурам на входе и выходе и допустимой потере напора. Без этих пяти параметров любая цена — догадка."),
      ("Работаете с оборотной водой, где есть хлориды?", "Да, именно поэтому мы спрашиваем качество воды: при хлоридах 316L может питтинговать, и марка поднимается до дуплекса или титана."),
    ],
  ),
 },
}

FORM = {
 "es": dict(
   subject="[es] Consulta producto /es/products", from_name="zhengweireactor.com /es/",
   redirect="https://zhengweireactor.com/es/thanks?src=lp-es-product",
   labels=[("Nombre", "Su nombre", True, "text"), ("Empresa", "Nombre de la empresa", True, "text"),
           ("Correo corporativo", "usted@empresa.com", True, "email"), ("País", "México, España, Argentina…", False, "text")],
   ta=("message", "¿Qué necesita conseguir?", "Medio, volumen, presión y temperatura, tiempo de lote, puerto de entrega…"),
   submit="Enviar solicitud",
   note="Sus datos se utilizan únicamente para responder a esta consulta.",
   title="Solicitar cotización", eyebrow="Contacto técnico",
   desc="Indique medio, volumen, presión y temperatura. Respondemos con una especificación, no con una lista de precios."),
 "ru": dict(
   subject="[ru] Запрос по продукции /ru/products", from_name="zhengweireactor.com /ru/",
   redirect="https://zhengweireactor.com/ru/thanks?src=lp-ru-product",
   labels=[("Имя", "Ваше имя", True, "text"), ("Компания", "Название компании", True, "text"),
           ("Рабочий email", "you@company.ru", True, "email"), ("Страна", "Россия, Казахстан, Узбекистан…", False, "text")],
   ta=("message", "Какую задачу нужно решить?", "Среда, объём, давление и температура, длительность цикла, порт поставки…"),
   submit="Отправить запрос",
   note="Ваши данные используются только для ответа на этот запрос.",
   title="Запросить предложение", eyebrow="Технический контакт",
   desc="Укажите среду, объём, давление и температуру. Мы ответим спецификацией, а не прайс-листом."),
}

KEYS = {"es": ("name", "company", "email", "country"), "ru": ("name", "company", "email", "country")}


def form_section(lang, prodname, slug):
    F = FORM[lang]
    fields = ""
    for (lab, ph, req, t), n in zip(F["labels"], KEYS[lang]):
        fields += ('<div class="form-row"><div class="form-group">'
                   f'<label for="{n}">{lab}</label>'
                   f'<input id="{n}" name="{n}" type="{t}" placeholder="{ph}"{" required" if req else ""}>'
                   '</div></div>\n')
    tn, tl, tp = F["ta"]
    return f"""<section class="section" id="quote" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{F['eyebrow']}</p>
      <h2 class="section-title">{F['title']} — {prodname}</h2>
      <p class="section-desc">{F['desc']}</p>
    </div>
    <form class="contact-form" action="https://api.web3forms.com/submit" method="POST" style="max-width:760px;">
      <input type="hidden" name="access_key" value="d7322e16-8a80-4989-a825-d3255552a57a">
      <input type="hidden" name="subject" value="{F['subject']}">
      <input type="hidden" name="from_name" value="{F['from_name']}">
      <input type="hidden" name="redirect" value="{F['redirect']}">
      <input type="hidden" name="form_locale" value="{lang}">
      <input type="hidden" name="form_page" value="https://zhengweireactor.com/{lang}/products/{slug}">
      <input type="checkbox" name="botcheck" class="hidden" tabindex="-1" autocomplete="off" style="display:none">
{fields}      <div class="form-group"><label for="message">{tl}</label><textarea id="message" name="message" rows="4" placeholder="{tp}"></textarea></div>
      <button type="submit" class="btn btn-primary btn-lg">{F['submit']}</button>
      <p style="margin-top:14px;font-size:.82rem;color:var(--steel);">{F['note']}</p>
    </form>
  </div>
</section>"""


def build(lang, slug):
    d = PRODUCTS[lang][slug]
    prod_name = {"es": {"industrial-reactor": "Reactor industrial", "hydrogenation-reactor": "Reactor de hidrogenación",
                        "heat-exchanger": "Intercambiador de calor"},
                 "ru": {"industrial-reactor": "Промышленный реактор", "hydrogenation-reactor": "Реактор гидрирования",
                        "heat-exchanger": "Теплообменник"}}[lang][slug]
    nav = {"es": ("Inicio", "Productos", "Ficha técnica"), "ru": ("Главная", "Продукция", "Технические данные")}[lang]
    img = {"industrial-reactor": "prod-industrial", "hydrogenation-reactor": "prod-hydrogenation",
           "heat-exchanger": "prod-heatex"}[slug]

    cap_rows = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td></tr>\n" for a, b in d["capacity_rows"])
    t_rows = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td></tr>\n" for a, b in d["table_rows"])
    hi = "".join(f"""      <div class="highlight-item"><span class="highlight-icon">{ic}</span><div><strong>{t}</strong><span>{x}</span></div></div>\n"""
                 for ic, t, x in d["highlights"])
    st = "".join(f"      <li><span class=\"check\">&#10003;</span> {x}</li>\n" for x in d["standards"])
    faq_html = "".join(f"""      <div class="faq-item"><h3>{q}</h3><p>{a}</p></div>\n""" for q, a in d["faq"])
    faq_schema = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q,
                                  "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}
    import json
    schema_extra = ('<script type="application/ld+json">\n' + json.dumps(faq_schema, ensure_ascii=False, indent=1) + '\n</script>')

    body = f"""<div class="page-header">
  <div class="container">
    <p class="section-eyebrow">{d['eyebrow']}</p>
    <h1>{d['h1']}</h1>
    <p>{d['sub']}</p>
    <div class="breadcrumb"><a href="../index.html">{nav[0]}</a> &gt; <a href="../index.html#products">{nav[1]}</a> &gt; {prod_name}</div>
  </div>
</div>

<section class="section">
  <div class="container">
    <div class="product-showcase">
      <div class="product-main-img"><img src="{P}images/{img}.webp" alt="{prod_name}" loading="lazy"></div>
      <div class="product-details">
        <h2>{prod_name}</h2>
{''.join(f'<p>{para}</p>' for para in d['overview'])}
        <div class="specs-table-wrapper">
          <table class="specs-table">
            <thead><tr><th>{'Parámetro' if lang=='es' else 'Параметр'}</th><th>{'Especificación' if lang=='es' else 'Исполнение'}</th></tr></thead>
            <tbody>
{cap_rows}            </tbody>
          </table>
        </div>
        <div class="product-highlights">
{hi}        </div>
        <a href="#quote" class="btn btn-primary btn-lg">{'Solicitar cotización' if lang=='es' else 'Запросить предложение'}</a>
      </div>
    </div>
  </div>
</section>

<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{nav[2]}</p>
      <h2 class="section-title">{d['table_title']}</h2>
    </div>
    <div class="specs-table-wrapper">
      <table class="specs-table">
        <thead><tr><th>{d['table_head'][0]}</th><th>{d['table_head'][1]}</th></tr></thead>
        <tbody>
{t_rows}        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{'Calidad' if lang=='es' else 'Качество'}</p>
      <h2 class="section-title">{d['standards_title']}</h2>
    </div>
    <ul class="feature-list feature-list-lg">
{st}    </ul>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{'Aplicaciones' if lang=='es' else 'Применение'}</p>
      <h2 class="section-title">{'Dónde se instala y qué no fabricamos' if lang=='es' else 'Где применяется и чего мы не делаем'}</h2>
    </div>
    <p>{d.get('apps','')}</p>
  </div>
</section>

<section class="section" style="background:var(--gray-100);">
  <div class="container">
    <div class="section-header">
      <p class="section-eyebrow">{'Preguntas frecuentes' if lang=='es' else 'Частые вопросы'}</p>
      <h2 class="section-title">{'Lo que nos preguntan antes de cotizar' if lang=='es' else 'Что спрашивают до расчёта цены'}</h2>
    </div>
{faq_html}  </div>
</section>

{form_section(lang, prod_name, slug)}"""

    meta = dict(path=f"products/{slug}",
                title=d["title"], desc=d["desc"],
                schema={"@context": "https://schema.org", "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": nav[0], "item": f"{BASE}/{lang}/"},
                            {"@type": "ListItem", "position": 2, "name": nav[1], "item": f"{BASE}/{lang}/"},
                            {"@type": "ListItem", "position": 3, "name": prod_name, "item": f"{BASE}/{lang}/products/{slug}"}]})
    html = wrap(lang, meta, body, schema_extra=schema_extra, prefix=P)
    # inside /es/products/ the three localised products link to each other locally; everything else stays on the English site
    for s in ("industrial-reactor", "hydrogenation-reactor", "heat-exchanger"):
        html = html.replace(f'href="{P}products/{s}.html"', f'href="{s}.html"')
    return html


if __name__ == "__main__":
    n = 0
    for lang in ("es", "ru"):
        for slug in ("industrial-reactor", "hydrogenation-reactor", "heat-exchanger"):
            rel = f"{lang}/products/{slug}.html"
            write(rel, build(lang, slug))
            n += 1
    print("built %d localised product pages" % n)
