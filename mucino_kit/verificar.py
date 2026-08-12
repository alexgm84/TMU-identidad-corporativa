# -*- coding: utf-8 -*-
"""
Verificación automática de cumplimiento del manual Muciño.

    python3 verificar.py ruta/al/documento.pdf

Comprueba las ocho reglas de la sección 11 de BRAND.md y devuelve
código de salida 1 si alguna falla.
"""
import sys

from reportlab.lib.units import cm

PW, PH = 612.0, 792.0
ML = MR = 1.76 * cm
MT = 2.85 * cm
MB = 2.30 * cm
OCUPACION_MAX = 85.0
OCUPACION_MIN = 45.0        # por debajo de esto la página está desperdiciada
PALETA = {
    # marca
    "#19529C", "#FF1B1C", "#1A1A1A", "#484848", "#5A5A5A",
    "#D9DEE7", "#F4F6FA", "#FFFFFF", "#000000", "#999999",
    # series de gráfica
    "#4A7CBF", "#98B4DA", "#B34547",
    # semántica de estado
    "#1B7A3D", "#9A6400", "#C62828",
}
FUENTES_ESPERADAS = {"Tachyon", "Montserrat-Regular", "Montserrat-SemiBold",
                     "Montserrat-Bold"}


def _hex(col):
    if isinstance(col, (list, tuple)) and len(col) == 3:
        return "#%02X%02X%02X" % tuple(round(v * 255) for v in col)
    if isinstance(col, (list, tuple)) and len(col) == 1:
        v = round(col[0] * 255)
        return "#%02X%02X%02X" % (v, v, v)
    return None


def verificar_pdf(ruta, version=None):
    import pdfplumber
    from pypdf import PdfReader

    fallos, avisos = [], []
    pdf = pdfplumber.open(ruta)
    n = len(pdf.pages)
    tope = PH - MB

    sello = f"kit v{version}" if version else "kit (versión no reportada)"
    print(f"\n{'='*66}\nVERIFICACIÓN — {ruta}\n{n} páginas · {sello}\n{'='*66}")

    # 1. ocupación vertical  ·  2. márgenes  ·  7. páginas huérfanas
    for i, p in enumerate(pdf.pages, 1):
        ws = [w for w in p.extract_words() if 60 < w["top"] < PH - MB + 5]
        if not ws:
            fallos.append(f"pág {i}: sin contenido")
            continue
        fin = max(w["bottom"] for w in ws)
        ocup = (fin - MT) / (tope - MT) * 100 if i > 1 else 0.0
        if i > 1:
            if ocup > OCUPACION_MAX:
                fallos.append(f"pág {i}: ocupación {ocup:.1f}% (máx {OCUPACION_MAX}%) "
                              "— parte el contenido")
            elif ocup < OCUPACION_MIN:
                fallos.append(f"pág {i}: ocupación {ocup:.1f}% (mín {OCUPACION_MIN}%) "
                              "— demasiado blanco, une esta sección con la "
                              "siguiente o reacomoda")
            print(f"  pág {i}: ocupación {ocup:5.1f}%")
        fuera = [w["text"] for w in ws
                 if w["x1"] > PW - MR + 0.8 or w["x0"] < ML - 0.8]
        if fuera:
            fallos.append(f"pág {i}: fuera de márgenes -> {fuera[:4]}")

    # 3. encabezados de tabla partidos
    for i, p in enumerate(pdf.pages, 1):
        th = [c for c in p.chars if "Tachyon" in c["fontname"]
              and 8.0 <= round(c["size"], 1) <= 9.0
              and _hex(c.get("non_stroking_color")) == "#FFFFFF"]
        filas = {}
        for c in th:
            filas.setdefault(round(c["top"]), []).append(c)
        tops = sorted(filas)
        for a, b in zip(tops, tops[1:]):
            if b - a < 12:
                fallos.append(f"pág {i}: encabezado de tabla partido en dos líneas")
                break

    # 4. medida de lectura
    largos = []
    for p in pdf.pages:
        lineas = {}
        for c in p.chars:
            if round(c["size"], 1) == 8.0 and "Montserrat-Regular" in c["fontname"]:
                lineas.setdefault(round(c["top"]), []).append(c)
        for k, cs in lineas.items():
            if len(cs) > 40:
                largos.append(len(cs))
    if largos:
        prom = sum(largos) / len(largos)
        print(f"  medida de lectura: {min(largos)}–{max(largos)} car/línea "
              f"(promedio {prom:.0f})")
        if max(largos) > 85:
            fallos.append(f"líneas de hasta {max(largos)} caracteres (máx 80): "
                          "reduce MEDIDA_TEXTO")

    # 5. fuentes embebidas
    r = PdfReader(ruta)
    base = set()
    for pg in r.pages:
        f = pg.get("/Resources", {}).get("/Font")
        if f:
            for _, v in f.items():
                bf = str(v.get_object().get("/BaseFont", "")).lstrip("/").split("+")[-1]
                if bf and bf != "Helvetica":
                    base.add(bf)
    print(f"  fuentes: {', '.join(sorted(base))}")
    faltan = {f for f in FUENTES_ESPERADAS if f not in base}
    if "Tachyon" in faltan:
        fallos.append("Tachyon no está embebida: los titulares usan un sustituto")
    if len([b for b in base if b.startswith("Montserrat")]) < 2:
        fallos.append("solo hay una Montserrat embebida: los pesos colapsaron "
                      "y las negritas no se ven")

    # 6. paleta
    ajenos = {}
    for p in pdf.pages:
        for c in p.chars:
            h = _hex(c.get("non_stroking_color"))
            if h and h not in PALETA:
                ajenos[h] = ajenos.get(h, 0) + 1
    if ajenos:
        fallos.append(f"colores fuera de paleta: {sorted(ajenos)[:5]}")

    # 8. foliado
    for i, p in enumerate(pdf.pages, 1):
        pie = [w["text"] for w in p.extract_words() if w["top"] > PH - MB - 5]
        tiene = str(i) in pie
        if i == 1 and tiene:
            avisos.append("la portada no debe llevar folio")
        if i > 1 and not tiene:
            fallos.append(f"pág {i}: sin folio")

    print("-" * 66)
    for a in avisos:
        print(f"  AVISO   {a}")
    for f in fallos:
        print(f"  FALLA   {f}")
    if not fallos:
        print("  Cumple las ocho reglas del manual.")
    print("=" * 66 + "\n")
    return not fallos


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(0 if verificar_pdf(sys.argv[1]) else 1)
