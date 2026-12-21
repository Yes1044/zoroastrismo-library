# -*- coding: utf-8 -*-
"""Capa avéstica: pasajes del Yasna 0–27 que Mills no imprime. Fuente separada de Mills; sin traducir."""
import json, os, html
from yasna_apertura import nota
from avestico_es import ES

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'avestico.json'), encoding='utf-8') as f:
    D = json.load(f)

FUENTE = ('<b>Fuente:</b> transcripción de J. H. Peterson sobre K. F. Geldner, <i>Avesta</i> (1896), avesta.org. No cotejada con el impreso. No es texto de Mills. Debajo de cada estrofa va el original; la traducción española es de trabajo, hecha por el proyecto directamente desde el avéstico, sin revisión especializada. «(?)» marca lecturas dudosas.',
          '<b>Source:</b> J. H. Peterson’s transcription of K. F. Geldner, <i>Avesta</i> (1896), avesta.org. Not collated with the print. Not Mills’s text. No English translation is provided.')
NOTAS = {
 '5': [('5.6 es la fórmula Yénhé hātąm.', '5.6 is the Yénhé hātąm formula.')],
 '17': [('Los puntos suspensivos son de la fuente. En Mills, el bloque «1-10, 11» solo imprime el texto de 11.', 'Ellipses are the source’s. In Mills, the block “1-10, 11” prints only the text of 11.')],
 '18': [('18.2–7 corresponden a Yasna 47.1–6; aquí se traducen de nuevo desde el avéstico.', '18.2–7 correspond to Yasna 47.1–6.')],
 '24': [('La fuente salta las estrofas 14–26 y 29–31 con «…», y 13, 27, 28 y 32 están incompletas. No se rellenan.', 'The source skips stanzas 14–26 and 29–31 with “…”, and 13, 27, 28 and 32 are incomplete. They are not filled in.')],
 '27': [('27.4 es Y 34.15; 27.5, el Airyema Ishyo (Y 54.1); 27.8–11, Y 33.11–14. Numeración de Geldner.', '27.4 is Y 34.15; 27.5 the Airyema Ishyo (Y 54.1); 27.8–11 are Y 33.11–14. Geldner’s numbering.')],
}
secs = []
for n, v in D.items():
    out = []
    for i in (0, 1):
        L = [nota(FUENTE[i])]
        for j, (k, t) in enumerate(v):
            av = html.escape(t, quote=False)
            if i: L.append('<p><sup class="pg">%d</sup> %s</p>' % (k, av))
            else: L += ['<p><sup class="pg">%d</sup> %s</p>' % (k, html.escape(ES[n][j], quote=False)), '<p class="nota-fil"><i>%s</i></p>' % av]
        L += [nota(x[i]) for x in NOTAS.get(n, [])]
        out.append(L)
    ks = [k for k, _ in v]
    runs = []
    for k in ks:
        if runs and k == runs[-1][1] + 1: runs[-1][1] = k
        else: runs.append([k, k])
    lab = 'Yasna %s · %s' % (n, ', '.join('%d' % x if x == y else '%d–%d' % (x, y) for x, y in runs))
    secs.append(dict(title=(lab, lab), pages=('Yasna ' + n, 'Yasna ' + n), es=out[0], en=out[1]))

TEXT = dict(
 id='avestico', group=('Avesta · Yasna', 'Avesta · Yasna'),
 title=('Yasna en avéstico · complementos', 'Yasna in Avestan · supplements'),
 kicker=('Yasna 0–27 · texto de Geldner', 'Yasna 0–27 · Geldner’s text'),
 meta=('Yasna 0–27 · %d estrofas en avéstico' % sum(map(len, D.values())), 'Yasna 0–27 · %d stanzas in Avestan' % sum(map(len, D.values()))),
 blurb=('Los pasajes que Mills no imprime, en su lengua original.', 'The passages Mills does not print, in the original language.'),
 sub=('Complementos en avéstico transliterado, con traducción de trabajo, separados del texto de Mills.', 'Supplements in transliterated Avestan, kept apart from Mills’s text.'),
 credit=(FUENTE[0], FUENTE[1]),
 src=('Peterson / Geldner: https://www.avesta.org/yasna/', 'Peterson / Geldner: https://www.avesta.org/yasna/'),
 legend=('Los números son las estrofas de Geldner. «…», paréntesis y repeticiones «(2)» son de la fuente. «zôt» y «râspî» marcan los oficiantes.', 'Numbers are Geldner’s stanzas. “…”, parentheses and repeat marks “(2)” are the source’s. “zôt” and “râspî” mark the officiants.'),
 secs=secs)
