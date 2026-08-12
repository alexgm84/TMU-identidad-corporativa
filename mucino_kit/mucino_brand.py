# -*- coding: utf-8 -*-
"""
Identidad visual Transportes Muciño — módulo reutilizable.

Uso mínimo:

    import sys; sys.path.insert(0, "/home/claude/muciño_kit")
    from mucino_brand import *

    doc, story = nuevo_documento(
        "/mnt/user-data/outputs/Mi_Reporte.pdf",
        titulo="CONSOLIDADO\\nDE SERVICIOS",
        antetitulo="REPORTE OPERATIVO",
        subtitulo="Grupo Cabrera · junio 2026",
        ficha=[("Cliente", "Grupo Cabrera, S.A. de C.V."),
               ("Periodo", "01/06/2026 – 30/06/2026")],
        pie_referencia="Transportes Muciño · Cliente: Cabrera",
        nombre_documento="Consolidado de servicios · Cabrera")

    story += h1("Resumen ejecutivo")
    story += [parrafo("Texto del resumen...")]
    story += [tabla(["Ruta", "Importe"], [["Pachuca", "$ 1,000.00"]],
                    [0.7, 0.3], ["L", "R"])]
    construir(doc, story)

Todos los tamaños, colores y espacios ya cumplen el manual de identidad.
No los sobrescribas sin leer BRAND.md.
"""
import os
import glob

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, Image,
                                NextPageTemplate, PageBreak)

__all__ = [
    "AZUL", "ROJO", "TXT", "GRIS_P", "TXT2", "LINEA", "ZEBRA", "BLANCO",
    "__version__", "GRIS_40", "ESTADO", "SERIES", "PW", "PH", "ML", "MR", "MT", "MB", "W",
    "MEDIDA_TEXTO", "nuevo_documento", "construir", "h1", "h2", "h3",
    "parrafo", "nota", "tabla", "kpis", "filete_rojo", "grafica",
    "notas_numeradas", "firmas", "importe", "insignia", "tarjeta",
    "hallazgos", "Spacer", "PageBreak", "Image", "Paragraph", "cm",
]

__version__ = "2.0.0"

BASE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(BASE, "fonts")
LOGOS = os.path.join(BASE, "logos")

# --------------------------------------------------------------- 1. COLOR
AZUL   = colors.HexColor("#19529C")   # dominante
ROJO   = colors.HexColor("#FF1B1C")   # acento, máx 5% de la superficie
TXT    = colors.HexColor("#1A1A1A")   # datos y tablas
GRIS_P = colors.HexColor("#484848")   # texto corrido
TXT2   = colors.HexColor("#5A5A5A")   # secundario y notas
LINEA  = colors.HexColor("#D9DEE7")
ZEBRA  = colors.HexColor("#F4F6FA")
BLANCO = colors.white
SERIES = ["#19529C", "#FF1B1C", "#4A7CBF", "#98B4DA", "#B34547", "#5A5A5A"]

GRIS_40 = colors.HexColor("#999999")   # rótulos subordinados (gris al 40%)

# Paleta semántica. SOLO para comunicar estado: cumple / revisar / falta.
# Nunca decorativa, nunca en titulares, nunca como fondo de página.
ESTADO = {
    "ok":     (colors.HexColor("#E7F4EC"), colors.HexColor("#1B7A3D")),
    "aviso":  (colors.HexColor("#FFF4E0"), colors.HexColor("#9A6400")),
    "riesgo": (colors.HexColor("#FDECEC"), colors.HexColor("#C62828")),
    "info":   (colors.HexColor("#EAF0F9"), colors.HexColor("#19529C")),
    "neutro": (colors.HexColor("#F0F2F5"), colors.HexColor("#5A5A5A")),
}
NOTA_AVISO_BG = colors.HexColor("#FFFBF0")

# ------------------------------------------------------------ 2. FUENTES
_FONTS = {
    "Mont":    "Montserrat-400.ttf",
    "Mont-Md": "Montserrat-500.ttf",
    "Mont-Sb": "Montserrat-600.ttf",
    "Mont-B":  "Montserrat-700.ttf",
    "Tach":    "Tachyon-Regular.ttf",
    "Tach-Lt": "Tachyon-Light.ttf",
}
TACHYON_OK = True
for alias, fn in _FONTS.items():
    ruta = os.path.join(FONTS, fn)
    if os.path.exists(ruta):
        pdfmetrics.registerFont(TTFont(alias, ruta))
    elif alias.startswith("Tach"):
        TACHYON_OK = False
