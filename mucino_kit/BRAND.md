# MANUAL DE IDENTIDAD VISUAL — TRANSPORTES MUCIÑO

**Instrucciones para Claude.** Cuando este kit esté presente en la conversación,
todo PDF, presentación o entregable visual institucional debe cumplir estas
reglas al pie de la letra. Si algo no se puede cumplir, avísalo antes de
generar el archivo; nunca improvises un sustituto en silencio.

Lo más rápido es **importar `mucino_brand.py`**, que ya implementa todo lo que
sigue. Este documento explica el porqué y sirve para casos que el módulo no
cubra.

---

## 0. Arranque rápido

```python
import sys, shutil, os
shutil.unpack_archive("/mnt/user-data/uploads/mucino_kit.zip", "/home/claude/mucino_kit")
sys.path.insert(0, "/home/claude/mucino_kit")
from mucino_brand import *

doc, story = nuevo_documento(
    "/mnt/user-data/outputs/Reporte.pdf",
    titulo="TÍTULO\nEN DOS LÍNEAS",
    antetitulo="TIPO DE REPORTE",
    subtitulo="Cliente · periodo",
    ficha=[("Cliente", "..."), ("Periodo", "...")],
    pie_referencia="Transportes Muciño · Cliente: ...",
    nombre_documento="Nombre corto del documento")

story += h1("Resumen ejecutivo")
story += [parrafo("...")]
construir(doc, story)
```

`construir()` corre la verificación de la sección 11 automáticamente e imprime
el resultado. Reporta ese resultado al usuario.

Consulta `ejemplo.py` para un documento completo de cuatro páginas.

---

## 1. Archivos del kit

```
mucino_kit/
├── BRAND.md            este manual
├── mucino_brand.py     módulo con toda la identidad implementada
├── verificar.py        verificación automática de cumplimiento
├── ejemplo.py          documento de ejemplo / plantilla
├── fonts/
│   ├── Montserrat-400.ttf   Regular
│   ├── Montserrat-500.ttf   Medium
│   ├── Montserrat-600.ttf   SemiBold
│   ├── Montserrat-700.ttf   Bold
│   ├── Tachyon-Regular.ttf  titulares
│   └── Tachyon-Light.ttf    uso excepcional
└── logos/
    ├── logo_color.png       para fondos claros
    └── logo_blanco.png      para fondos azules
```

Las fuentes ya vienen **listas para reportlab**: Tachyon convertida de
contornos PostScript a TrueType, y cada peso de Montserrat con nombre
PostScript único. No las regeneres ni las descargues de internet; si lo haces,
Tachyon será rechazada y los pesos de Montserrat colapsarán en uno solo,
dejando las negritas invisibles.

Los logos ya vienen recortados al bounding box del alfa. Relación 1083 × 715 px
(0.66).

---

## 2. Color

Paleta cerrada. No introduzcas colores fuera de esta lista.

| Uso | Hex | Constante |
|---|---|---|
| Azul Muciño (dominante) | `#19529C` | `AZUL` |
| Rojo Muciño (acento) | `#FF1B1C` | `ROJO` |
| Texto de tablas y datos | `#1A1A1A` | `TXT` |
| Texto corrido (párrafos) | `#484848` | `GRIS_P` |
| Texto secundario y notas | `#5A5A5A` | `TXT2` |
| Líneas y bordes | `#D9DEE7` | `LINEA` |
| Fondo alterno de tabla | `#F4F6FA` | `ZEBRA` |

**Azul:** portada, titulares, encabezados y filas de total de tabla, filetes
superiores, foliado.

**Rojo:** solo acento, nunca más del 5% de la superficie impresa. Permitido en
filete bajo el título, barra lateral de tarjetas KPI, antetítulo de portada,
numeración de notas, barra destacada en gráficas y el segmento del filete
superior. Prohibido en fondos amplios, texto corrido y encabezados de tabla.

**Series de gráfica, en orden** (`SERIES`):
`#19529C`, `#FF1B1C`, `#4A7CBF`, `#98B4DA`, `#B34547`, `#5A5A5A`.
Nunca las paletas por defecto de matplotlib, Excel o Bootstrap.

---

## 3. Tipografía

**Titulares y encabezados de tabla:** Tachyon, siempre en VERSALITAS.
**Todo lo demás:** Montserrat.

