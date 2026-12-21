#!/usr/bin/env python3
"""Ensambla la app (un solo index.html + PWA) a partir de src/ y content/.
Uso:  python3 tools/build.py [--out dist]
Sin dependencias externas (solo la biblioteca estándar)."""
import sys, os, json, html, hashlib, base64, importlib, re, argparse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'content'))

BOOK_MODULES = ['gathas', 'haptanghaiti', 'yasna_apertura', 'hom_yasht', 'confesion', 'comentarios', 'presentaciones', 'preludio', 'avestico', 'oraciones', 'vendidad', 'bundahishn']   # orden de lectura
APP_ID = 'zoroastrismo'
CACHE_PREFIX = 'zoroastrismo'
E = lambda s: html.escape(s, quote=True)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

books = [importlib.import_module(m).TEXT for m in BOOK_MODULES]
from glosario import GLOSARIO
from mapa import MAPA, ESTADO

# ---------- comprobaciones ----------
for b in books:
    for s in b['secs']:
        assert s['es'] and s['en'], b['id']
ids = [b['id'] for b in books]
assert len(ids) == len(set(ids))

# ---------- vistas de libro ----------
def view_html(i, b):
    bid = b['id']
    toc = ''.join('<a href="#%s-%d" data-en="%s">%s</a>' % (bid, n+1, E(s['title'][1]), E(s['title'][0])) for n, s in enumerate(b['secs']))
    secs = ''
    for n, s in enumerate(b['secs']):
        sid = '%s-%d' % (bid, n+1)
        secs += ('<section class="sec" id="%s" data-title="%s" data-title-en="%s">'
                 '<div class="lx lx-es"><h2><span class="pages">%s</span>%s</h2>%s</div>'
                 '<div class="lx lx-en" hidden><h2><span class="pages">%s</span>%s</h2>%s</div></section>\n') % (
                 sid, E(s['title'][0]), E(s['title'][1]),
                 E(s['pages'][0]), E(s['title'][0]), '\n'.join(s['es']),
                 E(s['pages'][1]), E(s['title'][1]), '\n'.join(s['en']))
    prev = books[i-1] if i > 0 else None
    nxt = books[i+1] if i < len(books)-1 else None
    nb = ''
    if prev: nb += '<a href="#%s" data-en="← Previous: %s">← Anterior: %s</a>' % (prev['id'], E(prev['title'][1]), E(prev['title'][0]))
    if nxt:  nb += '<a href="#%s" data-en="Next: %s →">Siguiente: %s →</a>' % (nxt['id'], E(nxt['title'][1]), E(nxt['title'][0]))
    return ('<div class="view" id="view-%s" data-name="%s" hidden>\n'
            '<div class="hero">\n<p class="kicker" data-en="%s">%s</p>\n<h1 data-en="%s">%s</h1>\n'
            '<p class="sub" data-en="%s">%s</p>\n<p class="credito" data-en="%s">%s</p>\n</div>\n'
            '<nav class="toc" aria-label="Secciones">%s</nav>\n'
            '<p class="leyenda" data-en="%s">%s</p>\n%s<p class="fin">✦ ✦ ✦</p>\n<div class="nextbook">%s</div>\n</div>\n') % (
            bid, E(b['title'][0]),
            E(b['kicker'][1]), E(b['kicker'][0]), E(b['title'][1]), E(b['title'][0]),
            E(b['sub'][1]), E(b['sub'][0]), E(b['credit'][1]), E(b['credit'][0]),
            toc, E(b['legend'][1]), E(b['legend'][0]), secs, nb)