pdfmetrics.registerFontFamily("Mont", normal="Mont", bold="Mont-B")

if not TACHYON_OK:
    # Sustituto declarado. El manual exige avisarlo, no callarlo.
    print("AVISO: Tachyon no está disponible; los titulares usarán "
          "Montserrat Bold como sustituto. Repórtalo al usuario.")
    pdfmetrics.registerFont(TTFont("Tach", os.path.join(FONTS, "Montserrat-700.ttf")))

TITULAR = "Tach"

# Glifos que Tachyon NO tiene. Nunca los uses en texto compuesto con Tachyon.
TACHYON_SIN_GLIFO = "·º≤±"

# -------------------------------------------------------- 3. MAQUETACIÓN
PW, PH = letter
ML = MR = 1.76 * cm
MT = 2.85 * cm
MB = 2.30 * cm
W = PW - ML - MR                 # 18.08 cm
MEDIDA_TEXTO = 11.1 * cm         # 70–80 caracteres por línea a 8 pt
BANDA_PORTADA = 5.2 * cm
LOGO_AR = 715 / 1083.0


def _S(name, **kw):
    base = dict(name=name, fontName="Mont", fontSize=8, leading=11.6,
                textColor=GRIS_P, spaceAfter=0)
    base.update(kw)
    return ParagraphStyle(**base)


# --------------------------------------------------------- 4. TIPOGRAFÍA
ST = {
    "titulo":    _S("titulo", fontName=TITULAR, fontSize=36, leading=39, textColor=AZUL),
    "antetitulo": _S("ante", fontName="Mont-Sb", fontSize=8, leading=11, textColor=ROJO),
    "subtitulo": _S("sub", fontName="Mont-Md", fontSize=11.5, leading=16.5, textColor=TXT2),
    "ficha_k":   _S("fk", fontName="Mont-Sb", fontSize=8.5, leading=12.5, textColor=AZUL),
    "ficha_v":   _S("fv", fontName="Mont", fontSize=9, leading=12.5, textColor=TXT),
    "h1":        _S("h1", fontName=TITULAR, fontSize=21, leading=24, textColor=AZUL,
                    spaceAfter=9),
    "h2":        _S("h2", fontName=TITULAR, fontSize=13, leading=16, textColor=AZUL,
                    spaceBefore=30, spaceAfter=11),
    "h3":        _S("h3", fontName="Mont-B", fontSize=10, leading=13.5, textColor=TXT,
                    spaceBefore=10, spaceAfter=4),
    "cuerpo":    _S("cuerpo", alignment=TA_LEFT, spaceAfter=12,
                    rightIndent=W - MEDIDA_TEXTO),
    "nota":      _S("nota", fontSize=7.5, leading=10.8, textColor=TXT2),
    "celda_l":   _S("cl", fontSize=9, leading=12.5, textColor=TXT),
    "celda_r":   _S("cr", fontSize=9, leading=12.5, textColor=TXT, alignment=TA_RIGHT),
    "th_l":      _S("thl", fontName=TITULAR, fontSize=8.5, leading=11, textColor=BLANCO),
    "th_r":      _S("thr", fontName=TITULAR, fontSize=8.5, leading=11, textColor=BLANCO,
                    alignment=TA_RIGHT),
    "kpi_v":     _S("kv", fontName=TITULAR, fontSize=21, leading=23, textColor=AZUL),
    "kpi_l":     _S("kl", fontName="Mont-Sb", fontSize=7, leading=9.5, textColor=TXT2),
}


def _esp(t):
    """
    Doble espacio entre palabras para rótulos pequeños en versalitas.
    NUNCA separes carácter por carácter: destruye la legibilidad y borra
    los límites entre palabras.
    """
    return "&nbsp;&nbsp;".join(str(t).split())


def importe(v, moneda="$ "):
    return "{}{:,.2f}".format(moneda, v)


# --------------------------------------------------------- 5. ELEMENTOS
FILETE_ALINEACION = "CENTER"   # "LEFT" para anclarlo al margen del título


