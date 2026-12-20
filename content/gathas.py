# -*- coding: utf-8 -*-
"""Las Gathas completas (Yasna 28–34, 43–51, 53): 17 himnos, 239 estrofas.
Inglés: L. H. Mills, SBE 31 (1887), dominio público, con corrección de OCR (gathas_en.json).
Español: traducción de trabajo propia a partir del inglés de Mills (gathas_es/*.py)."""
import json, os, re, html, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'gathas_es'))
from ahunavaiti import ES as ES1
from ushtavaiti_a import ES as ES2
from ushtavaiti_b import ES as ES3
from spentamainyu_vohu_vahishtoishti import ES as ES4
ES = {}; [ES.update(d) for d in (ES1, ES2, ES3, ES4)]
EN = json.load(open(os.path.join(HERE, 'gathas_en.json'), encoding='utf-8'))

def para(n, t):
    t = html.escape(t, quote=False)
    t = re.sub(r'^(\[[^\]]{2,60}\])', r'<span class="rotulo">\1</span>', t)
    return '<p><sup class="pg">%d</sup> %s</p>' % (n, t)
def paras(lst): return [para(i + 1, t) for i, t in enumerate(lst)]

G = {'A': ('Gatha Ahunavaiti', 'Ahunavaiti Gatha'), 'U': ('Gatha Ushtavaiti', 'Ushtavaiti Gatha'),
     'S': ('Gatha Spentamainyu', 'Spentamainyu Gatha'), 'V': ('Gatha Vohu Khshathra', 'Vohu Khshathra Gatha'),
     'H': ('Gatha Vahishtoishti', 'Vahishtoishti Gatha')}
# (nº de Yasna, Gatha, subtítulo es, subtítulo en)
HIMNOS = [
 ('28','A','Oraciones sobre todo por la gracia y por las palabras de la revelación','Prayers chiefly for grace and for the words of revelation'),
 ('29','A','El lamento de la Vaca. La llamada de Zaratustra. Su oración de auxilio','The wail of the Kine. The call of Zarathustra. His prayer for aid'),
 ('30','A','La doctrina del dualismo','The doctrine of dualism'),
 ('31','A','El progreso y las luchas de la causa','The progress and struggles of the cause'),
 ('32','A','La lucha continúa en medio de reveses','The struggle continues in the midst of reverses'),
 ('33','A','Oraciones, esperanzas y autoconsagración','Prayers, hopes and self-consecration'),
 ('34','A','','' ),
 ('43','U','La salvación se anuncia como universal para los creyentes','Salvation is announced as universal for believers'),
 ('44','U','Preguntas hechas a Ahura con gratitud y devoción','Questions asked of Ahura with thankfulness and devotion'),
 ('45','U','La doctrina del dualismo. Homenaje a Ahura','The doctrine of dualism. Homage to Ahura'),
 ('46','U','Sufrimientos personales, esperanzas y súplicas','Personal sufferings, hopes and appeals'),
 ('47','S','La generosidad de Ahura','The bountifulness of Ahura'),
 ('48','S','Luchas anticipadas y oraciones por campeones y defensores','Anticipated struggles and prayers for champions and defenders'),
 ('49','S','Reveses y esperanzas. Honra a Frashaostra y a otros jefes','Reverses and hopes. Honour to Frashaostra and other chiefs'),
 ('50','S','',''),
 ('51','V','Instrucciones y súplicas a una asamblea de los fieles','Instructions and appeals to an assembly of the faithful'),
 ('53','H','',''),
]
INTRO = {
 '28': ('<p class="nota-fil">Las Gathas son diecisiete himnos en avéstico antiguo, atribuidos a Zaratustra, y forman el núcleo más antiguo del Avesta. Se agrupan en cinco: Ahunavaiti (Yasna 28–34), Ushtavaiti (43–46), Spentamainyu (47–50), Vohu Khshathra (51) y Vahishtoishti (53). Mills ordena el Yasna 29 antes del 28 y numera 12 estrofas en el Yasna 28 (las ediciones modernas, 11); aquí se sigue el orden numérico y su numeración.</p>',
        '<p class="nota-fil">The Gathas are seventeen hymns in Old Avestan, attributed to Zarathustra, and form the oldest core of the Avesta. They fall into five groups: Ahunavaiti (Yasna 28–34), Ushtavaiti (43–46), Spentamainyu (47–50), Vohu Khshathra (51) and Vahishtoishti (53). Mills puts Yasna 29 before 28 and numbers 12 stanzas in Yasna 28 (modern editions, 11); here the numerical order and his numbering are followed.</p>'),
}
secs = []
for n, g, sub_es, sub_en in HIMNOS:
    t_es = 'Yasna %s' % n + (' · ' + sub_es if sub_es else '')
    t_en = 'Yasna %s' % n + (' · ' + sub_en if sub_en else '')
    es = paras(ES[n]); en = paras(EN[n])
    if n in INTRO: es = [INTRO[n][0]] + es; en = [INTRO[n][1]] + en
    assert len(ES[n]) == len(EN[n]), n
    secs.append(dict(title=(t_es, t_en), pages=('Yasna %s · %s' % (n, G[g][0]), 'Yasna %s · %s' % (n, G[g][1])), es=es, en=en))