| Elemento | Fuente | pt | Interlineado | Color |
|---|---|---|---|---|
| Título de portada | Tachyon | 36 | 39 | `#19529C` |
| Antetítulo de portada | Montserrat SemiBold | 8 | 11 | `#FF1B1C` |
| Subtítulo de portada | Montserrat Medium | 11.5 | 16.5 | `#5A5A5A` |
| Clave de ficha | Montserrat SemiBold | 8.5 | 12.5 | `#19529C` |
| Valor de ficha | Montserrat Regular | 9 | 12.5 | `#1A1A1A` |
| H1 (apertura de sección) | Tachyon | 21 | 24 | `#19529C` |
| H2 (subsección) | Tachyon | 13 | 16 | `#19529C` |
| H3 | Montserrat Bold | 10 | 13.5 | `#1A1A1A` |
| **Cuerpo de texto** | Montserrat Regular | **8** | 11.6 | `#484848` |
| Celda de tabla | Montserrat Regular | 9 | 12.5 | `#1A1A1A` |
| Encabezado de tabla | Tachyon | 8.5 | 11 | blanco sobre azul |
| Fila de totales | Montserrat Bold | 9 | 12.5 | blanco sobre azul |
| Nota al pie de tabla | Montserrat Regular | 7.5 | 10.8 | `#5A5A5A` |
| Valor KPI | Tachyon | 21 (se reduce si hace falta) | 23 | `#19529C` |
| Etiqueta KPI | Montserrat SemiBold | 7 | 9.5 | `#5A5A5A` |
| Encabezado y pie de página | Montserrat Regular | 7.5 | — | `#5A5A5A` |
| Folio | Tachyon | 9 | — | `#19529C` |

Las tablas se quedan en 9 pt y `#1A1A1A` a propósito, aunque el cuerpo esté en
8 pt: los datos son el contenido que más se consulta y su legibilidad no se
sacrifica por jerarquía visual.

**Rótulos pequeños en versalitas.** Usa **doble espacio entre palabras**, nunca
separación carácter por carácter. Separar por carácter destruye los límites
entre palabras: "INFORME A DIRECCIÓN" se convierte en "INFORMEADIRECCIÓN", que
es ilegible. La función `_esp()` ya lo hace bien; aplícala al antetítulo de
portada y a las etiquetas de KPI.

**Pesos de Tachyon.** Solo existen Hairline, Thin, Light y Regular. **Regular es
el más alto disponible**; no pidas Bold ni Black. La familia tampoco incluye
`·`, `º`, `≤` ni `±`: mantén esos caracteres fuera de cualquier texto compuesto
en Tachyon. En Montserrat sí existen.

**Si Tachyon falta**, avísalo explícitamente y usa Montserrat Bold en titulares.
Nunca sustituyas en silencio por Helvetica ni por la fuente por defecto.

---

## 3b. Tarjetas KPI

Tres reglas no negociables, ya implementadas en `kpis()`:

1. **El valor siempre en un solo renglón.** Un número partido en dos líneas
   ("$155,22 / 6") es un error de lectura, no un detalle estético. El
   componente calcula un tamaño común para las cuatro tarjetas que haga caber
   el valor más largo, bajando de 21 pt hasta donde sea necesario. Nunca
   permitas que un número se parta.
2. **Todas las tarjetas del mismo alto.** Se reservan siempre dos renglones de
   etiqueta, así la fila queda perfectamente alineada aunque un rótulo sea
   corto y otro largo.
3. **Etiquetas con doble espacio entre palabras**, en versalitas, 7 pt.

Máximo cuatro tarjetas por fila.

---

## 3c. Estado, encapsulados y hallazgos

Para datos que se agrupan por caso, periodo o expediente, la tabla plana obliga
al lector a reconstruir la agrupación de memoria. Usa **encapsulados**.

### Paleta semántica

Es la única ampliación permitida a la paleta de marca, y **solo comunica
estado**. Nunca decorativa, nunca en titulares, nunca como fondo de página.

| Estado | Fondo | Texto | Cuándo |
|---|---|---|---|
| `ok` | `#E7F4EC` | `#1B7A3D` | cuadra, cumple, confirmado |
| `aviso` | `#FFF4E0` | `#9A6400` | requiere verificación, diferencia menor |
| `riesgo` | `#FDECEC` | `#C62828` | falta, excede, incumple |
| `info` | `#EAF0F9` | `#19529C` | neutro informativo |
| `neutro` | `#F0F2F5` | `#5A5A5A` | sin clasificar |

Fondo de nota de aviso al pie de un encapsulado: `#FFFBF0`.

### Componentes

**`insignia(texto, estado)`** — etiqueta encapsulada de esquinas redondeadas
(CONFIRMADO, ALTA, VERIFICAR, EXCEDE). Versalitas, 6.5 pt, Montserrat Bold.
Se puede anidar dentro de una celda: en `tabla()` y en `tarjeta()`, cualquier
celda que sea una tupla `("Alta", "ok")` se renderiza como insignia.

**`tarjeta(...)`** — bloque con borde redondeado: cabecera con título a la
izquierda y resumen a la derecha, filas de detalle, y nota de aviso opcional al
pie en ámbar. En el resumen, lo que va entre `[[ ]]` se resalta con el color
del estado. Uno por caso o periodo, separados por 8 pt.

