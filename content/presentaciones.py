# -*- coding: utf-8 -*-
"""Yasna 22–24: el sacrificio continúa, los Fravashis y las presentaciones (25 estrofas impresas por Mills).
Inglés: L. H. Mills, SBE 31 (1887), extraído del OCR (presentaciones_en.json). Español: traducción de trabajo desde Mills.
Mills no imprime 22.5–19 ni la repetición de Y. 4.4–25 al final del 24: no se rellenan."""
import json, os, html
from yasna_apertura import nota, TEXT as _A
from notas_mills_22_27 import bloque

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'presentaciones_en.json'), encoding='utf-8') as f:
    EN = json.load(f)

ES = {
'22': [
"Con el Baresman traído aquí junto con el Zaothra, para el culto del Creador Ahura Mazda, el resplandeciente, el glorioso, y para el de los Inmortales Generosos, deseo acercarme a este Haoma con mi alabanza, ofrecido (como está) con escrupulosa santidad (o, para una bendición), y a esta leche fresca, y a esta planta Hadhánaépata.",
"Y, como acto de culto a las aguas benéficas, deseo acercarme a estos Zaothras con (mi) alabanza, ofrecidos (como están) con escrupulosa santidad, que tienen consigo el Haoma, y la carne, con el Hadhánaépata. Y deseo acercarme al agua del Haoma con mi alabanza por las aguas benéficas; y deseo acercarme al mortero de piedra y al mortero de hierro con mi alabanza.",
"Y deseo acercarme a esta planta para el Baresman con mi alabanza, y a la oportuna oración de bendiciones, la que se ha acercado (para aceptar nuestro homenaje), y a la recitación memorizada y al cumplimiento de la buena Fe mazdeísta, y a la recitación oída de las Gathas, y a la oportuna y eficaz oración de bendiciones, la del santo señor del orden ritual. Y deseo acercarme a estos leños y a su perfume con mi alabanza, el tuyo, el del Fuego, ¡oh hijo de Ahura Mazda! Sí, deseo acercarme a todas las cosas buenas con mi alabanza, las que Mazda hizo, y que tienen (en sí) la semilla de la santidad,",
"para la propiciación de Ahura Mazda y de los Inmortales Generosos, y de Sraosha el bendito, y del Fuego de Ahura Mazda, ¡el excelso señor ritual!",
"Y deseo acercarme a este Haoma con (mi) alabanza, el que así es elevado con santidad, y a esta leche (fresca como está, y como si) viva y elevada con santidad, y a esta planta, el Hadhánaépata, elevada con santidad.",
"Y deseo acercarme a estos Zaothras con (mi) alabanza por las aguas benéficas, estos Zaothras que tienen consigo el Haoma y la leche, y el Hadhánaépata, y que son elevados con santidad. Y deseo acercarme al agua del Haoma con (mi) alabanza por las aguas benéficas, y a los dos morteros, el de piedra y el de hierro,",
"y deseo acercarme a esta rama para el Baresman con mi alabanza, y a la recitación memorizada y al cumplimiento de la ley mazdeísta, y a la recitación oída de las Gathas, y a la oportuna y persistente oración de bendiciones (pronunciada) por el santo señor del orden ritual, y a esta leña y perfume, el tuyo, ¡oh Fuego, hijo de Ahura Mazda!, y a todos los objetos buenos hechos por Mazda,",
"para la propiciación de Ahura Mazda, el resplandeciente, el glorioso, y de los Inmortales Generosos, y de Mithra de los anchos pastos, y de Raman Hvastra;",
"y del sol resplandeciente, inmortal, radiante, de veloces caballos, y de Vayu, (de influencia predominante y) que obra en lo alto, puesto sobre los demás seres de la creación [(Pazand); esto es para ti así (¡oh Vayu!) cuando tu influencia es la que pertenece a Spenta Mainyu;], y para la propiciación del más justo conocimiento dado por Mazda, y de la santa y buena Religión, la Fe mazdeísta;",
"para la propiciación del Mathra Spenta, (el generoso) y santo, y el eficaz, instituido contra los Daévas, la ley zaratustriana, y de la larga tradición de la buena Fe mazdeísta [el retener en la mente y la devoción al Mathra Spenta, y el conocimiento de la Religión mazdeísta] para la propiciación del entendimiento que es innato y hecho por Mazda, y del que se oye por el oído;",
"y para tu propiciación, la del Fuego, ¡oh hijo de Ahura Mazda! [(Pazand); (sí) la tuya, la del Fuego, ¡oh hijo de Ahura Mazda!] con todos los fuegos, y para la propiciación del Monte Ushi-darena, el hecho por Mazda, radiante de santidad;",
"y de todos los santos Yazads, espirituales y terrenales, y de los santos Fravashis, los temibles y arrolladores, los de la antigua doctrina, y los de los parientes más próximos, ¡y del Yazad del nombre pronunciado!",
],
'23': [
"Deseo acercarme con mi alabanza a aquellos Fravashis que han existido desde antiguo, los Fravashis de las casas, y de las aldeas, de las comunidades y de las provincias, que mantienen el cielo en su lugar aparte, y el agua, la tierra y el ganado, que mantienen a los hijos en los vientres, encerrados a salvo y aparte, para que no aborten.",
"Y deseo acercarme al Fravashi de Ahura Mazda, y con mi alabanza, y a los de los Inmortales Generosos, con todos los santos Fravashis que son los de los Yazads celestiales. Y deseo acercarme al Fravashi de Gaya Maretan (el hombre-vida) en mi culto con mi alabanza, y al de Zaratustra Spitama, y a los de Kavi Vistaspa, y de Isat-vastra, el zaratustriano, con todos los santos Fravashis de los demás antiguos consejeros asimismo.",
"Y deseo en mi culto acercarme a todo santo Fravashi, sea de quien fuere, y dondequiera (que haya yacido su poseedor,) muerto sobre esta tierra, la mujer piadosa, o la muchacha de tierna edad, la doncella diligente (entre el ganado) en el campo (que) haya morado (aquí; sí, a todos) los que ahora son adorados desde esta casa, que atienden a (nuestros) buenos Yasnas y (nuestro) homenaje y llegan hasta ellos.",
"Sí, deseo acercarme con mi alabanza a los Fravashis de los santos, temibles (como son) y arrolladores, los Fravashis de los que se atuvieron a la antigua doctrina, y los Fravashis de los parientes más próximos; y deseo acercarme al Fravashi de mi propia alma en mi culto con mi alabanza; y deseo con ello acercarme a todos los señores del ritual, y con alabanza; y deseo acercarme a todos los buenos Yazads con mi alabanza, los celestiales y los terrenales, que son dignos de sacrificio y homenaje, ¡a causa de la Rectitud la Mejor!",
],
'24': [
"(Y habiéndonos acercado a estos Haomas con nuestro culto), los presentamos a Ahura Mazda; (sí, presentamos) estos Haomas, Myazdas, Zaothras, y el Baresman extendido con escrupulosa santidad, y la carne, y la leche, fresca como si viviera, y elevada con escrupulosa santidad, y esta rama, el Hadhánaépata, igualmente elevada con santidad.",
"(Y habiéndonos acercado a estos Zaothras en nuestro culto), los presentamos a las buenas aguas, que tienen consigo el Haoma, y la leche, y el Hadhánaépata, y elevados con escrupulosa santidad; y (con ellos) presentamos el agua del Haoma a las buenas aguas, y ambos, el mortero de piedra y el de hierro.",
"Y presentamos esta planta del Baresman, y la oportuna oración de bendiciones, que se ha acercado en el debido curso del ritual, y el recuerdo y la práctica de la buena Religión mazdeísta, y la recitación oída de las Gathas, y la oportuna oración de bendiciones que se ha acercado como la oración del santo señor del orden ritual; y estos leños, y el perfume, (el) tuyo, el del Fuego, ¡oh hijo de Ahura Mazda!, y todos los objetos buenos hechos por Mazda, que tienen la semilla de la rectitud, los ofrecemos y presentamos.",
"Y estos presentamos por la presente a Ahura Mazda, y a Sraosha (la Obediencia) el bendito (y Justo), y a los Inmortales Generosos; y a los Fravashis de los santos, a las almas de los santos, y al Fuego de Ahura Mazda, el excelso señor de toda la santa creación, para sacrificio, homenaje, propiciación y alabanza.",
"Y estos presentamos por la presente al Fravashi de Zaratustra Spitama, el santo, para sacrificio, propiciación y alabanza, y al de las gentes que aman la Rectitud, con todos los santos Fravashis de los santos que han muerto y que viven, y a los de los hombres aún no nacidos, y a los de los profetas que nos servirán, y trabajarán para completar el progreso y la renovación del mundo.",
"Y presentamos estos Haomas, Myazdas, Zaothras, y el Baresman extendido con santidad, y la carne, y la leche (fresca como si) viviera, y elevada con santidad, y la rama Hadhánaépata.",
"Y presentamos estos Zaothras a las aguas benéficas, que tienen consigo el Haoma, y la carne, y el Hadhánaépata elevado con santidad, y el agua del Haoma, a las buenas aguas, con los morteros de piedra y de hierro,",
"y esta planta del Baresman, (y) la oportuna Oración y el recuerdo y la práctica de la buena Fe mazdeísta, y estos leños, y el perfume, el tuyo, el del Fuego, ¡oh hijo de Ahura Mazda!, y todos los objetos hechos por Mazda, y que tienen, y son, la semilla de la Rectitud, estos ofrecemos y presentamos.",
"(Sí,) ¡presentamos estos por la presente a los Inmortales Generosos que gobiernan rectamente, y que disponen rectamente de todo, los siempre vivos, siempre auxiliadores, que moran con la Buena Mente (del Señor y de Su pueblo)!",
],
}
NOTAS = {
'22': [
 ('<b>Nota · lo que Mills no imprime (22.5–19).</b> Del 4 se pasa al 20. La nota de Mills dice «5-19 = Y. III, 5-19; 20-23 = 1-4 from imem». Una copia del OCR lee «IT»; otras tres transcripciones leen «III». El tramo no se rellena aquí: es una abreviación de la edición base, no una omisión de este proyecto. Puede leerse en Yasna 3.5–19 (libro «Yasna 1–8»), sin darlo por idéntico palabra por palabra: Mills advierte que las repeticiones se acortan y varían.', '<b>Note · what Mills does not print (22.5–19).</b> The text passes from 4 to 20. Mills’s footnote reads “5-19 = Y. III, 5-19; 20-23 = 1-4 from imem”. One OCR copy reads “IT”; three other transcriptions read “III”. The stretch is not filled in here: it is an abbreviation in the base edition, not an omission by this project. It can be read at Yasna 3.5–19 (book “Yasna 1–8”), without assuming word-for-word identity: Mills warns that repetitions are curtailed and varied.'),
 ('<b>Nota.</b> Los «(4)» y «(22)» a «(27)» que Mills marca dentro de párrafos se separan como estrofas.', '<b>Note.</b> The “(4)” and “(22)” to “(27)” that Mills marks inside paragraphs are split off as stanzas.')],
'23': [
 ('<b>Nota · uso funerario.</b> La afirmación de que este capítulo se reserva a funerales es de Mills (nota 272:3, con un «se dice»). No es una descripción general de la liturgia zoroástrica y esta edición no la ha cotejado.', '<b>Note · funeral use.</b> The statement that this chapter is reserved for funerals is Mills’s (note 272:3, worded as hearsay: “is said”). It is not a general description of Zoroastrian liturgy, and this edition has not collated it.'),
 ('<b>Nota.</b> Para «deseo acercarme con mi alabanza» Mills ofrece como alternativa «I pray for the approach». En 23.4 llama la atención sobre la aparente distinción entre Fravashi y alma.', '<b>Note.</b> For “I desire to approach with my praise” Mills offers the alternative “I pray for the approach”. At 23.4 he draws attention to the seeming distinction between Fravashi and soul.')],
'24': [
 ('<b>Nota · lo que Mills no imprime (tras 24.9).</b> Su nota al final del capítulo dice «See Y. IV, 4-25, which is repeated here. Expressions are curtailed». Esa repetición no está impresa y no se reconstruye aquí; Yasna 4.4–25 puede leerse en el libro «Yasna 1–8», con la salvedad de que las expresiones se abrevian.', '<b>Note · what Mills does not print (after 24.9).</b> His footnote at the end of the chapter reads “See Y. IV, 4-25, which is repeated here. Expressions are curtailed”. That repetition is not printed and is not reconstructed here; Yasna 4.4–25 can be read in the book “Yasna 1–8”, with the caveat that expressions are curtailed.'),
 ('<b>Nota.</b> El «(8)» que Mills marca dentro de un párrafo se separa como estrofa.', '<b>Note.</b> The “(8)” that Mills marks inside a paragraph is split off as a stanza.')],
}
TIT = {'22': ('El sacrificio continúa', 'The sacrifice continues'),
       '23': ('Los Fravashis de los santos', 'The Fravashis of the saints'),
       '24': ('Presentaciones', 'Presentations')}