TEXT = dict(
 id='gathas', group=('Avesta · Gathas', 'Avesta · Gathas'),
 title=('Las Gathas de Zaratustra', 'The Gathas of Zarathustra'),
 kicker=('Yasna 28–34, 43–51, 53 · avéstico antiguo · versión de L. H. Mills (1887)', 'Yasna 28–34, 43–51, 53 · Old Avestan · version by L. H. Mills (1887)'),
 meta=('Yasna 28–53 · 17 himnos · 239 estrofas · unos 90 min', 'Yasna 28–53 · 17 hymns · 239 stanzas · about 90 min'),
 blurb=('Los diecisiete himnos atribuidos al propio Zaratustra, el núcleo más antiguo del Avesta, completos: los dos espíritus, el lamento de la Vaca, las preguntas a Ahura, la profecía de la renovación y el himno nupcial.',
        'The seventeen hymns attributed to Zarathustra himself, the oldest core of the Avesta, complete: the two spirits, the wail of the Kine, the questions to Ahura, the prophecy of renovation and the wedding hymn.'),
 sub=('Los diecisiete himnos de las Gathas, completos (239 estrofas), en la versión inglesa de L. H. Mills (1887, dominio público) y en una traducción española de trabajo hecha a partir de ella. La versión de Mills sigue la tradición pahlavi y añade entre paréntesis muchas explicaciones; es una versión comentada, no literal. Estudios posteriores difieren a menudo de ella.',
      'The seventeen hymns of the Gathas, complete (239 stanzas), in the English version by L. H. Mills (1887, public domain) and in a working Spanish translation made from it. Mills follows the Pahlavi tradition and adds many explanations in brackets; it is an annotated version, not a literal one. Later scholarship often differs from it.'),
 credit=('Fuente: L. H. Mills, <i>The Zend-Avesta, Part III</i> (Sacred Books of the East, vol. 31, 1887; dominio público). El inglés es su texto con las erratas de OCR corregidas. El español es traducción de trabajo propia a partir del inglés de Mills, pendiente de revisión por un especialista.',
         'Source: L. H. Mills, <i>The Zend-Avesta, Part III</i> (Sacred Books of the East, vol. 31, 1887; public domain). The English is his text with OCR errors corrected. The Spanish is a working translation of my own from Mills\'s English, pending review by a specialist.'),
 legend=('Los números dorados son las estrofas, con la numeración de Mills. Lo que va entre paréntesis son interpolaciones explicativas de Mills, parte de su versión. Lo que va entre corchetes, al comienzo, indica quién habla.',
         'The gold numbers are the stanzas, numbered as in Mills. What is in parentheses are Mills\'s explanatory interpolations, part of his version. What is in square brackets at the start shows who speaks.'),
 src=('<b>Inglés:</b> L. H. Mills, SBE 31 (1887), dominio público, texto limpiado de OCR. <b>Español:</b> traducción de trabajo propia a partir de Mills. Las 17 Gathas completas.',
      '<b>English:</b> L. H. Mills, SBE 31 (1887), public domain, OCR-cleaned text. <b>Spanish:</b> own working translation from Mills. All 17 Gathas.'),
 secs=secs)
