# Kit de identidad visual — Transportes Muciño

Fuente única de verdad para la imagen de todos los documentos institucionales.
Cada release publica `mucino_kit.zip`, que Claude descarga automáticamente antes
de generar cualquier PDF o presentación de la empresa.

**Versión publicada:** ver [CHANGELOG.md](CHANGELOG.md)

---

## Cómo se consume

Las instrucciones a nivel organización en Claude apuntan a la etiqueta vigente:

```
https://github.com/ORG/REPO/releases/download/v2.0.0/mucino_kit.zip
```

No usamos `releases/latest` a propósito: un cambio mal probado se propagaría a
toda la empresa de inmediato. La URL apunta a una versión fija y se actualiza a
mano cuando la nueva se valida.

---

## Cómo publicar una versión nueva

1. Haz los cambios en `mucino_kit/`.
2. Prueba en local:
   ```bash
   cd mucino_kit && python3 ejemplo.py && python3 prueba.py
   ```
   Ambos deben terminar con "Cumple las ocho reglas del manual".
3. Sube el número de versión **en los dos lugares**:
   - `mucino_kit/VERSION`
   - `__version__` en `mucino_kit/mucino_brand.py`

   Si no coinciden, el empaquetado falla a propósito.
4. Anota los cambios en `CHANGELOG.md`.
5. Commit, etiqueta y empuja:
   ```bash
   git commit -am "v2.1.0: descripción"
   git tag v2.1.0
   git push && git push --tags
   ```
6. La acción de GitHub valida, prueba, empaqueta y publica el release sola.
7. **Actualiza la URL en las instrucciones de organización de Claude** a la
   etiqueta nueva. Mientras no lo hagas, la empresa sigue usando la anterior:
   eso es intencional.

Para generar el ZIP sin publicar: `./empaquetar.sh`

---

## Versionado

- **Mayor** (3.0.0) — cambia la identidad visual: colores, tipografías, escala.
- **Menor** (2.1.0) — componentes o reglas nuevas, compatibles hacia atrás.
- **Parche** (2.0.1) — correcciones que no alteran el resultado visual esperado.

---

## Seguridad

Este repositorio **ejecuta código** en las sesiones de Claude de toda la
empresa. Quien pueda escribir aquí puede ejecutar código en la sesión de
cualquier empleado.

Configuración mínima obligatoria:

- Rama `main` protegida, sin push directo.
- Revisión obligatoria de al menos una persona en cada pull request.
- Colaboradores con permiso de escritura limitados al área de Sistemas.
- Etiquetas protegidas, para que un release publicado no se pueda reescribir.

---

## Contenido del kit

| Archivo | Qué es |
|---|---|
| `BRAND.md` | El manual. Es lo primero que Claude debe leer. |
| `mucino_brand.py` | Colores, tipografía, portada, tablas, KPIs, encapsulados, gráficas y firmas. |
| `verificar.py` | Revisa el PDF terminado contra las ocho reglas del manual. |
| `ejemplo.py` | Consolidado de cuatro páginas. Plantilla de arranque. |
| `prueba.py` | Ejercita KPIs, encapsulados, insignias, hallazgos y firmas. |
| `fonts/` | Tachyon y Montserrat, ya preparadas para reportlab. |
| `logos/` | Versión a color y versión blanca, recortadas al alfa. |

Las fuentes **no se regeneran ni se redescargan**. Tachyon viene convertida de
contornos PostScript a TrueType, y cada peso de Montserrat tiene nombre
PostScript propio. Sin ese trabajo, reportlab rechaza Tachyon y los pesos de
Montserrat colapsan en uno solo, dejando las negritas invisibles.
