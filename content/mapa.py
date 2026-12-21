# -*- coding: utf-8 -*-
# (nombre es, nombre en, estado, detalle es, detalle en, enlace a libro o None)
ESTADO = {'completo':('Completo','Complete'),'parcial':('Incluido en parte','Partly included'),'pendiente':('Pendiente','Pending')}
MAPA = [
 ('Avesta','Avesta',[
  ('Gathas (Yasna 28–34, 43–51, 53)','Gathas (Yasna 28–34, 43–51, 53)','completo','Los 17 himnos, 239 estrofas, en la versión de Mills (1887) con traducción española de trabajo.','The 17 hymns, 239 stanzas, in Mills\'s 1887 version with a working Spanish translation.','gathas'),
  ('Yasna Haptanghaiti (Yasna 35–41) y Yasna 42','Yasna Haptanghaiti (Yasna 35–41) and Yasna 42','completo','Los siete capítulos y el Yasna 42 como adjunto (su pertenencia al conjunto se discute), 46 estrofas, en la versión de Mills (1887) con traducción española de trabajo.','The seven chapters and Yasna 42 as an appendix (its membership of the set is debated), 46 stanzas, in Mills\'s 1887 version with a working Spanish translation.','haptanghaiti'),
  ('Yasna 1–8 (apertura de la liturgia)','Yasna 1–8 (opening of the liturgy)','completo','Los capítulos 1 a 8 (153 estrofas; el 5 reproduce el 37, que Mills da como idéntico), en la versión de Mills (1887) con traducción española de trabajo. Los 9–11 están en el libro Hom Yasht.',"Chapters 1 to 8 (153 stanzas; 5 reproduces 37, which Mills gives as identical), in Mills's 1887 version with a working Spanish translation. Chapters 9–11 are in the Hom Yasht book.",'yasna_apertura'),
  ('Yasnas 9–11 (Hom Yasht y preludio)','Yasnas 9–11 (Hom Yasht and prelude)','completo','68 estrofas, en la versión de Mills (1887) con traducción española de trabajo.',"68 stanzas, in Mills's 1887 version with a working Spanish translation.",'hom_yasht'),
  ('Yasna 12–18 (confesión e invocaciones)','Yasna 12–18 (confession and invocations)','completo','45 estrofas, en la versión de Mills (1887) con traducción española de trabajo.',"45 stanzas, in Mills's 1887 version with a working Spanish translation.",'confesion'),
  ('Yasna 19–21 (comentarios a las tres oraciones)','Yasna 19–21 (commentaries on the three prayers)','completo','31 estrofas del Zand, con las notas a pie de Mills y las voces separadas, en la versión de Mills (1887) con traducción española de trabajo.',"31 stanzas of the Zand, with Mills's footnotes and the voices kept apart, in Mills's 1887 version with a working Spanish translation.",'comentarios'),
  ('Yasna 22–24 (ofrendas y presentaciones)','Yasna 22–24 (offerings and presentations)','completo','25 estrofas tal como las imprime Mills; 22.5–19 y la repetición de Y. 4.4–25 tras el 24 no están impresas y no se reconstruyen.','25 stanzas as Mills prints them; 22.5–19 and the repetition of Y. 4.4–25 after 24 are not printed and are not reconstructed.','presentaciones'),
  ('Yasna 25–27 (Fravashis y preludio)','Yasna 25–27 (Fravashis and prelude)','completo','26 estrofas tal como las imprime Mills, con sus notas; 27.3–5 y 27.8–12 no están impresas, ni el Ashem Vohu ni el Yénhé hatam en este lugar.','26 stanzas as Mills prints them, with his notes; 27.3–5 and 27.8–12 are not printed, nor are the Ashem Vohu or Yénhé hatam here.','preludio'),
  ('Yasna 0–27 en avéstico (complementos)','Yasna 0–27 in Avestan (supplements)','parcial','Pasajes que Mills no imprime, según Geldner (transcripción de Peterson); con traducción de trabajo al español. En el 24 la fuente omite estrofas.','Passages Mills does not print, after Geldner (Peterson transcription); Spanish working translation only. In ch. 24 the source omits stanzas.','avestico'),
  ('Resto del Yasna (cap. 52, 54–72)','Rest of the Yasna (ch. 52, 54–72)','parcial','Incluidos: Yasna 12 (abreviado), 27.13–15 y 54.1. Pendiente el resto.','Included: Yasna 12 (abridged), 27.13–15 and 54.1. The rest is pending.','oraciones'),
 ('Visperad','Visperad','pendiente','23 o 24 capítulos de invocaciones litúrgicas.','23 or 24 chapters of liturgical invocations.',None),
  ('Vendidad (22 fargards)','Vendidad (22 fargards)','parcial','Incluido en compendio: fargards 2 y 19. Pendiente la traducción íntegra.','Included as a digest: fargards 2 and 19. Full translation pending.','vendidad'),
  ('Yashts (21 himnos)','Yashts (21 hymns)','pendiente','Himnos a los yazatas: Ardvi Sura, Tishtrya, Mithra, Verethragna, Farvardin y otros.','Hymns to the yazatas: Ardvi Sura, Tishtrya, Mithra, Verethragna, Farvardin and others.',None),
  ('Khorda Avesta','Khorda Avesta','pendiente','Oraciones breves: Niyayesh, Gah, Sirozah, Afrinagan y otras.','Short prayers: Niyayesh, Gah, Sirozah, Afrinagan and others.',None),
  ('Fragmentos (Nirangistan, Hadokht, Aogemadaecha)','Fragments (Nirangistan, Hadokht, Aogemadaecha)','pendiente','Textos litúrgicos y escatológicos fragmentarios.','Fragmentary liturgical and eschatological texts.',None),
 ]),
 ('Libros pahlavi','Pahlavi books',[
  ('Bundahishn','Bundahishn','parcial','Incluido en compendio: capítulos 1 y 30. Pendiente la traducción íntegra.','Included as a digest: chapters 1 and 30. Full translation pending.','bundahishn'),
  ('Denkard (9 libros)','Denkard (9 books)','pendiente','La gran enciclopedia de la tradición zoroástrica.','The great encyclopedia of the Zoroastrian tradition.',None),
  ('Dadestan i Denig','Dadestan i Denig','pendiente','«Decisiones religiosas»: 92 preguntas y respuestas.','“Religious Decisions”: 92 questions and answers.',None),
  ('Mainyo i Khrad','Mainyo i Khrad','pendiente','«El espíritu de la sabiduría»: preguntas y respuestas.','“The Spirit of Wisdom”: questions and answers.',None),
  ('Arda Viraf Namag','Arda Viraf Namag','pendiente','El viaje del justo Viraf por el cielo y el infierno.','The journey of the righteous Viraf through heaven and hell.',None),
  ('Zand i Wahman Yasn','Zand i Wahman Yasn','pendiente','Apocalipsis de las cuatro edades.','Apocalypse of the four ages.',None),
  ('Shayest ne-Shayest','Shayest ne-Shayest','pendiente','Lo que es y no es permitido: ritual y pureza.','What is and is not permitted: ritual and purity.',None),
  ('Wizidagiha i Zadspram','Wizidagiha i Zadspram','pendiente','Selecciones de Zadspram: cosmogonía y escatología.','Selections of Zadspram: cosmogony and eschatology.',None),
 ]),
]
