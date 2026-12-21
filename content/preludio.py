# -*- coding: utf-8 -*-
"""Yasna 25–27 (26 estrofas impresas por Mills). Inglés: Mills, SBE 31 (1887), preludio_en.json. Español: traducción de trabajo.
Mills no imprime 27.3–5 ni 27.8–12; tampoco el Ashem Vohu ni el Yénhé hatam. No se rellenan."""
import json, os, html
from yasna_apertura import nota, TEXT as _A
from notas_mills_22_27 import bloque

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preludio_en.json'), encoding='utf-8') as f:
    EN = json.load(f)

ES = {
'25': [
"Y adoramos con nuestro sacrificio a los Inmortales Generosos, que gobiernan rectamente y que disponen rectamente de todo; y adoramos este Haoma, esta carne y rama,",
"y estos Zaothras para las buenas aguas, que tienen consigo el Haoma, y la carne consigo, y el Hadhánaépata, y elevados con santidad, y adoramos el agua del Haoma por las aguas benéficas; y adoramos los dos, el mortero de piedra y el mortero de hierro;",
"y adoramos esta planta para el Baresman y la oportuna oración de bendiciones que se ha acercado (en su lugar propio dentro del curso ritual), y asimismo el recuerdo y la práctica de la buena Religión mazdeísta, y la recitación oída de las Gathas, y la oportuna oración de bendiciones del santo señor del orden ritual que se ha acercado, y estos leños con el perfume, (el) tuyo, el del Fuego, ¡oh hijo de Ahura Mazda!, y adoramos todos los objetos buenos que son hechos por Mazda, y que contienen (y son) la semilla de la Rectitud.",
"Y adoramos con nuestro sacrificio a Ahura Mazda, el resplandeciente, el glorioso, y a los Inmortales Generosos que gobiernan rectamente, y que disponen (de todo) rectamente, y a Mithra de los anchos pastos y a Raman Hvastra; y adoramos al sol brillante, el resplandeciente, el inmortal, de veloces caballos.",
"Y adoramos al santo viento que obra en lo alto, puesto más alto que las demás criaturas de la creación; y adoramos esto que es tuyo, ¡oh Vayu!, y que pertenece al Spenta Mainyu dentro de ti; y adoramos el Conocimiento religioso más verdadero, hecho por Mazda y santo, y la buena ley mazdeísta.",
"Y adoramos al Mathra Spenta, verdaderamente glorioso (como es), la ley pronunciada contra los Daévas, la ley zaratustriana, y su larga tradición; sí, adoramos a la buena Religión mazdeísta, y al Mathra, que es devoto de corazón y generoso (que imparte al santo la devoción del corazón); sí, adoramos a la Religión mazdeísta mantenida en el entendimiento del santo; y honramos aquella ciencia que es el Mathra Spenta, y el entendimiento innato hecho por Mazda, y el entendimiento adquirido, oído con el oído, y hecho por Mazda.",
"Sí, te adoramos a ti, el Fuego, ¡hijo de Ahura Mazda!, el santo señor del orden ritual; y adoramos a todos los Fuegos, y al Monte Ushi-darena (que retiene la luz), hecho por Mazda y santo, el monte Yazad, brillante de santidad.",
"Y adoramos a todo santo Yazad espiritual; ¡y a todo santo Yazad terrenal (que existe)!",
],
'26': [
"Alabo, invoco y tejo mi himno a los buenos, heroicos y generosos Fravashis de los santos; (y habiéndolos invocado, entonces) adoramos a los Nmanyas, y a los Visyas, y a los Zantumas, y a los Dahvyumas, y a los Zarathustrótemas.",
"Y de todos estos Fravashis anteriores, adoramos aquí el Fravashi de Ahura Mazda, que es el más grande y el mejor, el más hermoso y el más firme, el más sabio y el mejor en forma, y el que más alcanza sus fines a causa de la Rectitud.",
"Y (habiéndolos invocado) aquí, adoramos a los buenos, heroicos, generosos Fravashis de los santos, los de los Inmortales Generosos, los brillantes, de mirada eficaz, los excelsos, los devotos, los veloces de entre las criaturas de Ahura, que son imperecederos y santos.",
"Y (habiéndolos invocado) aquí, adoramos el espíritu y la conciencia, la inteligencia y el alma y el Fravashi de aquellos santos hombres y mujeres que temprano oyeron la doctrina y los mandatos (de Dios), y amaron y se esforzaron por la Rectitud, la verdad ritual; y adoramos el alma de la Vaca de benditos dones.",
"Y (habiéndolo invocado) aquí, adoramos el Fravashi de Gaya Maretan el santo, y la santidad y el Fravashi de Zaratustra Spitama el santo; y adoramos el Fravashi de Kavi Vistaspa el santo, y el de Isat-vastra el zaratustriano, el santo.",
"Y (habiéndolos invocado) aquí; adoramos la vida, la conciencia, la inteligencia, el alma y el Fravashi de los parientes más próximos, de los santos varones y mujeres que se han esforzado por la verdad ritual, que son los de los santos muertos y vivos, y que son también los de los hombres aún no nacidos, de los futuros profetas que ayudarán a la renovación y completarán el progreso humano, con todos ellos.",
"Y (habiéndolos invocado) aquí, adoramos las almas de los muertos [(Pazand) que son los Fravashis de los santos]; y de todos los parientes próximos que han fallecido en esta casa, de los Aéthrapaitis (los maestros) y de los discípulos; sí, de todos los santos hombres y mujeres;",
"y adoramos los Fravashis de todos los santos maestros y discípulos; y de todos los santos, así varones como mujeres.",
"(Y habiéndolos invocado) aquí adoramos los Fravashis de todos los santos niños que cumplen las obras de piedad; y adoramos los Fravashis de los santos de dentro de la provincia; y los de los santos de fuera de la provincia.",
"Adoramos los Fravashis de (aquellos) santos hombres y santas mujeres; adoramos a todos los buenos, heroicos, generosos Fravashis de los santos desde Gaya Maretan (el primer creado) hasta el Saoshyant, el victorioso.",
"Sí, adoramos a todos los Fravashis de los santos, ¡y adoramos las almas de los muertos [(Pazand) que son los Fravashis de los santos]!",
],
'27': [
"Esto es para rendir: Aquel que es el más grande de todos, nuestro señor y maestro (es decir) Ahura Mazda. Y esto para golpear al malvado Angra Mainyu, y para golpear a Aéshma de la lanza sangrienta, y a los Daévas Mazainya, y para golpear a todos los malvados Daévas Varenya.",
"Y esto es para favorecer a Ahura Mazda, el resplandeciente, el glorioso, para favorecer a los Inmortales Generosos, y las influencias de la estrella Tistrya, la resplandeciente, la gloriosa, (y) para el progreso del hombre santo, y de todas las (generosas y) santas criaturas del Espíritu Generoso.",
"Los Haomas son prensados, ¡oh Mazda, Khshathra y Asha, oh Señores! Bueno es Sraosha, que acompaña al sacrificio con la gran gloria, y que esté presente prestando ayuda vigorosa.",
"Ofrecemos actos salvadores de sabiduría y de culto con el don sagrado del Ahuna-vairya entonado con santidad, y de los dos morteros aquí traídos con acto santo, y con el de las palabras correctamente pronunciadas asimismo; y por tanto sean para nosotros tanto más salvadores en su sabio significado.",
"Así como el Ahû es excelente, así es el Ratu (el que rige) desde (su) santidad, creador de bondad mental y de las acciones de la vida hechas para Mazda; y el Reino (es) para Ahura, el cual pueda ofrecer a los pobres un sustentador.",
"(¿Cuál es vuestro Reino, vuestras riquezas; cómo puedo ser vuestro en mis acciones, para sustentar a vuestros pobres, oh Mazda? Más allá; sí, más allá de todo os declaramos, lejos de los Daévas y de los mortales malditos por Khrafstra!)",
"Adoramos al Ahuna-vairya. Adoramos a Asha Vahista, la más hermosa, la Inmortal Generosa.",
],
}

