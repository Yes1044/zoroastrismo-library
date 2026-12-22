# Yes, this project is vibecoded.

But it has manual review, and it's still being reviewed to this day (if I remember to update this README). It's still being worked on. The complete corpus isn't finished yet.

# Textos zoroástricos

Biblioteca de textos sagrados del zoroastrismo (Avesta y libros pahlavi) en **español e inglés**, como página única y **PWA** que funciona **sin conexión**. Misma plantilla que Textos gnósticos, Biblia Testamentum, Coranic Library y Jewish Library: cabecera compartida, kit de lectura (tema claro/oscuro, marcadores con notas, copiar cita, «continuar leyendo», atajos, copia de seguridad), búsqueda y service worker.

## Estado: tanda 4b, versión final (no es el corpus completo)

11 libros, 63 secciones.

**Criterio de recuento (Yasnas):** «estrofa» es una unidad con texto impreso. No se cuentan los rótulos numerados sin contenido (27.3–5 y 27.8–12), así que las 26 de Yasna 25–27 son solo unidades con texto. Un tramo impreso en un solo bloque cuenta como una unidad (11.12–15; 17.1-10, 11), y también el párrafo sin número de Yasna 20.

**Fuente y traducción:** la edición de Mills es la fuente textual de referencia de los Yasnas; sus omisiones, abreviaciones, numeración y notas se documentan y no se corrigen silenciosamente. La traducción española de los Yasnas es indirecta, desde el inglés de Mills, y está pendiente de revisión especializada.


- **Las Gathas de Zaratustra — completas** (Yasna 28–34, 43–51, 53: 17 himnos, 239 estrofas con la numeración de Mills). Inglés: L. H. Mills, SBE 31 (1887, dominio público), con las erratas de OCR corregidas. Español: traducción de trabajo propia a partir del inglés de Mills (conserva sus paréntesis explicativos). La versión de Mills es comentada y sigue la tradición pahlavi; estudios posteriores difieren a menudo.
- **Yasnas 1–8 — completos** (apertura de la liturgia: 8 capítulos, 153 estrofas; el Yasna 5 reproduce el 37, que Mills da como idéntico). Inglés: Mills, SBE 31 (1887, dominio público), con el OCR cotejado contra otras copias y corregido a mano (`content/yasna_apertura.py`). Español: traducción de trabajo propia a partir del inglés de Mills.
- **Yasnas 12–18 completos** (45 estrofas según la numeración de Mills; 17.1–10 como él los presenta y 18 con su única estrofa impresa). Inglés: Mills, SBE 31 (1887, dominio público). Español: traducción de trabajo propia desde Mills.
- **Yasnas 19–21 completos** (el Zand, o comentario, a las tres oraciones sagradas: 31 estrofas según Mills, con sus notas a pie de página). En cada capítulo se separan cuatro voces: la fórmula (versión entre paréntesis de Mills; el avéstico no se reproduce), la explicación del propio Yasna, las notas de Mills y las notas del proyecto. Inglés: Mills, SBE 31 (1887, dominio público). Español: traducción de trabajo propia desde Mills.
- **Yasnas 22–24** (25 estrofas, todas las que imprime Mills). Mills no imprime 22.5–19 (remite a Y. 3.5–19) ni la repetición de Y. 4.4–25 al final del 24; no se reconstruyen y queda señalado en nota. 
- **Yasnas 25–27** (26 estrofas). En el 27 Mills no imprime 3–5 ni 8–12; de las tres oraciones solo imprime el Ahuna Vairya, y no contiene el Fravarane. El cotejo con «Oraciones fundamentales» está en las notas del 27.
- **Criterio de notas de Mills:** cada libro dice si reproduce todas o una selección. 22–27: todas. 19–21: todas las notas, pero con pasajes ilegibles en el OCR marcados con «[…]», la 262:10 resumida y una frase final ilegible omitida en la 259:5. Los libros de los Yasnas 1–18 no incluyen las notas de Mills (sus notas del proyecto solo recogen algunas observaciones), y los de las Gathas y los Yasnas 35–42 tampoco las reproducen. Por tanto, las notas de Mills no están reproducidas íntegramente en el corpus.
- **Remisiones conservadas** (véase el registro de revisión; todo complemento irá separado del texto de Mills y con su procedencia): Y. III, 5–19 (remisión desde 22; nota 271:1) e Y. IV, 4–25 (remisión tras 24.9; nota 276:1).
- **Yasnas 9–11 completos** (68 estrofas; el Hom Yasht abarca 9–11.11). Inglés: Mills, SBE 31 (1887, dominio público). Español: traducción de trabajo propia desde Mills.
- **Yasna Haptanghaiti — completo** (Yasna 35–41, más el Yasna 42 como adjunto cuya pertenencia al conjunto se discute: 8 capítulos, 46 estrofas con la numeración de Mills). Inglés: Mills, SBE 31 (1887, dominio público), con el OCR cotejado entre dos copias y corregido a mano (`content/haptanghaiti.py`). Español: traducción de trabajo propia a partir del inglés de Mills, con notas filológicas por capítulo. No se reproduce el avéstico.
- Oraciones fundamentales (Yasna 12 abreviado, 27.13–15, 46.7, 54.1): traducción propia desde el avéstico.
- Vendidad (fargards 2 y 19) y Bundahishn (caps. 1 y 30): compendios propios, no literales.

