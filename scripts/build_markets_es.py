# -*- coding: utf-8 -*-
"""生成 /es/markets/mexico。"""
import sys, re
sys.path.insert(0, r"D:\zw\scripts")
import build_markets_ru2 as R2
from build_markets_ru2 import sec, apps, feats, grids, table, faqs, rel, faq_schema, org_meta
from i18n_lib import wrap, write, BASE

PRE = R2.PRE
WA = R2.WA


def head_es(h1, lede, crumb):
    return f"""<div class="page-header">
  <div class="container">
    <h1>{h1}</h1>
    <p>{lede}</p>
    <div class="breadcrumb"><a href="{PRE}index.html">Inicio</a> &gt; <a href="{PRE}markets.html">Mercados</a> &gt; {crumb}</div>
  </div>
</div>
"""


def cta_es(h2, p, btn):
    return f"""<section class="section cta">
  <div class="container">
    <div class="cta-box">
      <h2>{h2}</h2>
      <p>{p}</p>
      <div class="cta-actions">
        <a href="{PRE}inquiry.html" class="btn btn-primary btn-lg">{btn}</a>
        <a href="{WA}" class="btn btn-outline btn-lg">WhatsApp</a>
      </div>
    </div>
  </div>
</section>"""


CAP_ES = [
    ("Volumen", "50&ndash;20.000 L", "por debajo de 50 L, unidades piloto y de laboratorio"),
    ("Presión de diseño", "hasta 10 MPa (más de 30 L); hasta 20 MPa (hasta 10 L)", "por encima de 10 MPa en tamaño de producción no aceptamos el pedido"),
    ("Temperatura de diseño", "&minus;20 &hellip; 350 &deg;C", "350&ndash;470 &deg;C, estudio caso por caso"),
    ("Materiales", "S30408 (AISI 304), S31603 (AISI 316L), dúplex 2205, 904L, C-276, Monel, titanio, circonio", "construcción clad S31603 + Q345R"),
    ("Código de diseño", "ASME VIII Div.1 (GB/T 150 a petición)", "licencia china de recipientes a presión Clase III"),
    ("Sellado", "empaquetadura / mecánico simple / mecánico doble / acoplamiento magnético", "acoplamiento magnético como estándar para hidrógeno"),
    ("Transferencia de calor", "camisa, serpentín interno (2&ndash;6 capas), media caña", "el número de capas lo fija su calor de reacción"),
    ("Documentación", "EN 10204 3.1, RT/UT, protocolo hidrostático 1,5&times;, registro dimensional", "FAT presenciable o por vídeo"),
]

mx_faq = [
    ("¿Tienen reactores instalados en México?",
     "No. Nuestro registro verificable son dos unidades de laboratorio en Singapur y un recipiente de 2.000 L en la República Checa (septiembre de 2020). No vamos a inventar una instalación mexicana para parecer más grandes en una licitación."),
    ("¿Qué es la NOM-020-STPS y aplica a un equipo que importamos?",
     "Es la norma oficial mexicana que regula los recipientes sujetos a presión en su operación, inspección y mantenimiento. Aplica al equipo en servicio, no sustituye al código de diseño: el usuario y su unidad de verificación completan el expediente. Nosotros entregamos el libro de cálculo, los planos, los certificados de material y los protocolos de prueba que ese expediente necesita."),
    ("¿El nearshoring realmente les crea oportunidad?",
     "Crea demanda y también nos crea un problema. Una planta que se traslada al corredor norte puede comprar a un fabricante estadounidense en semanas, sin flete marítimo ni trámite aduanal. Competir con un recipiente estándar de 316L con camisa en ese corredor es una posición perdedora. Sí competimos en aleaciones y presiones que los talleres estadounidenses no quieren tomar: dúplex, C-276, titanio y recipientes de 5&ndash;10 MPa entre 3.000 y 10.000 L."),
    ("¿Qué documentos emiten en español?",
     "Manuales de operación y mantenimiento, datos de placa, listas de empaque y el índice de certificados. Los cálculos de diseño y los informes de END permanecen en inglés con las referencias normativas intactas: traducir una hoja de cálculo es una buena forma de introducir un error de transcripción en un documento que revisará un inspector."),
    ("¿Cuál es la ruta de entrega?",
     "Marítima a Manzanillo, L&aacute;zaro C&aacute;rdenas o Veracruz en 30&ndash;40 días desde Qingdao o Shanghái. Existe también la opción terrestre: descargar en la costa del Golfo de Estados Unidos y transbordar por Laredo, más rápido hacia el corredor norte pero añade un trámite aduanal estadounidense para mercancía de origen chino &mdash; conviene verificarlo antes de planearlo."),
]