# ---------- inicio ----------
HOME = {
 'es': dict(
  kicker='Textos sagrados del zoroastrismo · en español e inglés',
  h1='Textos zoroástricos',
  sub='La religión de Zaratustra, una de las más antiguas del mundo: Ahura Mazda, los dos espíritus, el Asha y la Mentira, el juicio y la renovación final. Selección del Avesta y de los libros pahlavi, en español y en inglés, para leer sin conexión.',
  note='<b>Estado de esta edición:</b> hay <b>%d textos</b>; no es todavía el corpus completo. Las <b>Gathas están completas</b> (17 himnos), igual que el <b>Yasna Haptanghaiti</b> (Yasna 35–41, más el 42 como adjunto), y están los <b>Yasnas 1–27</b> (los 22–27 con las abreviaciones de la edición base): el inglés es la versión de L. H. Mills (1887, dominio público) y el español es mi traducción de trabajo a partir de ella. Las oraciones, el Vendidad y el Bundahishn son una selección propia. <b>Todo está pendiente de revisión por un especialista.</b> El mapa de abajo dice qué está incluido y qué falta.',
  start='<b>Por dónde empezar:</b> las Oraciones fundamentales son lo más breve y lo más recitado. Yasna 30, en las Gathas, expone la idea central: los dos espíritus gemelos y la elección entre ellos. El Bundahishn cuenta la historia completa, de la creación a la renovación final.',
  how='Arriba, <b style="color:var(--gold)">Libros</b> abre la lista de textos y <b style="color:var(--gold)">Índice</b> las secciones del que estás leyendo. <b style="color:var(--gold)">Buscar</b> encuentra palabras («Asha», «Mazda», «Yima») y referencias («yasna 30»). Toca un párrafo para copiarlo, marcarlo o anotarlo. Todo funciona sin conexión.',
  h_how='Cómo moverte por la página', h_gloss='Glosario breve', h_map='Mapa del corpus: qué hay y qué falta',
  p_map='Los textos sagrados del zoroastrismo son el Avesta (en avéstico antiguo y reciente) y los libros en persa medio o pahlavi. Esta tabla muestra el corpus tradicional y el estado de cada parte en esta edición.',
  h_src='Fuente y licencia por libro',
  p_src='De dónde sale cada traducción. Todas las traducciones al español y al inglés son de trabajo propio; las traducciones antiguas se citan solo como apoyo y son de dominio público.',
  footer='<p><strong>Fuentes y licencias.</strong> Traducciones propias desde el avéstico y el persa medio, hechas para esta página, apoyadas en la tradición filológica: C. Bartholomae, <i>Altiranisches Wörterbuch</i> (1904); J. Darmesteter y L. H. Mills, <i>The Zend-Avesta</i> (Sacred Books of the East 4, 23, 31; 1880–1887); E. W. West, <i>Pahlavi Texts</i> (SBE 5, 18, 24, 37, 47; 1880–1897), todos de dominio público (las Gathas siguen el texto de Mills, SBE 31); y las ediciones de S. Insler (1975) y H. Humbach (1991), consultadas como referencia, no reproducidas.</p><p>[ ] marca una laguna o una aclaración añadida. Los títulos de sección son ayuda de lectura, no parte del texto antiguo. «Compendio» significa que el texto resume pasajes sin ser traducción literal.</p>'),
 'en': dict(
  kicker='Sacred texts of Zoroastrianism · in Spanish and English',
  h1='Zoroastrian Texts',
  sub='The religion of Zarathustra, one of the oldest in the world: Ahura Mazda, the two spirits, Asha and the Lie, the judgement and the final renovation. A selection from the Avesta and the Pahlavi books, in Spanish and English, to read offline.',
  note='<b>State of this edition:</b> there are <b>%d texts</b>; it is not yet the complete corpus. The <b>Gathas are complete</b> (17 hymns), as is the <b>Yasna Haptanghaiti</b> (Yasna 35–41, plus 42 as an appendix), and <b>Yasnas 1–27</b> are included (22–27 with the abbreviations of the base edition): the English is L. H. Mills\'s version (1887, public domain) and the Spanish is my working translation from it. The prayers, the Vendidad and the Bundahishn are a selection of my own. <b>Everything is pending review by a specialist.</b> The map below says what is included and what is missing.',
  start='<b>Where to start:</b> the Fundamental Prayers are the shortest and the most recited. Yasna 30, in the Gathas, sets out the central idea: the two twin spirits and the choice between them. The Bundahishn tells the whole story, from creation to the final renovation.',
  how='At the top, <b style="color:var(--gold)">Books</b> opens the list of texts and <b style="color:var(--gold)">Index</b> the sections of the one you are reading. <b style="color:var(--gold)">Search</b> finds words (“Asha”, “Mazda”, “Yima”) and references (“yasna 30”). Tap a paragraph to copy, bookmark or annotate it. Everything works offline.',
  h_how='How to move around', h_gloss='Short glossary', h_map='Corpus map: what is here and what is missing',
  p_map='The sacred texts of Zoroastrianism are the Avesta (in Old and Young Avestan) and the books in Middle Persian or Pahlavi. This table shows the traditional corpus and the state of each part in this edition.',
  h_src='Source and licence by book',
  p_src='Where each translation comes from. All Spanish and English translations are working translations of my own; older translations are cited only as support and are in the public domain.',
  footer='<p><strong>Sources and licences.</strong> Own translations from Avestan and Middle Persian, made for this page, supported by the philological tradition: C. Bartholomae, <i>Altiranisches Wörterbuch</i> (1904); J. Darmesteter and L. H. Mills, <i>The Zend-Avesta</i> (Sacred Books of the East 4, 23, 31; 1880–1887); E. W. West, <i>Pahlavi Texts</i> (SBE 5, 18, 24, 37, 47; 1880–1897), all public domain; and the editions of S. Insler (1975) and H. Humbach (1991), consulted as references, not reproduced.</p><p>[ ] marks a gap or an added clarification. Section titles are a reading aid, not part of the ancient text. “Digest” means the text summarizes passages and is not a literal translation.</p>'),
}