**`hallazgos([...])`** — lista de conclusiones con insignia de estado. Cada
elemento es `(estado, entradilla, texto)`: la entradilla va en negrita y carga
la conclusión, el texto la sustenta. Es el formato correcto para cerrar un
informe: el lector puede leer solo las entradillas y quedarse con lo esencial.

**Cuándo NO usarlos.** Si los datos son homogéneos y comparables columna a
columna, la tabla plana de `tabla()` es superior. Los encapsulados sirven
cuando cada grupo tiene su propio veredicto.

---

## 3d. Firmas

Jerarquía obligatoria, de menor a mayor peso visual:

| Elemento | Fuente | pt | Color |
|---|---|---|---|
| Rótulo (ELABORÓ, AUTORIZÓ) | Tachyon versalitas | 8 | `#999999` (gris 40%) |
| **Nombre** | Montserrat SemiBold | **10.5** | `#1A1A1A` |
| Cargo | Montserrat Regular | 8 | `#999999` (gris 40%) |

El nombre es el elemento dominante: es lo que identifica al responsable. El
rótulo y el cargo son subordinados y van en gris tenue.

**Entre el rótulo y la línea van 1.75 cm de espacio real para firmar.** Un
bloque de firma sin espacio para firmar no sirve para nada.

Si un bloque no tiene nombre de persona (por ejemplo "Dirección General"), el
cargo asciende al renglón principal. Nunca dejes vacío el renglón dominante.

---

## 4. Espacio en blanco

El aire es parte del diseño, no espacio sobrante. Reglas duras, no sugerencias.

**Ocupación vertical: banda de 45% a 85%.** El aire de más es tan defecto como
el aire de menos.

- Por encima del **85%**: parte el contenido en otra página. Nunca comprimas
  interlineados, paddings ni tamaños para que quepa.
- Por debajo del **45%**: la página está desperdiciada. Une la sección con la
  siguiente o reacomoda los cortes. Una página con dos párrafos y media hoja en
  blanco no "deja respirar", solo obliga a pasar hoja de más.
- El objetivo es **60–85%**. Por debajo del 45% solo con justificación
  explícita (portadas, separadores, anexos que deban empezar en hoja nueva).

No abras página nueva para una sección que no llene al menos un tercio.

**Medida de lectura.** El texto corrido nunca excede **11.1 cm** de ancho aunque
la caja mida 18.08 cm. A 8 pt da 70–80 caracteres por línea. Tablas, gráficas e
imágenes sí usan el ancho completo. **Si cambias el tamaño del cuerpo, ajusta la
medida en la misma proporción** — es la dependencia que más se olvida.

**Alineación.** Cuerpo en bandera derecha. Nunca justificado: sin partición de
palabras el justificado abre ríos de espacio.

| Separación mínima entre | pt |
|---|---|
| Filete rojo de un H1 y lo que sigue | 24 |
| Cualquier elemento y un H2 siguiente | 30 |
| H2 y su contenido | 11 |
| Párrafos consecutivos | 12 |
| Padding vertical por fila de tabla | 7 |
| Padding de fila de encabezado | 8 |
| Padding de fila de totales | 9 |
| Tabla y su nota al pie | 10 |
| Nota introductoria y su tabla | 14 |
| Padding vertical de tarjeta KPI | 14 |
| Notas y bloque de firmas | 34 |

**Prohibido:** páginas huérfanas con solo una firma, una nota suelta o un
encabezado sin su tabla. Si el último elemento no cabe entero, adelanta el
corte de página.

---

## 5. Logotipo

| Contexto | Ancho | Versión |
|---|---|---|
| Portada (sobre banda azul) | 3.72 cm | blanca |
| Encabezado de páginas interiores | 1.75 cm | a color |

Zona de resguardo mínima igual a la altura de la "M" del isotipo. Ancho mínimo
absoluto 1.5 cm. No lo deformes, recolorees, rotes, le apliques sombras ni lo
coloques sobre fondos con textura o fotografías.

---

## 6. Maquetación

**Formato:** carta (letter), salvo indicación contraria.
**Márgenes:** 1.76 cm izq/der, 2.85 cm superior, 2.30 cm inferior.
**Caja resultante:** 18.08 cm de ancho.

### Portada

1. Banda azul superior de 5.2 cm a sangre completa.
2. Logotipo blanco centrado verticalmente en la banda, al margen izquierdo.
3. Filete rojo de 4 pt a sangre completa al pie de la banda.
4. Antetítulo rojo con tracking manual.
5. Título en Tachyon versalitas azul, hasta dos líneas.
6. Filete rojo de 4.2 cm × 4 pt bajo el título.
7. Subtítulo con cliente y periodo.
8. Ficha de datos: cliente, RFC, periodo, fecha de emisión, folio, elaboró.
   Claves en versalitas azules, valores en negro, separadas por líneas
   `#D9DEE7` de 0.5 pt.