es_body = head_es("Reactores para México",
                  "Química fina y API en el corredor del nearshoring, síntesis agroquímica y recipientes para minería &mdash; en las aleaciones y presiones donde un taller estadounidense no es la opción más barata.",
                  "México")
es_body += sec("Mercado", "El nearshoring movió las plantas &mdash; también movió la lista de proveedores",
               "México es el único mercado donde nuestra competencia no son otros fabricantes asiáticos, sino el taller estadounidense a tres días por carretera. Entenderlo define qué vale la pena cotizar.",
               "<p>El corredor norte absorbió buena parte de la producción de química fina y API que abastece al mercado estadounidense, junto con una base madura de recubrimientos y adhesivos automotrices, formulación agroquímica, minería de plata y cobre, y una industria de bebidas con servicio continuo de transferencia de calor.</p>\n"
               "    <p>La geografía juega en contra. Un comprador en Monterrey consigue un recipiente estándar de 316L con camisa de un taller de Texas u Ohio en seis a ocho semanas, sin tránsito marítimo, sin agente aduanal y sin exposición cambiaria. En esa clase de equipo no somos competitivos, y fingir lo contrario hace perder el tiempo a ambos lados.</p>\n"
               "    <p>Donde la posición cambia: recipientes en dúplex, C-276, titanio y circonio, y todo lo que esté entre 5 y 10 MPa en tamaño de producción. Son los trabajos que los talleres estadounidenses cotizan lento y caro, y donde un flete marítimo todavía deja margen.</p>\n"
               + apps([
                   ("&#128138;", "Química fina y API", "Reactores de hidrogenación y reducción, 1.000&ndash;5.000 L, 5&ndash;9 MPa, para plantas que abastecen al mercado farmacéutico estadounidense. S31603 + Q345R con camisa y lazo externo de enfriamiento."),
                   ("&#129514;", "Síntesis agroquímica", "Esterificación y amoniación, 1.000&ndash;8.000 L, lote multiproducto. El margen de corrosión importa más que la presión nominal en casi todas estas campañas."),
                   ("&#9935;", "Minería y metalurgia", "Recipientes de lixiviación y preparación de reactivos para operaciones de plata y cobre. La química de cloruros empuja la selección hacia dúplex, con margen de corrosión declarado por escrito."),
                   ("&#127866;", "Bebidas y alimentos", "Equipos de transferencia de calor y mezcla con acabado higiénico y drenaje total. Mercado principalmente de suministro local &mdash; solo entramos donde el servicio en aleación o temperatura es inusual."),
               ]))
es_body += sec("Proyectos típicos", "Dónde un proyecto mexicano tiene sentido para ambas partes",
               "Tipos de proyecto que perseguimos &mdash; y, en la misma frase, los que dejamos pasar.",
               feats([
                   "1.000&ndash;5.000 L de hidrogenación, 5&ndash;9 MPa, S31603 + Q345R con camisa, para química fina y API en el corredor de la USMCA",
                   "Esterificación y amoniación, 1.000&ndash;8.000 L, para productores agroquímicos",
                   "Recipientes en dúplex, C-276 o titanio donde el medio descarta el 316L &mdash; la clase que los talleres estadounidenses cotizan lento",
                   "Servicio amargo con materiales compatibles NACE MR0175 cuando hay H&#8322;S",
                   "Paquete documental bilingüe, inglés y español",
                   "No es nuestro mercado: tanques estándar de baja presión en 316L, donde un taller estadounidense o mexicano siempre nos ganará en flete y plazo",
               ]), gray=True)
es_body += sec("Capacidad", "Lo que podemos y no podemos hacer",
               "Una sola frontera, publicada en todas partes. No se estira porque el plazo de la licitación esté cerca.",
               table(["Parámetro", "Lo que fabricamos", "Límite / nota"], CAP_ES))
