# -*- coding: utf-8 -*-
"""Yasna Haptanghaiti (Yasna 35–41) y su suplemento (Yasna 42): 8 capítulos, 46 estrofas (numeración de Mills).
Inglés: L. H. Mills, SBE 31 (1887), dominio público, OCR cotejado entre dos copias y corregido a mano.
Español: traducción de trabajo propia a partir del inglés de Mills."""
import html, re

def para(n, t):
    t = html.escape(t, quote=False)
    return '<p><sup class="pg">%d</sup> %s</p>' % (n, t)
def paras(lst): return [para(i + 1, t) for i, t in enumerate(lst)]
def nota(t): return '<p class="nota-fil">%s</p>' % t

# ---------------------------------------------------------------- INGLÉS (Mills 1887, limpio)
EN = {
'35': [
"We sacrifice to Ahura Mazda, the holy Lord of the ritual order, and to the Bountiful Immortals, who rule aright, who dispose of all aright; and we sacrifice to the entire creation of the clean, the spiritual and the mundane, with the longing blessing of the beneficent ritual, with the longing blessing of the benignant Religion, the Mazdayasnian Faith.",
"We are praisers of good thoughts, of good words, and of good actions, of those now and those hereafter [(Pazand) of those being done, and of those completed]. We implant (?) them (with our homage, and we do this) the more, and yet the more since we are (praisers) of the good (from whom they spring).",
"That, therefore, would we choose, O Ahura Mazda! and thou, O Righteousness the beauteous! that we should think, and speak, and do those thoughts, and words, and deeds, among actual good thoughts, and words, and actions, which are the best for both the worlds;",
"and together with these gifts (?) and actions which are thus the best, we would pray for the Kine (which represents the pure creation), that she may have comfort and have fodder from the famed, and from the humble, from the potent and the weak.",
"To the best of good rulers (is) verily the Kingdom, because we render and ascribe it to Him, and make it thoroughly His own (?), to Mazda Ahura do we ascribe it, and to Righteousness the Best.",
"As thus both man or woman knows (the duty), both thoroughly and truly, so let him, or her, declare it and fulfil it, and inculcate it upon those who may perform it as it is.",
"We would be deeply mindful of Your sacrifice and homage, Yours, O Ahura Mazda! and the best, (and we would be mindful) of the nurture of the Kine. And that let us inculcate and perform for You according as we may, and (for) such (praisers as we are).",
"Under the shelter of the ritual Order let us do so in the active fulfilment of its (precepts) toward every one of the (clean) and better creatures which are fit to live, with a gift for both the worlds.",
"Yea, those words and sayings, O Ahura Mazda! we would proclaim as Righteousness, and as of the better mind (?); and we would make Thee the one who both supports (us in our proclamation) of them, and who throws still further light upon them (as they are),",
"And by reason of Thy Righteous Order, Thy Good Mind, and Thy Sovereign Power, and through the instrumentality of our praises of Thee, O Ahura Mazda! and for the purpose of (still further) praises, by Thy spoken words, and for (still further) spoken words, through Thy Yasna, and for (still further) Yasnas (would we thus proclaim them, and make Thee the bestower of our light).",
],
'36': [
"We would approach You two, O (Ye) primeval ones, in the house of this Thy holy Fire, O Ahura Mazda, Thou most bounteous Spirit! Who brings pollutions to this (Thy flame) him wilt Thou cover with pollutions (in his turn).",
"But as the most friendly do Thou give us zeal, O Fire of the Lord! and approach us, and with the loving blessing of the most friendly, with the praise of the most adored. Yea, may'st thou approach to aid us in this our greatest (undertaking) among the efforts of our zeal.",
"The Fire of Ahura Mazda art thou verily; yea, the most bounteous one of His Spirit, wherefore Thine is the most potent of all names (for grace), O Fire of the Lord!",
"And therefore we would approach Thee, (O Ahura!) with the help of Thy Good Mind (which Thou dost implant within us), with Thy (good) Righteousness, and with the actions and the words inculcated by Thy good wisdom!",
"We therefore bow before Thee, and we direct our prayers to Thee with confessions of our guilt, O Ahura Mazda! with all the good thoughts (which Thou dost inspire), with all the words well said, and the deeds well done, with these would we approach Thee.",
"And to Thy most beauteous body do we make our deep acknowledgments, O Ahura Mazda! to those stars (which are Thy body); and to that one, the highest of the high, [such as the sun was called]!",
],
'37': [
"Thus therefore do we worship Ahura Mazda, who made the Kine (the living creation), and the (embodied) Righteousness (which is incarnate in the clean), and the waters, and the wholesome plants, the stars, and the earth, and all (existing) objects that are good.",
"Yea, we worship Him for His Sovereign Power and His greatness, beneficent (as they are), and with priority among the Yazads who abide beside the Kine (and care for her protection and support).",
"And we worship Him under His name as Lord, to Mazda dear, the most beneficent (of names). We worship Him with our bones, and with our flesh, (with our bodies and our life). And we worship the Fravashis of the saints, of holy men, and holy women;",
"and Righteousness the Best do we worship, the most beauteous, the Bountiful Immortal and that which is endowed with light in all things good.",
"And we worship the Good Mind (of the Lord), and His Sovereign Power, and the Good Faith, the good law of our thrift, and Piety the ready mind (within Thy folk)!",
],
'38': [
"And now we worship this earth which bears us, together with Thy wives, O Ahura Mazda! yea, those Thy wives do we worship which are so desired from their sanctity. We sacrifice to their zealous wishes, and their capabilities, their inquiries (as to duty), and their wise acts of pious reverence, and with these their blessedness, their full vigour and good portions, their good fame and ample wealth.",
"O ye waters! now we worship you, you that are showered down, and you that stand in pools and vats, and you that bear forth (our loaded vessels?) ye female Ahuras of Ahura, you that serve us (all) in helpful ways, well forded and full-flowing, and effective for the bathings, we will seek you and for both the worlds!",
"Therefore did Ahura Mazda give you names, O ye beneficent ones! when He who made the good bestowed you. And by these names we worship you, and by them we would ingratiate ourselves with you, and with them would we bow before you, and direct our prayers to you with free confessions of our debt.",
"O waters, ye who are productive, and ye maternal ones, ye with heat that suckles the (frail and) needy (before birth), ye waters (that have once been) rulers of (us) all, we will now address you as the best, and the most beautiful; those (are) yours, those good (objects) of our offerings, ye long of arm to reach our sickness, or misfortune, ye mothers of our life!",
],
'39': [
"And now we sacrifice to the Kine's soul, and to her created body, and we sacrifice to the souls of cattle who are fit to live (for us), and whose (we?) are, such as are the same to them.",
"And we worship the souls of those beasts which are tame and broken in, and of wild herds, and the souls of the saints wherever they were born, both of men and of women, whose good consciences are conquering in the strife against the Daevas, or will conquer, or have conquered.",
"And now we worship the Bountiful Immortals (all) the good, and both those male, and those female (by their names). The males among them do we worship, ever living, and ever helpful, who dwell beside the pious, and the females thus the same.",
"As Thou, O Ahura Mazda! hast thought and spoken, as thou hast determined, and hast done these things (effecting) what is good, therefore do we offer to Thee, therefore do we ascribe to Thee our praises, and worship Thee, and bow ourselves before Thee; and therefore would we direct our prayers to Thee, Ahura! with confessions of our sin.",
"And we thus draw near to Thee together with the good kinship of our kindred, with that of Righteousness the blessed, and the good law of thrift and energy and the good Piety, the ready mind (within Thy folk)!",
],
'40': [
"And now in these Thy dispensations, O Ahura Mazda! do Thou wisely act for us, and with abundance with Thy bounty and Thy tenderness as touching us; and grant that reward which Thou hast appointed to our souls, O Ahura Mazda!",
"Of this do Thou Thyself bestow upon us for this world and the spiritual; and now as part thereof (do Thou grant) that we may attain to fellowship with Thee, and Thy Righteousness for all duration.",
"And do Thou grant us, O Ahura! men who are righteous, and both lovers and producers of the Right as well. And give us trained beasts for the pastures, broken in for riding, and for bearing, (that they may be) in helpful companionship with us, and as a source of long enduring vigour, and a means of rejoicing grace to us for this (life).",
"So let there be a kinsman lord for us, with the labourers of the village, and so likewise let there be the clients (or the peers). And by the help of those may we arise. So may we be to You, O Mazda Ahura! holy and true, and with free giving of our gifts.",
],
'41': [
"Praises, and songs, and adorations do we offer to Ahura Mazda, and to Righteousness the Best; yea, we offer and we ascribe them, and proclaim them.",
"And to Thy good Kingdom, O Ahura Mazda! may we attain for ever, and a good King be Thou over us; and let each man of us, and so each woman, thus abide, O Thou most beneficent of beings, and for both the worlds!",
"Thus do we render Thee, the helpful Yazad, endowed with good devices, the friend of them (who worship Thee) with (well-adjusted) ritual; so may'st Thou be to us our life, and our body's vigour, O Thou most beneficent of beings, and that for both the worlds!",
"Aye, let us win and conquer (?) long life, O Ahura Mazda! in Thy grace, and through Thy will may we be powerful. May'st Thou lay hold on us to help, and long, and with salvation, O Thou most beneficent of beings!",
"Thy praisers and Mathra-speakers may we be called, O Ahura Mazda! so do we wish, and to this may we attain. What reward most meet for our deserving Thou hast appointed for the souls, O Ahura Mazda!",
"Of that do Thou bestow on us for this life, and for that of mind. Of that reward (do Thou Thyself grant this advantage), that we may come under Thy protecting guardianship, and that of Righteousness for ever. We sacrifice to that brave Yasna, the Yasna Haptanghaiti, the holy, the ritual chief!",
],
'42': [
"We worship You, O Ye Bountiful Immortals! with the entire collection of this Yasna Haptanghaiti (as we sum up all). And we sacrifice to the fountains of the waters, and to the fordings of the rivers, to the forkings of the highways, and to the meetings of the roads.",
"And we sacrifice to the hills that run with torrents, and the lakes that brim with waters, and to the corn that fills the corn-fields; and we sacrifice to both the protector and the Creator, to both Zarathustra and the Lord.",
"And we sacrifice to both earth and heaven, and to the stormy wind that Mazda made, and to the peak of high Haraiti, and to the land, and all things good.",
"And we worship the Good Mind (in the living) and the spirits of the saints. And we sacrifice to the fish of fifty fins, and to that sacred beast the Unicorn (?) which stands in Vouru-kasha, and we sacrifice to that sea of Vouru-kasha where he stands,",
"and to the Haoma, golden-flowered, growing on the heights; yea, to the Haoma that restores us, and aids this world's advance. We sacrifice to Haoma that driveth death afar,",
"and to the flood-streams of the waters, and to the great flights of the birds, and to the approaches of the Fire-priests, as they approach us from afar, and seek to gain the provinces, and spread the ritual lore. And we sacrifice to the Bountiful Immortals all!",
],
}

