# Historial de versiones

El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/).
Este proyecto usa versionado semántico.

## [2.0.0] — 2026-07-29

### Corregido
- Los rótulos pequeños en versalitas usan **doble espacio entre palabras**.
  Se eliminó la separación carácter por carácter, que borraba los límites entre
  palabras y era ilegible ("INFORMEADIRECCIÓN").
- Los valores de las tarjetas KPI **nunca se parten en dos renglones**. El
  componente calcula un tamaño común que haga caber el valor más largo.
- Todas las tarjetas KPI miden **exactamente lo mismo de alto**.
- El bloque de firmas se ancla al margen izquierdo. Antes reportlab lo centraba
  por ser más angosto que la caja, desfasándolo 12.7 pt del resto de la página.

### Añadido
- Componentes `insignia()`, `tarjeta()` y `hallazgos()` con paleta semántica de
  estado (ok / aviso / riesgo / info / neutro), para datos agrupados por caso o
  periodo.
- La ocupación de página es una **banda de 45% a 85%**, no solo un techo. El
  verificador marca como falla tanto la página comprimida como la desperdiciada.
- Jerarquía real en las firmas: nombre a 10.5 pt dominante, rótulo y cargo en
  gris al 40%, y 1.75 cm de espacio para firmar entre el rótulo y la línea.
- `FILETE_ALINEACION` para controlar si el filete rojo bajo los títulos va
  centrado (comportamiento actual) o anclado al margen.
- Sello de versión en la salida del verificador.

## [1.0.0] — 2026-07-28

Primera versión empaquetada: manual, fuentes preparadas, logos recortados,
módulo `mucino_brand.py` y verificador automático.
