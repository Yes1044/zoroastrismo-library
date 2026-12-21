# -*- coding: utf-8 -*-
"""Notas a pie de L. H. Mills a los Yasnas 22–27, completas. (código página:número, inglés, español)."""
import html
N = {
'22': [
('271:1', '5-19 = Y. III, 5-19; 20-23 = 1-4 from imem.', '5-19 = Y. III, 5-19; 20-23 = 1-4 from imem.'),
('271:2', 'The priest? (Repetitions are, as everywhere, curtailed and varied.)', '¿El sacerdote? (Las repeticiones, como en todas partes, se acortan y varían.)'),
('271:3', 'For closer rendering of details, see verses 2, 3, 4, which differ chiefly in the final dedication.', 'Para una versión más exacta de los detalles, véanse los versículos 2, 3 y 4, que difieren sobre todo en la dedicatoria final.'),
('272:1', 'And not the evil Vayu, which appertains to Angra Mainyu.', 'Y no el Vayu malo, que pertenece a Angra Mainyu.'),
('272:2', "Insert, 'and of the good Zarathustrian devotion.'", 'Insértese: «y de la buena devoción zaratustriana».')],
'23': [
('272:3', 'This chapter is said to be reserved for funeral occasions.', 'Se dice que este capítulo está reservado a ocasiones funerarias.'),
('272:4', "Or, 'I pray for the approach.' See Y. XXVI.", 'O: «ruego por el acercamiento». Véase Y. XXVI.'),
('273:1', 'Fravashi seems a dative; comp. ati.', 'Fravashi parece un dativo; compárese ati.'),
('273:2', "Zarathustra's eldest son by his wife Padokhshah; he was the chief of priests according to tradition.", 'Hijo mayor de Zaratustra con su esposa Padokhshah; según la tradición, fue jefe de los sacerdotes.'),
('273:3', 'This Yasna was recited from house to house.', 'Este Yasna se recitaba de casa en casa.'),
('273:4', "The 'own' soul; notice the seeming distinction between Fravashi and soul.", 'El alma «propia»; obsérvese la aparente distinción entre Fravashi y alma.')],
'24': [
('274:1', 'Or the memorised recital and performance of its rites.', 'O la recitación memorizada y la ejecución de sus ritos.'),
('275:1', 'Elsewhere perhaps, erroneously, as a proper name: or read angheus.', 'En otro lugar quizá, erróneamente, como nombre propio; o léase angheus.'),
('275:2', 'Pahlavi frashakard kardaran.', 'Pahlavi frashakard kardaran.'),
('275:3', "'And the heard recital of the Gathas.'", '«Y la recitación oída de las Gathas».'),
('276:1', 'See Y. IV, 4-25, which is repeated here. Expressions are curtailed.', 'Véase Y. IV, 4-25, que se repite aquí. Las expresiones están abreviadas.')],
'25': [
('276:2', 'Or the memorised recital and fulfilment.', 'O la recitación memorizada y el cumplimiento.'),
('277:1', 'Its long tradition.', 'Su larga tradición.'),
('277:2', 'Or maintaining the understanding.', 'O que sostiene el entendimiento.'),
('277:3', 'A sunrise or Sunset mountain; see the word applied intellectually just previously, also previous notes on it.', 'Una montaña del amanecer o del ocaso; véase la palabra aplicada en sentido intelectual justo antes, y también notas anteriores sobre ella.'),
('277:4', 'That is, heavenly.', 'Es decir, celestial.')],
'26': [
('278:1', 'Dahyumas.', 'Dahyumas.'),
('278:2', "'Of the early religion.'", '«De la religión primitiva».'),
('279:1', 'Whether a real distinction existed in the minds of these early writers, between a Fravashi and a departed soul, is hard to say. That a Fravashi was worshipped as existing before the person to whom it appertained was born, may be owing to a poetical, and not a dogmatic, anticipation.', 'Es difícil decir si en la mente de estos antiguos escritores existía una distinción real entre un Fravashi y un alma difunta. Que un Fravashi fuera venerado como existente antes de nacer la persona a la que pertenecía puede deberse a una anticipación poética, y no dogmática.'),
('279:2', 'From the Iranian Adam to the Christ of the resurrection; see Yast XIX, 89, 91.', 'Desde el Adán iranio hasta el Cristo de la resurrección; véase Yast XIX, 89, 91.')],
'27': [
('280:1', "Dazdyai would be an infin. for an imperative; but it here refers to the Ahuna. We might say, 'Let this render,' &c.", 'Dazdyai sería un infinitivo por imperativo; pero aquí se refiere al Ahuna. Podría decirse: «Que esto rinda», etc.'),
('280:2', 'See Y. XXXIV, 5.', 'Véase Y. XXXIV, 5.'),
('280:3', 'Referring to the Ahû and Ratu of the Ahuna, but with erroneous application.', 'Se refiere al Ahû y al Ratu del Ahuna, pero con aplicación errónea.'),
('280:4', 'Comp. Vend. XIX, 9 (Wg.).', 'Compárese Vend. XIX, 9 (Wg.).'),
('280:5', 'The Ahuna appears here in the MS. with Y. XXXIV, 5, the â airyema, and the Ashem Vohû.', 'El Ahuna aparece aquí en el manuscrito con Y. XXXIV, 5, el â airyema y el Ashem Vohû.'),
('280:6', 'Maza raya; otherwise mazaraya, with greatness (see Y. XLIII, 12).', 'Maza raya; de otro modo mazaraya, con grandeza (véase Y. XLIII, 12).'),
('281:1', 'Here the Parsi priests now manipulate the mortars.', 'Aquí los sacerdotes parsis manejan hoy los morteros.'),
('281:2', 'See Y. XXXIII, 11-14; and Y. I, 23, and Y. XII.', 'Véase Y. XXXIII, 11-14; Y. I, 23; e Y. XII.'),
('281:3', 'See Y. XXXIV, 15. The Ashem follows.', 'Véase Y. XXXIV, 15. Sigue el Ashem.'),
('281:4', "Or, 'the best.'", 'O: «la mejor».'),
('281:5', 'The Yénhé hatam follows. For Y. XXVIII-XXXIV, see the Gatha Ahunavaiti above, pp. 2-194.', 'Sigue el Yénhé hatam. Para Y. XXVIII-XXXIV, véase arriba la Gatha Ahunavaiti, pp. 2-194.')],
}
COMPLETAS = ('Notas a pie de Mills: se reproducen todas las de este capítulo (según el OCR, cotejado entre copias).',
             "Mills’s footnotes: all of this chapter’s are reproduced (from the OCR, collated between copies).")
def bloque(n, i):
    out = ['<p class="voz">%s</p>' % COMPLETAS[i]]
    for c, en, es in N[n]:
        out.append('<p class="nota-mills"><b>%s</b> %s</p>' % (c, html.escape(en if i else es, quote=False)))
    return out
