# -*- coding: utf-8 -*-
"""Prueba de los componentes nuevos: KPIs, encapsulados, hallazgos, firmas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mucino_brand import *          # noqa: F401,F403

SALIDA = "/mnt/user-data/outputs/Prueba_Componentes.pdf"

doc, story = nuevo_documento(
    SALIDA,
    titulo="INCIDENTE DE\nRANSOMWARE",
    antetitulo="INFORME A DIRECCIÓN",
    subtitulo="Estado a la fecha, impacto y necesidades de inversión",
    ficha=[("Folio", "SIS-2026-INC-01"),
           ("Área responsable", "Sistemas"),
           ("Fecha de emisión", "29/07/2026")],
    pie_referencia="Transportes Muciño · Área de Sistemas",
    nombre_documento="Informe de incidente de ransomware")

# ---------------------------------------------------------------- página 2
story += h1("Situación y alcance")
story += [
    parrafo("El 3 de julio de 2026 se detectó cifrado de archivos en la unidad "
            "de almacenamiento en red. La operación se restableció de forma "
            "parcial el mismo día y de forma completa siete días después."),
    Spacer(1, 10),
    kpis([("7 días", "Paro del ERP Advan"),
          ("17 horas", "Información perdida"),
          ("6", "Sistemas afectados"),
          ("$155,226", "Inversión solicitada")]),
    h2("Información cifrada y extraída"),
    parrafo("El volumen principal afectado son aproximadamente <b>26 TB</b> "
            "alojados en la unidad de almacenamiento en red, que permanecen "
            "inaccesibles. A ello se suman las bases de datos del ERP, ya "
            "recuperadas, y archivos de Intranet y Power BI."),
    parrafo("Las bitácoras registran actividad de descarga desde los servidores "
            "el 3 de julio, el día previo al cifrado. Debe asumirse que "
            "información de la empresa fue copiada por terceros no autorizados. "
            "No consta que haya sido publicada."),
    h2("Hallazgos y pendientes"),
    hallazgos([
        ("Confirmado", "El ERP quedó operativo el 10 de julio.",
         "La restauración se hizo desde el respaldo del 2 de julio; se perdieron "
         "17 horas de captura que ya fue reconstruida manualmente."),
        ("Confirmado", "Los respaldos en cinta no fueron alcanzados.",
         "El aislamiento físico del medio evitó su cifrado."),
        ("Verificar", "Vector de entrada no determinado.",
         "La hipótesis principal es una credencial de acceso remoto "
         "comprometida. Falta el análisis forense del perímetro."),
    ]),
    PageBreak(),
]

# ---------------------------------------------------------------- página 3
story += h1("Conciliación de pagos")
story += [
    parrafo("Cada quincena se presenta con sus dispersiones y el resultado de "
            "la conciliación contra la base contratada."),
    Spacer(1, 6),
    tarjeta("15 mzo 26", resumen="suma comprobantes: [[$7,500.07]] · CUADRA",
            resumen_estado="ok",
            filas=[["#53", "14-03-2026", "APLICADO", "$5,700.07", ("Alta", "ok")],
                   ["#54", "26-03-2026", "DEPÓSITO BBVA", "$1,800.00", ("Alta", "ok")]],
            fracciones=[0.10, 0.18, 0.32, 0.22, 0.18],
            alineaciones=["L", "L", "L", "R", "L"]),
    Spacer(1, 8),
    tarjeta("31 mzo 26", resumen="suma comprobantes: [[$5,800.07]] · FALTAN $1,700.00",
            resumen_estado="riesgo",
            filas=[["#55", "01-04-2026", "TRANSMITIDO", "$5,000.00", ("Alta", "ok")],
                   ["#56", "08-04-2026", "TRANSMITIDO", "$800.07", ("Alta", "ok")]],
            fracciones=[0.10, 0.18, 0.32, 0.22, 0.18],
            alineaciones=["L", "L", "L", "R", "L"],
            aviso="No hay depósito complementario en esta pestaña."),
    Spacer(1, 8),
    tarjeta("15 may 26", resumen="suma comprobantes: [[$7,499.64]] · CUADRA",
            resumen_estado="ok",
            filas=[["#62", "18-05-2026", "APLICADO", "$6,374.64", ("Alta", "ok")],
                   ["#63", "19-05-2026", "DEPÓSITO EFECTIVO", "$1,125.00",
                    ("Media", "aviso")]],
            fracciones=[0.10, 0.18, 0.32, 0.22, 0.18],
            alineaciones=["L", "L", "L", "R", "L"],
            aviso="Diferencia de −$0.43 por redondeo del depósito en efectivo."),
    PageBreak(),
]

# ---------------------------------------------------------------- página 4
story += h1("Inversión solicitada")
story += [
    parrafo("Las tres partidas atienden las causas identificadas: ausencia de "
            "respaldo inmutable, red plana sin segmentación y falta de "
            "capacidad forense propia. Se propone ejecutarlas en ese orden."),
    Spacer(1, 6),
    tabla(["Concepto", "Prioridad", "Importe"],
          [["Licencias de respaldo inmutable", ("Alta", "ok"), importe(68400)],
           ["Segmentación de red y firewall", ("Alta", "ok"), importe(52300)],
           ["Auditoría forense externa", ("Media", "aviso"), importe(34526)]],
          [0.56, 0.20, 0.24], ["L", "L", "R"],
          total=["Total", "", importe(155226)]),
    Spacer(1, 10),
    nota("Importes antes de IVA. Cotizaciones vigentes a 30 días."),
    h2("Recomendación"),
    parrafo("Autorizar las dos primeras partidas de inmediato y contratar la "
            "auditoría forense una vez concluida la segmentación, para que el "
            "análisis se haga sobre la arquitectura definitiva."),
    Spacer(1, 40),
    firmas(("Elaboró", "Alejandro García", "Jefe de Sistemas"),
           ("Autorizó", "", "Dirección General")),
]

construir(doc, story)
print("Generado:", SALIDA)