def filete_rojo(ancho=2.6 * cm, alto=2.5, alineacion=None):
    t = Table([[""]], colWidths=[ancho], rowHeights=[alto])
    t.hAlign = alineacion or FILETE_ALINEACION
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), ROJO),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def h1(texto):
    """Apertura de sección: versalitas + filete rojo + 24 pt de aire."""
    return [Paragraph(texto.upper(), ST["h1"]), filete_rojo(), Spacer(1, 24)]


def h2(texto):
    return Paragraph(texto.upper(), ST["h2"])


def h3(texto):
    return Paragraph(texto, ST["h3"])


def parrafo(texto):
    """Texto corrido: 8 pt, #484848, bandera derecha, medida de 11.1 cm."""
    return Paragraph(texto, ST["cuerpo"])


def nota(texto):
    return Paragraph(texto, ST["nota"])


def _verificar_encabezados(header, widths):
    """El manual prohíbe encabezados partidos en dos líneas."""
    problemas = []
    for h, w in zip(header, widths):
        necesita = pdfmetrics.stringWidth(h.upper(), TITULAR, 8.5)
        disponible = w - 16
        if necesita > disponible:
            problemas.append(
                f'  "{h}" necesita {necesita:.1f} pt y solo hay {disponible:.1f} pt')
    if problemas:
        raise ValueError(
            "Encabezados de tabla que se partirían en dos líneas:\n"
            + "\n".join(problemas)
            + "\nEnsancha la columna o acorta el rótulo.")


def tabla(header, filas, fracciones, alineaciones, total=None, total_span=None,
          ancho=None):
    """
    header        : lista de rótulos
    filas         : lista de listas
    fracciones    : proporción de cada columna, deben sumar 1.0
    alineaciones  : "L" o "R" por columna
    total         : fila de totales opcional (fondo azul)
    total_span    : (col_ini, col_fin) para fusionar la etiqueta del total
    """
    ancho = ancho or W
    widths = [ancho * f for f in fracciones]
    _verificar_encabezados(header, widths)

    data = [[Paragraph(h.upper(), ST["th_r"] if a == "R" else ST["th_l"])
             for h, a in zip(header, alineaciones)]]
    for fila in filas:
        data.append([Paragraph(str(c), ST["celda_r"] if a == "R" else ST["celda_l"])
                     for c, a in zip(fila, alineaciones)])

    style = [
        ("BACKGROUND", (0, 0), (-1, 0), AZUL),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, 0), 8),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
        ("TOPPADDING", (0, 1), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("LINEBELOW", (0, 1), (-1, -1), 0.5, LINEA),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [BLANCO, ZEBRA]),
    ]
    if total:
        data.append([Paragraph(str(c), ParagraphStyle(
            "tot", parent=(ST["celda_r"] if a == "R" else ST["celda_l"]),
            fontName="Mont-B", textColor=BLANCO))
            for c, a in zip(total, alineaciones)])
        i = len(data) - 1
        if total_span:
            style.append(("SPAN", (total_span[0], i), (total_span[1], i)))
        style += [("BACKGROUND", (0, i), (-1, i), AZUL),
                  ("LINEBELOW", (0, i), (-1, i), 0, BLANCO),
                  ("TOPPADDING", (0, i), (-1, i), 9),
                  ("BOTTOMPADDING", (0, i), (-1, i), 9)]

    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle(style))
    return t