def home_lang(l):
    i = 0 if l == 'es' else 1
    H = HOME[l]
    out = '<div class="lx lx-%s"%s>\n<div class="hero">\n<p class="kicker">%s</p>\n<h1>%s</h1>\n<p class="sub">%s</p>\n</div>\n' % (
        l, '' if l == 'es' else ' hidden', H['kicker'], H['h1'], H['sub'])
    out += '<div class="note">%s</div>\n' % (H['note'] % len(books))
    seen = []
    for b in books:
        g = b['group'][i]
        if g not in seen:
            seen.append(g); out += '<h3 class="group">%s</h3>\n' % E(g)
        go = ('Leer ' if l == 'es' else 'Read ') + b['title'][i] + ' →'
        out += '<a class="bookrow" href="#%s"><p class="meta">%s</p><h2>%s</h2><p>%s</p><span class="go">%s</span></a>\n' % (
            b['id'], E(b['meta'][i]), E(b['title'][i]), E(b['blurb'][i]), E(go))
    out += '<div class="note">%s</div>\n' % H['start']
    out += '<h2 class="block">%s</h2>\n<p class="leyenda" style="font-size:15.5px;color:var(--mut)">%s</p>\n' % (H['h_how'], H['how'])
    out += '<h2 class="block">%s</h2><dl class="gloss">\n' % H['h_gloss']
    for g in GLOSARIO:
        out += '<dt>%s</dt><dd>%s</dd>\n' % (E(g[0 if i == 0 else 1]), E(g[2 if i == 0 else 3]))
    out += '</dl>\n<h2 class="block">%s</h2>\n<p class="leyenda" style="font-size:15.5px;color:var(--mut)">%s</p>\n' % (H['h_map'], H['p_map'])
    for grp in MAPA:
        out += '<h3 class="group">%s</h3>\n<ul class="fuentes">\n' % E(grp[1 - 1 + i] if False else grp[i])
        for w in grp[2]:
            name = w[i]; st = ESTADO[w[2]][i]; det = w[3 + i]; link = w[5]
            nm = ('<a href="#%s">%s</a>' % (link, E(name))) if link else E(name)
            out += '<li><p class="fname">%s <span class="tag %s">%s</span></p><p class="fdet">%s</p></li>\n' % (nm, 'ok' if w[2] in ('parcial', 'completo') else '', E(st), E(det))
        out += '</ul>\n'
    out += '<h2 class="block">%s</h2>\n<p class="leyenda" style="font-size:15.5px;color:var(--mut)">%s</p>\n<ul class="fuentes">\n' % (H['h_src'], H['p_src'])
    for b in books:
        out += '<li><p class="fname"><a href="#%s">%s</a></p><p class="fdet">%s</p></li>\n' % (b['id'], E(b['title'][i]), b['src'][i])
    out += '</ul>\n<footer>\n%s\n</footer>\n</div>\n' % H['footer']
    return out

home = '<div class="view" id="view-inicio" data-name="Inicio">\n%s%s</div>\n' % (home_lang('es'), home_lang('en'))

# ---------- datos para el JS ----------
BOOKS = {}
for b in books:
    BOOKS[b['id']] = {'es': b['title'][0], 'en': b['title'][1], 'g_es': b['group'][0], 'g_en': b['group'][1],
                      'm_es': b['meta'][0], 'm_en': b['meta'][1]}
UI = ("{es:{home:'Inicio',books:'Libros',index:'Índice',search:'Buscar',close:'Cerrar ✕',none:function(q){return 'Sin resultados para «'+q+'».';},"
      "title:'Textos zoroástricos · Avesta, Gathas, Vendidad y libros pahlavi',ph:'Buscar en los textos: «Asha», «Mazda», «Yima», «yasna 30»…'},\n"
      " en:{home:'Home',books:'Books',index:'Index',search:'Search',close:'Close ✕',none:function(q){return 'No results for \"'+q+'\".';},"
      "title:'Zoroastrian Texts · Avesta, Gathas, Vendidad and Pahlavi books',ph:'Search the texts: \"Asha\", \"Mazda\", \"Yima\", \"yasna 30\"…'}}")
