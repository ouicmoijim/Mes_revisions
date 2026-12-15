#!/usr/bin/env python3
"""Notes de cours interactives, chapitre 8 : transformateurs triphasés (d'après Chapitre 8.pdf du professeur)."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes_commun import *  # noqa

R3 = math.sqrt(3)
B = []
HT = vt('HT', 'haute tension (côté primaire en général), désignée par des majuscules A, B, C')
BT = vt('BT', 'basse tension, désignée par des minuscules a, b, c')
MG = vt('m<sub>g</sub>', 'rapport de transformation global : rapport des tensions de LIGNE V<sub>L1</sub>/V<sub>L2</sub>', label='mg')
IH = vt('indice horaire', 'nombre h de 0 à 11 : retard de la tension de ligne BT sur la tension de ligne HT homologue, en multiples de 30°', True)
BANC = vt('banc', 'trois transformateurs monophasés identiques reliés pour former un transformateur triphasé', True)
BETA = vt('β', 'taux de charge S/S<sub>n</sub> du transformateur', label='beta')

B.append(entete(8, 'Transformateurs triphasés', '≈ 2 h',
    'Les réseaux de transport et de distribution sont triphasés : il faut des transformateurs triphasés pour passer de 25 kV à 600 V, ou de 14.4 kV à 120/208 V. Le choix des couplages (étoile, triangle) fixe le rapport des tensions de ligne, la présence d\'un neutre et le déphasage entre primaire et secondaire, résumé par l\'indice horaire.',
    'C\'est la synthèse du cours : un transformateur triphasé se calcule comme trois transformateurs monophasés (ch. 3) branchés en étoile ou en triangle (ch. 4). Le bilan d\'une installation reprend la méthode de Boucherot du ch. 4 en ajoutant les pertes du transformateur.',
    'Deux problèmes de l\'examen formatif : le problème 1 (25 points) est une installation complète avec un banc de transformateurs (m, m<sub>g</sub>, puissance du banc, taux de charge, courants de ligne et d\'enroulement, pertes, rendement, pertes de ligne, tension de la source). Le problème 5 (10 points) demande l\'indice horaire à partir de schémas d\'enroulements.',
    [('s1', 'Banc ou transformateur à trois colonnes'), ('s2', 'Couplages et rapport global'), ('s3', 'Courants de ligne et d\'enroulement'), ('s4', 'L\'indice horaire'),
     ('s5', 'Trouver l\'indice à partir d\'un schéma'), ('s6', 'Installation complète, pertes et rendement'),
     ('s7', 'Exercices au format de l\'examen'), ('s8', 'Questions à réponse courte'), ('s9', 'Pour ta feuille de notes'), ('s10', 'Liste de contrôle'), ('lexique', 'Lexique')]))

# ============================================================ 1. Banc / 3 colonnes
B.append(head_sec(1, 's1', 'Banc ou transformateur à trois colonnes', 'reconnaître les deux réalisations et lire une plaque signalétique.',
                  'donner la puissance d\'un banc et calculer les courants nominaux de ligne à partir de la plaque.', 1))
B.append(mcq('Un ' + BANC + ' est formé de trois transformateurs monophasés de 50 kVA. Sa puissance nominale est…', ['50 kVA', '86.6 kVA', '150 kVA', '50/√3 kVA'], 2,
             'Chaque transformateur porte une phase : les puissances s\'additionnent, 3 × 50 = 150 kVA (exemple 8.2 du cours).', first=True))
B.append(duo('<b>Banc de 3 transformateurs monophasés</b><br>Un appareil par phase. Une seule unité de réserve suffit (on remplace la phase en défaut), transport plus facile.',
             '<b>Transformateur à 3 colonnes</b><br>Un seul noyau à trois colonnes ; chaque colonne porte l\'enroulement HT et l\'enroulement BT d\'une phase. Moins de fer : plus léger, moins cher, moins de pertes.'))
B.append('<p>La <b>plaque</b> d\'un transformateur triphasé donne la puissance apparente <b>triphasée totale</b> et les tensions <b>de ligne</b>, puis les couplages et l\'' + IH + '. Exemple 8.1 du cours : « 500 kVA, 25 kV / 600 V, Dyn1 ».</p>')
B.append(formule('IL1n = Sn / (√3 VL1n)        IL2n = Sn / (√3 VL2n)\n(valable quel que soit le couplage)'))
B.append(fillq('Exemple 8.1 : 500 kVA, 25 kV / 600 V.', [('I<sub>L1n</sub> (A)', ans(500e3 / (R3 * 25e3), 2), 0.01), ('I<sub>L2n</sub> (A)', ans(500e3 / (R3 * 600), 1), 0.01)],
               'I<sub>L1n</sub> = 500 000/(√3 × 25 000) = 11.55 A ; I<sub>L2n</sub> = 500 000/(√3 × 600) = 481.1 A.'))
B.append(grid('Vrai ou faux ?', ['Vrai', 'Faux'], [('Les tensions d\'une plaque triphasée sont des tensions de ligne.', 0), ('Un transformateur à 3 colonnes contient plus de fer qu\'un banc équivalent.', 1), ('Dans un banc, chaque transformateur porte un tiers de la puissance.', 0)],
              'Les flux des trois colonnes ont une somme nulle : le noyau commun économise le fer de retour que demanderaient trois noyaux séparés.'))

# ============================================================ 2. Couplages
B.append(head_sec(2, 's2', 'Couplages et rapport global', 'relier les spires d\'une colonne aux tensions de ligne.',
                  'calculer m et ' + MG + ' pour Yy, Dd, Yd et Dy, et en déduire une tension de ligne.', 2))
B.append(mcq('Un banc Yd est formé de transformateurs 7200/600 V. Le réseau HT est à 12.47 kV entre lignes. Quelle est la tension de ligne BT ?', ['600 V', '346 V', '1039 V', '208 V'], 0,
             'Côté HT en étoile, chaque enroulement voit 12 470/√3 = 7200 V : la BT en triangle donne 600 V par enroulement, donc 600 V entre lignes. m<sub>g</sub> = 12 470/600 = 20.78 = √3 × 12.', first=True))
B.append('<p>Chaque côté est couplé en étoile (Y, y), en triangle (D, d) ou en zigzag (Z, z) ; majuscule pour la ' + HT + ', minuscule pour la ' + BT + ', <b>n</b> si le neutre est sorti. Le rapport <b>m</b> concerne une colonne (comme au ch. 3) ; le rapport global m<sub>g</sub> concerne les tensions de ligne :</p>')
B.append('<table><tr><th>Couplage</th><th>m<sub>g</sub> = V<sub>L1</sub>/V<sub>L2</sub></th><th>Pourquoi</th></tr>'
         '<tr><td>Yy</td><td>m</td><td>les deux côtés : V<sub>enr</sub> = V<sub>L</sub>/√3</td></tr><tr><td>Dd</td><td>m</td><td>les deux côtés : V<sub>enr</sub> = V<sub>L</sub></td></tr>'
         '<tr><td>Yd</td><td>√3 m</td><td>V<sub>L1</sub> = √3 V<sub>enr1</sub>, V<sub>L2</sub> = V<sub>enr2</sub></td></tr><tr><td>Dy</td><td>m/√3</td><td>V<sub>L1</sub> = V<sub>enr1</sub>, V<sub>L2</sub> = √3 V<sub>enr2</sub></td></tr></table>')
B.append(box('tip', 'Méthode sûre', 'Ne retiens pas le tableau : pars d\'une tension de ligne, trouve la tension d\'enroulement (÷ √3 si étoile), passe de l\'autre côté avec m, puis remonte à la tension de ligne (× √3 si étoile).'))
B.append(examen('L\'examen formatif demande m <b>et</b> m<sub>g</sub>. Exemple 8.1 du cours, Dyn1 500 kVA 25 kV / 600 V : chaque enroulement HT voit 25 000 V, chaque enroulement BT 600/√3 = 346.4 V, donc m = 72.17 et m<sub>g</sub> = 41.67.'))
B.append(fillq('Banc Dy de trois transformateurs 13 800 / 240 V, primaire sur 13.8 kV.', [('m', '57.5', 0.001), ('V<sub>L2</sub> (V)', ans(240 * R3, 1), 0.01), ('m<sub>g</sub>', ans(13800 / (240 * R3), 2), 0.01)],
               'm = 13 800/240 = 57.5 ; secondaire en étoile : V<sub>L2</sub> = √3 × 240 = 415.7 V ; m<sub>g</sub> = 13 800/415.7 = 33.20 = m/√3.'))
B.append(match('Relie chaque désignation à sa description.', [('Dyn1', 'HT triangle, BT étoile avec neutre sorti, indice 1'), ('Yd11', 'HT étoile, BT triangle, indice 11'), ('YNd7', 'HT étoile avec neutre sorti, BT triangle, indice 7'), ('Yy0', 'étoile des deux côtés, pas de déphasage')],
               'Lettres : HT puis BT ; N ou n = neutre sorti ; chiffre = indice horaire.'))
B.append(sort('Quel rapport global ?', ['m<sub>g</sub> = m', 'm<sub>g</sub> = √3 m', 'm<sub>g</sub> = m/√3'], [('Yy', 0), ('Dd', 0), ('Yd', 1), ('Dy', 2), ('YNd', 1), ('Dyn', 2)],
              'Le √3 apparaît du côté en étoile : il multiplie la tension de ligne de ce côté.'))

# ============================================================ 3. Courants
Sn = 300e3
B.append(head_sec(3, 's3', 'Courants de ligne et d\'enroulement', 'distinguer le courant dans une ligne et le courant dans un enroulement.',
                  'calculer le courant dans les enroulements HT et BT pour une charge donnée.', 2))
B.append(mcq('Un transformateur Dyn débite 300 A de courant de ligne au secondaire. Le courant dans un enroulement BT vaut…', ['300 A', '173 A', '520 A', '100 A'], 0,
             'Le secondaire est en étoile : chaque enroulement est en série avec sa ligne, I<sub>enr</sub> = I<sub>L</sub>. Au primaire en triangle, ce serait I<sub>L1</sub>/√3.', first=True))
B.append(formule('étoile : Ienr = IL          triangle : Ienr = IL/√3\nIL1 = IL2 / mg          Ienr1 = Ienr2 / m        (pertes et courant à vide négligés)\nS par enroulement = Ienr × Venr = S/3'))
B.append(fillq('Transformateur Dyn 300 kVA, 12.47 kV / 600 V, à pleine charge.', [('I<sub>L1</sub> (A)', ans(Sn / (R3 * 12470), 2), 0.01), ('courant dans un enroulement HT (A)', ans(Sn / (R3 * 12470) / R3, 3), 0.01), ('courant dans un enroulement BT (A)', ans(Sn / (R3 * 600), 1), 0.01)],
               'I<sub>L1</sub> = 300 000/(√3 × 12 470) = 13.89 A ; HT en triangle : 13.89/√3 = 8.02 A. BT en étoile : I<sub>enr</sub> = I<sub>L2</sub> = 288.7 A. Vérification par enroulement : 12 470 × 8.02 = 100 kVA = S/3.'))
B.append(grid('Courant dans l\'enroulement = courant de ligne ?', ['Oui', 'Non (÷ √3)'], [('enroulement HT d\'un Yd', 0), ('enroulement BT d\'un Yd', 1), ('enroulement HT d\'un Dy', 1), ('enroulement BT d\'un Dyn', 0)],
              'Étoile : enroulement en série avec la ligne. Triangle : le courant de ligne est la différence de deux courants d\'enroulement.'))

# ============================================================ 4. Indice horaire
B.append(head_sec(4, 's4', 'L\'indice horaire', 'traduire le déphasage entre tensions de ligne HT et BT en une heure.',
                  'calculer h à partir des angles, et prévoir l\'effet d\'une inversion ou d\'une permutation des bornes.', 3))
B.append(mcq('Avec V̄<sub>AB</sub> à 0°, la tension V̄<sub>ab</sub> du secondaire est à −30°. L\'indice horaire vaut…', ['1', '11', '−1', '30'], 0,
             'h = (θ<sub>AB</sub> − θ<sub>ab</sub>)/30° = (0 − (−30))/30 = 1 : la BT est en retard de 30°, la petite aiguille est sur 1 h.', first=True))
B.append('<p>Sur un cadran, la tension de ligne HT V̄<sub>AB</sub> est la grande aiguille, posée sur 12. La tension de ligne BT homologue V̄<sub>ab</sub> est la petite aiguille ; l\'heure indiquée est l\'indice h. Chaque heure correspond à 30° de <b>retard</b> de la BT sur la HT.</p>')
B.append(formule('h = (θAB − θab) / 30°        (V̄AB pris à 0° ; ramener h entre 0 et 11)\nYy, Dd : h pair (0, 4, 6, 8…)      Yd, Dy : h impair (1, 5, 7, 11…)'))
B.append(sim('horloge', 'indice horaire', 'Montages de base de ces notes : Yy0 et Dd0 (enroulements homologues en phase), Dy11 et Yd1 (schémas de la section 5). Ajoute une inversion des bornes BT ou un décalage circulaire.',
             [select('ht', 'HT', ['Y', 'D'], 'D'), select('bt', 'BT', ['y', 'd'], 'y'), check('inv', 'inverser les bornes BT'), select('sh', 'décalage circulaire (a→b→c)', ['0', '1', '2'], '0')],
             a_faire='trouve les réglages qui donnent Dy5 (exemple 8.4 du cours), puis Yd7. Remarque que l\'indice reste impair tant que les couplages diffèrent.'))
B.append(fillq('Indices.', [('θ<sub>ab</sub> = −150° (V̄<sub>AB</sub> à 0°) : h', '5', 0.001), ('θ<sub>ab</sub> = +30° : h', '11', 0.001), ('Dyn1 dont on inverse les bornes BT : h', '7', 0.001)],
               '(0 + 150)/30 = 5 ; (0 − 30)/30 = −1 → 11 ; 1 + 6 = 7.'))
B.append(match('Relie chaque règle à son effet sur l\'indice.', [('inverser les bornes d\'un côté (ou les sens d\'enroulement)', 'h + 6'), ('permutation circulaire des bornes BT', 'h ± 4'), ('séquence inverse', '12 − h'), ('relier V̄<sub>AB</sub> à 0° au lieu de V̄<sub>AN</sub>', 'aucun : h ne dépend que du déphasage relatif')],
               'Une inversion ajoute 180° (6 h), une permutation 120° (4 h) ; en séquence inverse les retards deviennent des avances.'))

# ============================================================ 5. Méthode
B.append(head_sec(5, 's5', 'Trouver l\'indice à partir d\'un schéma', 'appliquer la méthode en 4 étapes du cours à un schéma d\'enroulements.',
                  'lire un schéma (bornes, colonnes, points) et en déduire l\'indice en moins de 5 minutes.', 4))
B.append(mcq('Sur un schéma, l\'enroulement HT de la colonne 1 est branché entre A et B, l\'enroulement BT de la même colonne entre a et n, avec les points du même côté. Alors…', ['V̄<sub>an</sub> est en phase avec V̄<sub>AB</sub>', 'V̄<sub>an</sub> est en phase avec V̄<sub>AN</sub>', 'V̄<sub>ab</sub> est en phase avec V̄<sub>AB</sub>', 'on ne peut rien dire'], 0,
             'Deux enroulements d\'une même colonne voient le même flux : leurs tensions (comptées depuis les points) sont en phase. Ici la tension HT de la colonne 1 est V̄<sub>AB</sub>.', first=True))
B.append(order('Remets la méthode du cours dans l\'ordre.', [
    'tracer les tensions des enroulements HT, avec V̄<sub>AB</sub> à 0° (séquence directe)',
    'tracer chaque tension d\'enroulement BT parallèle à celle de l\'enroulement HT de la même colonne (sens selon les points)',
    'construire la tension de ligne BT V̄<sub>ab</sub> à partir des tensions d\'enroulement',
    'lire θ<sub>ab</sub> et calculer h = (θ<sub>AB</sub> − θ<sub>ab</sub>)/30°'],
    'Tout repose sur une seule idée physique : même colonne = même flux = tensions en phase.'))
B.append('<figure class="fig"><svg viewBox="0 0 600 220" width="600">'
         + ''.join('<rect x="%d" y="20" width="12" height="150" fill="#5a6273"/><rect x="%d" y="32" width="80" height="44" rx="6" fill="#1d1729" stroke="#d2a8ff" stroke-width="2"/>'
                   '<text x="%d" y="60" text-anchor="middle" fill="#e4dafa" font-size="14" font-family="ui-monospace,Consolas">%s</text>'
                   '<rect x="%d" y="108" width="80" height="44" rx="6" fill="#2a2410" stroke="#f2cc60" stroke-width="2"/><text x="%d" y="136" text-anchor="middle" fill="#f6e3a8" font-size="14" font-family="ui-monospace,Consolas">%s</text>'
                   '<circle cx="%d" cy="38" r="4" fill="#e3e6eb"/><circle cx="%d" cy="114" r="4" fill="#e3e6eb"/>'
                   % (x - 6, x - 40, x, ht, x - 40, x, bt, x - 34, x - 34) for x, ht, bt in [(110, 'A → N', 'a → b'), (300, 'B → N', 'b → c'), (490, 'C → N', 'c → a')])
         + '<text x="300" y="200" text-anchor="middle" fill="#9aa4b2" font-size="13" font-family="system-ui">Yd : HT en étoile (enroulement entre ligne et neutre), BT en triangle (enroulement entre deux lignes)</text></svg>'
         '<div class="cap">Points = bornes homologues. Colonne 1 : la tension BT V̄<sub>ab</sub> est parallèle à la tension HT V̄<sub>AN</sub>.</div></figure>')
B.append(stepper('Schéma ci-dessus (Yd).', [
    ('1. Tensions HT', 'Enroulements HT entre ligne et neutre : V̄<sub>AN</sub>, V̄<sub>BN</sub>, V̄<sub>CN</sub>. Avec V̄<sub>AB</sub> à 0°, V̄<sub>AN</sub> est à −30°.'),
    ('2. Tensions BT', 'Colonne 1 : V̄<sub>ab</sub> ∥ V̄<sub>AN</sub>, donc V̄<sub>ab</sub> à −30° (points du même côté).'),
    ('3. Tension de ligne BT', 'En triangle, la tension d\'enroulement est déjà la tension de ligne : θ<sub>ab</sub> = −30°.'),
    ('4. Indice', 'h = (0 − (−30))/30 = 1 : <b>Yd1</b>. Si les points BT étaient de l\'autre côté : Yd7.')]))
B.append(examen('Au problème 5 de l\'examen formatif, on donne les schémas d\'enroulements (bornes et colonnes) et on demande l\'indice : c\'est exactement cette méthode. Écris toujours la tension de chaque enroulement avec ses deux bornes (V̄<sub>AB</sub>, V̄<sub>an</sub>…) : le sens de la flèche (de quelle borne vers quelle borne) fait la différence entre h et h + 6.'))
B.append(mcq('Dy, colonne 1 : HT entre A et B, BT entre a et n (points du même côté). V̄<sub>ab</sub> = V̄<sub>an</sub> − V̄<sub>bn</sub> est à +30°. L\'indice est…', ['11', '1', '5', '7'], 0,
             'V̄<sub>an</sub> ∥ V̄<sub>AB</sub> (0°), V̄<sub>bn</sub> ∥ V̄<sub>BC</sub> (−120°) : V̄<sub>ab</sub> = 1∠0° − 1∠−120° = √3∠30°. h = (0 − 30)/30 = −1 → 11 : Dyn11.'))
B.append(fillq('Même Dy que la question précédente, mais on renomme les bornes BT : a devient b, b devient c, c devient a (permutation circulaire). Nouvel indice selon la règle h + 4 ?', [('h', '3', 0.001)],
               '11 + 4 = 15 → 3. (Avec la permutation dans l\'autre sens, ce serait 11 − 4 = 7.) Une permutation circulaire déplace l\'aiguille BT de 120°.'))

# ============================================================ 6. Installation
B.append(head_sec(6, 's6', 'Installation complète, pertes et rendement', 'enchaîner tous les calculs d\'un problème d\'installation.',
                  'calculer le taux de charge, les pertes, le rendement, les courants HT et la tension de la source.', 4))
B.append(mcq('Un transformateur de 500 kVA alimente 400 kVA. Ses pertes en court-circuit nominales valent 6 kW. Ses pertes cuivre actuelles valent…', ['6 kW', '4.8 kW', '3.84 kW', '7.5 kW'], 2,
             'Les pertes cuivre varient comme le carré du taux de charge : β = 0.8, β² × 6 = 3.84 kW.', first=True))
B.append(formule('Charges : ΣP, ΣQ (Boucherot) → S2,  β = S2/Sn,  IL2 = S2/(√3 VL2)\nTransformateur : pt = P0 + β² Pcc      η = Pcharges / (Pcharges + pt)\nCourants HT : IL1 = IL2 / mg      enroulements : ÷ √3 si triangle\nLigne HT : Pℓ = 3 Rℓ IL1²   Qℓ = 3 Xℓ IL1²\nSource : Ps = ΣP + pt + Pℓ   Qs = ΣQ + Qℓ   VLs = Ss / (√3 IL1)'))
B.append(box('trap', 'Piège', 'Les pertes de la ligne HT se calculent avec I<sub>L1</sub>, pas I<sub>L2</sub>. P₀ et P<sub>cc</sub> d\'un banc : trois fois celles d\'un transformateur. Et on précise toujours ce qu\'on néglige (ici, la puissance réactive absorbée par le transformateur, sauf indication contraire).'))
B.append(stepper('Chaîne de calcul résumée', [
    ('1. Charges', 'P et Q de chaque charge (étoile : 3RI<sub>ph</sub>², triangle : idem avec I<sub>ph</sub> = V<sub>L</sub>/Z, moteur : S × FP), puis S₂ = √(P² + Q²).'),
    ('2. Transformateur', 'β = S₂/S<sub>n</sub>, p<sub>t</sub> = P₀ + β²P<sub>cc</sub>, η.'),
    ('3. Courants', 'I<sub>L2</sub> = S₂/(√3 V<sub>L2</sub>), I<sub>L1</sub> = I<sub>L2</sub>/m<sub>g</sub>, courants d\'enroulement.'),
    ('4. Ligne et source', 'P<sub>ℓ</sub>, Q<sub>ℓ</sub>, puis S<sub>s</sub> et V<sub>Ls</sub> = S<sub>s</sub>/(√3 I<sub>L1</sub>).')]))
b = 0.75
B.append(fillq('Transformateur 750 kVA : P₀ = 1.5 kW, P<sub>cc</sub> = 8 kW, alimentant 562.5 kVA à FP 0.9.', [('β', ans(b, 2), 0.001), ('p<sub>t</sub> (kW)', ans(1.5 + b * b * 8, 2), 0.01), ('η (%)', ans(562.5 * 0.9 / (562.5 * 0.9 + 1.5 + b * b * 8) * 100, 2), 0.002)],
               'β = 0.75 ; p<sub>t</sub> = 1.5 + 0.5625 × 8 = 6 kW ; P = 506.25 kW ; η = 506.25/512.25 = 98.83 %.'))
B.append(grid('Qu\'est-ce qui dépend de la charge ?', ['dépend de la charge', 'constant'], [('pertes fer P₀', 1), ('pertes cuivre', 0), ('m<sub>g</sub>', 1), ('courant I<sub>L1</sub>', 0)],
              'P₀ ne dépend que de la tension. Les pertes cuivre suivent β². m<sub>g</sub> est fixé par la construction.'))

# ============================================================ 7. Exercices
m = 14400 / 347
VL2n = 347 * R3
mg = 14400 / VL2n
Snb = 300e3
P0b, Pccb = 900.0, 3300.0
VL = 600.0
Zy = complex(3, 2.25)
Iy = VL / R3 / abs(Zy)
Py, Qy = 3 * Zy.real * Iy ** 2, 3 * Zy.imag * Iy ** 2
Pm, Qm = 80e3, 60e3
Zd = complex(18, -24)
Idl = VL / abs(Zd)
Pd, Qd = 3 * Zd.real * Idl ** 2, 3 * Zd.imag * Idl ** 2
P2, Q2 = Py + Pm + Pd, Qy + Qm + Qd
S2 = math.hypot(P2, Q2)
beta = S2 / Snb
IL2 = S2 / (R3 * VL)
IL1 = IL2 / mg
pt = P0b + beta ** 2 * Pccb
eta = P2 / (P2 + pt)
Rl, Xl = 8.0, 15.0
Pl, Ql = 3 * Rl * IL1 ** 2, 3 * Xl * IL1 ** 2
Ps, Qs = P2 + pt + Pl, Q2 + Ql
Ss = math.hypot(Ps, Qs)
VLs = Ss / (R3 * IL1)
B.append(head_sec(7, 's7', 'Exercices au format de l\'examen', 't\'entraîner dans les conditions de l\'examen.', 'faire la partie B en 35 minutes.', 4))
B.append('<h3>Partie A : choix multiples (style Moodle)</h3>')
B.append(mcq('Un transformateur Yd a m = 10. Son rapport global vaut…', ['17.32', '10', '5.77', '30'], 0, 'Yd : m<sub>g</sub> = √3 m.', label='A1'))
B.append(mcq('Lequel de ces indices est impossible pour un transformateur Dy ?', ['6', '1', '5', '11'], 0, 'Couplages différents : indice impair.', label='A2'))
B.append(mcq('Un banc de 3 × 25 kVA alimente 60 kVA. Son taux de charge vaut…', ['0.8', '2.4', '0.27', '0.6'], 0, 'S<sub>n</sub> = 75 kVA ; β = 60/75 = 0.8.', label='A3'))
B.append(mcq('Inverser les connexions d\'un enroulement BT de chaque colonne d\'un Dyn11 donne…', ['Dyn5', 'Dyn11', 'Dyn7', 'Dyn1'], 0, '11 + 6 = 17 → 5.', label='A4'))
B.append('<h3>Partie B : problème (25 points, maximum 35 minutes)</h3>')
B.append('<div class="q"><h4>Énoncé</h4><div class="timer" data-min="35"></div><div class="data">'
         '<p>Un banc Dyn est formé de trois transformateurs monophasés identiques de <b>100 kVA, 14 400 V / 347 V</b>. Chaque transformateur a P₀ = 300 W et P<sub>cc</sub> = 1100 W.</p>'
         '<p>Le primaire est alimenté par une ligne HT d\'impédance 8 + j15 Ω par conducteur. Au secondaire, sous <b>600 V</b> entre lignes :</p>'
         '<p>1. une charge en étoile de Z<sub>Y</sub> = 3 + j2.25 Ω par phase ; 2. un moteur de 100 kVA, FP 0.8 AR ; 3. une charge en triangle de Z<sub>Δ</sub> = 18 − j24 Ω par branche.</p>'
         '<p>On néglige la puissance réactive absorbée par le transformateur et on prend I<sub>L1</sub> = I<sub>L2</sub>/m<sub>g</sub>.</p></div></div>')
B.append(partie('a', 4, '<p>Calcule la puissance nominale du banc, m, m<sub>g</sub> et la tension de ligne BT nominale.</p>',
                eq('Sn = 3 × 100 = 300 kVA\nm = 14 400/347 = %s\nBT en étoile : VL2n = √3 × 347 = %s V\nmg = 14 400/%s = %s  (= m/√3)' % (fx(m, 3), fx(VL2n, 1), fx(VL2n, 1), fx(mg, 3))),
                [('S<sub>n</sub> (kVA)', '300', 0.001), ('m', ans(m, 3), 0.005), ('V<sub>L2n</sub> (V)', ans(VL2n, 1), 0.005), ('m<sub>g</sub>', ans(mg, 3), 0.005)],
                'Primaire en triangle : chaque enroulement HT est sous 14 400 V, la tension de ligne HT. Secondaire en étoile : √3 × 347 V entre lignes.'))
B.append(partie('b', 6, '<p>Fais le bilan des charges : P et Q de chacune, puis P, Q, S totales et le taux de charge β.</p>',
                eq('Y : I = 346.4/3.75 = %s A   P = %s kW   Q = %s kvar\nmoteur : P = 80 kW   Q = 60 kvar\nΔ : I = 600/30 = 20 A   P = 3 × 18 × 400 = %s kW   Q = %s kvar\nP = %s kW   Q = %s kvar   S = %s kVA\nβ = %s/300 = %s'
                   % (fx(Iy, 2), fx(Py / 1e3, 2), fx(Qy / 1e3, 2), fx(Pd / 1e3, 1), fx(Qd / 1e3, 1), fx(P2 / 1e3, 2), fx(Q2 / 1e3, 2), fx(S2 / 1e3, 2), fx(S2 / 1e3, 2), fx(beta, 4))),
                [('P totale (kW)', ans(P2 / 1e3, 2), 0.005), ('Q totale (kvar)', ans(Q2 / 1e3, 2), 0.01), ('S totale (kVA)', ans(S2 / 1e3, 2), 0.005), ('β', ans(beta, 4), 0.005)],
                'Boucherot : la charge en triangle capacitive réduit Q. β compare S₂ à la puissance du banc.', 'Une charge en étoile voit 600/√3 V, une charge en triangle 600 V.'))
B.append(partie('c', 5, '<p>Calcule les courants de ligne BT et HT, et le courant dans un enroulement HT et dans un enroulement BT.</p>',
                eq('IL2 = %s/(√3 × 600) = %s A    → enroulement BT (étoile) : %s A\nIL1 = IL2/mg = %s A    → enroulement HT (triangle) : %s A'
                   % (fx(S2, 0), fx(IL2, 2), fx(IL2, 2), fx(IL1, 3), fx(IL1 / R3, 3))),
                [('I<sub>L2</sub> (A)', ans(IL2, 2), 0.005), ('I<sub>L1</sub> (A)', ans(IL1, 3), 0.005), ('enroulement HT (A)', ans(IL1 / R3, 3), 0.005), ('enroulement BT (A)', ans(IL2, 2), 0.005)],
                'Étoile : courant d\'enroulement = courant de ligne. Triangle : ÷ √3.'))
B.append(partie('d', 4, '<p>Calcule les pertes du banc et son rendement.</p>',
                eq('P0 = 3 × 300 = 900 W    Pcc = 3 × 1100 = 3300 W\npt = 900 + %s² × 3300 = %s W\nη = %s/(%s + %s) = %s %%' % (fx(beta, 4), fx(pt, 0), fx(P2, 0), fx(P2, 0), fx(pt, 0), fx(eta * 100, 2))),
                [('p<sub>t</sub> (W)', ans(pt, 0), 0.01), ('η (%)', ans(eta * 100, 2), 0.002)], 'Pertes du banc = trois fois celles d\'un transformateur ; les pertes cuivre suivent β².'))
B.append(partie('e', 6, '<p>Calcule les pertes de la ligne HT et la tension de ligne nécessaire à la source.</p>',
                eq('Pℓ = 3 × 8 × %s² = %s W    Qℓ = 3 × 15 × %s² = %s var\nPs = %s + %s + %s = %s kW    Qs = %s kvar\nSs = %s kVA    VLs = Ss/(√3 IL1) = %s V'
                   % (fx(IL1, 3), fx(Pl, 0), fx(IL1, 3), fx(Ql, 0), fx(P2 / 1e3, 2), fx(pt / 1e3, 3), fx(Pl / 1e3, 3), fx(Ps / 1e3, 2), fx(Qs / 1e3, 2), fx(Ss / 1e3, 2), fx(VLs, 0))),
                [('Pℓ (W)', ans(Pl, 0), 0.01), ('Qℓ (var)', ans(Ql, 0), 0.01), ('V<sub>Ls</sub> (V)', ans(VLs, 0), 0.003)],
                'La ligne HT est traversée par I<sub>L1</sub>. La source fournit toutes les puissances : charges, pertes du transformateur et de la ligne.', 'Ajoute la ligne et les pertes du transformateur au bilan, puis S = √3 V I côté HT.'))
B.append('<p>Ensuite, fais les problèmes 1 et 5 de <a href="%s#p1">l\'examen formatif corrigé</a>.</p>' % EXAM)

# ============================================================ 8-10
B.append(head_sec(8, 's8', 'Questions à réponse courte (2 ou 3 phrases)', 'expliquer avec tes mots.', 'justifier sans tes notes.', 3))
B.append(write('Pourquoi les distributeurs utilisent-ils souvent un couplage Dyn pour alimenter des clients basse tension ?',
               'Le secondaire en étoile avec neutre sorti fournit deux tensions (par exemple 347/600 V ou 120/208 V) pour les charges monophasées et triphasées. Le primaire en triangle n\'a pas besoin de neutre côté HT et fait circuler les courants homopolaires dus aux charges déséquilibrées, ce qui stabilise les tensions.', 'C1'))
B.append(write('Pourquoi deux transformateurs triphasés d\'indices différents ne peuvent-ils pas être mis en parallèle ?',
               'Leurs tensions secondaires auraient le même module mais un déphasage (30° par heure d\'écart). Une différence de tension apparaîtrait dans la boucle formée par les deux secondaires et ferait circuler un très grand courant, limité seulement par les impédances de fuite.', 'C2'))
B.append(head_sec(9, 's9', 'Pour ta feuille de notes', 'les formules à recopier.', 'savoir quand utiliser chacune.', 1))
B.append(feuille(['Plaque : S triphasée totale, tensions de ligne   IL = S/(√3 VL)   banc : Sn = 3 S1φ',
                  'm = N1/N2 (une colonne)   mg = VL1/VL2 : Yy, Dd : m   Yd : √3 m   Dy : m/√3',
                  'Ienr = IL (étoile)   Ienr = IL/√3 (triangle)   IL1 = IL2/mg',
                  'h = (θAB − θab)/30°   (V̄AB à 0°)   inversion : +6   permutation : ±4   séquence inverse : 12 − h',
                  'Méthode : tensions HT → BT parallèle (même colonne) → construire V̄ab → h',
                  'β = S/Sn   pt = P0 + β² Pcc   η = P/(P + pt)',
                  'Ligne HT : Pℓ = 3 Rℓ IL1²   Qℓ = 3 Xℓ IL1²   VLs = Ss/(√3 IL1)']))
B.append(head_sec(10, 's10', 'Liste de contrôle', 'faire le bilan.', 'cocher honnêtement.', 1))
B.append(checklist('c8_', ['Je lis une plaque (puissance totale, tensions de ligne, couplages, indice).', 'Je calcule m et m<sub>g</sub> pour les quatre couplages.',
                           'Je distingue courant de ligne et courant d\'enroulement.', 'Je calcule l\'indice horaire à partir des angles.',
                           'J\'applique la méthode en 4 étapes à un schéma d\'enroulements.', 'J\'utilise les règles +6, ±4 et 12 − h.',
                           'Je calcule β, les pertes et le rendement d\'un banc.', 'Je fais toute la chaîne d\'une installation jusqu\'à V<sub>Ls</sub>.']))
B.append(lexique([('β', 'taux de charge S/S<sub>n</sub>'), ('D, d / Y, y / Z, z', 'triangle / étoile / zigzag (HT majuscule, BT minuscule)'), ('h', 'indice horaire'), ('HT, BT', 'haute tension, basse tension'),
                  ('I<sub>L1</sub>, I<sub>L2</sub>', 'courants de ligne HT, BT'), ('I<sub>enr</sub>, V<sub>enr</sub>', 'courant et tension d\'un enroulement'), ('m, m<sub>g</sub>', 'rapport par colonne, rapport global'),
                  ('n, N', 'neutre sorti (BT, HT)'), ('P₀, P<sub>cc</sub>', 'pertes à vide, pertes en court-circuit nominales'), ('p<sub>t</sub>', 'pertes totales du transformateur'),
                  ('S<sub>n</sub>', 'puissance nominale triphasée'), ('V<sub>Ls</sub>', 'tension de ligne à la source')],
                 [('banc', 'trois transformateurs monophasés couplés'), ('bornes homologues', 'bornes repérées par un point, dont les tensions sont en phase sur une colonne'),
                  ('indice horaire', 'retard de la BT sur la HT en multiples de 30°'), ('colonne', 'partie verticale du noyau qui porte les enroulements HT et BT d\'une phase')]))

build(8, '\n'.join(B), 'ele3400-notes8')