# ---------------------------------------------------------------- ESPAÑOL (traducción de trabajo propia)
ES = {
'35': [
"Sacrificamos a Ahura Mazda, el santo Señor del orden ritual, y a los Inmortales Generosos, que gobiernan rectamente, que disponen rectamente de todo; y sacrificamos a toda la creación de lo puro, la espiritual y la mundana, con la ansiada bendición del ritual benéfico, con la ansiada bendición de la Religión benigna, la Fe mazdayasnia.",
"Somos alabadores de los buenos pensamientos, de las buenas palabras y de las buenas acciones, de las de ahora y de las de después [(pazand) de las que se están haciendo y de las ya cumplidas]. Las implantamos (?) (con nuestro homenaje, y lo hacemos) cada vez más, y aún más, puesto que somos (alabadores) del bien (de quien brotan).",
"Eso, pues, quisiéramos elegir, ¡oh Ahura Mazda!, y tú, ¡oh Rectitud, la hermosa!: que pensemos, y hablemos, y hagamos esos pensamientos, y palabras, y obras, entre los buenos pensamientos, palabras y acciones reales, que son los mejores para ambos mundos;",
"y junto con estos dones (?) y acciones, que son así los mejores, quisiéramos rogar por la Vaca (que representa la creación pura), para que tenga alivio y tenga forraje de parte del famoso y del humilde, del poderoso y del débil.",
"Al mejor de los buenos gobernantes (pertenece) verdaderamente el Reino, porque se lo rendimos y se lo atribuimos a Él, y lo hacemos enteramente suyo (?); a Mazda Ahura se lo atribuimos, y a la Rectitud, la Mejor.",
"Así como tanto el hombre como la mujer conocen (el deber), plena y verdaderamente, así lo declare él, o ella, y lo cumpla, y lo inculque a quienes puedan practicarlo tal como es.",
"Quisiéramos tener muy presente vuestro sacrificio y homenaje, el vuestro, ¡oh Ahura Mazda!, y el mejor, (y tener presente) el cuidado de la Vaca. Y eso inculquémoslo y cumplámoslo para Vosotros según podamos, y (para) tales (alabadores como somos).",
"Al amparo del Orden ritual hagámoslo así, en el cumplimiento activo de sus (preceptos) hacia cada una de las criaturas (puras) y mejores que son aptas para vivir, con un don para ambos mundos.",
"Sí, esas palabras y dichos, ¡oh Ahura Mazda!, quisiéramos proclamarlos como Rectitud y como propios de la mejor mente (?); y quisiéramos hacerte a Ti quien a la vez nos sostiene (en nuestra proclamación) de ellos y quien derrama aún más luz sobre ellos (tal como son),",
"Y en virtud de Tu Orden Justo, Tu Buena Mente y Tu Poder Soberano, y por medio de nuestras alabanzas a Ti, ¡oh Ahura Mazda!, y con el fin de (más) alabanzas, por Tus palabras pronunciadas, y para (más) palabras pronunciadas, por Tu Yasna, y para (más) Yasnas (quisiéramos así proclamarlos y hacerte el dador de nuestra luz).",
],
'36': [
"Quisiéramos acercarnos a Vosotros dos, ¡oh (Vosotros) primordiales!, en la casa de este Tu santo Fuego, ¡oh Ahura Mazda, Tú, el Espíritu más generoso! A quien traiga impurezas a esta (Tu llama), a él lo cubrirás de impurezas (a su vez).",
"Pero como el más amigable, danos Tú celo, ¡oh Fuego del Señor!, y acércate a nosotros, y con la amorosa bendición del más amigable, con la alabanza del más adorado. Sí, que te acerques a ayudarnos en esta nuestra mayor (empresa) entre los esfuerzos de nuestro celo.",
"El Fuego de Ahura Mazda eres Tú ciertamente; sí, el más generoso de Su Espíritu, por lo cual Tuyo es el más poderoso de todos los nombres (de gracia), ¡oh Fuego del Señor!",
"Y por eso quisiéramos acercarnos a Ti, (¡oh Ahura!) con la ayuda de Tu Buena Mente (que Tú implantas dentro de nosotros), con Tu (buena) Rectitud, y con las acciones y las palabras inculcadas por Tu buena sabiduría.",
"Por eso nos inclinamos ante Ti, y dirigimos nuestras oraciones a Ti con confesiones de nuestra culpa, ¡oh Ahura Mazda!, con todos los buenos pensamientos (que Tú inspiras), con todas las palabras bien dichas y las obras bien hechas; con ellos quisiéramos acercarnos a Ti.",
"Y a Tu cuerpo más hermoso hacemos nuestro profundo reconocimiento, ¡oh Ahura Mazda!, a esas estrellas (que son Tu cuerpo); y a aquel, el más alto de los altos, [tal como se llamó al sol].",
],
'37': [
"Así, pues, adoramos a Ahura Mazda, que hizo la Vaca (la creación viviente), y la Rectitud (encarnada) (que se hace carne en los puros), y las aguas, y las plantas saludables, las estrellas, y la tierra, y todos los objetos (existentes) que son buenos.",
"Sí, lo adoramos por Su Poder Soberano y Su grandeza, benéficos (como son), y con prioridad entre los Yazads que moran junto a la Vaca (y cuidan su protección y sustento).",
"Y lo adoramos bajo Su nombre de Señor, querido de Mazda, el más benéfico (de los nombres). Lo adoramos con nuestros huesos y con nuestra carne, (con nuestros cuerpos y nuestra vida). Y adoramos a los Fravashis de los santos, de los hombres santos y de las mujeres santas;",
"y adoramos a la Rectitud, la Mejor, la más hermosa, la Inmortal Generosa, la dotada de luz en todas las cosas buenas.",
"Y adoramos la Buena Mente (del Señor), y Su Poder Soberano, y la Buena Fe, la buena ley de nuestra laboriosidad, y la Piedad, la mente dispuesta (dentro de Tu pueblo).",
],
'38': [
"Y ahora adoramos a esta tierra que nos sostiene, junto con Tus esposas, ¡oh Ahura Mazda!; sí, a esas Tus esposas adoramos, tan deseadas por su santidad. Sacrificamos a sus ardientes deseos, y a sus capacidades, a sus preguntas (acerca del deber) y a sus sabios actos de piadosa reverencia, y con ellos a su bienaventuranza, su pleno vigor y sus buenas porciones, su buena fama y su abundante riqueza.",
"¡Oh aguas!, ahora os adoramos, las que sois derramadas en lluvia, y las que os detenéis en estanques y pilas, y las que lleváis (nuestras vasijas cargadas?), vosotras, Ahuras hembras de Ahura, las que nos servís (a todos) de modo provechoso, bien vadeables y de caudal pleno, y eficaces para los baños; os buscaremos, y por ambos mundos.",
"Por eso Ahura Mazda os dio nombres, ¡oh benéficas!, cuando Él, que hizo lo bueno, os concedió. Y por esos nombres os adoramos, y con ellos quisiéramos congraciarnos con vosotras, y con ellos nos inclinaríamos ante vosotras y dirigiríamos nuestras oraciones a vosotras con libre confesión de nuestra deuda.",
"¡Oh aguas, las fecundas, y vosotras, las maternales, las del calor que amamanta a los (frágiles y) necesitados (antes del nacimiento), aguas (que fuisteis en otro tiempo) soberanas de (todos nosotros)!, ahora os invocaremos como las mejores y las más hermosas; vuestros son esos buenos (objetos) de nuestras ofrendas, ¡vosotras, de brazo largo para alcanzar nuestra enfermedad o desgracia, madres de nuestra vida!",
],
'39': [
"Y ahora sacrificamos al alma de la Vaca y a su cuerpo creado, y sacrificamos a las almas del ganado apto para vivir (para nosotros), y de quienes (somos?), siendo lo mismo para ellos.",
"Y adoramos las almas de aquellas bestias que son mansas y domadas, y de los rebaños salvajes, y las almas de los santos dondequiera que hayan nacido, tanto de hombres como de mujeres, cuyas buenas conciencias están venciendo en la lucha contra los Daevas, o vencerán, o han vencido.",
"Y ahora adoramos a los Inmortales Generosos, (a todos) los buenos, tanto a los varones como a las mujeres (por sus nombres). A los varones entre ellos los adoramos, siempre vivos y siempre auxiliadores, que moran junto a los piadosos, y a las mujeres de igual modo.",
"Como Tú, ¡oh Ahura Mazda!, has pensado y dicho, como has determinado, y has hecho estas cosas (realizando) lo bueno, por eso te ofrecemos, por eso te atribuimos nuestras alabanzas, y te adoramos, y nos inclinamos ante Ti; y por eso quisiéramos dirigir nuestras oraciones a Ti, ¡Ahura!, con confesiones de nuestro pecado.",
"Y así nos acercamos a Ti junto con el buen parentesco de nuestros allegados, con el de la Rectitud bendita, y la buena ley de laboriosidad y energía, y la buena Piedad, la mente dispuesta (dentro de Tu pueblo).",
],
'40': [
"Y ahora, en estas Tus disposiciones, ¡oh Ahura Mazda!, obra Tú sabiamente por nosotros, y con abundancia, con Tu generosidad y Tu ternura para con nosotros; y concede esa recompensa que has destinado a nuestras almas, ¡oh Ahura Mazda!",
"De ella concédenos Tú mismo para este mundo y para el espiritual; y ahora, como parte de ella, (concede) que alcancemos la comunión contigo, y con Tu Rectitud, por toda duración.",
"Y concédenos, ¡oh Ahura!, hombres que sean justos, y a la vez amantes y productores de lo Recto. Y danos bestias adiestradas para los pastos, domadas para la monta y para la carga, (para que estén) en provechosa compañía con nosotros, y como fuente de vigor duradero, y medio de gracia gozosa para nosotros en esto (la vida).",
"Que haya para nosotros un señor pariente, con los labradores de la aldea, y que haya igualmente los clientes (o los pares). Y con la ayuda de ellos, que nos levantemos. Así seamos para Vosotros, ¡oh Mazda Ahura!, santos y verdaderos, y con libre entrega de nuestros dones.",
],
'41': [
"Alabanzas, y cantos, y adoraciones ofrecemos a Ahura Mazda y a la Rectitud, la Mejor; sí, las ofrecemos, y las atribuimos, y las proclamamos.",
"Y a Tu buen Reino, ¡oh Ahura Mazda!, que lleguemos para siempre, y que Tú seas un buen Rey sobre nosotros; y que cada hombre de entre nosotros, y asimismo cada mujer, permanezca así, ¡oh Tú, el más benéfico de los seres!, y para ambos mundos.",
"Así Te rendimos a Ti, el Yazad auxiliador, dotado de buenos recursos, el amigo de quienes (Te adoran) con ritual (bien ordenado); así seas Tú para nosotros nuestra vida y el vigor de nuestro cuerpo, ¡oh Tú, el más benéfico de los seres!, y esto para ambos mundos.",
"Sí, que ganemos y conquistemos (?) larga vida, ¡oh Ahura Mazda!, por Tu gracia, y por Tu voluntad seamos poderosos. Que nos tomes Tú de la mano para ayudarnos, por largo tiempo y con salvación, ¡oh Tú, el más benéfico de los seres!",
"Que seamos llamados Tus alabadores y recitadores de Mathra, ¡oh Ahura Mazda!; así lo deseamos, y a esto quisiéramos llegar. La recompensa más digna de nuestro mérito que Tú has destinado a las almas, ¡oh Ahura Mazda!,",
"de esa concédenos para esta vida y para la de la mente. De esa recompensa (concédenos Tú mismo esta ventaja): que vengamos a quedar bajo Tu guardia protectora y la de la Rectitud para siempre. Sacrificamos a ese valiente Yasna, el Yasna Haptanghaiti, el santo, el jefe ritual.",
],
'42': [
"Os adoramos, ¡oh Inmortales Generosos!, con la colección entera de este Yasna Haptanghaiti (al sumarlo todo). Y sacrificamos a las fuentes de las aguas, y a los vados de los ríos, a las bifurcaciones de los caminos y a los encuentros de las rutas.",
"Y sacrificamos a las colinas por donde corren los torrentes, y a los lagos que rebosan de agua, y al grano que llena los campos de cereal; y sacrificamos tanto al protector como al Creador, tanto a Zaratustra como al Señor.",
"Y sacrificamos tanto a la tierra como al cielo, y al viento tormentoso que hizo Mazda, y a la cima de la alta Haraiti, y a la tierra, y a todas las cosas buenas.",
"Y adoramos la Buena Mente (en los vivientes) y los espíritus de los santos. Y sacrificamos al pez de cincuenta aletas, y a esa bestia sagrada, el Unicornio (?), que está en el Vouru-kasha, y sacrificamos a ese mar Vouru-kasha donde él está,",
"y al Haoma, de flor dorada, que crece en las alturas; sí, al Haoma que nos restaura y ayuda al avance de este mundo. Sacrificamos al Haoma que aleja la muerte,",
"y a las corrientes caudalosas de las aguas, y a los grandes vuelos de las aves, y a las llegadas de los sacerdotes del Fuego, cuando se nos acercan desde lejos, y buscan ganar las provincias y difundir la doctrina ritual. ¡Y sacrificamos a todos los Inmortales Generosos!",
],
}

