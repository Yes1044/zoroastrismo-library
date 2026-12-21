# -*- coding: utf-8 -*-
"""Yasna 19–21: los tres comentarios (Zand) a las fórmulas sagradas (31 unidades con texto).
Inglés: L. H. Mills, SBE 31 (1887), OCR cotejado y corregido (comentarios_en.py).
Español: traducción de trabajo desde Mills. Las cuatro voces se mantienen separadas en cada capítulo."""
import html
from yasna_apertura import nota, TEXT as _A
import comentarios_en as C

ES_HEAD = {
'19': "(Así como el Ahû es excelente, así (es) el Ratu (el que rige) desde el Orden justo, creador de bondad mental y de las acciones de la vida hechas para Mazda; y el Reino (es) para Ahura, el cual ofrecerá un sustentador a los pobres)",
'21': "(El Yénhé. (A aquel) de los seres a quien ofrecemos, cuya superior (fidelidad) en el sacrificio reconoce Ahura Mazda en razón de la santidad (que hay en él; sí, también a aquellas santas ofrecemos sacrificio) cuya (superior fidelidad es así igualmente conocida; así) sacrificamos a (todos, a ambos) los varones y las mujeres (de los santos)!)",
}
ES_ST = {
'19': [
"Zaratustra preguntó a Ahura Mazda: ¡Oh Ahura Mazda, Tú, Espíritu generosísimo, hacedor de los mundos corpóreos, el santo! ¿Cuál fue aquella palabra que Tú me declaraste,",
"la cual fue antes del cielo, y antes del agua, antes de la tierra y antes del ganado, antes de las plantas y antes del fuego, y antes del hombre santo, y de los dioses-demonios (los Daévas), antes de los Khrafstra-men, y antes de todo el mundo encarnado; aun antes de todas las buenas criaturas hechas por Mazda, y que contienen (y son) la semilla de la rectitud?",
"Entonces dijo Ahura Mazda: Fue esta pieza, el Ahuna-vairya, ¡oh Spitama Zaratustra!, la que pronuncié como tuya",
"antes del cielo, y antes de las aguas, antes de la tierra y antes del ganado y de las plantas, y antes del fuego, hijo de Ahura Mazda, antes del hombre santo, y antes de los Daévas y los Khrafstra-men, y antes de todo el mundo corpóreo, aun antes de las buenas criaturas hechas por Mazda, que contienen (y son) la semilla de la rectitud.",
"Fueron estas parte(s) del Ahuna-vairya, ¡oh Spitama Zaratustra!, las que me pertenecen en especial, y cuando cada una se entona en voz alta sin la (innecesaria) repetición de versos y de palabras, y sin su omisión, vale cien de sus otras estrofas, aunque estas sean prominentes en el ritual, y asimismo igual de bien recitadas sin adiciones ni omisiones; y aún más, cuando se entona imperfectamente, pero con añadidos y con omisiones, equivale incluso entonces en efecto (no a cien, ciertamente, sino) a diez otras (estrofas) que son prominentes.",
"Y quienquiera en este mi mundo, que es corpóreo, recuerde mentalmente, ¡oh Spitama Zaratustra!, una porción del Ahuna-vairya, y habiéndola así recordado, la murmure, o comenzando a recitarla en voz baja, la pronuncie luego en voz alta, o cantándola con voz entonada, así adore, entonces con triple (seguridad y con presteza) haré pasar su alma por el Puente de Kinvat, yo que soy Ahura Mazda (la ayudaré a pasarlo) al Cielo (la mejor vida), y a la Rectitud la Mejor, y a las luces del cielo.",
"Y quienquiera, ¡oh Spitama Zaratustra!, al murmurar las parte(s) del Ahuna-vairya (o esta pieza, el Ahuna-vairya), quite algo de ella, sea la mitad, o la tercera parte, o la cuarta, o la quinta, yo, que soy Ahura Mazda, apartaré su alma del mundo mejor; sí, tan lejos la apartaré cuanto la tierra es grande y ancha; [y esta tierra es tan larga como ancha].",
"Y pronuncié este dicho, que contiene su Ahû y su Ratu, antes de la creación de este cielo, antes de la hechura de las aguas, y de las plantas, y del ganado cuadrúpedo, antes del nacimiento del hombre santo, bípedo, antes de este sol con su cuerpo hecho para la adquisición de la creación de los Inmortales Generosos.",
"Y el más generoso de los dos Espíritus (Ahura) me declaró (a mí, Zaratustra) toda la creación de lo puro, lo que existe al presente, lo que está en curso de llegar a la existencia, y lo que será, con referencia a la ejecución y realización de las acciones de una vida consagrada a Mazda.",
"Y esta palabra es la más enfática de las palabras que jamás se han pronunciado, o que se pronuncian ahora, o que se pronunciarán en el futuro; pues (la eminencia de) esta enunciación es de tal naturaleza, que si todo el mundo corpóreo y viviente la aprendiera, y aprendiéndola se aferrara a ella, serían redimidos de su mortalidad.",
"Y esta nuestra palabra la he proclamado como un símbolo que ha de aprenderse, y que ha de recitarse, por así decir, a cada uno de los seres bajo la influencia de la Rectitud la Mejor y por causa de ella.",
"Y «como» (el adorador) la ha pronunciado aquí, cuando así ha «designado» al «Señor y regulador», así (al recitar estas palabras autorizadas) reconoce a Ahura Mazda (como anterior y supremo) sobre aquellas criaturas que tienen «la mente»; como su primero. «Como» lo reconoce como el mayor de todos ellos, «así» le asigna las criaturas (como a su originador).",
"Al murmurar la tercera sentencia, anuncia con ello que «todas las comodidades de la vida pertenecen al «bueno» Mazda, (y vienen) de Él. Al recitar «dazda mananghé», «el creador de la mente», lo reconoce como superior y anterior a la mente; y al hacerlo Aquel que indica (la verdad) a la mente, (diciendo) «manangho de la mente», lo cual significa que con esto lo hace (su director), y luego lo hace «el señor de las acciones».",
"Y cuando lo reconoce así para las criaturas, «¡Oh Mazda!», lo reconoce (como su gobernante) cuando le asigna así las criaturas. Luego asigna el Reino a Ahura, diciendo: «Tuyo, ¡oh Mazda!, es el Reino». Y asigna un sustentador y protector a los pobres, diciendo: Yim driguby6 dadat vastarem; es decir, como amigo de Spitama. Esta es la quinta sentencia, (y concluye) toda la recitación y palabra, (aun) toda esta palabra de Ahura Mazda.",
"Aquel que es el mejor (de todos), Ahura Mazda, pronunció el Ahuna-vairya, y así como lo pronunció como el mejor, así hizo que tuviera su efecto, (Él, siempre) el mismo, (como es).\n\nEl maligno se levantó al instante (para oponérsele), pero Él (Ahura) repelió a aquel malvado con su interdicto, y con esta renuncia repelente: Ni nuestras mentes están en armonía, ni nuestros preceptos, ni nuestras comprensiones, ni nuestras creencias, ni nuestras palabras, ni nuestras acciones, ni nuestras conciencias, ni nuestras almas.",
"Y este dicho, pronunciado por Mazda, tiene tres etapas, o medidas, y pertenece a cuatro clases (de hombres como sus sostenedores), y a cinco jefes (en el mundo político, sin los cuales su eficacia queda menoscabada), y tiene una conclusión que termina en un don. (Pregunta.) ¿Cómo (se constituyen) sus medidas? (Respuesta.) El buen pensamiento, la buena palabra y la buena obra.",
"(Pregunta.) ¿Con qué clases de hombres? (Respuesta.) El sacerdote, el auriga (como jefe de los guerreros), el labrador sistemático de la tierra y el artesano. Estas clases acompañan, pues, al hombre religioso a lo largo de todo su deber, con el pensamiento correcto, la palabra veraz y la acción justa. Estas son las clases y estados de la vida que prestan atención a los gobernantes, y cumplen las (leyes) de la religión; (sí, son los guías y compañeros de ese hombre religioso) por cuyas acciones se promueven los asentamientos en la rectitud.",
"(Pregunta.) ¿Cómo (se constituyen) los jefes? (Respuesta.) Son el jefe de la casa, el jefe de la aldea y el jefe de la tribu, el jefe de la provincia y el Zaratustra como quinto. Es decir, en cuanto a aquellas provincias que son distintas de la regencia o dominio zaratustriano y están fuera de él. [Ragha, que tiene cuatro jefes (solamente), es el (distrito) zaratustriano]. (Pregunta.) ¿Cómo se constituyen los jefes de este? (Respuesta.) (Son) el jefe de la casa, el jefe de la aldea, el jefe de la tribu y el Zaratustra como cuarto.",
"(Pregunta.) ¿Cuál es el pensamiento bien pensado? (Respuesta.) (Es el que piensa el hombre santo), el que sostiene que el pensamiento santo está antes que todas las demás cosas. (Pregunta.) ¿Cuál es la palabra bien dicha? (Respuesta.) Es el Mathra Spenta, la palabra generosa de razón. (Pregunta.) ¿Cuál es la obra bien hecha? (Respuesta.) Es la hecha con alabanzas, y por las criaturas que consideran la Rectitud como anterior a todas las demás cosas.",
"(Pregunta.) Mazda hizo una proclamación; ¿a quién anunció? (Respuesta.) A alguien que era santo, y a la vez celestial y mundano. (Pregunta.) ¿Cuál era el carácter de Aquel que hizo esta enunciación sagrada? (Respuesta.) El que es el mejor (de todos), el que rige. (Pregunta.) ¿De qué carácter (lo proclamó como el que ha de venir)? (Respuesta.) Como santo y el mejor, un gobernante que no ejerce poder arbitrario ni despótico.",
"Sacrificamos a la(s) parte(s) del Ahuna-vairya. Sacrificamos a la recitación memorizada del Ahuna-vairya, y a su canto regular y a su uso en el Yasna completo.",
],
'20': [
"Una bendición es la Rectitud (llamada) la mejor; hay bienestar, hay bienestar para este hombre cuando lo Recto (ayuda) a la Rectitud la mejor, (cuando el hombre piadoso la sirve con verdad). Ahura Mazda habló: Ashem vohû vahistem asti. A esta Asha, la santidad ritual, se le atribuyen las cualidades de «buena» y «mejor», como se atribuye una propiedad a un dueño; así queda fundamentada (de inmediato) esta sentencia vohû vahistem asti.",
"Usta asti usta ahmai; con esta atribución de bienaventuranza (el alabador) asigna toda persona (o cosa) de naturaleza sagrada a toda persona santa, y como uno suele (?) y regularmente (?) asigna toda persona o cosa (?) que es santa a todo hombre santo.",
"Yat ashâi vahistâi; con estas palabras el adorador atribuye todo el Mathra (a Asha Vahista), y atribuye todo al Mathra, como se atribuye el reino a la Rectitud, y como se atribuye la rectitud al santo que invoca; sí, como se atribuye la rectitud a nosotros, que somos los profetas (que ayudaremos y bendeciremos al pueblo). Las tres máximas de las sentencias (se cumplen así). Y cada palabra (en su detalle), y toda la enunciación en su proclamación, es la palabra de Ahura Mazda.",
"Mazda ha hecho una proclamación. (Pregunta.) ¿A quién anunció? (Respuesta.) A aquel santo que es a la vez celestial y terrenal. (Pregunta.) ¿De qué carácter es Aquel que así lo ha anunciado? (Respuesta.) Es el mejor, y el que ejerce el poder soberano. (Pregunta.) ¿De qué carácter es el hombre a quien anunció? (Respuesta.) El santo y el mejor, el que rige sin tiranía caprichosa.",
"Sacrificamos a la(s) parte(s) del Asha Vahista (la oración). Sacrificamos a la recitación escuchada del Asha Vahista, a su memorización, a su canto y a su uso sacrificial.",
],
'21': [
"Una palabra para el Yasna, de Zaratustra, el santo. Yénhé, &c. Aquí el adorador indica y ofrece el Yasna (que es el culto sacrificial) de Mazda como por mandato (o como institución) de Ahura. Hatam. Aquí el adorador ofrece el culto sacrificial como si junto con los seres que están entre los destinados a vivir.",
"Yaungham. Aquí indica y ofrece el culto sacrificial de aquellas santas que tienen a Aramaiti a su cabeza, como homenaje a los Inmortales. Estas son las tres sentencias que comprenden todo el discurso yásnico. (Pregunta.) ¿A quién se dirige este Yasna? (Respuesta.) A los Inmortales Generosos (en el curso del Yasna).",
"Entonces habló Mazda: ¡Salvación a este, quienquiera que sea! Que el gobernante absoluto, Ahura, la conceda. (Pregunta.)",
"¿A quién respondió con esta respuesta? (Respuesta.) Respondió: El estado de salvación; y con esta respuesta, «el estado de salvación», respondió a todo santo que existe, a todo el que está llegando a la existencia y a todo el que existirá en el futuro. (Pregunta. ¿Quién respondió así? Respuesta.) El Mejor. (Pregunta. ¿Qué respondió?) (Respuesta.) Lo mejor. (Es decir,) el Mejor, Mazda, respondió lo mejor y lo santo (como respuesta) para el hombre mejor y santo.",
"Sacrificamos a esta pieza, el Yénhé hatam, el Yast prominente y santo.",
],
}

