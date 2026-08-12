# -*- coding: utf-8 -*-
"""Ejemplo completo: consolidado de servicios. Sirve como plantilla."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mucino_brand import *          # noqa: F401,F403

SALIDA = "/mnt/user-data/outputs/Ejemplo_Consolidado.pdf"

doc, story = nuevo_documento(
    SALIDA,
    titulo="CONSOLIDADO\nDE SERVICIOS",
    antetitulo="REPORTE OPERATIVO Y DE FACTURACIÓN",
    subtitulo="Grupo Cabrera &nbsp;·&nbsp; junio 2026",
    ficha=[("Cliente", "Grupo Cabrera, S.A. de C.V."),
           ("RFC", "GCA210415K73"),
           ("Periodo consolidado", "01/06/2026 – 30/06/2026"),
           ("Fecha de emisión", "28/07/2026"),
           ("Folio de documento", "CONS-CAB-2026-06"),
           ("Elaboró", "Dirección de Operaciones · Transportes Muciño")],
    pie_referencia="Transportes Muciño · Cliente: Cabrera",
    nombre_documento="Consolidado de servicios · Cabrera")

# ---------------------------------------------------------------- página 2
story += h1("Resumen ejecutivo")
story += [
    parrafo("Durante junio de 2026 se prestaron <b>142 servicios de "
            "autotransporte de carga</b> a Grupo Cabrera, con origen principal "
            "en el centro de distribución de Pachuca. El importe facturado "
            "creció 8.4% respecto a mayo, impulsado por el corredor "
            "Pachuca–Querétaro, que concentra el 30.8% del total."),
    Spacer(1, 10),
    kpis([("142", "Servicios"), ("3,418 t", "Tonelaje"),
          ("$1.33 M", "Facturado"), ("96.5 %", "En tiempo")]),
    h2("Importe facturado por ruta"),
    grafica(["Pachuca–Querétaro", "Pachuca–CDMX", "Tula–Toluca",
             "Pachuca–Puebla", "Actopan–CDMX"],
            [412300, 358900, 246500, 188400, 121750],
            "/tmp/g_rutas.png", destacar=0,
            formato_y=lambda v: f"{v/1000:.0f}k" if v else "0"),
    Spacer(1, 9),
    nota("Cifras en pesos mexicanos, antes de IVA. Se destaca en rojo la ruta "
         "de mayor participación."),
    PageBreak(),
]

# ---------------------------------------------------------------- página 3
story += h1("Detalle por ruta")
story += [
    tabla(["Ruta", "Servicios", "Toneladas", "Importe", "Part."],
          [["Pachuca – Querétaro", "38", "1,062", importe(412300), "30.8%"],
           ["Pachuca – CDMX", "41", "845", importe(358900), "26.8%"],
           ["Tula – Toluca", "27", "703", importe(246500), "18.4%"],
           ["Pachuca – Puebla", "22", "512", importe(188400), "14.1%"],
           ["Actopan – CDMX", "14", "296", importe(121750), "9.1%"]],
          [0.28, 0.18, 0.20, 0.21, 0.13], ["L", "R", "R", "R", "R"],
          total=["Total", "142", "3,418", importe(1327850), "100.0%"]),
    Spacer(1, 10),
    nota("Participación calculada sobre el importe facturado antes de impuestos."),
    h2("Concentrado de facturación"),
]

sub = 1327850.00
story += [
    tabla(["Concepto", "Importe (MXN)"],
          [["Subtotal por servicios de autotransporte", importe(sub)],
           ["IVA trasladado 16%", importe(sub * 0.16)],
           ["Retención de IVA 4% (autotransporte terrestre de carga)",
            "-" + importe(sub * 0.04)]],
          [0.68, 0.32], ["L", "R"],
          total=["Total a pagar", importe(sub * 1.12)]),
    Spacer(1, 10),
    nota("Retención del 4% conforme al artículo 1-A, fracción II, inciso c) de "
         "la Ley del IVA y su Reglamento."),
    PageBreak(),
]

# ---------------------------------------------------------------- página 4
story += h1("Nivel de servicio y cierre")
story += [
    tabla(["Indicador", "Meta", "Real", "Estatus"],
          [["Entregas en tiempo", "95.0%", "96.5%", "Cumple"],
           ["Talones sin incidencia documental", "98.0%", "99.3%", "Cumple"],
           ["Unidades con Carta Porte 3.1 vigente", "100.0%", "100.0%", "Cumple"],
           ["Tiempo de confirmación de POD (hrs)", "24.0", "18.4", "Cumple"]],
          [0.43, 0.19, 0.19, 0.19], ["L", "R", "R", "R"]),
    Spacer(1, 10),
    nota("Indicadores medidos sobre los 142 servicios del periodo."),
    h2("Notas y observaciones"),
    notas_numeradas([
        "Las cinco entregas fuera de tiempo se concentraron en el corredor "
        "Pachuca–Puebla los días 13 y 14 de junio, por cierre parcial de la "
        "autopista México–Puebla.",
        "Los CFDI del periodo incluyen el complemento Carta Porte 3.1 vigente.",
        "El presente consolidado es informativo y no sustituye a los "
        "comprobantes fiscales digitales emitidos."]),
    Spacer(1, 34),
    firmas(("Elaboró", "Dirección de Operaciones"),
           ("Revisó", "Dirección de Administración y Finanzas")),
]

construir(doc, story)
print("Generado:", SALIDA)