def kpis(items):
    """
    items: lista de (valor, etiqueta). Máximo 4 para que respiren.

    Garantiza dos cosas del manual:
      - el valor SIEMPRE cabe en un solo renglón (reduce el cuerpo si hace
        falta, con un tamaño común para las cuatro tarjetas);
      - todas las tarjetas miden exactamente lo mismo de alto.
    """
    n = len(items)
    PAD_IZQ, PAD_DER, MARGEN = 10, 8, 3
    ancho_celda = W / n - 9
    ancho_util = ancho_celda - PAD_IZQ - PAD_DER - MARGEN

    # tamaño común que hace caber el valor más largo en una sola línea
    tam = 21.0
    while tam > 11.0:
        if all(pdfmetrics.stringWidth(str(v), TITULAR, tam) <= ancho_util
               for v, _ in items):
            break
        tam -= 0.5
    st_v = ParagraphStyle("kpi_v_fit", parent=ST["kpi_v"],
                          fontSize=tam, leading=tam * 1.12)

    # altura fija: dos renglones de etiqueta reservados siempre
    alto_valor = tam * 1.12 + 16
    alto_etiq = 2 * 9.5 + 16

    celdas = []
    for valor, etiqueta in items:
        inner = Table([[Paragraph(str(valor), st_v)],
                       [Paragraph(_esp(etiqueta.upper()), ST["kpi_l"])]],
                      colWidths=[ancho_celda],
                      rowHeights=[alto_valor, alto_etiq])
        inner.setStyle(TableStyle([
            ("LEFTPADDING", (0, 0), (-1, -1), PAD_IZQ),
            ("RIGHTPADDING", (0, 0), (-1, -1), PAD_DER),
            ("TOPPADDING", (0, 0), (0, 0), 14),
            ("BOTTOMPADDING", (0, 0), (0, 0), 2),
            ("TOPPADDING", (0, 1), (0, 1), 0),
            ("BOTTOMPADDING", (0, 1), (0, 1), 14),
            ("VALIGN", (0, 0), (0, 0), "BOTTOM"),
            ("VALIGN", (0, 1), (0, 1), "TOP"),
            ("BACKGROUND", (0, 0), (-1, -1), ZEBRA),
            ("LINEBEFORE", (0, 0), (0, -1), 2.5, ROJO),
        ]))
        celdas.append(inner)

    outer = Table([celdas], colWidths=[W / n] * n,
                  rowHeights=[alto_valor + alto_etiq])
    outer.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return outer


def notas_numeradas(items):
    """items: lista de textos. La numeración va en Tachyon rojo."""
    filas = [[Paragraph(str(i), ParagraphStyle("nn", fontName=TITULAR, fontSize=10,
                                               leading=13, textColor=ROJO)),
              Paragraph(t, ParagraphStyle("nt", fontName="Mont", fontSize=8,
                                          leading=11.6, textColor=GRIS_P,
                                          rightIndent=W - MEDIDA_TEXTO - 0.8 * cm))]
             for i, t in enumerate(items, 1)]
    t = Table(filas, colWidths=[0.75 * cm, W - 0.75 * cm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (0, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, 0), (-1, -2), 0.5, LINEA),
    ]))
    return t