# ---------------- Notas a pie de Mills (voz 3): (código, inglés, español)
OM = "[…]"
NF = {
'19': [
('259:5', "The obvious errors contained in this ancient comment cannot destroy its great interest as a specimen of early exegesis. Where I hold it to be erroneous may be seen from my rendering of the Ahuna without further observations. The Ahuna-vairya is in the Gathic dialect, and the Ahunavaiti metre. This Zand is in the Zend (sic).",
 "Los errores evidentes de este antiguo comentario no pueden destruir su gran interés como muestra de exégesis temprana. Dónde lo tengo por erróneo puede verse en mi traducción del Ahuna, sin más observaciones. El Ahuna-vairya está en dialecto gáthico y en métrica ahunavaiti. Este Zand está en el Zend (sic)."),
('260:1', "See daunghdit para below.", "Véase más abajo el párrafo daunghdit."),
('260:2', "May not khrafstra be a degeneration from kehrp-astar? While the term may be applied to wild beasts, one is strongly inclined to hold that foul insects are chiefly referred to.", "¿No podría khrafstra ser una degeneración de kehrp-astar? Aunque el término puede aplicarse a las fieras, uno se inclina fuertemente a pensar que se refiere sobre todo a los insectos inmundos."),
('260:3', "This part of the Ahuna (?), meaning its several parts.", "Esta parte del Ahuna (?), es decir, sus varias partes."),
('260:4', "Tradition naturally specifies Gaya Maretan.", "La tradición especifica naturalmente a Gaya Maretan."),
('261:1', "I do not think that mispronunciation is here intended; the Pahlavi has " + OM + ". I am strongly inclined to read anapashtta for anapishdta.", "No creo que aquí se entienda una mala pronunciación; el pahlavi tiene " + OM + ". Me inclino fuertemente a leer anapashtta por anapishdta."),
('261:2', "Three times seems to me to lack meaning, but it may have given rise to a foolish belief that the soul went three times before death to heaven.", "Tres veces me parece carecer de sentido, pero puede haber dado origen a la necia creencia de que el alma iba tres veces al cielo antes de la muerte."),
('261:3', "Vahistaéibyô retaining this sense here.", "Vahistaéibyô conservando aquí este sentido."),
('262:1', "Im here equals iyam.", "Im aquí equivale a iyam."),
('262:2', "Pazand.", "Pazand."),
('262:3', "So, referring to the wording of the Ahuna.", "Así, refiriéndose a la redacción del Ahuna."),
('262:4', "Enabling us to receive the blessings which they bestow through the influence of the sun. 'The sun-shaped matter' would give us a materialism. The Pahlavi has " + OM + ".", "Que nos permite recibir las bendiciones que ellos otorgan por influencia del sol. «La materia con forma de sol» nos daría un materialismo. El pahlavi tiene " + OM + "."),
('262:5', "I hold that Ahura speaks no further here.", "Considero que Ahura no habla más aquí."),
('262:6', "See Y. XLV, 1.", "Véase Y. XLV, 1."),
('262:7', "Of course fictitious, as Z. had long been among the dead.", "Naturalmente ficticio, pues Z. llevaba ya mucho tiempo entre los muertos."),
('262:8', "Does bavaintika mean 'past?'", "¿Significa bavaintika «pasado»?"),
('262:9', "Through the state of action; skyaothananam angheus Mazdadi.", "Por el estado de acción; skyaothananam angheus Mazdadi."),
('262:10', "[Garbled in the OCR copies: Mills asks whether a form of mruyé can be a third singular like ghné, isé.]", "[Dañada en las copias del OCR: Mills pregunta si una forma de mruyé puede ser una tercera persona del singular como ghné, isé.]"),
('263:1', "Or, 'it has been declared to us, the learner, and the one in charge of the ritual.'", "O: «se nos ha declarado, a nosotros el que aprende y el encargado del ritual»."),
('263:2', "In the words yatha ahû vairyô, atha ratus.", "En las palabras yatha ahû vairyô, atha ratus."),
('263:3', "See dazda mananghé, coming 'before' skyaothananam angheus, khshathrem, and vastarem.", "Véase dazda mananghé, que viene «antes de» skyaothananam angheus, khshathrem y vastarem."),
('263:4', "Can the Ahuna have lost words, and is Mazdau hugitis vangheus a citation? At all events, the Zandist errs in separating vangheus from mananghé. He attributes mystical meaning to every word.", "¿Puede el Ahuna haber perdido palabras, y es Mazdau hugitis vangheus una cita? En todo caso, el Zandista yerra al separar vangheus de mananghé. Atribuye un sentido místico a cada palabra."),
('263:5', "Comp. aha-skyaothananam.", "Compárese aha-skyaothananam."),
('263:6', "Reading Mazda (?).", "Leyendo Mazda (?)."),
('264:1', "Khshathremka Ahurâi â.", "Khshathremka Ahurâi â."),
('264:2', "As having the interest of the poor at heart.", "Por tener a su cargo el interés de los pobres."),
('264:3', "Supposing Ahura (?) to be meant by Ahû and Ratu; see Mazdâi Ahurâi. The Zandist may have rendered: As Ahura is the (first) to be chosen, so He is our Ratu from His righteousness, the creator of Vohûman (including all good creatures), &c.", "Suponiendo que con Ahû y Ratu se quiere decir Ahura (?); véase Mazdâi Ahurâi. El Zandista pudo haber entendido: Así como Ahura es el (primero) que ha de ser elegido, así Él es nuestro Ratu por su rectitud, el creador de Vohûman (incluidas todas las criaturas buenas), &c."),
('264:4', "'Praised' (?).", "«Alabado» (?)."),
('264:5', "Reading haithwat; Pahlavi tiz; possibly 'being present.'", "Leyendo haithwat; pahlavi tiz; posiblemente «estando presente»."),
('264:6', "See Y. XLV, 2.", "Véase Y. XLV, 2."),
('264:7', "This Zand differs, as to the application of Ahû and Ratu, from the former.", "Este Zand difiere, en cuanto a la aplicación de Ahû y Ratu, del anterior."),
('264:8', "Afsman elsewhere applies to metre.", "Afsman se aplica en otros lugares a la métrica."),
('265:1', "These are 'the poor,' but not mendicants.", "Estos son «los pobres», pero no mendigos."),
('265:2', "A class not in the Gathas; observe the rise of a caste system.", "Una clase que no está en las Gathas; obsérvese el surgimiento de un sistema de castas."),
('265:3', "Or, 'experience.'", "O «experiencia»."),
('265:4', "Or, 'the ritual.'", "O «el ritual»."),
('265:5', "The title of a governor.", "El título de un gobernador."),
('265:6', "It did not need the fifth. It was a centre of rule.", "No necesitaba el quinto. Era un centro de gobierno."),
('265:7', "Ashavan manas paoiryô.", "Ashavan manas paoiryô."),
('266:1', "Probably the Gathas with their lost portions, also the Vendidad.", "Probablemente las Gathas con sus porciones perdidas, y también el Vendidad."),
('266:2', "Ritual strictness based upon practical piety.", "Rigor ritual basado en la piedad práctica."),
('266:3', "The Saoshyant.", "El Saoshyant."),
('266:4', "The latter part of this Zand shows that the Ratu was recognised as a human ruler in it.", "La última parte de este Zand muestra que en él se reconocía al Ratu como un gobernante humano."),
],
'20': [
('266:5', "Elsewhere verbally different; 'when Asha is for A.V.'", "En otro lugar con palabras distintas: «cuando Asha es para A.V.»"),
('267:1', "It is carried into effect; possibly 'rendered fit for praising' (?).", "Se lleva a efecto; posiblemente «hecho apto para la alabanza» (?)."),
('267:2', "The Pahlavi indicates na stâitya (?).", "El pahlavi indica na stâitya (?)."),
('267:3', "Ashavanem here and in Y. XIX, 19 might be a neuter from a transition, or addition.", "Ashavanem aquí y en Y. XIX, 19 podría ser un neutro por una transición, o una adición."),
('267:4', "'Ashem.'", "«Ashem.»"),
('267:5', "This Catechetical addition is identical with that in Y. XIX. The wording alone is slightly altered in the translation to relieve the sameness.", "Esta adición catequética es idéntica a la de Y. XIX. Solo se ha alterado un poco la redacción en la traducción, para aliviar la uniformidad."),
('268:1', "The Yénhé hatam follows.", "Sigue el Yénhé hatam."),
],
'21': [
('268:2', "The expressions in this prayer were suggested by Y. LI, 22; but the Zand does not consistently follow the thoughts in the Gatha. Tem understood should be supplied as an object for yazamaidé in connection with yénhé, as well as tauska for yaungham. In Y. LI, 22, it is, however, by no means certain that yazai applies to a tem yéhya. Holding the twenty-first verse in mind, I am obliged to refer yéhyâ to nâ spentô. Here, however, men and women are worshipped, as it is improbable that the 'Immortals' whose names are in the feminine are meant. The prayer is in the Gathic dialect, and ancient metre would hardly contain so artificial a formation. It can only be defended from the teng yazai hvdais namenis of Y. LI, 22.\n\nOr did the composer of the prayer correctly render Y. LI, 22, and boldly write his succinct words as being clear to his hearers from explanations which are now lost? Such explanations (oral or written) as a matter of course existed from the first. No composer fails to discuss his productions.",
 "Las expresiones de esta oración fueron sugeridas por Y. LI, 22; pero el Zand no sigue de manera consistente los pensamientos de la Gatha. Debe suplirse tem, sobreentendido, como objeto de yazamaidé en conexión con yénhé, así como tauska para yaungham. En Y. LI, 22, sin embargo, no es en modo alguno seguro que yazai se aplique a un tem yéhya. Teniendo presente el versículo veintiuno, me veo obligado a referir yéhyâ a nâ spentô. Aquí, sin embargo, se adora a hombres y mujeres, pues es improbable que se refiera a los «Inmortales» cuyos nombres están en femenino. La oración está en dialecto gáthico, y la métrica antigua difícilmente contendría una formación tan artificial. Solo puede defenderse a partir del teng yazai hvdais namenis de Y. LI, 22.\n\n¿O acaso el compositor de la oración vertió correctamente Y. LI, 22, y escribió audazmente sus concisas palabras por ser claras para sus oyentes gracias a explicaciones que ahora se han perdido? Tales explicaciones (orales o escritas) existieron, como es natural, desde el principio. Ningún compositor deja de comentar sus producciones."),
('269:1', "Referring yénhé to Ahura (?).", "Refiriendo yénhé a Ahura (?)."),
('269:2', "Fit to live, clean.", "Apto para vivir, limpio."),
('269:3', "The Ameshaspends whose names are in the feminine; so the Zandist erroneously.", "Los Ameshaspends cuyos nombres están en femenino; así el Zandista, erróneamente."),
],
}