# ---------------------------------------------------------------- NOTAS FILOLÓGICAS (es, en)
NOTAS = {   # cada capítulo: lista de notas (es, en). «Nota abierta» = punto pendiente de verificar.
'35': [(
 "El Yasna Haptanghaiti («de los siete capítulos», Yasna 35–41) es liturgia en prosa. Según A. Hintze (diapositivas de introducción al avéstico, Gotinga), 35.1 está en avéstico reciente y 35.2–41 en avéstico antiguo, en un estilo rítmico no métrico. Las fuentes consultadas lo sitúan en la época de las Gathas o poco después, y suelen atribuirlo a los discípulos inmediatos de Zaratustra; la cronología se discute. A diferencia de las Gathas, no habla un profeta que pregunta, sino una comunidad que adora: el verbo «veneramos» (<i>yazamaide</i>) se aplica aquí a Ahura Mazda, a los Inmortales Generosos, al Fuego, a las aguas, a la tierra y al alma de la Vaca. Mills, siguiendo la tradición pahlavi, añade muchos paréntesis explicativos; el corchete de la estrofa 2 recoge una glosa de esa tradición (pazand). Los «(?)» son dudas del propio Mills.",
 "The Yasna Haptanghaiti (“of the seven chapters”, Yasna 35–41) is liturgical prose. According to A. Hintze (introductory slides on Avestan, Göttingen), 35.1 is in Young Avestan and 35.2–41 in Old Avestan, in a rhythmic, non-metrical style. The sources consulted place it in the time of the Gathas or shortly after, and tend to attribute it to Zarathustra’s immediate disciples; the chronology is debated. Unlike the Gathas, it is not a prophet who asks, but a community at worship: the verb “we worship” (<i>yazamaide</i>) is applied here to Ahura Mazda, the Bountiful Immortals, the Fire, the waters, the earth and the soul of the Kine. Mills, following the Pahlavi tradition, adds many explanatory parentheses; the square bracket in stanza 2 preserves a gloss from that tradition (Pazand). The “(?)” are Mills’s own doubts.")],
'36': [(
 "Es el único capítulo del Haptanghaiti dedicado por entero al Fuego (Atar). En la estrofa 1, Mills sugiere, con dudas, que el dual («Vosotros dos») puede referirse a Ahura Mazda y al Fuego; la tradición pahlavi entendió «al servicio del Fuego» donde Mills traduce «en la casa».",
 "This is the only chapter of the Haptanghaiti devoted wholly to the Fire (Atar). In stanza 1, Mills suggests, with doubt, that the dual (“You two”) may refer to Ahura Mazda and the Fire; the Pahlavi tradition understood “in the service of the Fire” where Mills has “in the house”."),
 ("<b>Nota abierta · 36.6.</b> Mills traduce «Tu cuerpo más hermoso» y lo glosa como las estrellas y el sol, según la tradición. Qué designa exactamente esa expresión queda pendiente de cotejo con ediciones críticas; aquí no se da por establecida.",
  "<b>Open note · 36.6.</b> Mills renders “Thy most beauteous body” and glosses it as the stars and the sun, following the tradition. What exactly the expression designates is left pending a check against critical editions; it is not taken as settled here.")],
'37': [(
 "Es una lista de lo que se adora: la creación de Ahura Mazda, los Fravashis (según la tradición, los espíritus preexistentes de los justos), la Rectitud y los demás Inmortales Generosos. Mills numera cinco estrofas.",
 "It is a list of what is worshipped: the creation of Ahura Mazda, the Fravashis (in the tradition, the pre-existent spirits of the righteous), Righteousness and the other Bountiful Immortals. Mills numbers five stanzas.")],
'38': [(
 "<b>Nota abierta · numeración.</b> Mills numera cuatro estrofas. La edición de A. Hintze (<i>A Zoroastrian Liturgy</i>, 2008), citada en avesta.org (WZSE 333), da las estrofas 3–5 al pasaje de las aguas, de modo que su numeración llega a cinco. Por el contenido, la estrofa 1 de Mills parece abarcar las 1–2 de Hintze, y las 2, 3 y 4 de Mills serían sus 3, 4 y 5; esa correspondencia es una inferencia a partir de una cita de segunda mano y está pendiente de cotejo con la edición misma. Mientras tanto se mantiene la numeración de Mills, sin darla por cerrada.",
 "<b>Open note · numbering.</b> Mills numbers four stanzas. A. Hintze’s edition (<i>A Zoroastrian Liturgy</i>, 2008), as quoted on avesta.org (WZSE 333), gives stanzas 3–5 to the passage on the waters, so its numbering reaches five. By content, Mills’s stanza 1 seems to cover Hintze’s 1–2, and Mills’s 2, 3 and 4 would be his 3, 4 and 5; that correspondence is an inference from a second-hand quotation and is pending a check against the edition itself. Meanwhile Mills’s numbering is kept, not treated as final."),
 ("<b>Nota.</b> Mills traduce «esposas» y compara el término con el védico <i>gnā</i>, «mujeres divinas». Hintze, en la cita mencionada, lo vierte «noblewomen» («damas nobles»). El adjetivo <i>ahurānī</i> («Ahuras hembras de Ahura» en Mills) se ha interpretado como «esposas de Ahura», pero esa lectura es discutida (Shahidi y Javadpour, 2024).",
  "<b>Note.</b> Mills renders “wives” and compares the term with Vedic <i>gnā</i>, “divine women”. Hintze, in the quotation mentioned, renders it “noblewomen”. The adjective <i>ahurānī</i> (“female Ahuras of Ahura” in Mills) has been interpreted as “Ahura’s wives”, but that reading is disputed (Shahidi and Javadpour, 2024).")],
'39': [(
 "Aquí se adora el alma de la Vaca (la tradición la llama <i>Geush Urvan</i>), el alma de los animales útiles y las almas de los justos, hombres y mujeres. Los Inmortales Generosos se mencionan por sexos (estrofa 3).",
 "Here the soul of the Kine (the tradition calls it <i>Geush Urvan</i>), the souls of useful animals and the souls of the righteous, men and women, are worshipped. The Bountiful Immortals are mentioned by sex (stanza 3).")],
'40': [(
 "Oración por bienes concretos: justos, animales de monta y de carga, y una comunidad de parientes, labradores y clientes. En una nota, Mills ve en el término traducido «clientes (o pares)» una palabra que aclararía el sentido del <i>airyaman</i> de las Gathas; es una sugerencia suya.",
 "A prayer for concrete goods: righteous men, beasts of riding and burden, and a community of kinsmen, labourers and clients. In a note, Mills sees in the term rendered “clients (or peers)” a word that would shed light on the meaning of the <i>airyaman</i> of the Gathas; this is his suggestion.")],
'41': [(
 "La estrofa 6 cierra el Haptanghaiti con una fórmula en la que el texto se nombra a sí mismo («ese valiente Yasna, el Yasna Haptanghaiti»). Mills anota aquí que «el Haptanghaiti terminaba en origen».",
 "Stanza 6 closes the Haptanghaiti with a formula in which the text names itself (“that brave Yasna, the Yasna Haptanghaiti”). Mills notes here that “the Haptanghaiti once ended”.")],
'42': [(
 "<b>Nota abierta · pertenencia al Haptanghaiti.</b> La clasificación del Yasna 42 no es uniforme. Mills lo titula «suplemento» y lo numera aparte, y anota que es de origen «no muy posterior». Otras fuentes lo separan: Hintze lo clasifica como avéstico reciente («alabanzas del Haptanghaiti») y limita el Haptanghaiti propiamente dicho a 35.2–41; la <i>Encyclopaedia Iranica</i> lo llama interpolación posterior. En la práctica litúrgica parsi, en cambio, los ocho capítulos 35–42 se recitan juntos como el <i>Moti Haptan Yasht</i> del Khorda Avesta (avesta.org, WZSE 333). Por eso se incluye aquí como adjunto, sin darlo por parte del Haptanghaiti en sentido estricto. El número de estrofas también varía según la fuente; aquí se sigue a Mills (seis).",
 "<b>Open note · membership of the Haptanghaiti.</b> The classification of Yasna 42 is not uniform. Mills calls it a “supplement”, numbers it separately, and notes that it is “of not greatly later origin”. Other sources set it apart: Hintze classifies it as Young Avestan (“praises of the Haptanghaiti”) and limits the Haptanghaiti proper to 35.2–41; the <i>Encyclopaedia Iranica</i> calls it a later interpolation. In Parsi liturgical practice, however, the eight chapters 35–42 are recited together as the <i>Moti Haptan Yasht</i> of the Khorda Avesta (avesta.org, WZSE 333). It is therefore included here as an appendix, not taken as part of the Haptanghaiti in the strict sense. The number of stanzas also varies by source; Mills (six) is followed here."),
 ("<b>Nota abierta · «Unicornio» (42.4).</b> «Unicornio» es la lectura de Mills, que remite al Bundahishn (cap. 19), donde el asno de tres patas está en medio del océano. Es su interpretación, no una identificación indiscutida; tampoco queda resuelto qué es el «pez de cincuenta aletas».",
  "<b>Open note · “Unicorn” (42.4).</b> “Unicorn” is Mills’s reading, referring to the Bundahishn (ch. 19), where the three-legged ass stands in the midst of the ocean. It is his interpretation, not an undisputed identification; nor is it settled what the “fish of fifty fins” is."),
 ("<b>Nota · Zaratustra en 42.2.</b> Que aparezca el nombre de Zaratustra en esta estrofa es lo que muestra la versión de Mills. Aquí no se afirma nada sobre cómo lo leen otras ediciones.",
  "<b>Note · Zarathustra in 42.2.</b> That the name of Zarathustra appears in this stanza is what Mills’s version shows. Nothing is claimed here about how other editions read it.")],
}