# ------------------------------------------------- 5b. ESTADO Y ENCAPSULADOS
def insignia(texto, estado="neutro", tam=6.5):
    """
    Etiqueta encapsulada de estado (CONFIRMADO, ALTA, VERIFICAR, EXCEDE...).
    Devuelve una Table pequeña, apta para anidar dentro de una celda.
    Usa versalitas y doble espacio entre palabras.
    """
    bg, fg = ESTADO.get(estado, ESTADO["neutro"])
    st = ParagraphStyle("ins", fontName="Mont-B", fontSize=tam,
                        leading=tam * 1.35, textColor=fg)
    ancho = pdfmetrics.stringWidth(_esp(texto.upper()).replace("&nbsp;", " "),
                                   "Mont-B", tam) + 14
    t = Table([[Paragraph(_esp(texto.upper()), st)]], colWidths=[ancho])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("ROUNDEDCORNERS", [3, 3, 3, 3]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    t.hAlign = "LEFT"
    return t


def tarjeta(titulo, resumen=None, resumen_estado=None, filas=None,
            fracciones=None, alineaciones=None, aviso=None, ancho=None):
    """
    Bloque encapsulado: cabecera con título a la izquierda y resumen a la
    derecha, filas de detalle, y una nota de aviso opcional al pie en ámbar.

    filas: lista de listas. Cualquier celda puede ser (texto, estado) y se
    renderiza como insignia.

    Úsalo cuando los datos se agrupan por periodo, expediente o caso, y la
    tabla plana obligaría al lector a reconstruir esa agrupación de memoria.
    """
    ancho = ancho or W
    fracciones = fracciones or [0.14, 0.20, 0.30, 0.20, 0.16]
    alineaciones = alineaciones or ["L"] * len(fracciones)
    widths = [ancho * f for f in fracciones]

    st_tit = ParagraphStyle("tj_t", fontName="Mont-B", fontSize=9,
                            leading=12, textColor=AZUL)
    st_res = ParagraphStyle("tj_r", fontName="Mont", fontSize=8,
                            leading=11, textColor=TXT2, alignment=TA_RIGHT)
    st_avi = ParagraphStyle("tj_a", fontName="Mont", fontSize=7.5,
                            leading=10.8, textColor=ESTADO["aviso"][1])

    bloques = []

    # cabecera
    res_par = ""
    if resumen:
        color = ESTADO.get(resumen_estado or "info", ESTADO["info"])[1]
        res_par = Paragraph(
            f'{resumen}'.replace("[[", f'<font color="#{color.hexval()[2:]}"><b>')
                        .replace("]]", "</b></font>"), st_res)
    cab = Table([[Paragraph(titulo, st_tit), res_par]],
                colWidths=[ancho * 0.34, ancho * 0.66])
    cab.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), ZEBRA),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINEA),
    ]))
    bloques.append([cab])

    # detalle
    if filas:
        data, estilos = [], []
        for r, fila in enumerate(filas):
            celdas = []
            for c, (val, al) in enumerate(zip(fila, alineaciones)):
                if isinstance(val, tuple):
                    celdas.append(insignia(val[0], val[1]))
                else:
                    st = ParagraphStyle(
                        f"tj_c{r}{c}", fontName="Mont-B" if al == "R" else "Mont",
                        fontSize=8.5, leading=11.5, textColor=TXT,
                        alignment=TA_RIGHT if al == "R" else TA_LEFT)
                    celdas.append(Paragraph(str(val), st))
            data.append(celdas)
        det = Table(data, colWidths=widths)
        estilos = [
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 9),
            ("RIGHTPADDING", (0, 0), (-1, -1), 9),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINEA),
            ("BACKGROUND", (0, 0), (-1, -1), BLANCO),
        ]
        det.setStyle(TableStyle(estilos))
        bloques.append([det])

    # aviso al pie
    if aviso:
        av = Table([[Paragraph(aviso, st_avi)]], colWidths=[ancho])
        av.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), NOTA_AVISO_BG),
            ("LEFTPADDING", (0, 0), (-1, -1), 9),
            ("RIGHTPADDING", (0, 0), (-1, -1), 9),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LINEABOVE", (0, 0), (-1, -1), 0.4, LINEA),
        ]))
        bloques.append([av])

    caja = Table(bloques, colWidths=[ancho])
    caja.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("BOX", (0, 0), (-1, -1), 0.5, LINEA),
        ("ROUNDEDCORNERS", [4, 4, 4, 4]),
    ]))
    return caja


def hallazgos(items, ancho=None):
    """
    Lista de hallazgos con insignia de estado.
    items: lista de (estado, entradilla, texto). La entradilla va en negrita
    y carga la conclusión; el texto la sustenta.
    """
    ancho = ancho or W
    st = ParagraphStyle("hz", fontName="Mont", fontSize=8, leading=11.6,
                        textColor=GRIS_P,
                        rightIndent=max(0, (ancho - 2.55 * cm) - MEDIDA_TEXTO))
    filas = []
    for estado, entradilla, texto in items:
        filas.append([
            insignia(estado, "ok" if estado.lower().startswith("confirm")
                     else "aviso" if estado.lower().startswith("verific")
                     else "riesgo" if estado.lower().startswith(("riesgo", "falta"))
                     else "neutro"),
            Paragraph(f"<b>{entradilla}</b> {texto}", st)])
    t = Table(filas, colWidths=[2.55 * cm, ancho - 2.55 * cm])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (0, -1), 0),
        ("LEFTPADDING", (1, 0), (1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, 0), (-1, -2), 0.5, LINEA),
    ]))
    return t