# ---------------- Notas del proyecto (voz 4): (español, inglés)
ORAC = "Los textos de las propias oraciones están en el libro «Oraciones fundamentales» (Yasna 27.13–15), con su transliteración y traducción propias; aquí no se repiten."
ORAC_E = "The texts of the prayers themselves are in the book “Fundamental prayers” (Yasna 27.13–15), with their own transliteration and translation; they are not repeated here."
PN = {
'19': [
("<b>Nota · lugar en el Yasna y en el Bag Nask.</b> Según Skjærvø (<i>Encyclopaedia Iranica</i>, «Bag Nask»), el Bag Nask es uno de los nasks avésticos del grupo <i>gāhānīg</i> (textos ligados a las Gāthās), hoy perdido casi por completo. Constaba de veintidós fragards (veintiuno según las Rivayats persas) y su contenido se resume en el Dēnkard 9.47–68. Los tres primeros fragards se conservan como Y. 19–21: son esos fragards mismos, transmitidos dentro del Yasna, y no una reconstrucción de una obra desaparecida. La parte perdida contenía un comentario a las Gāthās y a la oración <i>Airyēma Išyō</i>. Skjærvø añade que los manuscritos llaman a Y. 19–21 «Bagān yašt». Malandra (<i>Encyclopaedia Iranica</i>, «Yasna») sitúa Y. 19–21 dentro del tramo 19–27, que enmarca las Gāthās por el principio; observa que el capítulo 19 abre con la fórmula didáctica «Zaratustra preguntó a Ahura Mazda…» y que la exégesis cita una frase y la explica con un término técnico («significa»), atendiendo al sentido más que a la gramática. Nada de esto es de Mills ni del texto del Yasna.",
 "<b>Note · place in the Yasna and in the Bag Nask.</b> According to Skjærvø (<i>Encyclopaedia Iranica</i>, “Bag Nask”), the Bag Nask is one of the Avestan nasks of the <i>gāhānīg</i> group (texts connected with the Gāthās), now lost almost in its entirety. It consisted of twenty-two fragards (twenty-one according to the Persian Rivayats) and its contents are summarised in Dēnkard 9.47–68. The first three fragards are extant as Y. 19–21: they are those fragards themselves, transmitted within the Yasna, and not a reconstruction of a lost work. The lost part contained a commentary on the Gāthās and on the prayer <i>Airyēma Išyō</i>. Skjærvø adds that the manuscripts call Y. 19–21 “Bagān yašt”. Malandra (<i>Encyclopaedia Iranica</i>, “Yasna”) places Y. 19–21 within the stretch 19–27 that frames the Gāthās at their beginning; he observes that chapter 19 opens with the didactic formula “Zarathustra asked Ahura Mazda…” and that the exegesis quotes a phrase and explains it with a technical term (“it signifies”), attending to meaning rather than grammar. None of this is Mills’s nor the Yasna text’s."),
       ("<b>Nota · las cuatro voces.</b> En cada capítulo de este libro se separan: (1) la versión inglesa de la fórmula según Mills, cuyo texto avéstico no se reproduce; (2) la explicación del propio Yasna (el «Zand», en la terminología de Mills), que es lo que se traduce en las estrofas numeradas; (3) las notas a pie de Mills (1887), con fondo dorado, que son sus interpretaciones; y (4) estas notas del proyecto. Los paréntesis dentro de las estrofas son, como siempre, interpolaciones de Mills. " + ORAC,
 "<b>Note · the four voices.</b> In each chapter of this book are kept apart: (1) Mills’s English version of the formula, whose Avestan text is not reproduced; (2) the explanation by the Yasna itself (the “Zand”, in Mills’s terminology), which is what the numbered stanzas translate; (3) Mills’s footnotes (1887), with a gold rule, which are his interpretations; and (4) these project notes. Parentheses inside the stanzas are, as always, Mills’s interpolations. " + ORAC_E),
("<b>Nota · fórmula.</b> La frase entre paréntesis al comienzo es la versión de Mills de la fórmula (Ahuna Vairya), con sus propias interpolaciones; no es el texto avéstico, que no está en el OCR y no se reconstruye de memoria. Las palabras avésticas que cita el propio comentario (<i>dazda mananghé</i>, <i>yim driguby6 dadat vastarem</i>…) van en la grafía de Mills tal como la dan las copias del OCR, con diacríticos sin verificar (la de 19.14 está dañada).",
 "<b>Note · formula.</b> The parenthesised sentence at the beginning is Mills’s rendering of the formula (Ahuna Vairya), with his own interpolations; it is not the Avestan text, which is not in the OCR and is not reconstructed from memory. The Avestan words quoted by the commentary itself (<i>dazda mananghé</i>, <i>yim driguby6 dadat vastarem</i>…) appear in Mills’s spelling as the OCR copies give it, with diacritics unverified (the one in 19.14 is damaged)."),
("<b>Nota · presentación de Mills.</b> Mills numera «1.», «3.», «5.»… y marca «(2)» y «(4)» dentro de los párrafos; aquí 1–2 y 3–4 se separan. Las estrofas 16–20 llevan en Mills el rótulo «Catechetical Zand» (preguntas y respuestas), y 15 contiene dos párrafos, el segundo sin número propio. En 19.7 se conserva «ought», la lectura de ambas copias del OCR. La nota 259:5 de Mills termina en las copias con una frase ilegible, que no se reproduce.",
 "<b>Note · Mills’s presentation.</b> Mills numbers “1.”, “3.”, “5.”… and marks “(2)” and “(4)” inside paragraphs; here 1–2 and 3–4 are split. Stanzas 16–20 carry in Mills the label “Catechetical Zand” (questions and answers), and 15 contains two paragraphs, the second without a number of its own. In 19.7 “ought” is kept, the reading of both OCR copies. Mills’s note 259:5 ends in the copies with an illegible sentence, which is not reproduced."),
("<b>Nota abierta · juicio sobre el Zand.</b> Mills tiene por erróneas partes de este comentario y lo valora como muestra de exégesis temprana (259:5); son juicios suyos, de 1887, y no se evalúan aquí. Las notas 261:1 y 262:4 citan formas pahlavi y sánscritas que el OCR no permite reproducir; se marcan con «[…]».",
 "<b>Open note · judgment on the Zand.</b> Mills holds parts of this commentary to be erroneous and values it as a specimen of early exegesis (259:5); these are his judgments, of 1887, and are not evaluated here. Notes 261:1 and 262:4 cite Pahlavi and Sanskrit forms that the OCR does not allow to reproduce; they are marked “[…]”."),
],
'20': [
("<b>Nota · fórmula.</b> En las dos copias del OCR este capítulo no lleva, a diferencia de los capítulos 19 y 21, una versión entre paréntesis de la fórmula al comienzo; empieza directamente en 1. Las palabras avésticas citadas (<i>ashem vohû vahistem asti</i>, <i>usta asti usta ahmai</i>, <i>yat ashâi vahistâi</i>) siguen la grafía de Mills según el OCR, con diacríticos sin verificar (en 20.3 las copias difieren: «Yyat ashdi» / «Yyaé¢ ashai»). " + ORAC,
 "<b>Note · formula.</b> In both OCR copies this chapter, unlike chapters 19 and 21, has no parenthesised rendering of the formula at the beginning; it starts directly at 1. The Avestan words quoted (<i>ashem vohû vahistem asti</i>, <i>usta asti usta ahmai</i>, <i>yat ashâi vahistâi</i>) follow Mills’s spelling as given by the OCR, with diacritics unverified (in 20.3 the copies differ: “Yyat ashdi” / “Yyaé¢ ashai”). " + ORAC_E),
("<b>Nota · presentación de Mills.</b> Rótulo «Catechetical Addition» antes de 4. El último párrafo («Sacrificamos a la(s) parte(s) del Asha Vahista») no lleva número en Mills y así se reproduce, sin numerar. Según la nota 267:5 de Mills, esta adición es idéntica a la de Y. XIX; el inglés de 20.4 y el de 19.20 difieren levemente en la redacción, como el propio Mills avisa, y las dos traducciones españolas reflejan esa diferencia.",
 "<b>Note · Mills’s presentation.</b> Label “Catechetical Addition” before 4. The last paragraph (“We sacrifice to the (several) part(s) of the Asha Vahista”) bears no number in Mills and is reproduced unnumbered. According to Mills’s note 267:5, this addition is identical with that in Y. XIX; the English of 20.4 and of 19.20 differ slightly in wording, as Mills himself warns, and the two Spanish versions reflect that difference."),
],
'21': [
("<b>Nota · fórmula.</b> La frase entre paréntesis al comienzo es la versión de Mills del Yénhé hátam, con sus interpolaciones; no es el texto avéstico, que no se reconstruye de memoria. Las palabras citadas (<i>yénhé</i>, <i>hátam</i>, <i>yaungham</i>) siguen la grafía del OCR. " + ORAC,
 "<b>Note · formula.</b> The parenthesised sentence at the beginning is Mills’s rendering of the Yénhé hátam, with his interpolations; it is not the Avestan text, which is not reconstructed from memory. The words quoted (<i>yénhé</i>, <i>hátam</i>, <i>yaungham</i>) follow the OCR spelling. " + ORAC_E),
("<b>Nota · presentación de Mills.</b> Mills numera «1.»–«5.» dentro de un solo bloque de texto; aquí se separan. El «(Question.)» que precede a «4.» queda al final de 3, tal como está impreso. «Yast» (21.5) es la grafía de Mills.",
 "<b>Note · Mills’s presentation.</b> Mills numbers “1.”–“5.” within a single block of text; here they are split. The “(Question.)” preceding “4.” stays at the end of 3, as printed. “Yast” (21.5) is Mills’s spelling."),
("<b>Nota abierta · Yasna 51.22.</b> La nota 268:2 de Mills relaciona la oración con Y. LI, 22 y discute si el Zand la entendió bien y qué «Inmortales» (femeninos) se mencionan; es su interpretación y no se ha cotejado con otra edición. Las dos frases avésticas de esa nota están dañadas en el OCR y se dan en su grafía, sin garantía.",
 "<b>Open note · Yasna 51.22.</b> Mills’s note 268:2 relates the prayer to Y. LI, 22 and discusses whether the Zand understood it correctly and which (feminine) “Immortals” are mentioned; this is his interpretation and has not been collated with another edition. The two Avestan phrases in that note are damaged in the OCR and are given in their spelling, without guarantee."),
],
}
TIT = {'19': ('Comentario a las fórmulas del Ahuna Vairya', 'Commentary on the Ahuna Vairya formulas'),
       '20': ('Comentario al Ashem Vohu', 'Commentary on the Ashem Vohu'),
       '21': ('Comentario catequético al Yénhé hátam', 'Catechetical commentary on the Yénhé hátam')}
