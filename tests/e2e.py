import sys, threading, http.server, socketserver, os, functools, json
from playwright.sync_api import sync_playwright
DIST = sys.argv[1]; SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
if SHOTS: os.makedirs(SHOTS, exist_ok=True)
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=DIST)
class Q(H.func):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), functools.partial(Q, directory=DIST)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:%d/' % port
errs = []; ok = []
def check(name, cond, extra=''):
    (ok if cond else errs).append(name); print(('PASS ' if cond else 'FAIL ') + name + (' · ' + str(extra) if extra else ''))
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='allow')
    pg = ctx.new_page(); console = []
    pg.on('console', lambda m: console.append(m.text) if m.type in ('error',) else None)
    pg.on('pageerror', lambda e: console.append('PAGEERROR ' + str(e)))
    pg.goto(URL); pg.wait_for_timeout(800)
    check('home visible', pg.locator('#view-inicio').is_visible())
    check('home hero h1', pg.locator('#view-inicio .lx-es h1').inner_text() == 'Textos zoroástricos')
    check('12 book rows (es)', pg.locator('#view-inicio .lx-es a.bookrow').count() == 12)
    if SHOTS: pg.screenshot(path=SHOTS + '/01-inicio.png')
    pg.goto(URL + '#gathas-3'); pg.wait_for_timeout(400)
    check('gathas view shown', pg.locator('#view-gathas').is_visible() and not pg.locator('#view-inicio').is_visible())
    check('Y30 first stanza es', 'proclamaré' in pg.locator('#gathas-3 .lx-es').inner_text())
    if SHOTS: pg.screenshot(path=SHOTS + '/02-yasna30.png')
    pg.click('#lang-en'); pg.wait_for_timeout(300)
    check('english shown', 'And now I will proclaim' in pg.locator('#gathas-3 .lx-en').inner_text() and pg.locator('#gathas-3 .lx-es').is_hidden())
    check('brand translated', pg.locator('header.bar .brand span').inner_text() == 'Zoroastrian texts')
    pg.click('#lang-es'); pg.wait_for_timeout(200)
    # índice y libros
    pg.click('#btn-index'); pg.wait_for_timeout(200)
    check('index lists 17 sections', pg.locator('#drawer-body a').count() == 17, pg.locator('#drawer-body a').count())
    pg.click('#btn-close')
    pg.click('#btn-books'); check('books drawer lists 12', pg.locator('#drawer-body a').count() == 12); pg.click('#btn-close')
    # búsqueda
    pg.click('#btn-search'); pg.fill('#q', 'yasna 30'); pg.wait_for_timeout(300)
    check('search by reference', pg.locator('#results a').count() >= 1 and 'Yasna 30' in pg.locator('#results a').first.inner_text(), pg.locator('#results a').first.inner_text()[:60])
    pg.fill('#q', 'yima'); pg.wait_for_timeout(300)
    check('search by word (Yima)', pg.locator('#results a').count() >= 1)
    pg.fill('#q', 'zzzzxx'); pg.wait_for_timeout(300)
    check('search no results msg', 'Sin resultados' in pg.locator('#results').inner_text())
    pg.click('#results >> text=Sin') if False else None
    # marcar un párrafo (kit)
    pg.goto(URL + '#oraciones-1'); pg.wait_for_timeout(400)
    pg.locator('#oraciones-1 .lx-es p').nth(1).click(); pg.wait_for_timeout(300)
    check('kit bar appears on tap', pg.locator('#kit-bar').is_visible())
    if SHOTS: pg.screenshot(path=SHOTS + '/03-oraciones-kit.png')
    pg.locator('#kit-bar button').first.click(); pg.wait_for_timeout(300)
    check('bookmark counted', pg.locator('#kit-btn-marks .kit-count').inner_text().strip() == '1', pg.locator('#kit-btn-marks .kit-count').inner_text())
    # PWA
    pg.goto(URL); pg.wait_for_timeout(1500)
    sw = pg.evaluate("navigator.serviceWorker.getRegistrations().then(r=>r.length)")
    check('service worker registered', sw >= 1, sw)
    man = pg.evaluate("fetch('manifest.webmanifest').then(r=>r.json()).then(j=>j.icons.length+'|'+j.display)")
    check('manifest ok', man == '4|standalone', man)
    pg.wait_for_function("navigator.serviceWorker.controller!==null || true"); pg.reload(); pg.wait_for_timeout(1200)
    cached = pg.evaluate("caches.keys().then(async ks=>{let n=0;for(const k of ks){n+=(await (await caches.open(k)).keys()).length}return n})")
    check('assets precached', cached >= 7, cached)
    # offline
    ctx.set_offline(True)
    pg.goto(URL + '#vendidad-1'); pg.wait_for_timeout(800)
    check('offline: loads from cache', pg.locator('#view-vendidad').is_visible() and 'Yima' in pg.locator('#vendidad-1 .lx-es').inner_text())
    if SHOTS: pg.screenshot(path=SHOTS + '/04-offline-vendidad.png')
    ctx.set_offline(False)
    # tema claro
    pg.goto(URL + '#bundahishn-1'); pg.evaluate("localStorage.setItem('kit:zoroastrismo:theme','\"light\"')"); pg.reload(); pg.wait_for_timeout(500)
    if SHOTS: pg.screenshot(path=SHOTS + '/05-bundahishn-claro.png')
    check('no console errors', not console, console[:5])
    b.close()
print('\n%d ok, %d fallos' % (len(ok), len(errs))); sys.exit(1 if errs else 0)