COTEJO = [
('<b>Cotejo · Ahuna Vairya (27.13).</b> Misma ubicación que en «Oraciones fundamentales». Mills da solo una versión inglesa, sin avéstico: no hay grafía ni transliteración del original que comparar. <i>Interpretación (cada edición):</i> Mills conserva «Ahû» y «Ratu»; las Oraciones traducen «Señor» y «Maestro» y hablan de «pastor de los pobres» donde Mills dice «nurturer» (sustentador). <i>Puntuación:</i> en Mills es una oración encadenada con comas y punto y coma; en las Oraciones, dos frases. <i>OCR:</i> una copia lee «Ahd» y otra «Ah?» por «Ahû»; es daño de escaneo, no variante.',
 '<b>Collation · Ahuna Vairya (27.13).</b> Same location as in “Fundamental Prayers”. Mills gives only an English version, no Avestan: there is no original spelling or transliteration to compare. <i>Interpretation (each edition):</i> Mills keeps “Ahû” and “Ratu”; the Prayers book translates “Lord” and “Master” and has “shepherd of the poor” where Mills has “nurturer”. <i>Punctuation:</i> one chained sentence with commas and semicolon in Mills; two sentences in the Prayers. <i>OCR:</i> one copy reads “Ahd” and another “Ah?” for “Ahû”; scan damage, not a variant.'),
('<b>Cotejo · Ashem Vohu. Discrepancia de segmentación documentada.</b> «Oraciones fundamentales» lo sitúa en 27.14. En Mills, 27.14 es otro texto (entre paréntesis, muy próximo a su Yasna 34.5), y el Ashem solo se anuncia en la nota 281:3 («The Ashem follows»), sin imprimirse. La diferencia está en las ediciones, no en el OCR. <i>Observación editorial:</i> la referencia de Mills en la nota 281:3 (XXXIV, 15) se conserva tal como aparece; el pasaje de 27.14 parece guardar mayor semejanza con su Yasna 34.5. Ninguna de las dos versiones se ha modificado.',
 '<b>Collation · Ashem Vohu. Documented segmentation discrepancy.</b> “Fundamental Prayers” places it at 27.14. In Mills, 27.14 is a different text (in parentheses, very close to his Yasna 34.5), and the Ashem is only announced in note 281:3 (“The Ashem follows”), not printed. The difference lies in the editions, not the OCR. <i>Editorial observation:</i> Mills’s reference in note 281:3 (XXXIV, 15) is kept as it appears; the passage at 27.14 seems to resemble his Yasna 34.5 more closely. Neither version has been changed.'),
('<b>Cotejo · Yénhé hatam.</b> «Oraciones fundamentales» lo sitúa en 27.15 (grafía «Yenghe Hatam»). En Mills, 27.15 es la adoración del Ahuna-vairya y de Asha Vahista, y el Yénhé hatam solo se anuncia en la nota 281:5. La diferencia de grafía (Yénhé / Yenghe) y de ubicación procede de las ediciones. No se traslada aquí la versión de Yasna 21, que es otro pasaje.',
 '<b>Collation · Yénhé hatam.</b> “Fundamental Prayers” places it at 27.15 (spelled “Yenghe Hatam”). In Mills, 27.15 is the worship of the Ahuna-vairya and Asha Vahista, and the Yénhé hatam is only announced in note 281:5. The difference in spelling (Yénhé / Yenghe) and location comes from the editions. The Yasna 21 version is not carried over, being a different passage.'),
('<b>Cotejo · Fravarane.</b> No figura en los Yasnas 25–27 de Mills. «Oraciones fundamentales» lo toma de Yasna 12 (abreviado: 1, 2, 8 y 9), que está completo en el libro «Yasna 12–18» con la numeración de Mills. Allí los números no delimitan siempre igual: lo que las Oraciones ponen en su 2–3 (robo, saqueo, libre paso) corresponde en Mills sobre todo a 12.2–3, con otra interpretación. Se mantiene aparte de las tres oraciones.',
 '<b>Collation · Fravarane.</b> It does not appear in Mills’s Yasnas 25–27. “Fundamental Prayers” takes it from Yasna 12 (abridged: 1, 2, 8 and 9), given in full in the book “Yasna 12–18” with Mills’s numbering. The numbers do not always delimit alike: what the Prayers put in their 2–3 (theft, raiding, free passage) corresponds in Mills mainly to 12.2–3, with a different interpretation. It is kept apart from the three prayers.'),
]
TIT = {'25': ('El sacrificio a los Inmortales y a las ofrendas', 'Sacrifice to the Immortals and the offerings'),
       '26': ('A los Fravashis: sacrificio y alabanza', 'The Fravashis: sacrifice and praise'),
       '27': ('Preludio a la recitación principal del Ahuna-vairya', 'Prelude to the chief recital of the Ahuna-vairya')}