LBL = {'form': ('Versión inglesa de la fórmula según Mills (entre paréntesis; aquí traducida)', 'English version of the formula according to Mills (in parentheses)'),
       'zand': ('Explicación del propio Yasna (Zand)', 'Explanation by the Yasna itself (Zand)'),
       'mills': ('Notas a pie de Mills (1887)', 'Mills’s footnotes (1887)'),
       'proj': ('Notas del proyecto', 'Project notes')}

def voz(k, i): return '<p class="voz">%s</p>' % LBL[k][i]
def stz(lbl, t):
    parts = [html.escape(x, quote=False) for x in t.split('\n\n')]
    first = ('<sup class="pg">%s</sup> ' % lbl) if lbl else ''
    return ''.join('<p>%s%s</p>' % (first if j == 0 else '', x) for j, x in enumerate(parts))
def nm(code, t, i):
    paras = [html.escape(x, quote=False) for x in t.split('\n\n')]
    return ''.join('<p class="nota-mills">%s%s</p>' % (('<b>Mills %s.</b> ' % code) if j == 0 else '', x) for j, x in enumerate(paras))

secs = []
for n in ['19', '20', '21']:
    st = C.ST[n]
    nums = [l for l, _ in st if l != '#']
    assert len([l for l in nums]) == len(ES_ST[n]), (n, len(nums), len(ES_ST[n]))
    out = []
    for i in (0, 1):
        L = []
        if n in C.HEAD:
            L.append(voz('form', i)); L.append('<p class="formula">%s</p>' % html.escape((ES_HEAD if i == 0 else C.HEAD)[n], quote=False))
        L.append(voz('zand', i))
        k = 0
        for lbl, t in st:
            if lbl == '#':
                L.append('<p class="voz sub">%s</p>' % ({'CATECHETICAL ZAND': ('Zand catequético', 'Catechetical Zand'), 'CATECHETICAL ADDITION': ('Adición catequética', 'Catechetical addition')}[t][i]))
                continue
            L.append(stz(lbl, (ES_ST[n][k] if i == 0 else t))); k += 1
        L.append(voz('mills', i))
        L.append('<p class="nota-fil">%s</p>' % ('Se reproducen todas las notas del capítulo, salvo lo ilegible en el OCR: «[…]», la 262:10 resumida y una frase final de la 259:5 omitida.', 'All the chapter’s notes are reproduced, except what is illegible in the OCR: “[…]”, note 262:10 summarised and a final sentence of 259:5 omitted.')[i])
        for code, en, es in NF[n]:
            L.append(nm(code, es if i == 0 else en, i))
        L.append(voz('proj', i))
        for a, b in PN[n]:
            L.append(nota(a if i == 0 else b))
        out.append(L)
    secs.append(dict(title=('Yasna %s · %s' % (n, TIT[n][0]), 'Yasna %s · %s' % (n, TIT[n][1])),
                     pages=('Yasna ' + n, 'Yasna ' + n), es=out[0], en=out[1]))