def firmas(*bloques):
    """
    Bloques de firma. Cada bloque: (rotulo, nombre, cargo) o (rotulo, nombre).

    Jerarquía obligatoria:
      - rótulo (ELABORÓ / AUTORIZÓ) en versalitas, gris al 40%, subordinado;
      - espacio real para firmar entre el rótulo y la línea;
      - nombre 10.5 pt SemiBold, el elemento dominante;
      - cargo 8 pt en gris al 40%.
    """
    n = len(bloques)
    st_rot = ParagraphStyle("fr", fontName=TITULAR, fontSize=8, leading=11,
                            textColor=GRIS_40)
    st_nom = ParagraphStyle("fn", fontName="Mont-Sb", fontSize=10.5,
                            leading=14, textColor=TXT)
    st_car = ParagraphStyle("fc", fontName="Mont", fontSize=8, leading=11,
                            textColor=GRIS_40)

    fila_rot, fila_esp, fila_nom, fila_car = [], [], [], []
    for b in bloques:
        rotulo, nombre = b[0], b[1]
        cargo = b[2] if len(b) > 2 else ""
        # Si no hay nombre de persona, el cargo asciende al lugar dominante:
        # nunca dejes vacío el renglón principal de una firma.
        if not str(nombre).strip():
            nombre, cargo = cargo, ""
        fila_rot.append(Paragraph(_esp(rotulo.upper()), st_rot))
        fila_esp.append("")
        fila_nom.append(Paragraph(nombre, st_nom))
        fila_car.append(Paragraph(cargo, st_car))

    ancho_col = (W - (n - 1) * 0.9 * cm) / n
    t = Table([fila_rot, fila_esp, fila_nom, fila_car],
              colWidths=[ancho_col] * n,
              rowHeights=[None, 1.75 * cm, None, None])
    estilo = [
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0.9 * cm),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, 0), 0),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 2), (-1, 2), 5),
        ("BOTTOMPADDING", (0, 2), (-1, 2), 0),
        ("TOPPADDING", (0, 3), (-1, 3), 0),
    ]
    for c in range(n):
        estilo.append(("LINEBELOW", (c, 1), (c, 1), 0.7, LINEA))
    t.setStyle(TableStyle(estilo))
    t.hAlign = "LEFT"
    return t