El mapa de lo que falta está en la portada de la app. **Todo está pendiente de revisión por un especialista.**

## Directrices del proyecto (rigen todas las tandas futuras)

**Principio general: todos los textos, completos; todas las fuentes, identificadas; todas las tandas, terminadas.**

El objetivo es incorporar TODO el corpus zoroástrico definido para la biblioteca, con todos sus textos completos. Las tandas solo ordenan el trabajo: no limitan el corpus ni justifican dejar textos incompletos.

1. **Integridad del corpus.** El resultado final contiene todos los textos del corpus definido. No basta con lo que aparece en Mills.
2. **Integridad de cada texto.** Si una edición abrevia, omite, resume o remite a otro pasaje, se localiza el texto completo en otra fuente académica fiable y se incorpora. Fidelidad a una edición no equivale a integridad del corpus.
3. **Procedencia transparente.** Cada fragmento identifica su fuente. Lo que reproduce Mills se atribuye a Mills; lo completado desde otra edición identifica esa edición y documenta la diferencia. Nunca se presenta una reconstrucción propia como texto transmitido.
4. **Variantes editoriales.** Se conserva la estructura de la edición base cuando corresponda y se documentan las diferencias de numeración, segmentación, transliteración y contenido.
5. **Traducciones.** Cada traducción identifica su fuente. Si es indirecta desde el inglés de Mills, se declara. El material de otra edición indica su procedencia y lengua de partida.
6. **Notas y aparato crítico.** Documentación consistente, distinguiendo siempre las notas originales de los editores, las observaciones académicas modernas y las decisiones editoriales del proyecto.
7. **Cierre de tandas.** Cada tanda queda completamente incorporada, revisada, documentada, integrada en la página y probada antes de comenzar la siguiente. Una tanda cerrada es una entrega definitiva, no un borrador ni una selección parcial.

**Textos cerrados.** No se modifican retroactivamente sin una razón textual o documental concreta. Si una sección anterior resulta incompleta respecto del corpus, se registra abajo y se propone su corrección como revisión específica.

## Inventario, fuentes y auditoría

- [CORPUS.md](CORPUS.md): inventario de obras y textos.
- [FUENTES.md](FUENTES.md): ediciones, enlaces y derechos.
- [AUDITORIA.md](AUDITORIA.md): estado de lo incorporado y plan de revisiones.

La tanda 4b sigue cerrada; las correcciones se harán como revisiones específicas. El corpus no está completo.

## Fuentes y reproducibilidad

`sources/SBE_Avesta_Darmesteter_Mills_completo.txt` es el OCR limpio de SBE 4, 23 y 31 (dominio público). Las Gathas se extrajeron con `tools/import_mills/1_extraer_versos.py` y se corrigieron con `2_corregir_ocr.py` (lista de correcciones verso a verso); el resultado está en `content/gathas_en.json`. El español está en `content/gathas_es/`.

## Publicar

Sube el **contenido de `dist/`** (index.html, sw.js, manifest.webmanifest, iconos) a GitHub Pages o a cualquier hosting estático con HTTPS. Abre la página una vez con conexión: queda guardada y funciona sin red.

## Reconstruir

```bash
python3 tools/make_icons.py src      # solo si cambias el icono (requiere Pillow)
python3 tools/build.py               # genera dist/ (solo biblioteca estándar)
python3 tests/e2e.py dist shots      # pruebas en navegador (requiere playwright)
```

## Añadir un texto

1. Crea `content/<id>.py` con un diccionario `TEXT` (copia `content/gathas.py`): título, tipo, `secs` con párrafos `es` y `en` (`<sup class="pg">n</sup>` marca la estrofa).
2. Añade `<id>` a `BOOK_MODULES` en `tools/build.py` y actualiza `content/mapa.py`.
3. `python3 tools/build.py`. El service worker cambia de versión solo (hash del contenido).

## Corpus aún no incorporado

Resto del Yasna (52, 54–72, salvo lo incluido en «Oraciones fundamentales»), Vendidad completo, Yashts, Visperad, Khorda Avesta y libros pahlavi.