es_body += sec("Normativa", "ASME para el diseño, NOM para el servicio", "",
               feats([
                   "<strong>Base de diseño:</strong> ASME VIII Div.1, el código que esperan los compradores mexicanos y sus aseguradoras, y el que usamos como estándar.",
                   "<strong>NOM-020-STPS:</strong> norma oficial mexicana para la operación, inspección y mantenimiento de recipientes sujetos a presión. Aplica al equipo en servicio; el usuario y su unidad de verificación completan el expediente. Nosotros entregamos cálculo, planos, certificados y protocolos.",
                   "<strong>Idioma de la documentación:</strong> manuales, placas, listas de empaque e índice de certificados en español a petición; cálculos e informes de END en inglés con las referencias normativas intactas.",
                   "<strong>Sismo:</strong> buena parte del parque construido en el centro y sur del país especifica un caso de carga sísmica; envíe la aceleración de diseño y entra en el detalle de soportes y boquillas.",
               ]), gray=True)
es_body += sec("Logística y condiciones de sitio", "Dos rutas de entrada, una advertencia honesta", "",
               grids([
                   ("Ruta marítima", "Qingdao / Shanghái a Manzanillo, L&aacute;zaro C&aacute;rdenas o Veracruz, 30&ndash;40 d"),
                   ("Ruta terrestre", "descarga en la costa del Golfo de EE. UU. y transbordo por Laredo &mdash; añade trámite aduanal estadounidense"),
                   ("Embalaje", "cuna pesada, película VCI; la humedad del Golfo exige barrera real"),
                   ("Arancel", "sin TLC China&ndash;México para la mayoría de partidas 8419 &mdash; presupueste el arancel NMF"),
                   ("Eléctrico", "440 V / 60 Hz estándar; 220 V / 60 Hz en equipos pequeños"),
                   ("Sitio", "zonas sísmicas, humedad del Golfo, altitud del altiplano por encima de 2.000 m"),
                   ("Documentación", "manuales y placas en español a petición"),
                   ("Refacciones", "lista a dos años cotizada con el recipiente"),
               ]))
es_body += sec("Registro verificable", "Lo que podemos documentar",
               "No hemos entregado nada en México. Los tres registros siguientes son toda la historia de exportación verificable de la empresa.",
               table(["#", "Fecha", "Equipo", "Destino"],
                     [("#220", "nov 2020", "2 L, S30408, 12 MPa, laboratorio", "Singapur"),
                      ("#229", "may 2021", "2 L, S31603, 1,2 MPa / 200 &deg;C", "Singapur"),
                      ("#203", "sep 2020", "2.000 L, S31603, grado alimentario, 1 MPa / 150 &deg;C", "República Checa")])
               + "\n    <p style=\"margin-top:24px;\">Lo que ofrecemos en lugar de una historia inventada es el papel y el testigo: certificados EN 10204 3.1, informes RT/UT, protocolo hidrostático a 1,5 veces la presión de diseño y una FAT a la que usted o su ingeniero pueden asistir en Weihai o seguir por vídeo.</p>\n")
es_body += sec("Preguntas del mercado", "Preguntas frecuentes", "", faqs(mx_faq), gray=True)
es_body += rel("Contenido relacionado", [
    ("Sudamérica &mdash; página regional", "Brasil, Argentina y minería andina.", f"{PRE}markets/south-america.html"),
    ("Reactor de hidrogenación", "Configuraciones, sellos y serpentines.", f"{PRE}products/hydrogenation-reactor.html"),
    ("Reactor de aleaciones especiales", "Dúplex, C-276 y titanio.", f"{PRE}products/non-ferrous-reactor.html"),
    ("Casos", "Especificaciones de equipos entregados.", f"{PRE}cases.html"),
])
es_body += cta_es("¿Trabaja en un proyecto mexicano?",
                  "Si el medio descarta el 316L, o la presión supera los 5 MPa en tamaño de producción, envíe las condiciones. Si es un tanque estándar de baja presión, le diremos que compre local &mdash; también es una respuesta útil.",
                  "Solicitar cotización")

print("MEXICO:")
write("es/markets/mexico.html",
      wrap("es", org_meta("Reactores para México | WEIHAI ZHENGWEI",
                          "Reactores para química fina, API, agroquímicos y minería en México: hidrogenación hasta 9 MPa, dúplex y C-276, ASME VIII Div.1, documentación bilingüe y NOM-020-STPS.",
                          "markets/mexico", ["Spanish", "English"]),
           es_body, faq_schema(mx_faq), prefix=PRE, switch=R2.K.switch_for("mexico", "es")))