secs = []
for n in ['25', '26', '27']:
    assert len(ES[n]) == len(EN[n])
    out = []
    for i in (0, 1):
        L = []
        for k, (lbl, e) in enumerate(EN[n]):
            if n == '27' and lbl in ('6', '13'):
                L.append('<p class="rotulo">%s</p>' % (('3-5 (Mills imprime solo la numeración)', '8-12 (Mills imprime solo la numeración)'), ('3-5 (Mills prints the numbering only)', '8-12 (Mills prints the numbering only)'))[i][lbl == '13'])
            L.append('<p><sup class="pg">%s</sup> %s</p>' % (lbl, html.escape(e if i else ES[n][k], quote=False)))
        L += bloque(n, i)
        if n == '27':
            L += [nota(c[i]) for c in COTEJO]
        out.append(L)
    secs.append(dict(title=('Yasna %s · %s' % (n, TIT[n][0]), 'Yasna %s · %s' % (n, TIT[n][1])), pages=('Yasna ' + n, 'Yasna ' + n), es=out[0], en=out[1]))

TEXT = dict(
 id='preludio', group=('Avesta · Yasna', 'Avesta · Yasna'),
 title=('Yasna 25–27 · Fravashis y preludio al Ahuna-vairya', 'Yasna 25–27 · Fravashis and prelude to the Ahuna-vairya'),
 kicker=('Yasna 25–27 · versión de L. H. Mills (1887)', 'Yasna 25–27 · version by L. H. Mills (1887)'),
 meta=('Yasna 25–27 · 26 estrofas · unos 10 min', 'Yasna 25–27 · 26 stanzas · about 10 min'),
 blurb=('El sacrificio a los Inmortales, la alabanza a los Fravashis y el preludio al Ahuna-vairya.', 'Sacrifice to the Immortals, praise of the Fravashis and the prelude to the Ahuna-vairya.'),
 sub=('Los Yasnas 25 a 27 tal como los imprime L. H. Mills (1887, dominio público), con todas sus notas a pie, y en una traducción española de trabajo hecha a partir de su inglés.', 'Yasnas 25 to 27 as printed by L. H. Mills (1887, public domain), with all his footnotes, and in a working Spanish translation made from his English.'),
 credit=_A['credit'], src=_A['src'],
 legend=('Los números dorados son las estrofas según Mills. Paréntesis y corchetes son suyos. Con raya dorada, sus notas a pie; después, las notas del proyecto.', 'The gold numbers are the stanzas as in Mills. Parentheses and brackets are his. His footnotes carry a gold rule; the project notes follow.'),
 secs=secs)
