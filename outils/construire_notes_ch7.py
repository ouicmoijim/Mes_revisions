#!/usr/bin/env python3
"""Notes de cours interactives, chapitre 7 : machine asynchrone (et aperçu de la machine synchrone), d'après Chapitre 7.pdf du professeur."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes_commun import *  # noqa

R3 = math.sqrt(3)
B = []
MAS = vt('MAS', 'machine asynchrone, aussi appelée moteur à induction')
RLL = vt('R<sub>LL</sub>', 'résistance mesurée entre deux bornes du stator (ligne-ligne) ; R₁ = R<sub>LL</sub>/2 en étoile équivalente', label='RLL')
VF = vt('V/f', 'commande d\'un variateur qui garde le rapport tension/fréquence constant, donc le flux constant', label='V/f')
CAGE = vt('rotor à cage', 'rotor fait de barres conductrices court-circuitées par deux anneaux, sans connexion extérieure', True)
GLI = vt('glissement', 's = (n<sub>s</sub> − n)/n<sub>s</sub> : retard relatif du rotor sur le champ tournant', True)
ENT = vt('entrefer', 'mince couche d\'air entre stator et rotor, que traverse la puissance P<sub>tr</sub>', True)

B.append(entete(7, 'Machine asynchrone', '≈ 2 h 30',
    'La machine asynchrone est le moteur de l\'industrie : pompes, ventilateurs, convoyeurs, compresseurs. Robuste et simple (le rotor n\'a souvent aucune connexion), elle consomme une grande partie de l\'électricité produite. Ce chapitre explique d\'où vient son couple, suit la puissance du réseau jusqu\'à l\'arbre et montre comment la démarrer et régler sa vitesse.',
    'Il utilise le triphasé équilibré (ch. 4 : P = √3 V<sub>L</sub>I<sub>L</sub> cos φ, étoile équivalente) et ressemble beaucoup au transformateur (ch. 3) : même schéma équivalent, avec une charge R₂′/s qui dépend de la vitesse. Il se termine par un aperçu de la machine synchrone.',
    'Le problème 4 de l\'examen formatif (25 points) : à partir de la plaque et de quelques paramètres, il faut n<sub>s</sub>, s, f<sub>r</sub>, tout le bilan de puissance (P<sub>a</sub>, p<sub>js</sub>, P<sub>tr</sub>, p<sub>jr</sub>, P<sub>em</sub>, P<sub>u</sub>), le rendement et le couple utile, puis le courant et le couple de démarrage avec le schéma équivalent, et enfin la vitesse en commande V/f.',
    [('s1', 'Constitution et champ tournant'), ('s2', 'Le glissement'), ('s3', 'Le bilan de puissance'), ('s4', 'Le schéma équivalent et les essais'),
     ('s5', 'Le démarrage'), ('s6', 'Couple-vitesse et commande V/f'), ('s7', 'Aperçu : la machine synchrone'),
     ('s8', 'Exercices au format de l\'examen'), ('s9', 'Questions à réponse courte'), ('s10', 'Pour ta feuille de notes'), ('s11', 'Liste de contrôle'), ('lexique', 'Lexique')]))

# ============================================================ 1. Champ tournant
B.append(head_sec(1, 's1', 'Constitution et champ tournant', 'comprendre pourquoi un stator triphasé crée un champ qui tourne, et à quelle vitesse.',
                  'calculer la vitesse de synchronisme pour n\'importe quel nombre de pôles et fréquence.', 1))
B.append(mcq('Un moteur à 4 pôles est alimenté en 60 Hz. À quelle vitesse tourne son champ magnétique ?', ['3600 tr/min', '1800 tr/min', '1200 tr/min', '60 tr/min'], 1,
             'n<sub>s</sub> = 120 f/p = 120 × 60/4 = 1800 tr/min. Avec 2 pôles, le champ ferait un tour par période (3600 tr/min) ; chaque paire de pôles supplémentaire divise la vitesse.', first=True))
B.append('<p>Le <b>stator</b> porte trois enroulements identiques décalés de 120° dans l\'espace. Alimentés par trois courants décalés de 120° dans le temps, ils produisent un champ d\'amplitude constante qui <b>tourne</b> à la vitesse de synchronisme. Le <b>rotor</b> est soit un ' + CAGE + ' (le plus courant), soit un rotor bobiné relié à des bagues (on peut y ajouter des résistances).</p>')
B.append(formule('ns = 120 f / p        (tr/min ; p = nombre TOTAL de pôles)\nωs = 2π ns / 60      (rad/s)'))
B.append(box('trap', 'Piège', 'Dans ce cours, p est le nombre <b>total</b> de pôles (4 pôles = 2 paires). Avec le nombre de paires, la formule serait 60 f/p. Vérifie toujours avec une valeur connue : 4 pôles à 60 Hz = 1800 tr/min.'))
B.append(fillq('Vitesses de synchronisme.', [('8 pôles, 60 Hz (tr/min)', '900', 0.001), ('6 pôles, 50 Hz (tr/min)', '1000', 0.001), ('ω<sub>s</sub> pour 1800 tr/min (rad/s)', ans(2 * math.pi * 30, 2), 0.005)],
               'n<sub>s</sub> = 120 × 60/8 = 900 ; 120 × 50/6 = 1000 ; ω<sub>s</sub> = 2π × 1800/60 = 188.5 rad/s.'))
B.append(match('Relie chaque partie à son rôle.', [('stator', 'crée le champ tournant à partir du réseau triphasé'), ('rotor à cage', 'barres en court-circuit où le champ induit des courants'), ('entrefer', 'espace d\'air que traverse la puissance transmise'), ('bagues et balais', 'accès aux enroulements d\'un rotor bobiné')],
               'Le stator est l\'équivalent du primaire d\'un transformateur, le rotor celui d\'un secondaire en court-circuit.'))
B.append(mcq('Comment inverse-t-on le sens de rotation d\'une MAS triphasée ?', ['en permutant deux phases d\'alimentation', 'en inversant le rotor', 'en changeant la fréquence', 'c\'est impossible'], 0, 'Permuter deux phases inverse la séquence, donc le sens du champ tournant.'))

# ============================================================ 2. Glissement
B.append(head_sec(2, 's2', 'Le glissement', 'définir s et f<sub>r</sub>, et reconnaître les modes de fonctionnement.',
                  'calculer s et f<sub>r</sub> à partir de la plaque, et déduire le nombre de pôles d\'une vitesse nominale.', 2))
B.append(mcq('Une plaque indique 1170 tr/min à 60 Hz. Combien de pôles a ce moteur ?', ['4', '6', '8', '2'], 1,
             'La vitesse nominale est juste sous une vitesse de synchronisme possible : 1200 tr/min, soit 6 pôles. Le ' + GLI + ' vaut 30/1200 = 2.5 %.', first=True))
B.append('<p>Le rotor est entraîné par le champ, mais ne peut pas l\'atteindre : à la même vitesse, il ne verrait plus de variation de flux, donc plus de courant induit, donc plus de couple. L\'écart relatif est le glissement s. Le rotor « voit » le champ défiler à n<sub>s</sub> − n : ses courants ont la fréquence f<sub>r</sub> = s f, de l\'ordre du hertz.</p>')
B.append(formule('s = (ns − n)/ns        n = (1 − s) ns        ngl = ns − n  (vitesse de glissement)\nfr = s f'))
B.append(duo('<b>Modes</b><br>0 &lt; s &lt; 1 : moteur. s = 1 : démarrage (rotor arrêté). s &lt; 0 : génératrice (entraînée au-dessus de n<sub>s</sub>). s &gt; 1 : frein (entraînée à l\'envers).',
             '<b>Ordres de grandeur</b><br>s nominal : 1 à 5 % (gros moteurs : moins de 1 %). f<sub>r</sub> nominale : 0.5 à 3 Hz, d\'où des pertes fer du rotor négligeables.'))
B.append(fillq('Moteur 460 V, 60 Hz, 1746 tr/min.', [('n<sub>s</sub> (tr/min)', '1800', 0.001), ('s', '0.03', 0.01), ('f<sub>r</sub> (Hz)', '1.8', 0.01)],
               'n<sub>s</sub> = 1800 (4 pôles) ; s = 54/1800 = 0.030 ; f<sub>r</sub> = 0.03 × 60 = 1.8 Hz.'))
B.append(grid('Dans quel mode fonctionne la machine ?', ['Moteur', 'Génératrice', 'Frein'], [('n = 1764 tr/min, n<sub>s</sub> = 1800', 0), ('n = 1836 tr/min, n<sub>s</sub> = 1800', 1), ('n = −200 tr/min, n<sub>s</sub> = 1800', 2), ('s = 0.04', 0)],
              's = (1800 − 1836)/1800 = −0.02 &lt; 0 : génératrice. s = 2000/1800 &gt; 1 : la machine est entraînée contre le champ, elle freine.'))

# ============================================================ 3. Bilan de puissance
B.append(head_sec(3, 's3', 'Le bilan de puissance', 'suivre la puissance du réseau à l\'arbre et calculer toutes les pertes.',
                  'faire le bilan complet à partir de la plaque (V, I, FP, n), de ' + RLL + ' et des pertes fer et mécaniques.', 3))
B.append(mcq('Un moteur reçoit 20 kW à travers l\'' + ENT + ' et tourne avec s = 5 %. Combien de watts sont perdus en chaleur dans le rotor ?', ['50 W', '1000 W', '5 % de la puissance utile', 'aucun'], 1,
             'p<sub>jr</sub> = s P<sub>tr</sub> = 0.05 × 20 000 = 1000 W. C\'est la relation la plus utile du chapitre.', first=True))
B.append('<div class="diagram"><div class="blk">P<sub>a</sub><br><small>√3 V<sub>L</sub>I<sub>L</sub> cos φ</small></div><span class="arrow">→</span>'
         '<div class="blk">− p<sub>js</sub> − p<sub>fer</sub><br><small>stator</small></div><span class="arrow">→</span><div class="blk hl">P<sub>tr</sub><br><small>entrefer</small></div><span class="arrow">→</span>'
         '<div class="blk">− p<sub>jr</sub> = s P<sub>tr</sub><br><small>rotor</small></div><span class="arrow">→</span><div class="blk">P<sub>em</sub><br><small>(1 − s) P<sub>tr</sub></small></div><span class="arrow">→</span>'
         '<div class="blk">− p<sub>méc</sub><br><small>frottements</small></div><span class="arrow">→</span><div class="blk hl">P<sub>u</sub></div></div>')
B.append(formule('Pa = √3 VL IL cos φ\npjs = 3 R1 I² = 1.5 RLL IL²          (R1 = RLL/2, étoile équivalente)\nPtr = Pa − pjs − pfer\npjr = s Ptr      Pem = (1 − s) Ptr      Pu = Pem − pméc      η = Pu/Pa\nTem = Ptr/ωs = Pem/ω        Tu = Pu/ω        (ω = 2πn/60)'))
B.append(examen('Dans l\'examen formatif, les pertes fer et mécaniques sont données et R<sub>LL</sub> est mesurée entre deux bornes : p<sub>js</sub> = 1.5 R<sub>LL</sub> I<sub>L</sub>², quel que soit le couplage réel. T<sub>em</sub> se calcule avec ω<sub>s</sub> (vitesse du champ), T<sub>u</sub> avec ω (vitesse du rotor) : ne les mélange pas.'))
B.append(sim('mas', 'bilan de puissance et couple', 'Moteur fictif 460 V, 60 Hz, 4 pôles (R₁ = 0.3 Ω, R₂′ = 0.35 Ω, Xéq = 2 Ω, X<sub>m</sub> = 30 Ω par phase, p<sub>fer</sub> = 400 W, p<sub>méc</sub> = 250 W). Règle la vitesse ; la barre colorée montre où va P<sub>a</sub>.',
             [slider('n', 'vitesse n (tr/min)', 0, 1799, 1, 1750), select('f', 'fréquence (V/f constant)', ['60', '50', '40', '30'], '60')],
             {'f': 60, 'vl': 460, 'p': 4, 'r1': 0.3, 'r2': 0.35, 'xeq': 2.0, 'xm': 30, 'pfer': 400, 'pmec': 250},
             'descends de 1790 à 1600 tr/min : la part orange (rotor) grandit comme s et le rendement chute. À 0 tr/min (démarrage), toute P<sub>tr</sub> part en chaleur dans le rotor.'))
VL, IL, fp, n, RL, pf, pm = 575.0, 30.0, 0.84, 1164.0, 0.6, 450.0, 280.0
ns = 1200
s = (ns - n) / ns
Pa = R3 * VL * IL * fp
pjs = 1.5 * RL * IL ** 2
Ptr = Pa - pjs - pf
Pu = (1 - s) * Ptr - pm
B.append(fillq('Moteur 575 V, 6 pôles, 60 Hz : I<sub>L</sub> = 30 A, FP 0.84, n = 1164 tr/min, R<sub>LL</sub> = 0.6 Ω, p<sub>fer</sub> = 450 W, p<sub>méc</sub> = 280 W.', [
    ('P<sub>a</sub> (W)', ans(Pa, 0), 0.005), ('P<sub>tr</sub> (W)', ans(Ptr, 0), 0.005), ('p<sub>jr</sub> (W)', ans(s * Ptr, 0), 0.01), ('P<sub>u</sub> (W)', ans(Pu, 0), 0.005), ('η (%)', ans(Pu / Pa * 100, 2), 0.005)],
    'P<sub>a</sub> = √3 × 575 × 30 × 0.84 = %s W ; p<sub>js</sub> = 1.5 × 0.6 × 900 = 810 W ; P<sub>tr</sub> = %s W ; s = 36/1200 = 0.03 ; p<sub>jr</sub> = %s W ; P<sub>em</sub> = %s W ; P<sub>u</sub> = %s W ; η = %s %%.'
    % (fx(Pa, 0), fx(Ptr, 0), fx(s * Ptr, 0), fx((1 - s) * Ptr, 0), fx(Pu, 0), fx(Pu / Pa * 100, 2))))
B.append(order('Remets le bilan dans l\'ordre, du réseau à l\'arbre.', ['P<sub>a</sub> = √3 V<sub>L</sub>I<sub>L</sub> cos φ', 'P<sub>tr</sub> = P<sub>a</sub> − p<sub>js</sub> − p<sub>fer</sub>', 'p<sub>jr</sub> = s P<sub>tr</sub>', 'P<sub>em</sub> = (1 − s) P<sub>tr</sub>', 'P<sub>u</sub> = P<sub>em</sub> − p<sub>méc</sub>'],
               'Tout ce qui se perd dans le stator est retiré avant l\'entrefer.', ['p<sub>jr</sub> = s P<sub>a</sub>']))
B.append(mcq('Pourquoi néglige-t-on les pertes fer du rotor ?', ['parce que f<sub>r</sub> = s f est très faible', 'parce que le rotor n\'a pas de fer', 'parce qu\'elles sont comptées dans p<sub>méc</sub>', 'parce que le rotor est en cuivre'], 0, 'Les pertes fer croissent avec la fréquence ; à 1 ou 2 Hz, elles sont minuscules.'))

# ============================================================ 4. Schéma équivalent et essais
V0, I0, P0 = 460.0, 8.5, 900.0
R1e = 0.30 / 2
S0 = R3 * V0 * I0
Q0 = math.sqrt(S0 ** 2 - P0 ** 2)
Xm = (V0 / R3) ** 2 / (Q0 / 3)
prot = P0 - 3 * R1e * I0 ** 2
Vb, Ib, Pb = 85.0, 40.0, 2400.0
Zb = Vb / R3 / Ib
Rb = Pb / (3 * Ib ** 2)
Xb = math.sqrt(Zb ** 2 - Rb ** 2)
B.append(head_sec(4, 's4', 'Le schéma équivalent et les essais', 'représenter la MAS par un circuit par phase et en mesurer les paramètres.',
                  'tirer X<sub>m</sub>, Réq, Xéq et R₂′ de l\'essai à vide et de l\'essai à rotor bloqué.', 3))
B.append(mcq('Dans le schéma équivalent, la charge mécanique du moteur est représentée par…', ['une résistance R₂′(1 − s)/s', 'une inductance variable', 'la réactance magnétisante', 'une source de tension'], 0,
             'R₂′/s = R₂′ + R₂′(1 − s)/s. Le premier terme dissipe p<sub>jr</sub>, le second « consomme » la puissance électromagnétique P<sub>em</sub>, qui devient mécanique.', first=True))
B.append('<p>Par phase (en étoile équivalente), le schéma <b>en L</b> du cours place la réactance magnétisante X<sub>m</sub> aux bornes, puis la branche série R₁ + jXéq + R₂′/s. Ce qui change avec la vitesse, c\'est seulement R₂′/s.</p>')
B.append(formule('I2′ = V / √((R1 + R2′/s)² + Xéq²)        (V = tension de phase)\nPtr = 3 I2′² R2′/s       pjr = 3 I2′² R2′       Pem = 3 I2′² R2′(1 − s)/s'))
B.append(duo('<b>Essai à vide</b> (tension nominale, rotor libre, s ≈ 0)<br>R₂′/s → ∞ : la branche série est quasi ouverte.' + eq('P0 = pfer + pméc + 3R1I0²\nXm ≈ V² / (Q0/3)   (V par phase)'),
             '<b>Essai à rotor bloqué</b> (s = 1, courant nominal, tension réduite)<br>X<sub>m</sub> négligeable devant la branche série.' + eq('Zéq = (Vcc/√3)/Icc   Réq = Pcc/(3Icc²)\nXéq = √(Zéq² − Réq²)   R2′ = Réq − R1')))
B.append(stepper('Moteur 460 V (étoile équivalente), R<sub>LL</sub> = 0.30 Ω. À vide : 460 V, 8.5 A, 900 W. Rotor bloqué : 85 V, 40 A, 2400 W.', [
    ('R₁', 'R₁ = R<sub>LL</sub>/2 = 0.15 Ω.'),
    ('Essai à vide', 'S₀ = √3 × 460 × 8.5 = %s VA ; Q₀ = √(S₀² − P₀²) = %s var ; X<sub>m</sub> = (460/√3)²/(Q₀/3) = %s Ω. Pertes rotationnelles p<sub>fer</sub> + p<sub>méc</sub> = 900 − 3 × 0.15 × 8.5² = %s W.' % (fx(S0, 0), fx(Q0, 0), fx(Xm, 2), fx(prot, 1))),
    ('Essai à rotor bloqué', 'Zéq = (85/√3)/40 = %s Ω ; Réq = 2400/(3 × 1600) = %s Ω ; Xéq = %s Ω.' % (fx(Zb, 4), fx(Rb, 3), fx(Xb, 4))),
    ('R₂′', 'R₂′ = Réq − R₁ = %s Ω.' % fx(Rb - R1e, 3))]))
B.append(fillq('Même moteur.', [('X<sub>m</sub> (Ω)', ans(Xm, 2), 0.01), ('Xéq (Ω)', ans(Xb, 3), 0.01), ('R₂′ (Ω)', ans(Rb - R1e, 3), 0.01)], 'Voir le pas à pas : tension de phase, puissances divisées par 3.'))
B.append(sort('Quel essai donne quoi ?', ['Essai à vide', 'Essai à rotor bloqué'], [('X<sub>m</sub>', 0), ('pertes fer + mécaniques', 0), ('Réq', 1), ('Xéq', 1), ('R₂′ (avec R₁)', 1)],
              'Comme pour le transformateur : à vide la branche parallèle, rotor bloqué (court-circuit) la branche série.'))

# ============================================================ 5. Démarrage
Vp = 460 / R3
Id = Vp / abs(complex(0.15 + 0.35, 1.12))
B.append(head_sec(5, 's5', 'Le démarrage', 'calculer le courant et le couple de démarrage, et comparer les méthodes pour les réduire.',
                  'calculer I<sub>d</sub> et T<sub>d</sub> avec s = 1, et leur valeur en étoile-triangle ou sous tension réduite.', 3))
B.append(mcq('Au démarrage direct, un moteur absorbe typiquement…', ['son courant nominal', '5 à 8 fois son courant nominal', 'la moitié de son courant nominal', 'aucun courant'], 1,
             'À s = 1, R₂′/s est minimale : seule la petite impédance série limite le courant. D\'où les creux de tension sur le réseau et les méthodes de démarrage.', first=True))
B.append(formule('s = 1 :   Id = V / √((R1 + R2′)² + Xéq²)        (V par phase, Xm négligée)\nTd = 3 Id² R2′ / ωs\nÉtoile-triangle : IL et Td ÷ 3     Tension réduite k·V : I × k, T × k²\nAutotransformateur k : courant réseau × k², T × k²'))
B.append(duo('<b>Méthodes</b><br>Direct (petits moteurs), étoile-triangle (moteur prévu pour fonctionner en triangle), autotransformateur, démarreur électronique, variateur de fréquence, résistances rotoriques (rotor bobiné : augmente T<sub>d</sub> et réduit I<sub>d</sub>).',
             '<b>Le compromis</b><br>Réduire la tension réduit le courant, mais le couple chute comme V² : il doit rester supérieur au couple résistant de la charge, sinon le moteur ne démarre pas.'))
B.append(fillq('Moteur de la section 4 (V = 265.6 V par phase, R₁ = 0.15, R₂′ = 0.35, Xéq = 1.12 Ω), 4 pôles, 60 Hz.', [
    ('I<sub>d</sub> direct (A)', ans(Id, 1), 0.01), ('T<sub>d</sub> direct (N·m)', ans(3 * Id ** 2 * 0.35 / (2 * math.pi * 30), 1), 0.01), ('T<sub>d</sub> en étoile-triangle (N·m)', ans(Id ** 2 * 0.35 / (2 * math.pi * 30), 1), 0.01)],
    'I<sub>d</sub> = 265.6/|0.5 + j1.12| = 265.6/1.2265 = %s A ; T<sub>d</sub> = 3 × %s² × 0.35/188.5 = %s N·m ; en étoile-triangle, ÷ 3.' % (fx(Id, 1), fx(Id, 1), fx(3 * Id ** 2 * 0.35 / (2 * math.pi * 30), 1))))
B.append(mcq('Le réseau chute à 85 % de sa tension pendant un démarrage direct. Le couple de démarrage devient…', ['85 % de sa valeur', '72 % de sa valeur', '100 %', '92 %'], 1, 'T ∝ V² : 0.85² = 0.7225.'))
B.append(grid('L\'effet sur le démarrage d\'une augmentation de la résistance rotorique (rotor bobiné) ?', ['augmente', 'diminue'], [('courant de démarrage', 1), ('couple de démarrage (tant que R₂′ reste modérée)', 0), ('rendement en marche normale si on la laisse', 1)],
              'Plus de R₂′ limite le courant et rapproche le couple maximal de s = 1. On retire les résistances une fois lancé, sinon p<sub>jr</sub> = sP<sub>tr</sub> reste élevé.'))

# ============================================================ 6. Couple-vitesse et V/f
R1, R2, Xe, Vph = 0.3, 0.35, 2.0, 460 / R3
smax = R2 / math.hypot(R1, Xe)
ws = 2 * math.pi * 30
Tmax = 3 * Vph ** 2 / (2 * ws * (R1 + math.hypot(R1, Xe)))
B.append(head_sec(6, 's6', 'Couple-vitesse et commande V/f', 'lire la caractéristique couple-vitesse et régler la vitesse par la fréquence.',
                  'calculer le couple à un glissement donné, le glissement du couple maximal, et la nouvelle vitesse en ' + VF + '.', 4))
B.append(mcq('Un variateur passe de 60 Hz à 45 Hz en gardant V/f constant, à couple de charge constant. La vitesse de glissement n<sub>s</sub> − n…', ['reste à peu près la même', 'diminue de 25 %', 'augmente de 25 %', 'devient nulle'], 0,
             'À V/f constant, le flux est constant et, dans la zone utile, le couple dépend de la vitesse de glissement. Même couple ⇒ même n<sub>s</sub> − n : la courbe glisse simplement vers la gauche.', first=True))
B.append(formule('T = 3 V² (R2′/s) / (ωs [(R1 + R2′/s)² + Xéq²])\ns_max = R2′ / √(R1² + Xéq²)         Tmax = 3V² / (2ωs [R1 + √(R1² + Xéq²)])   (indépendant de R2′)\nzone utile (s petit) :  T ≈ k s       V/f constant :  ngl = ns − n ≈ constant à couple donné'))
B.append('<p>La courbe part du couple de démarrage (s = 1), monte jusqu\'au couple maximal (décrochage), puis redescend presque en ligne droite jusqu\'à zéro au synchronisme. Le moteur fonctionne sur cette partie droite, stable : si la charge augmente, il ralentit un peu et produit plus de couple. Pour la MAS-075 du cours : T<sub>d</sub> = 4.51 N·m, T<sub>max</sub> = 9.44 N·m à 1407 tr/min, T<sub>n</sub> = 3.10 N·m.</p>')
B.append(box('tip', 'Image mentale', 'En V/f constant, toute la courbe couple-vitesse se décale horizontalement avec n<sub>s</sub>, comme une règle qu\'on fait glisser : la forme de la zone utile reste la même.'))
B.append(fillq('Moteur du simulateur (R₁ = 0.3, R₂′ = 0.35, Xéq = 2 Ω, 460 V, 4 pôles, 60 Hz).', [('s<sub>max</sub>', ans(smax, 4), 0.01), ('vitesse du couple maximal (tr/min)', ans(1800 * (1 - smax), 0), 0.01), ('T<sub>max</sub> (N·m)', ans(Tmax, 1), 0.01)],
               's<sub>max</sub> = 0.35/√(0.09 + 4) = %s ; n = 1800 × (1 − %s) = %s tr/min ; T<sub>max</sub> = 3 × 265.6²/(2 × 188.5 × (0.3 + 2.022)) = %s N·m.' % (fx(smax, 4), fx(smax, 4), fx(1800 * (1 - smax), 0), fx(Tmax, 1))))
B.append(fillq('Commande V/f : un moteur 4 pôles tourne à 1750 tr/min à 60 Hz. On passe à 40 Hz, même couple de charge.', [('nouvelle n<sub>s</sub> (tr/min)', '1200', 0.001), ('nouvelle vitesse (tr/min)', '1150', 0.002), ('tension si 460 V à 60 Hz (V)', ans(460 * 40 / 60, 1), 0.01)],
               'n<sub>gl</sub> = 50 tr/min reste constant : n = 1200 − 50 = 1150 tr/min. V = 460 × 40/60 = 306.7 V.'))
B.append(grid('Que fait le couple maximal si…', ['augmente', 'diminue', 'ne change pas'], [('la tension baisse (f constante)', 1), ('R₂′ augmente', 2), ('on réduit V et f dans la même proportion (fréquences moyennes)', 2)],
              'T<sub>max</sub> ∝ V² et ne dépend pas de R₂′ (seul s<sub>max</sub> en dépend). En V/f, il reste à peu près constant (sauf à très basse fréquence, où R₁ pèse).'))

# ============================================================ 7. Machine synchrone
B.append(head_sec(7, 's7', 'Aperçu : la machine synchrone', 'situer la machine synchrone par rapport à l\'asynchrone.',
                  'calculer la puissance d\'une machine synchrone avec l\'angle de charge.', 2))
B.append(mcq('Un alternateur à 2 pôles d\'une centrale tourne à quelle vitesse sur le réseau 60 Hz ?', ['exactement 3600 tr/min', 'un peu moins de 3600 tr/min', 'un peu plus de 3600 tr/min', 'ça dépend de la charge'], 0,
             'Une machine synchrone n\'a pas de glissement : son rotor (électroaimant alimenté en continu) tourne exactement à n<sub>s</sub>. La charge change l\'angle δ, pas la vitesse.', first=True))
B.append(formule('Ē0 = V̄ + jXs Ī          (alternateur, par phase)\nP = 3 V E0 sin δ / Xs     Pmax = 3 V E0 / Xs  (δ = 90°, limite de stabilité)'))
B.append('<p>Le rotor porte un enroulement d\'excitation alimenté en courant continu : il crée un champ fixe par rapport au rotor, qui « s\'accroche » au champ tournant du stator. En agissant sur l\'excitation (E₀), on règle aussi la puissance réactive : une machine surexcitée fournit des var.</p>')
Pd = 3 * 7967 * 9000 * math.sin(math.radians(25)) / 12
B.append(fillq('Alternateur couplé en étoile : V = 7967 V par phase, E₀ = 9000 V, X<sub>s</sub> = 12 Ω, δ = 25°.', [('P (MW)', ans(Pd / 1e6, 3), 0.01), ('P<sub>max</sub> (MW)', ans(3 * 7967 * 9000 / 12 / 1e6, 3), 0.01)],
               'P = 3 × 7967 × 9000 × sin 25°/12 = %s MW ; P<sub>max</sub> = %s MW à δ = 90°.' % (fx(Pd / 1e6, 3), fx(3 * 7967 * 9000 / 12 / 1e6, 3))))
B.append(match('Synchrone ou asynchrone ?', [('vitesse exactement n<sub>s</sub>', 'machine synchrone'), ('vitesse légèrement inférieure à n<sub>s</sub>', 'machine asynchrone'), ('rotor alimenté en continu', 'machine synchrone'), ('courants rotoriques induits', 'machine asynchrone')],
               'La différence tient au rotor : excité de l\'extérieur (synchrone) ou par induction (asynchrone).'))

# ============================================================ 8. Exercices format examen
VL, f, p, IL, fp, n = 460.0, 60.0, 4, 42.0, 0.86, 1755.0
RLLx, pfer, pmec = 0.36, 520.0, 380.0
R1x, R2x, Xx, Xmx = 0.18, 0.25, 1.3, 22.0
ns = 120 * f / p
s = (ns - n) / ns
fr = s * f
Pa = R3 * VL * IL * fp
pjs = 1.5 * RLLx * IL ** 2
Ptr = Pa - pjs - pfer
pjr = s * Ptr
Pem = Ptr - pjr
Pu = Pem - pmec
eta = Pu / Pa
ws = 2 * math.pi * ns / 60
w = 2 * math.pi * n / 60
Tem, Tu = Ptr / ws, Pu / w
V = VL / R3
Idm = V / math.hypot(R1x + R2x, Xx)
Td = 3 * Idm ** 2 * R2x / ws
ngl = ns - n
n50 = 120 * 50 / p - ngl
B.append(head_sec(8, 's8', 'Exercices au format de l\'examen', 't\'entraîner dans les conditions de l\'examen.', 'faire la partie B en 30 minutes.', 4))
B.append('<h3>Partie A : choix multiples (style Moodle)</h3>')
B.append(mcq('Un moteur à 6 pôles alimenté en 50 Hz tourne à 960 tr/min. Son glissement vaut…', ['4 %', '2 %', '20 %', '0.4 %'], 0, 'n<sub>s</sub> = 1000 tr/min ; s = 40/1000 = 0.04.', label='A1'))
B.append(mcq('P<sub>tr</sub> = 10 kW et s = 0.02. P<sub>em</sub> vaut…', ['9.8 kW', '10.2 kW', '200 W', '9.98 kW'], 0, 'P<sub>em</sub> = (1 − s) P<sub>tr</sub> = 9.8 kW.', label='A2'))
B.append(mcq('L\'essai à rotor bloqué permet de mesurer…', ['Réq et Xéq', 'X<sub>m</sub>', 'les pertes mécaniques', 'le glissement nominal'], 0, 'À s = 1, X<sub>m</sub> est négligeable devant la branche série.', label='A3'))
B.append(mcq('En démarrage étoile-triangle, le couple de démarrage est…', ['divisé par 3', 'divisé par √3', 'inchangé', 'multiplié par 3'], 0, 'Chaque enroulement reçoit V/√3 : couple × 1/3.', label='A4'))
B.append('<h3>Partie B : problème (25 points, maximum 30 minutes)</h3>')
B.append('<div class="q"><h4>Énoncé</h4><div class="timer" data-min="30"></div><div class="data">'
         '<p>Un moteur asynchrone triphasé a une plaque : 460 V, 60 Hz, 4 pôles, 42 A, FP 0.86, 1755 tr/min.</p>'
         '<p>Résistance mesurée entre deux bornes du stator : R<sub>LL</sub> = 0.36 Ω. Pertes fer : 520 W. Pertes mécaniques : 380 W.</p>'
         '<p>Schéma équivalent en L par phase (étoile équivalente) : R₁ = 0.18 Ω, R₂′ = 0.25 Ω, Xéq = 1.3 Ω, X<sub>m</sub> = 22 Ω.</p></div></div>')
B.append(partie('a', 3, '<p>Calcule la vitesse de synchronisme, le glissement nominal et la fréquence des courants rotoriques.</p>',
                eq('ns = 120 × 60/4 = 1800 tr/min\ns = (1800 − 1755)/1800 = %s\nfr = s f = %s Hz' % (fx(s, 4), fx(fr, 2))),
                [('n<sub>s</sub> (tr/min)', ans(ns, 0), 0.001), ('s', ans(s, 4), 0.01), ('f<sub>r</sub> (Hz)', ans(fr, 2), 0.01)], 'La plaque donne la vitesse nominale ; n<sub>s</sub> vient du nombre de pôles.'))
B.append(partie('b', 5, '<p>Calcule la puissance absorbée, les pertes Joule au stator et la puissance transmise au rotor.</p>',
                eq('Pa = √3 × 460 × 42 × 0.86 = %s W\npjs = 1.5 × 0.36 × 42² = %s W\nPtr = Pa − pjs − pfer = %s W' % (fx(Pa, 0), fx(pjs, 1), fx(Ptr, 0))),
                [('P<sub>a</sub> (W)', ans(Pa, 0), 0.005), ('p<sub>js</sub> (W)', ans(pjs, 1), 0.01), ('P<sub>tr</sub> (W)', ans(Ptr, 0), 0.005)],
                'p<sub>js</sub> = 3R₁I² avec R₁ = R<sub>LL</sub>/2, d\'où 1.5 R<sub>LL</sub>I<sub>L</sub>².', 'R<sub>LL</sub> est entre deux bornes : par phase équivalente, R₁ = R<sub>LL</sub>/2.'))
B.append(partie('c', 6, '<p>Calcule p<sub>jr</sub>, P<sub>em</sub>, P<sub>u</sub> et le rendement.</p>',
                eq('pjr = s Ptr = %s W\nPem = (1 − s) Ptr = %s W\nPu = Pem − pméc = %s W\nη = Pu/Pa = %s %%' % (fx(pjr, 1), fx(Pem, 0), fx(Pu, 0), fx(eta * 100, 2))),
                [('p<sub>jr</sub> (W)', ans(pjr, 1), 0.01), ('P<sub>em</sub> (W)', ans(Pem, 0), 0.005), ('P<sub>u</sub> (W)', ans(Pu, 0), 0.005), ('η (%)', ans(eta * 100, 2), 0.005)],
                'Les pertes du rotor sont une fraction s de ce qui traverse l\'entrefer.'))
B.append(partie('d', 3, '<p>Calcule le couple électromagnétique et le couple utile.</p>',
                eq('ωs = 2π × 1800/60 = %s rad/s    ω = 2π × 1755/60 = %s rad/s\nTem = Ptr/ωs = %s N·m\nTu = Pu/ω = %s N·m' % (fx(ws, 2), fx(w, 2), fx(Tem, 2), fx(Tu, 2))),
                [('T<sub>em</sub> (N·m)', ans(Tem, 2), 0.005), ('T<sub>u</sub> (N·m)', ans(Tu, 2), 0.005)], 'T<sub>em</sub> avec la vitesse du champ, T<sub>u</sub> avec celle de l\'arbre.'))
B.append(partie('e', 5, '<p>Avec le schéma équivalent, calcule le courant de démarrage direct (X<sub>m</sub> négligée), le couple de démarrage et le rapport T<sub>d</sub>/T<sub>u</sub>.</p>',
                eq('V = 460/√3 = %s V\nId = V/√((0.18 + 0.25)² + 1.3²) = %s A  (%s × In)\nTd = 3 Id² R2′/ωs = %s N·m\nTd/Tu = %s' % (fx(V, 1), fx(Idm, 1), fx(Idm / IL, 2), fx(Td, 1), fx(Td / Tu, 3))),
                [('I<sub>d</sub> (A)', ans(Idm, 1), 0.01), ('T<sub>d</sub> (N·m)', ans(Td, 1), 0.01), ('T<sub>d</sub>/T<sub>u</sub>', ans(Td / Tu, 3), 0.01)],
                'Au démarrage s = 1 : R₂′/s = R₂′, la branche série est minimale et le courant est grand. Le couple vient de la puissance transmise, P<sub>tr</sub> = 3I²R₂′.', 'Pose s = 1 dans le schéma : seule la branche série compte.'))
B.append(partie('f', 3, '<p>Le moteur est alimenté par un variateur à V/f constant à 50 Hz, avec le même couple de charge. Calcule la tension d\'alimentation et la nouvelle vitesse.</p>',
                eq('V = 460 × 50/60 = %s V\nns = 1500 tr/min    ngl = 1800 − 1755 = 45 tr/min (constant)\nn = 1500 − 45 = %s tr/min' % (fx(460 * 50 / 60, 1), fx(n50, 0))),
                [('V (V)', ans(460 * 50 / 60, 1), 0.01), ('n (tr/min)', ans(n50, 0), 0.002)], 'À V/f constant et couple constant, la vitesse de glissement ne change pas.'))
B.append('<p>Ensuite, fais le problème 4 de <a href="%s#p4">l\'examen formatif corrigé</a>.</p>' % EXAM)

# ============================================================ 9-11
B.append(head_sec(9, 's9', 'Questions à réponse courte (2 ou 3 phrases)', 'expliquer avec tes mots.', 'justifier sans tes notes.', 3))
B.append(write('Pourquoi un moteur asynchrone ne peut-il pas atteindre la vitesse de synchronisme par lui-même ?',
               'Au synchronisme, le rotor tournerait à la vitesse du champ : il ne verrait plus de flux variable, donc aucune f.é.m. ni courant induit, donc aucun couple. Les frottements le ralentiraient aussitôt ; il se stabilise un peu en dessous, au glissement qui produit le couple demandé.', 'C1'))
B.append(write('Pourquoi garde-t-on le rapport V/f constant quand on réduit la fréquence ?',
               'Le flux est proportionnel à V/f (Boucherot). Réduire f sans réduire V ferait saturer le fer et exploser le courant magnétisant ; garder V/f constant garde le flux, donc le couple disponible, au même niveau.', 'C2'))
B.append(head_sec(10, 's10', 'Pour ta feuille de notes', 'les formules à recopier.', 'savoir quand utiliser chacune.', 1))
B.append(feuille(['ns = 120 f/p (p total)   ωs = 2π ns/60   s = (ns − n)/ns   fr = s f   n = (1 − s) ns',
                  'Pa = √3 VL IL cos φ   pjs = 1.5 RLL IL² = 3 R1 I²   Ptr = Pa − pjs − pfer',
                  'pjr = s Ptr   Pem = (1 − s) Ptr   Pu = Pem − pméc   η = Pu/Pa',
                  'Tem = Ptr/ωs = Pem/ω   Tu = Pu/ω',
                  'Schéma en L : I2′ = V/√((R1 + R2′/s)² + Xéq²)   (V par phase)',
                  'Vide : Xm = V²/(Q0/3)   Rotor bloqué : Zéq = (Vcc/√3)/Icc   Réq = Pcc/(3Icc²)   R2′ = Réq − R1',
                  'Démarrage (s = 1) : Id = V/√((R1 + R2′)² + Xéq²)   Td = 3 Id² R2′/ωs   Y-Δ : ÷ 3',
                  's_max = R2′/√(R1² + Xéq²)   V/f constant : ngl constant',
                  'Synchrone : P = 3 V E0 sin δ / Xs']))
B.append(head_sec(11, 's11', 'Liste de contrôle', 'faire le bilan.', 'cocher honnêtement.', 1))
B.append(checklist('c7_', ['Je calcule n<sub>s</sub>, s et f<sub>r</sub>, et je déduis le nombre de pôles d\'une plaque.', 'Je fais le bilan de puissance complet avec R<sub>LL</sub>.',
                           'Je distingue T<sub>em</sub> (ω<sub>s</sub>) et T<sub>u</sub> (ω).', 'Je dessine le schéma en L et j\'explique R₂′/s.',
                           'J\'exploite l\'essai à vide et l\'essai à rotor bloqué.', 'Je calcule I<sub>d</sub> et T<sub>d</sub>, et l\'effet de l\'étoile-triangle ou d\'une tension réduite.',
                           'Je trouve la nouvelle vitesse en commande V/f.', 'Je calcule la puissance d\'une machine synchrone avec δ.']))
B.append(lexique([('f<sub>r</sub>', 'fréquence des courants rotoriques'), ('MAS', 'machine asynchrone'), ('n, n<sub>s</sub>, n<sub>gl</sub>', 'vitesse du rotor, de synchronisme, de glissement'), ('p', 'nombre total de pôles'),
                  ('P<sub>a</sub>, P<sub>tr</sub>, P<sub>em</sub>, P<sub>u</sub>', 'puissances absorbée, transmise, électromagnétique, utile'), ('p<sub>js</sub>, p<sub>jr</sub>, p<sub>fer</sub>, p<sub>méc</sub>', 'pertes Joule stator et rotor, fer, mécaniques'),
                  ('R<sub>LL</sub>', 'résistance entre deux bornes du stator'), ('R₁, R₂′, Xéq, X<sub>m</sub>', 'paramètres du schéma en L par phase'), ('s', 'glissement'),
                  ('T<sub>em</sub>, T<sub>u</sub>, T<sub>d</sub>, T<sub>max</sub>', 'couples électromagnétique, utile, de démarrage, maximal'), ('V/f', 'commande à flux constant'),
                  ('ω, ω<sub>s</sub>', 'vitesses angulaires du rotor et du champ (rad/s)'), ('E₀, X<sub>s</sub>, δ', 'f.é.m. interne, réactance synchrone, angle de charge')],
                 [('entrefer', 'espace d\'air entre stator et rotor'), ('glissement', 'retard relatif du rotor sur le champ'), ('rotor à cage', 'barres court-circuitées par deux anneaux'),
                  ('champ tournant', 'champ d\'amplitude constante créé par trois enroulements décalés de 120°'), ('décrochage', 'dépassement du couple maximal : le moteur cale')]))

build(7, '\n'.join(B), 'ele3400-notes7')