9. Pie: razón social a la izquierda, leyenda de confidencialidad a la derecha.
10. **La portada no lleva folio.**

### Páginas interiores

1. Filete superior azul de 7 pt a sangre, con segmento rojo de 3.4 cm
   **alineado a la derecha**.
2. Logotipo a color bajo el filete, al margen izquierdo, 0.40 cm de separación.
3. Nombre del documento a la derecha, en gris.
4. Pie: línea `#D9DEE7`, referencia a la izquierda, folio en azul a la derecha
   en Tachyon.
5. Cada sección abre con H1 en versalitas + filete rojo de 2.6 cm × 2.5 pt.

**Alineación del filete.** Reportlab centra por defecto toda tabla más angosta
que el marco, así que el filete sale centrado bajo el título. Es el
comportamiento actual y es deliberado. Para anclarlo al margen izquierdo:
`filete_rojo(alineacion="LEFT")`, o `FILETE_ALINEACION = "LEFT"` para cambiarlo
en todo el documento.

---

## 7. Tablas

- Encabezado azul con texto blanco en Tachyon versalitas.
- Filas alternas blanco / `#F4F6FA`.
- Sin bordes verticales. Líneas horizontales `#D9DEE7` de 0.5 pt.
- Fila de totales con fondo azul y texto blanco en Montserrat Bold.
- Padding horizontal de 8 pt por celda.
- Importes a la derecha, formato `$ #,##0.00`. Porcentajes y cantidades también
  a la derecha.
- Encabezado repetido si la tabla se parte entre páginas.

**Anchos de columna.** Tachyon es mucho más ancha que Montserrat y los
encabezados se parten con facilidad. `tabla()` verifica esto y lanza un error
antes de generar. Si falla: ensancha la columna o acorta el rótulo
("Compromiso" → "Meta", "Resultado" → "Real"). Nunca dejes un encabezado en dos
renglones.

**Etiquetas largas en la fila de totales:** usa `total_span=(0, 3)` para
fusionar celdas en lugar de dejar que el texto se parta.

---

## 8. Gráficas

- Sin marco ni bordes de ejes.
- Solo cuadrícula horizontal `#D9DEE7` a 0.8 pt, detrás de los datos.
- Marcas de eje sin longitud, etiquetas de 7 pt en `#5A5A5A`.
- Valores sobre cada barra en 7.2 pt `#1A1A1A` Montserrat SemiBold.
- La serie más relevante puede destacarse en rojo; el resto en azul.
- Fondo transparente, 220 dpi mínimo.
- Siempre con una nota al pie que aclare unidades y base de cálculo.

---

## 9. Contenido y redacción

- Español de México.
- Fechas en formato dd/mm/aaaa.
- Terminología oficial: SAT, CFDI, Carta Porte, IVA, ISR, IMSS, UUID.
- Al citar una disposición fiscal, indica artículo, fracción e inciso.
- Cifras monetarias con dos decimales y moneda explícita si hay ambigüedad.
- Sin emojis en documentos institucionales.
- Tono profesional y directo, sin relleno.

---

## 10. Generación y entrega

- Deja el archivo en `/mnt/user-data/outputs/` y preséntalo.
- Nómbralo de forma descriptiva: `Consolidado_Cabrera_Junio2026.pdf`, no
  `documento.pdf`.
- Los metadatos (título, autor, asunto) los llena `nuevo_documento()`.

**Si los datos no están disponibles**, dilo explícitamente y márcalo en el
documento. No presentes cifras inventadas como si fueran reales.

---

## 11. Verificación antes de entregar

`construir()` la corre sola. También se puede invocar aparte:

```bash
python3 verificar.py /mnt/user-data/outputs/Reporte.pdf
```

Comprueba, sobre el PDF ya generado:

1. **Ocupación** — todas las páginas interiores dentro de la banda 45%–85%.
2. **Márgenes** — ninguna palabra fuera de la caja.
3. **Encabezados de tabla** — ninguno partido en dos líneas.
4. **Medida de lectura** — entre 70 y 80 caracteres por línea en el cuerpo.
5. **Fuentes embebidas** — Tachyon presente y los pesos de Montserrat como
   objetos distintos.
6. **Paleta** — solo los colores de la sección 2.
7. **Páginas huérfanas** — ninguna casi vacía.
8. **Foliado** — en todas las interiores, ausente en la portada.

**Reporta el resultado al usuario.** No basta con revisar mentalmente: las
fallas de esta lista son exactamente las que se cuelan cuando uno solo mira el
código.