app = rd('src/app.js').replace('/*BOOKS*/', json.dumps(BOOKS, ensure_ascii=False)).replace('/*ORDER*/', json.dumps(ids)).replace('/*UI*/', UI)

# ---------- cabecera ----------
header = rd('src/header.html')
header = header.replace('<span data-en="Gnostic texts">Textos gnósticos</span>', '<span data-en="Zoroastrian texts">Textos zoroástricos</span>')
header = re.sub(r'placeholder="[^"]*"', 'placeholder="Buscar en los textos: «Asha», «Mazda», «Yima», «yasna 30»…"', header)
header = re.sub(r'aria-label="Buscar en [^"]*"', 'aria-label="Buscar en los textos"', header)

extra_css = """
.rotulo{font-style:italic;color:var(--mut);font-family:var(--sans);font-size:.85em}
.orig{font-style:italic;color:var(--mut);letter-spacing:.01em}
.voz{font-family:var(--sans);font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--gold);margin:24px 0 6px}.voz.sub{margin:18px 0 4px;color:var(--mut)}.formula{border-left:2px solid var(--gold);padding-left:12px;font-style:italic}.nota-mills{font-family:var(--sans);font-size:14px;color:var(--mut);line-height:1.6;border-left:2px solid var(--gold);padding-left:12px;margin:8px 0 0}.nota-fil{font-family:var(--sans);font-size:14px;color:var(--mut);line-height:1.6;border-left:2px solid var(--bronze);padding-left:12px;margin:14px 0 0}
.tag{font:600 10.5px var(--sans);letter-spacing:.1em;text-transform:uppercase;border:1px solid var(--chip-line);color:var(--mut);border-radius:999px;padding:2px 9px;margin-left:8px;white-space:nowrap;vertical-align:middle}
.tag.ok{color:var(--gold);border-color:var(--gold)}
"""
base_css = rd('src/base.css.html').replace('</style>', extra_css + '</style>', 1)
fav = base64.b64encode(open(os.path.join(ROOT, 'src', 'favicon64.png'), 'rb').read()).decode()

page = ('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '<meta name="color-scheme" content="dark light">\n'
        '<link rel="icon" type="image/png" href="data:image/png;base64,%s">\n'
        '<title>Textos zoroástricos · Avesta, Gathas, Vendidad y libros pahlavi</title>\n%s\n%s\n'
        "<script>window.KIT_APP='%s';</script>\n%s\n</head>\n<body>\n<div id=\"progress\"></div>\n%s\n\n<main>\n<!-- INICIO -->\n%s\n%s</main>\n\n"
        '<div id="drawer" hidden><div class="sheet" role="dialog" aria-label="Índice">\n'
        '<button id="btn-close" type="button" style="float:right">Cerrar ✕</button>\n<h2 id="drawer-title">Índice</h2>\n<div id="drawer-body"></div>\n</div></div>\n'
        '<button id="topbtn" type="button" aria-label="Volver arriba" hidden>↑</button>\n\n<script>\n%s\n</script>\n'
        "<script>if('serviceWorker' in navigator){navigator.serviceWorker.register('./sw.js');}</script></body>\n</html>\n") % (
        fav, base_css, rd('src/kit.css.html'), APP_ID, rd('src/kit.js.html').replace('</script>', '</script>', 1),
        header, home, ''.join('<!-- %s -->\n%s' % (b['id'].upper(), view_html(i, b)) for i, b in enumerate(books)), app)
# el kit.js.html ya incluye su <script id="kit-js">…</script>; el <script>KIT_APP</script> va antes

ap = argparse.ArgumentParser(); ap.add_argument('--out', default=os.path.join(ROOT, 'dist')); a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)
open(os.path.join(a.out, 'index.html'), 'w', encoding='utf-8').write(page)
h = hashlib.sha256(page.encode('utf-8')).hexdigest()[:8]
sw = rd('src/sw.template.js').replace('__CACHE__', '%s-%s' % (CACHE_PREFIX, h))
open(os.path.join(a.out, 'sw.js'), 'w', encoding='utf-8').write(sw)
open(os.path.join(a.out, 'manifest.webmanifest'), 'w', encoding='utf-8').write(rd('src/manifest.webmanifest'))
print('index.html %.0f KB · cache %s-%s · %d libros · %d secciones' % (len(page.encode('utf-8'))/1024, CACHE_PREFIX, h, len(books), sum(len(b['secs']) for b in books)))
