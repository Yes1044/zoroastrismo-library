# -*- coding: utf-8 -*-
# (nombre es, nombre en, estado, detalle es, detalle en, enlace a libro o None)
ESTADO = {'completo':('Completo','Complete'),'parcial':('Incluido en parte','Partly included'),'pendiente':('Pendiente','Pending')}
MAPA = [
 ('Avesta','Avesta',[
  ('Gathas (Yasna 28–34, 43–51, 53)','Gathas (Yasna 28–34, 43–51, 53)','completo','Los 17 himnos, 239 estrofas, en la versión de Mills (1887) con traducción española de trabajo.','The 17 hymns, 239 stanzas, in Mills\'s 1887 version with a working Spanish translation.','gathas'),
  ('Resto del Yasna (cap. 1–27, 35–42, 52, 54–72)','Rest of the Yasna (ch. 1–27, 35–42, 52, 54–72)','parcial','Incluidos: Yasna 12 (abreviado), 27.13–15 y 54.1. Pendiente el resto, incluido el Yasna Haptanghaiti (35–41).','Included: Yasna 12 (abridged), 27.13–15 and 54.1. The rest is pending, including the Yasna Haptanghaiti (35–41).','oraciones'),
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