TITULOS = {
'35': ('Alabanza a Ahura y a los Inmortales; oración por la práctica y la difusión de la fe', 'Praise to Ahura and the Immortals; prayer for the practice and spread of the faith'),
'36': ('A Ahura y al Fuego', 'To Ahura and the Fire'),
'37': ('A Ahura, la creación santa, los Fravashis de los justos y los Inmortales Generosos', 'To Ahura, the holy creation, the Fravashis of the just and the Bountiful Immortals'),
'38': ('A la tierra y a las aguas sagradas', 'To the earth and the sacred waters'),
'39': ('Al alma de la Vaca y a los Inmortales Generosos', 'To the soul of the Kine and to the Bountiful Immortals'),
'40': ('Oraciones por ayudantes', 'Prayers for helpers'),
'41': ('Oración a Ahura como Rey, Vida y Remunerador', 'A prayer to Ahura as King, Life and Rewarder'),
'42': ('Alabanza adjunta al Haptanghaiti («suplemento» según Mills)', 'Praise appended to the Haptanghaiti (a “supplement” in Mills)'),
}

secs = []
for n in ['35', '36', '37', '38', '39', '40', '41', '42']:
    assert len(ES[n]) == len(EN[n]), n
    es, en = paras(ES[n]), paras(EN[n])
    for ne, nn in NOTAS.get(n, []):
        es.append(nota(ne)); en.append(nota(nn))
    secs.append(dict(title=('Yasna %s · %s' % (n, TITULOS[n][0]), 'Yasna %s · %s' % (n, TITULOS[n][1])),
                     pages=(('Yasna %s · Haptanghaiti' % n) if n != '42' else 'Yasna 42 · adjunto', ('Yasna %s · Haptanghaiti' % n) if n != '42' else 'Yasna 42 · appendix'), es=es, en=en))

