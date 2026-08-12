# Kit de identidad — Transportes Muciño

Arrastra `mucino_kit.zip` al chat y escribe:

> Descomprime el kit y genera [lo que necesites] siguiendo BRAND.md.

Eso es todo. Dentro vienen el manual, las fuentes ya preparadas, los logos
recortados, un módulo de Python que implementa el estilo completo y un
verificador automático de cumplimiento.

## Contenido

| Archivo | Qué es |
|---|---|
| `BRAND.md` | El manual. Es lo que Claude debe leer primero. |
| `mucino_brand.py` | Módulo con colores, tipografía, portada, tablas, KPIs y gráficas ya implementados. |
| `verificar.py` | Revisa el PDF terminado contra las ocho reglas del manual. |
| `ejemplo.py` | Documento completo de cuatro páginas. Sirve de plantilla. |
| `prueba.py` | Ejercita KPIs, encapsulados, insignias, hallazgos y firmas. |
| `fonts/` | Tachyon y Montserrat, listas para usar. |
| `logos/` | Versión a color y versión blanca, ya recortadas. |

## Por qué las fuentes vienen así

Tachyon original trae contornos PostScript que reportlab rechaza; aquí ya está
convertida. Montserrat de Google Fonts solo existe en versión variable, y al
generar los pesos estáticos todos heredan el mismo nombre PostScript, lo que
hace que colapsen en una sola fuente y las negritas desaparezcan; aquí cada
peso ya tiene nombre propio.

**No regeneres ni redescargues las fuentes.** Ese trabajo ya está hecho y es la
parte que más fácil se rompe.

## Requisitos

`reportlab`, `matplotlib`, `pdfplumber` y `pypdf`. Los dos últimos solo para la
verificación.

## Si cambias la escala tipográfica

Dos dependencias no obvias:

1. La medida de lectura (`MEDIDA_TEXTO`) debe moverse en la misma proporción
   que el tamaño del cuerpo, o las líneas se pasan de 80 caracteres.
2. Los anchos de columna dependen del tamaño del encabezado en Tachyon.
   `tabla()` avisa si algo ya no cabe.

## Versión

**v2 — julio 2026.** Cambios sobre la primera versión:

- Doble espacio entre palabras en rótulos pequeños. Se eliminó la separación
  carácter por carácter, que era ilegible.
- KPIs: el valor nunca se parte en dos renglones y todas las tarjetas miden lo
  mismo de alto.
- Ocupación de página como banda de 45% a 85%, no solo techo. Antes se permitían
  páginas casi vacías.
- Firmas con jerarquía real: nombre a 10.5 pt dominante, rótulo y cargo en gris
  al 40%, y 1.75 cm de espacio para firmar.
- Nuevos componentes `insignia()`, `tarjeta()` y `hallazgos()` con paleta
  semántica de estado.
- El bloque de firmas ya se ancla al margen; antes reportlab lo centraba.

Base: cuerpo a 8 pt en #484848, medida 11.1 cm, márgenes laterales 1.76 cm,
acento rojo del filete superior a la derecha.