secs = []
for n in ['22', '23', '24']:
    assert len(ES[n]) == len(EN[n])
    es = ['<p><sup class="pg">%s</sup> %s</p>' % (e, html.escape(t, quote=False)) for (e, _), t in zip(EN[n], ES[n])]
    en = ['<p><sup class="pg">%s</sup> %s</p>' % (e, html.escape(t, quote=False)) for e, t in EN[n]]
    es += bloque(n, 0); en += bloque(n, 1)
    for a, b in NOTAS[n]:
        es.append(nota(a)); en.append(nota(b))
    secs.append(dict(title=('Yasna %s · %s' % (n, TIT[n][0]), 'Yasna %s · %s' % (n, TIT[n][1])), pages=('Yasna ' + n, 'Yasna ' + n), es=es, en=en))

TEXT = dict(
 id='presentaciones', group=('Avesta · Yasna', 'Avesta · Yasna'),
 title=('Yasna 22–24 · ofrendas y presentaciones', 'Yasna 22–24 · offerings and presentations'),
 kicker=('Yasna 22–24 · versión de L. H. Mills (1887)', 'Yasna 22–24 · version by L. H. Mills (1887)'),
 meta=('Yasna 22–24 · 25 estrofas · unos 9 min', 'Yasna 22–24 · 25 stanzas · about 9 min'),
 blurb=('El sacrificio continúa: el Haoma y las ofrendas, los Fravashis de los santos y su presentación.', 'The sacrifice continues: the Haoma and the offerings, the Fravashis of the saints and their presentation.'),
 sub=('Los Yasnas 22 a 24 tal como los imprime L. H. Mills (1887, dominio público), y en una traducción española de trabajo hecha a partir de su inglés.', 'Yasnas 22 to 24 as printed by L. H. Mills (1887, public domain), and in a working Spanish translation made from his English.'),
 credit=_A['credit'], src=_A['src'],
 legend=('Los números dorados son las estrofas según Mills (por eso el 22 salta del 4 al 20). Lo que va entre paréntesis o corchetes son intervenciones de Mills.', 'The gold numbers are the stanzas as in Mills (hence 22 jumps from 4 to 20). What is in parentheses or brackets is Mills’s intervention.'),
 secs=secs)
