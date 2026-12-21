# Textos zoroástricos

Biblioteca de textos sagrados del zoroastrismo (Avesta y libros pahlavi) en **español e inglés**, como página única y **PWA** que funciona **sin conexión**. Misma plantilla que Textos gnósticos, Biblia Testamentum, Coranic Library y Jewish Library: cabecera compartida, kit de lectura (tema claro/oscuro, marcadores con notas, copiar cita, «continuar leyendo», atajos, copia de seguridad), búsqueda y service worker.

## Estado: tercera entrega, aún NO el corpus completo

9 libros, 57 secciones:

- **Las Gathas de Zaratustra — completas** (Yasna 28–34, 43–51, 53: 17 himnos, 239 estrofas con la numeración de Mills). Inglés: L. H. Mills, SBE 31 (1887, dominio público), con las erratas de OCR corregidas. Español: traducción de trabajo propia a partir del inglés de Mills (conserva sus paréntesis explicativos). La versión de Mills es comentada y sigue la tradición pahlavi; estudios posteriores difieren a menudo.
- **Yasnas 1–8 — completos** (apertura de la liturgia: 8 capítulos, 153 estrofas; el Yasna 5 reproduce el 37, que Mills da como idéntico). Inglés: Mills, SBE 31 (1887, dominio público), con el OCR cotejado contra otras copias y corregido a mano (`content/yasna_apertura.py`). Español: traducción de trabajo propia a partir del inglés de Mills. Los Yasnas 9–11 (Hom Yasht) se añaden en la siguiente tanda.
- **Yasnas 12–18 completos** (55 estrofas según la numeración de Mills; 17.1–10 como él los presenta y 18 con su única estrofa impresa). Inglés: Mills, SBE 31 (1887, dominio público). Español: traducción de trabajo propia desde Mills.
- **Yasnas 19–21 completos** (el Zand, o comentario, a las tres oraciones sagradas: 31 estrofas según Mills, con sus notas a pie de página). En cada capítulo se separan cuatro voces: la fórmula (versión entre paréntesis de Mills; el avéstico no se reproduce), la explicación del propio Yasna, las notas de Mills y las notas del proyecto. Inglés: Mills, SBE 31 (1887, dominio público). Español: traducción de trabajo propia desde Mills.
- **Yasnas 9–11 completos** (71 estrofas; el Hom Yasht abarca 9–11.11). Inglés: Mills, SBE 31 (1887, dominio público). Español: traducción de trabajo propia desde Mills.
- **Yasna Haptanghaiti — completo** (Yasna 35–41, más el Yasna 42 como adjunto cuya pertenencia al conjunto se discute: 8 capítulos, 46 estrofas con la numeración de Mills). Inglés: Mills, SBE 31 (1887, dominio público), con el OCR cotejado entre dos copias y corregido a mano (`content/haptanghaiti.py`). Español: traducción de trabajo propia a partir del inglés de Mills, con notas filológicas por capítulo. No se reproduce el avéstico.
- Oraciones fundamentales (Yasna 12 abreviado, 27.13–15, 46.7, 54.1): traducción propia desde el avéstico.
- Vendidad (fargards 2 y 19) y Bundahishn (caps. 1 y 30): compendios propios, no literales.

El mapa de lo que falta está en la portada de la app. **Todo está pendiente de revisión por un especialista.**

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

## Siguiente paso

Ya están descargados los textos de dominio público de Darmesteter/Mills (SBE 4, 23, 31) y de West (SBE 5, 18, 24, 37, 47). Falta importarlos y traducirlos al español por lotes. Orden propuesto: resto del Yasna (1–27, 52, 54–72; el 35–42 ya está), Vendidad, Yashts, Visperad, Khorda Avesta y libros pahlavi. Después, revisión por un especialista, sobre todo de las Gathas.