TEXT = dict(
 id='haptanghaiti', group=('Avesta · Yasna Haptanghaiti', 'Avesta · Yasna Haptanghaiti'),
 title=('Yasna Haptanghaiti (Yasna 35–41) y Yasna 42', 'Yasna Haptanghaiti (Yasna 35–41) and Yasna 42'),
 kicker=('Yasna 35–42 · avéstico antiguo y reciente · versión de L. H. Mills (1887)', 'Yasna 35–42 · Old and Young Avestan · version by L. H. Mills (1887)'),
 meta=('Yasna 35–41 + 42 · 8 capítulos · 46 estrofas · unos 20 min', 'Yasna 35–41 + 42 · 8 chapters · 46 stanzas · about 20 min'),
 blurb=('La liturgia en prosa de los «siete capítulos», vecina de las Gathas, más una alabanza adjunta (Yasna 42): la adoración a Ahura Mazda, a los Inmortales Generosos, al Fuego, a las aguas, a la tierra y al alma de la Vaca.',
        'The prose liturgy of the “seven chapters”, a neighbour of the Gathas, plus an appended praise (Yasna 42): the worship of Ahura Mazda, the Bountiful Immortals, the Fire, the waters, the earth and the soul of the Kine.'),
 sub=('El Yasna de los «Siete Capítulos» (35–41) y el Yasna 42, que Mills llama su suplemento y cuya pertenencia al conjunto se discute (véase la nota del capítulo), completos, en la versión inglesa de L. H. Mills (1887, dominio público) y en una traducción española de trabajo hecha a partir de ella. Es liturgia en prosa, en lengua muy próxima a la de las Gathas, y no la voz de un profeta, como ellas. La versión de Mills sigue la tradición pahlavi y añade entre paréntesis muchas explicaciones; es una versión comentada, no literal.',
      'The Yasna of the “Seven Chapters” (35–41) and Yasna 42, which Mills calls its supplement and whose membership of the set is debated (see the chapter note), complete, in the English version by L. H. Mills (1887, public domain) and in a working Spanish translation made from it. It is prose liturgy, in a language very close to that of the Gathas, and not the voice of a prophet, as they are. Mills’s version follows the Pahlavi tradition and adds many explanations in parentheses; it is an annotated version, not a literal one.'),
 credit=('Fuente: L. H. Mills, <i>The Zend-Avesta, Part III</i> (Sacred Books of the East, vol. 31, 1887; dominio público). El inglés es su texto, con el OCR cotejado entre dos copias y corregido. El español es traducción de trabajo propia a partir del inglés de Mills, pendiente de revisión por un especialista. No se reproduce el avéstico.',
         'Source: L. H. Mills, <i>The Zend-Avesta, Part III</i> (Sacred Books of the East, vol. 31, 1887; public domain). The English is his text, with the OCR checked against two copies and corrected. The Spanish is a working translation of my own from Mills’s English, pending review by a specialist. The Avestan is not reproduced.'),
 legend=('Los números dorados son las estrofas, con la numeración de Mills (donde él marca «(4)» dentro de un párrafo, aquí la estrofa se separa). Lo que va entre paréntesis son interpolaciones explicativas de Mills; «(?)» marca sus dudas. Las «notas abiertas» señalan puntos pendientes de verificar.',
         'The gold numbers are the stanzas, numbered as in Mills (where he marks “(4)” inside a paragraph, the stanza is split here). What is in parentheses are Mills’s explanatory interpolations; “(?)” marks his doubts. “Open notes” flag points still to be verified.'),
 src=('<b>Inglés:</b> L. H. Mills, SBE 31 (1887), dominio público, OCR corregido. <b>Español:</b> traducción de trabajo propia a partir de Mills. Yasna 35–42 completos (el 42 como adjunto).',
      '<b>English:</b> L. H. Mills, SBE 31 (1887), public domain, OCR corrected. <b>Spanish:</b> own working translation from Mills. Yasna 35–42 complete (42 as an appendix).'),
 secs=secs)