def grafica(categorias, valores, ruta_png, destacar=0, formato_y=None,
           figsize=(7.1, 2.12)):
    """Barras con el estilo de marca. Devuelve un Image listo para el story."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    for w in ("400", "600"):
        f = os.path.join(FONTS, f"Montserrat-{w}.ttf")
        if os.path.exists(f):
            font_manager.fontManager.addfont(f)
    plt.rcParams["font.family"] = "Montserrat Regular"

    fig, ax = plt.subplots(figsize=figsize, dpi=220)
    barras = ax.bar(categorias, valores, color=SERIES[0], width=0.55, zorder=3)
    if destacar is not None and 0 <= destacar < len(barras):
        barras[destacar].set_color(SERIES[1])
    ax.set_axisbelow(True)
    ax.yaxis.grid(True, color="#D9DEE7", linewidth=0.8, zorder=0)
    ax.xaxis.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(axis="both", length=0, labelsize=7, colors="#5A5A5A")
    tope = max(valores) * 1.14
    ax.set_ylim(0, tope)
    if formato_y:
        from matplotlib.ticker import FuncFormatter
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: formato_y(v)))
    for b, v in zip(barras, valores):
        ax.text(b.get_x() + b.get_width() / 2, v + tope * 0.022,
                "{:,.0f}".format(v), ha="center", va="bottom", fontsize=7.2,
                color="#1A1A1A", fontfamily="Montserrat SemiBold")
    fig.tight_layout(pad=0.2)
    fig.savefig(ruta_png, transparent=True)
    plt.close(fig)
    return Image(ruta_png, width=W, height=W * figsize[1] / figsize[0])


# --------------------------------------------------- 6. DOCUMENTO Y PÁGINAS
def nuevo_documento(ruta, titulo, antetitulo, subtitulo, ficha,
                    pie_referencia, nombre_documento,
                    autor="Transportes Muciño",
                    leyenda_portada="Documento de uso interno · Confidencial",
                    razon_social="Transportes Muciño, S.A. de C.V."):
    """Devuelve (doc, story) con la portada ya construida."""

    def _portada(canvas, d):
        canvas.saveState()
        canvas.setFillColor(AZUL)
        canvas.rect(0, PH - BANDA_PORTADA, PW, BANDA_PORTADA, stroke=0, fill=1)
        canvas.setFillColor(ROJO)
        canvas.rect(0, PH - BANDA_PORTADA - 4, PW, 4, stroke=0, fill=1)
        lw = 3.72 * cm
        lh = lw * LOGO_AR
        canvas.drawImage(os.path.join(LOGOS, "logo_blanco.png"), ML,
                         PH - BANDA_PORTADA + (BANDA_PORTADA - lh) / 2,
                         width=lw, height=lh, mask="auto")
        canvas.setFillColor(LINEA)
        canvas.rect(ML, MB + 20, W, 0.6, stroke=0, fill=1)
        canvas.setFont("Mont", 7.5)
        canvas.setFillColor(TXT2)
        canvas.drawString(ML, MB + 8, razon_social)
        canvas.drawRightString(PW - MR, MB + 8, leyenda_portada)
        canvas.restoreState()

    def _interior(canvas, d):
        canvas.saveState()
        canvas.setFillColor(AZUL)
        canvas.rect(0, PH - 7, PW, 7, stroke=0, fill=1)
        canvas.setFillColor(ROJO)
        canvas.rect(PW - 3.4 * cm, PH - 7, 3.4 * cm, 7, stroke=0, fill=1)
        lw = 1.75 * cm
        lh = lw * LOGO_AR
        top = PH - 7 - 0.40 * cm
        canvas.drawImage(os.path.join(LOGOS, "logo_color.png"), ML, top - lh,
                         width=lw, height=lh, mask="auto")
        canvas.setFont("Mont", 7.5)
        canvas.setFillColor(TXT2)
        canvas.drawRightString(PW - MR, top - lh + 2.5, nombre_documento)
        canvas.setFillColor(LINEA)
        canvas.rect(ML, MB - 0.55 * cm, W, 0.6, stroke=0, fill=1)
        canvas.setFont("Mont", 7.5)
        canvas.setFillColor(TXT2)
        canvas.drawString(ML, MB - 1.05 * cm, pie_referencia)
        canvas.setFont(TITULAR, 9)
        canvas.setFillColor(AZUL)
        canvas.drawRightString(PW - MR, MB - 1.08 * cm, str(d.page))
        canvas.restoreState()

    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    doc = BaseDocTemplate(ruta, pagesize=letter,
                          leftMargin=ML, rightMargin=MR,
                          topMargin=MT, bottomMargin=MB,
                          title=nombre_documento, author=autor,
                          subject=nombre_documento)
    doc.addPageTemplates([
        PageTemplate(id="portada",
                     frames=[Frame(ML, MB + 1.2 * cm, W,
                                   PH - BANDA_PORTADA - MB - 2.9 * cm,
                                   leftPadding=0, rightPadding=0,
                                   topPadding=0, bottomPadding=0)],
                     onPage=_portada),
        PageTemplate(id="interior",
                     frames=[Frame(ML, MB, W, PH - MT - MB - 0.55 * cm,
                                   leftPadding=0, rightPadding=0,
                                   topPadding=0, bottomPadding=0)],
                     onPage=_interior),
    ])

    story = [
        Spacer(1, 2.0 * cm),
        Paragraph(_esp(antetitulo.upper()), ST["antetitulo"]),
        Spacer(1, 10),
        Paragraph(titulo.replace("\n", "<br/>"), ST["titulo"]),
        Spacer(1, 14), filete_rojo(4.2 * cm, 4), Spacer(1, 16),
        Paragraph(subtitulo, ST["subtitulo"]),
        Spacer(1, 1.7 * cm),
    ]
    if ficha:
        t = Table([[Paragraph(k.upper(), ST["ficha_k"]), Paragraph(v, ST["ficha_v"])]
                   for k, v in ficha],
                  colWidths=[5.0 * cm, W - 5.0 * cm])
        t.setStyle(TableStyle([
            ("LINEABOVE", (0, 0), (-1, 0), 0.5, LINEA),
            ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINEA),
            ("TOPPADDING", (0, 0), (-1, -1), 9),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
            ("LEFTPADDING", (0, 0), (0, -1), 0),
        ]))
        story.append(t)
    story += [NextPageTemplate("interior"), PageBreak()]
    return doc, story


def construir(doc, story, verificar=True):
    doc.build(story)
    if verificar:
        try:
            from verificar import verificar_pdf
            verificar_pdf(doc.filename, version=__version__)
        except ImportError:
            pass
    return doc.filename