LEG = ('Cada capítulo separa cuatro voces: la versión inglesa de la fórmula según Mills (entre paréntesis; el avéstico no se reproduce), la explicación del propio Yasna (estrofas numeradas), las notas a pie de Mills (raya dorada) y las notas del proyecto. Los números dorados son las estrofas según Mills (donde marca «(2)» o «(4)» dentro de un párrafo, aquí se separa); lo que va entre paréntesis son interpolaciones de Mills y «(?)» sus dudas. «[…]» marca texto de nota ilegible en el OCR.',
       'Each chapter keeps four voices apart: Mills’s English version of the formula (in parentheses; the Avestan is not reproduced), the explanation by the Yasna itself (numbered stanzas), Mills’s footnotes (gold rule) and the project notes. The gold numbers are the stanzas as in Mills (where he marks “(2)” or “(4)” inside a paragraph, it is split here); what is in parentheses is Mills’s interpolation and “(?)” his doubts. “[…]” marks footnote text illegible in the OCR.')

TEXT = dict(
 id='comentarios', group=('Avesta · Yasna', 'Avesta · Yasna'),
 title=('Yasna 19–21 · comentarios a las tres oraciones', 'Yasna 19–21 · commentaries on the three prayers'),
 kicker=('Yasna 19–21 · versión de L. H. Mills (1887)', 'Yasna 19–21 · version by L. H. Mills (1887)'),
 meta=('Yasna 19–21 · 31 estrofas · unos 20 min', 'Yasna 19–21 · 31 stanzas · about 20 min'),
 blurb=('El Zand, o comentario, a las tres oraciones sagradas: Ahuna Vairya, Ashem Vohu y Yénhé hátam.', 'The Zand, or commentary, on the three sacred prayers: Ahuna Vairya, Ashem Vohu and Yénhé hátam.'),
 sub=('Los Yasnas 19 a 21 en la versión inglesa de L. H. Mills (1887, dominio público), con sus notas a pie, y en una traducción española de trabajo hecha a partir de ella.', 'Yasnas 19 to 21 in the English version by L. H. Mills (1887, public domain), with his footnotes, and in a working Spanish translation made from it.'),
 src=_A['credit'],
 credit=_A['credit'], legend=LEG, secs=secs)
