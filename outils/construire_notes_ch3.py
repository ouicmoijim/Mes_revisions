#!/usr/bin/env python3
"""Notes de cours interactives, chapitre 3 : transformateur monophasé (d'après Chapitre 3.pdf du professeur)."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes_commun import *  # noqa

B = []
HT = vt('HT', 'haute tension : le côté du transformateur qui a le plus de spires')
BT = vt('BT', 'basse tension : le côté qui a le moins de spires')
FMM = vt('f.m.m.', 'force magnétomotrice ℱ = N I, en ampères-tours (A·t) : ce qui « pousse » le flux dans un circuit magnétique')
FP = vt('FP', 'facteur de puissance cos φ = P/S ; AR = arrière (inductif), AV = avant (capacitif)')
UCC = vt('u<sub>cc</sub>', 'tension de court-circuit en pourcentage de la tension nominale : V<sub>cc</sub>/V<sub>n</sub>', label='ucc')
PU = vt('p.u.', 'per unit (« par unité ») : une grandeur divisée par sa valeur de base', label='p.u.')
REL = vt('réluctance', 'opposition d\'un circuit magnétique au passage du flux : ℛ = ℓ/(μ₀μ<sub>r</sub>S), en A·t/Wb', True)
FUITE = vt('flux de fuite', 'partie du flux qui n\'embrasse qu\'un seul enroulement ; il se modélise par une réactance série', True)
KAPP = vt('schéma de Kapp', 'schéma équivalent simplifié : branche magnétisante aux bornes d\'entrée, impédances série regroupées en Réq + jXéq', True)

B.append(entete(3, 'Transformateur monophasé', '≈ 2 h 30',
    'Le transformateur change le niveau de tension d\'un réseau alternatif presque sans pertes (rendement de 97 à 99 %). Il permet de transporter l\'énergie en haute tension (peu de pertes en ligne) et de l\'utiliser en basse tension. Ce chapitre construit son modèle électrique et montre comment mesurer ses paramètres.',
    'Le chapitre 3 commence par les circuits magnétiques (la base du transformateur et des machines). Le modèle du transformateur monophasé sert ensuite tel quel au chapitre 8 (un transformateur triphasé = trois monophasés) et, presque tel quel, pour la machine asynchrone (ch. 7). L\'aide-mémoire de l\'examen couvre la section 5 (transformateur monophasé).',
    'Un problème complet (20 points dans l\'examen formatif) : rapport m, courants nominaux, paramètres du schéma tirés des <b>deux essais</b> et ramenés d\'un côté à l\'autre, tension à appliquer au primaire et <b>régulation</b> pour une charge donnée, <b>rendement</b> en charge, charge optimale et rendement maximal.',
    [('s1', 'Le circuit magnétique'), ('s2', 'Le transformateur idéal'), ('s3', 'Le transformateur réel : schéma équivalent'), ('s4', 'Les essais à vide et en court-circuit'),
     ('s5', 'La régulation de tension'), ('s6', 'Pertes et rendement'), ('s7', 'Compléments : refroidissement, per-unit, autotransformateur'),
     ('s8', 'Exercices au format de l\'examen'), ('s9', 'Questions à réponse courte'), ('s10', 'Pour ta feuille de notes'), ('s11', 'Liste de contrôle'), ('lexique', 'Lexique')]))

# ============================================================ 1. Circuit magnétique
mu0 = 4e-7 * math.pi
l, S, mur, N, I = 0.6, 25e-4, 2000, 400, 0.5
Rf = l / (mu0 * mur * S)
Phi = N * I / Rf
Re = 1e-3 / (mu0 * S)
Phi2 = N * I / (Rf + Re)
B.append(head_sec(1, 's1', 'Le circuit magnétique', 'relier courant, flux et tension dans un noyau de fer.',
                  'calculer la réluctance d\'un noyau, le flux créé par une bobine, et le flux maximal imposé par une tension (Boucherot).', 2))
B.append(mcq('Un noyau de fer de 60 cm de longueur moyenne contient une petite fente d\'air (un entrefer) de 1 mm. Lequel des deux « résiste » le plus au passage du flux ?',
             ['Le fer, car il est 600 fois plus long', 'L\'entrefer, malgré son millimètre', 'Les deux à peu près autant', 'Aucun : le flux ne dépend que du courant'], 1,
             'L\'air a une perméabilité relative de 1, le fer d\'environ 2000 ou plus. Un millimètre d\'air « coûte » autant que plusieurs mètres de fer : ici, 3.3 fois plus que les 60 cm de fer. C\'est pour ça que les noyaux de transformateurs sont fermés et soigneusement assemblés.', first=True))
B.append('<p>Une bobine de N spires parcourue par un courant I crée une ' + FMM + ' ℱ = N I. Dans un noyau de fer, presque tout le flux Φ reste canalisé dans le fer, comme un courant dans un fil. '
         'La relation entre ℱ et Φ est l\'équivalent magnétique de la loi d\'Ohm : la <b>loi de Hopkinson</b>, où la ' + REL + ' ℛ joue le rôle de la résistance.</p>')
B.append(formule('B = Φ / S          (densité de flux, en tesla T = Wb/m²)\nB = μ₀ μr H        (μ₀ = 4π × 10⁻⁷ H/m ; H en A/m)\nℱ = N I = ℛ Φ      (loi de Hopkinson)\nℛ = ℓ / (μ₀ μr S)  (réluctance en A·t/Wb ; en série elles s\'additionnent)'))
B.append(duo('<b>Analogie électrique</b><br>ℱ ↔ tension, Φ ↔ courant, ℛ ↔ résistance. Des tronçons en série (fer + entrefer) : on additionne les réluctances.',
             '<b>Saturation</b><br>μ<sub>r</sub> n\'est pas constant : au-delà d\'environ 1.2 à 1.5 T, le fer sature, μ<sub>r</sub> chute et le courant magnétisant explose. On dimensionne pour rester sous le coude.'))
B.append('<p>Dans un transformateur, ce n\'est pas le courant qui fixe le flux, mais la <b>tension appliquée</b>. La loi de Faraday donne, pour une tension sinusoïdale, la <b>formule de Boucherot</b> :</p>')
B.append(formule('V = 4.44 f N Φmax        donc   Bmax = V / (4.44 f N S)\n→ le flux maximal est proportionnel à V/f : alimenter un transfo 60 Hz en 50 Hz sous la même tension augmente Bmax de 20 %.'))
B.append('<p>Le fer alternativement aimanté dans un sens puis dans l\'autre dissipe des <b>pertes fer</b> : les pertes par <b>hystérésis</b> (proportionnelles à f) et par <b>courants de Foucault</b> (proportionnelles à f², réduites en feuilletant le noyau). À tension et fréquence fixes, elles sont <b>constantes</b>, quelle que soit la charge.</p>')
B.append(match('Relie chaque grandeur à son unité.', [('ℱ (force magnétomotrice)', 'A·t'), ('Φ (flux)', 'Wb'), ('B (densité de flux)', 'T'), ('H (champ magnétique)', 'A/m'), ('ℛ (réluctance)', 'A·t/Wb')],
               'ℱ = NI se compte en ampères-tours ; B = Φ/S, donc 1 T = 1 Wb/m² ; ℛ = ℱ/Φ en A·t/Wb.'))
B.append(fillq('Noyau : ℓ = 60 cm, S = 25 cm², μ<sub>r</sub> = 2000, bobine de 400 spires parcourue par 0.5 A.', [
    ('réluctance du fer ℛ (A·t/Wb)', ans(Rf, 0), 0.01), ('flux Φ (mWb)', ans(Phi * 1e3, 3), 0.01), ('flux avec un entrefer de 1 mm (mWb)', ans(Phi2 * 1e3, 3), 0.01)],
    'ℛ = 0.6/(4π×10⁻⁷ × 2000 × 25×10⁻⁴) = %s A·t/Wb. Φ = 200/ℛ = %s mWb (B = %s T). L\'entrefer ajoute ℛ<sub>e</sub> = 0.001/(4π×10⁻⁷ × 25×10⁻⁴) = %s A·t/Wb : le flux tombe à %s mWb.'
    % (fx(Rf, 0), fx(Phi * 1e3, 3), fx(Phi / S, 3), fx(Re, 0), fx(Phi2 * 1e3, 3))))
phim = 240 / (4.44 * 60 * 200)
B.append(fillq('Boucherot : un enroulement de 200 spires est alimenté sous 240 V, 60 Hz.', [('Φ<sub>max</sub> (mWb)', ans(phim * 1e3, 3), 0.01), ('B<sub>max</sub> (T) si S = 40 cm²', ans(phim / 40e-4, 3), 0.01)],
               'Φ<sub>max</sub> = 240/(4.44 × 60 × 200) = %s mWb ; B<sub>max</sub> = Φ<sub>max</sub>/S = %s T : sous le coude de saturation.' % (fx(phim * 1e3, 3), fx(phim / 40e-4, 3))))
B.append(grid('Vrai ou faux ?', ['Vrai', 'Faux'], [
    ('Doubler la fréquence à tension constante divise le flux maximal par 2.', 0),
    ('Les pertes par courants de Foucault augmentent avec le carré de la fréquence.', 0),
    ('Les pertes fer d\'un transformateur augmentent avec la charge.', 1),
    ('Feuilleter le noyau réduit surtout les pertes par hystérésis.', 1)],
    'Φ<sub>max</sub> ∝ V/f. Les pertes fer dépendent de B et de f, donc de la tension : elles sont constantes en charge. Le feuilletage coupe les boucles de courants de Foucault ; l\'hystérésis dépend surtout de la qualité du fer.'))

# ============================================================ 2. Transformateur idéal
B.append(head_sec(2, 's2', 'Le transformateur idéal', 'comprendre le rôle du rapport de transformation et savoir « ramener » une impédance.',
                  'calculer m, les courants et une impédance ramenée au primaire en moins de 2 minutes.', 2))
B.append(mcq('Un transformateur 2400/240 V alimente une charge qui tire 50 A au secondaire. Quel courant circule au primaire (transformateur idéal) ?',
             ['500 A', '50 A', '5 A', '0.5 A'], 2, 'La puissance apparente se conserve : 2400 × I₁ = 240 × 50, donc I₁ = 5 A. Le côté haute tension porte le petit courant.', first=True))
B.append('<p>Deux enroulements de N₁ et N₂ spires sont traversés par le <b>même flux</b>. Chaque spire voit la même tension, donc les tensions sont dans le rapport des spires. Sans pertes ni fuites, la puissance apparente se conserve, et les courants sont dans le rapport inverse. '
         'Le côté ' + HT + ' a le plus de spires, le côté ' + BT + ' le moins.</p>')
B.append(formule('m = N₁/N₂ = V₁/V₂ = I₂/I₁        (m > 1 : abaisseur)\nS₁ = V₁I₁ = V₂I₂ = S₂\nZ₂′ = m² Z₂      (impédance du secondaire « vue » du primaire)\nV₂′ = m V₂ ,  I₂′ = I₂/m'))
B.append('<p>Les <b>points</b> (bornes homologues) indiquent les bornes dont les tensions sont en phase. <b>Ramener</b> une grandeur au primaire, c\'est la multiplier par m (tension), la diviser par m (courant) ou la multiplier par m² (impédance) : on obtient un circuit sans transformateur, plus simple à résoudre. On peut aussi tout ramener au secondaire (diviser par m²).</p>')
B.append(box('trap', 'Piège', 'm² et non m pour les impédances : Z₂′ = V₂′/I₂′ = (mV₂)/(I₂/m) = m²Z₂. Et on ramène toujours <b>vers</b> le côté où l\'on veut faire le calcul.'))
z2 = 0.8
B.append(fillq('Transformateur 14 400 / 240 V alimentant une charge Z₂ = 0.8 Ω.', [('m', '60', 0.001), ('Z₂ ramenée au primaire (Ω)', ans(3600 * z2, 0), 0.01), ('I₁ (A) si V₁ = 14 400 V', ans(14400 / (3600 * z2), 3), 0.01)],
               'm = 14 400/240 = 60 ; Z₂′ = 60² × 0.8 = 2880 Ω ; I₁ = 14 400/2880 = 5 A (et I₂ = 240/0.8 = 300 A = 60 × 5).'))
B.append(mcq('On veut ramener au secondaire (BT) une résistance mesurée au primaire (HT) d\'un transformateur 7200/240 V. On la…', ['multiplie par 30', 'divise par 30', 'multiplie par 900', 'divise par 900'], 3,
             'm = 30. Aller de HT vers BT, c\'est faire l\'opération inverse de ramener au primaire : diviser par m² = 900.'))
B.append(sort('Classe chaque grandeur selon ce qui arrive quand on la ramène du secondaire au primaire (m = N₁/N₂).', ['× m', '÷ m', '× m²'],
              [('tension V₂', 0), ('courant I₂', 1), ('impédance Z₂', 2), ('résistance R₂', 2), ('réactance X₂', 2)],
              'Les tensions suivent les spires, les courants l\'inverse, et toute impédance (R, X ou Z) le carré.'))

# ============================================================ 3. Schéma équivalent
B.append(head_sec(3, 's3', 'Le transformateur réel : schéma équivalent', 'savoir d\'où vient chaque élément du schéma et pourquoi on peut le simplifier.',
                  'dessiner le schéma en T et le ' + KAPP + ', et dire quelle perte ou quel phénomène représente chaque élément.', 3))
B.append(mcq('Un transformateur réel alimenté à vide (rien au secondaire) absorbe-t-il un courant ?', ['Non, aucun courant sans charge', 'Oui, un petit courant pour magnétiser le noyau et couvrir les pertes fer', 'Oui, son courant nominal', 'Seulement au démarrage'], 1,
             'Il faut une f.m.m. pour créer le flux (courant magnétisant, quelques % de I<sub>n</sub>) et le fer dissipe des pertes : c\'est la branche magnétisante R<sub>fe</sub> // jX<sub>m</sub>.', first=True))
B.append('<p>On ajoute à l\'idéal quatre imperfections, chacune par un élément :</p>')
B.append(duo('<b>En série (côté courant de charge)</b><br>R₁, R₂ : résistance des fils, pertes cuivre (Joule).<br>X₁, X₂ : ' + FUITE + ' de chaque enroulement.',
             '<b>En parallèle (côté tension)</b><br>R<sub>fe</sub> : pertes fer (hystérésis + Foucault).<br>X<sub>m</sub> : réactance magnétisante, le courant qui crée le flux.'))
B.append('<p>En ramenant tout au primaire, on obtient le <b>schéma en T</b> : R₁ + jX₁, puis la branche R<sub>fe</sub> // jX<sub>m</sub>, puis R₂′ + jX₂′. Comme le courant magnétisant est petit (2 à 5 % de I<sub>n</sub>), on peut déplacer la branche magnétisante aux bornes d\'entrée : c\'est le ' + KAPP + '.</p>')
B.append(formule('Réq = R₁ + R₂′ = R₁ + m²R₂        Xéq = X₁ + X₂′ = X₁ + m²X₂\nZéq = Réq + jXéq\nZn = Vn² / Sn  (impédance nominale, sert de référence : Zéq ≈ 2 à 10 % de Zn)'))
B.append('<figure class="fig"><svg viewBox="0 0 560 170" width="560"><g stroke="#c9d1d9" stroke-width="2" fill="none"><path d="M30,40 H530 M30,140 H530"/><path d="M110,40 V60 M110,120 V140 M170,40 V60 M170,120 V140"/></g>'
         '<rect x="98" y="60" width="24" height="60" rx="4" fill="#171a21" stroke="#7ee787" stroke-width="2"/><rect x="158" y="60" width="24" height="60" rx="4" fill="#171a21" stroke="#7ee787" stroke-width="2"/>'
         '<rect x="250" y="28" width="70" height="24" rx="4" fill="#171a21" stroke="#f2cc60" stroke-width="2"/><rect x="360" y="28" width="70" height="24" rx="4" fill="#171a21" stroke="#f2cc60" stroke-width="2"/>'
         '<g font-size="13" fill="#e3e6eb" font-family="system-ui"><text x="92" y="95" text-anchor="end">Rfe</text><text x="188" y="95">jXm</text><text x="285" y="20" text-anchor="middle">Réq</text><text x="395" y="20" text-anchor="middle">jXéq</text>'
         '<text x="22" y="95" text-anchor="end">V̄₁</text><text x="540" y="95">V̄₂′</text><text x="280" y="160" text-anchor="middle" fill="#9aa4b2">schéma de Kapp ramené au primaire</text></g></svg>'
         '<div class="cap">Branche magnétisante en entrée, impédance série équivalente, charge ramenée Z₂′ = m²Z₂ à droite.</div></figure>')
B.append(sort('Où place-t-on chaque phénomène dans le schéma ?', ['Branche série', 'Branche parallèle (magnétisante)'],
              [('pertes Joule dans les enroulements', 0), ('flux de fuite', 0), ('pertes par hystérésis', 1), ('courant qui crée le flux principal', 1), ('pertes par courants de Foucault', 1)],
              'Tout ce qui dépend du courant de charge est en série ; tout ce qui dépend de la tension (donc du flux) est en parallèle.'))
B.append(mcq('Pourquoi a-t-on le droit de déplacer la branche magnétisante aux bornes d\'entrée (schéma de Kapp) ?', [
    'Parce que la chute de tension dans R₁ + jX₁ est faible : la tension aux bornes de la branche change à peine',
    'Parce que R<sub>fe</sub> et X<sub>m</sub> sont nulles', 'Parce que le courant magnétisant est égal au courant nominal', 'Parce que le transformateur est idéal'], 0,
    'La chute dans R₁ + jX₁ est de l\'ordre du pourcent : la branche magnétisante voit pratiquement V₁, qu\'elle soit avant ou après. L\'erreur est négligeable et le calcul devient beaucoup plus simple.'))
Zn = 2400 ** 2 / 50e3
B.append(fillq('Transformateur 50 kVA, 2400/240 V : R₁ = 0.75 Ω, R₂ = 0.0075 Ω, X₁ = 1.5 Ω, X₂ = 0.015 Ω.', [
    ('Réq ramenée au primaire (Ω)', '1.5', 0.01), ('Xéq ramenée au primaire (Ω)', '3', 0.01), ('Z<sub>n</sub> au primaire (Ω)', ans(Zn, 1), 0.01)],
    'm = 10 : R₂′ = 100 × 0.0075 = 0.75 Ω, donc Réq = 1.5 Ω ; X₂′ = 1.5 Ω, donc Xéq = 3 Ω. Z<sub>n</sub> = 2400²/50 000 = 115.2 Ω : Zéq = 3.35 Ω vaut environ 2.9 % de Z<sub>n</sub>.'))

# ============================================================ 4. Essais
S0, Vt, I0, P0 = 10e3, 240.0, 1.2, 60.0
cos0 = P0 / (Vt * I0)
Ife = I0 * cos0
Im = math.sqrt(I0 ** 2 - Ife ** 2)
Rfe, Xm = Vt ** 2 / P0, Vt / Im
Vcc, Icc, Pcc = 72.0, 4.17, 180.0
Zeq, Req = Vcc / Icc, Pcc / Icc ** 2
Xeq = math.sqrt(Zeq ** 2 - Req ** 2)
B.append(head_sec(4, 's4', 'Les essais à vide et en court-circuit', 'tirer les quatre paramètres du schéma de deux mesures (V, I, P).',
                  'calculer R<sub>fe</sub>, X<sub>m</sub>, Zéq, Réq, Xéq et ' + UCC + ' à partir des essais, puis les ramener du bon côté.', 3))
B.append(mcq('Pendant l\'essai en court-circuit, on court-circuite le secondaire et on monte la tension jusqu\'à faire circuler le courant nominal. Quelle tension faut-il, environ ?',
             ['La tension nominale', 'Environ la moitié de la tension nominale', 'Quelques pourcents de la tension nominale', 'Aucune : le courant circule seul'], 2,
             'Seule Zéq limite le courant, et elle vaut quelques pourcents de Z<sub>n</sub> : il suffit de 2 à 10 % de V<sub>n</sub>. À cette faible tension, le flux est faible et les pertes fer sont négligeables : P<sub>cc</sub> ≈ pertes cuivre.', first=True))
B.append(duo('<b>Essai à vide</b> (en général côté BT, à V<sub>n</sub>)<br>Secondaire ouvert : seule la branche magnétisante est alimentée. P₀ ≈ pertes fer.<br>'
             + eq('cos φ₀ = P₀/(V₀I₀)\nI_fe = I₀ cos φ₀    Im = I₀ sin φ₀\nRfe = V₀²/P₀       Xm = V₀/Im'),
             '<b>Essai en court-circuit</b> (en général côté HT, à I<sub>n</sub>)<br>Secondaire court-circuité : seule la branche série compte. P<sub>cc</sub> ≈ pertes cuivre nominales.<br>'
             + eq('Zéq = Vcc/Icc   Réq = Pcc/Icc²\nXéq = √(Zéq² − Réq²)\nucc = Vcc/Vn  (en %)')))
B.append(examen('Les paramètres sont <b>du côté où l\'essai a été fait</b>. L\'essai à vide se fait presque toujours côté BT (tension plus facile à fournir), l\'essai en court-circuit côté HT (courant plus faible). '
                'Avant de combiner les deux dans un même schéma, ramène-les du même côté avec m². C\'est la question qui coûte le plus de points quand on l\'oublie.'))
B.append(stepper('Exemple 3.7 du cours : transformateur 100 kVA, 25 kV / 600 V. Essai à vide (BT) : 600 V, 2.5 A, 450 W. Essai en court-circuit (HT) : 1250 V, 4 A, 1400 W.', [
    ('1. Essai à vide : facteur de puissance', 'cos φ₀ = 450/(600 × 2.5) = 0.30, donc I<sub>fe</sub> = 0.75 A et I<sub>m</sub> = 2.5 × 0.954 = 2.385 A.'),
    ('2. Branche magnétisante côté BT', 'R<sub>fe</sub> = 600²/450 = 800 Ω ; X<sub>m</sub> = 600/2.385 = 251.6 Ω.'),
    ('3. Essai en court-circuit côté HT', 'Zéq = 1250/4 = 312.5 Ω ; Réq = 1400/4² = 87.5 Ω ; Xéq = √(312.5² − 87.5²) = 300 Ω.'),
    ('4. Tension de court-circuit', 'u<sub>cc</sub> = 1250/25 000 = 5 %. On peut vérifier : Z<sub>n</sub> = 25 000²/100 000 = 6250 Ω et 312.5/6250 = 5 %.'),
    ('5. Tout du même côté', 'm = 41.67, m² = 1736 : ramenée côté HT, R<sub>fe</sub>′ = 1.389 MΩ et X<sub>m</sub>′ = 436.8 kΩ ; ou bien Réq côté BT = 87.5/1736 = 0.0504 Ω.')]))
B.append(fillq('Transformateur 10 kVA, 2400/240 V. Essai à vide (BT) : 240 V, 1.2 A, 60 W. Essai en court-circuit (HT) : 72 V, 4.17 A, 180 W.', [
    ('R<sub>fe</sub> côté BT (Ω)', ans(Rfe, 1), 0.01), ('X<sub>m</sub> côté BT (Ω)', ans(Xm, 2), 0.01), ('Réq côté HT (Ω)', ans(Req, 3), 0.01),
    ('Xéq côté HT (Ω)', ans(Xeq, 3), 0.01), ('u<sub>cc</sub> (%)', '3', 0.01), ('R<sub>fe</sub> ramenée côté HT (kΩ)', ans(Rfe * 100 / 1000, 2), 0.01)],
    'cos φ₀ = 60/288 = %s, I<sub>m</sub> = %s A, R<sub>fe</sub> = 240²/60 = 960 Ω, X<sub>m</sub> = 240/%s = %s Ω. Zéq = 72/4.17 = %s Ω, Réq = 180/4.17² = %s Ω, Xéq = %s Ω. u<sub>cc</sub> = 72/2400 = 3 %%. Côté HT : × m² = 100.'
    % (fx(cos0, 4), fx(Im, 4), fx(Im, 4), fx(Xm, 2), fx(Zeq, 3), fx(Req, 3), fx(Xeq, 3))))
B.append(order('Remets dans l\'ordre le traitement de l\'essai à vide.', ['calculer cos φ₀ = P₀/(V₀I₀)', 'séparer I₀ en I<sub>fe</sub> = I₀cos φ₀ et I<sub>m</sub> = I₀sin φ₀', 'R<sub>fe</sub> = V₀²/P₀ et X<sub>m</sub> = V₀/I<sub>m</sub>', 'ramener au côté voulu avec m²'],
               'On part des puissances pour trouver l\'angle, puis on sépare le courant en partie active (pertes fer) et réactive (magnétisation).', ['X<sub>m</sub> = V₀/I₀']))

# ============================================================ 5. Régulation
B.append(head_sec(5, 's5', 'La régulation de tension', 'prévoir la tension en charge et la tension à appliquer au primaire.',
                  'calculer la régulation ε pour une charge et un ' + FP + ' donnés, et la tension V₁ nécessaire pour garder V₂ nominale.', 3))
B.append(mcq('Un transformateur alimente une charge <b>capacitive</b>. Sa tension secondaire en charge peut-elle être <b>supérieure</b> à sa tension à vide ?', ['Non, jamais', 'Oui, la régulation devient négative', 'Seulement si la charge est résistive', 'Seulement à vide'], 1,
             'Avec sin φ négatif, le terme Xéq sin φ devient négatif et peut l\'emporter sur Réq cos φ : la tension monte avec la charge (effet Ferranti).', first=True))
B.append('<p>Le courant de charge traverse Réq + jXéq : la tension au secondaire baisse quand la charge augmente. La <b>régulation</b> mesure cette variation, rapportée à la tension en charge. Dans le schéma de Kapp ramené au primaire, la chute de tension projetée sur V̄₂′ vaut à peu près ΔV ≈ (Réq cos φ + Xéq sin φ) I₂′ :</p>')
B.append(formule('ε = (V₂ à vide − V₂ en charge) / V₂ en charge\nε ≈ (Réq cos φ + Xéq sin φ) I₂′ / V₁n        (sin φ < 0 si la charge est capacitive)\nTension à appliquer pour garder V₂ nominale :  V₁ ≈ V₂′ + (Réq cos φ + Xéq sin φ) I₂′'))
B.append(sim('transfo', 'régulation et rendement', 'Transformateur de l\'exemple 3.7 (100 kVA, 25 kV / 600 V, Réq = 87.5 Ω et Xéq = 300 Ω côté HT, pertes fer 450 W, pertes cuivre nominales 1400 W). Choisis la charge x = S/S<sub>n</sub> et son facteur de puissance.',
             [slider('x', 'charge x', 0, 1.25, 0.05, 1), slider('fp', 'FP', 0.5, 1, 0.01, 0.8), select('t', 'type', ['AR', 'AV'], 'AR')],
             {'s': 100000, 'v1': 25000, 'v2': 600, 'req': 87.5, 'xeq': 300, 'pfer': 450, 'pcc': 1400},
             'passe de AR à AV avec FP = 0.6 : ε devient négative. Puis cherche la charge qui donne le meilleur rendement : elle tombe sur la ligne x<sub>opt</sub>.'))
eps = (87.5 * 0.8 + 300 * 0.6) * 4 / 25000
B.append(fillq('Exemple 3.7, pleine charge (I₂′ = 4 A côté HT), FP 0.8 AR.', [('chute ΔV (V)', ans((87.5 * 0.8 + 300 * 0.6) * 4, 0), 0.01), ('régulation ε (%)', ans(eps * 100, 2), 0.01), ('même charge à FP 0.8 AV : ε (%)', ans((87.5 * 0.8 - 300 * 0.6) * 4 / 250, 2), 0.02)],
               'ΔV = (87.5 × 0.8 + 300 × 0.6) × 4 = 1000 V, ε = 1000/25 000 = 4 %. En AV : (70 − 180) × 4 = −440 V, ε = −1.76 % : la tension monte.'))
B.append(grid('Qu\'est-ce qui augmente la régulation (en valeur) ?', ['Augmente', 'Diminue'], [
    ('augmenter la charge', 0), ('passer d\'un FP 0.9 AR à 0.7 AR', 0), ('installer un transformateur de Xéq plus petite', 1), ('passer à une charge capacitive', 1)],
    'ε est proportionnelle à I₂′. Avec Xéq &gt; Réq (cas habituel), c\'est le terme Xéq sin φ qui domine : plus la charge est inductive, plus la tension chute.'))

# ============================================================ 6. Rendement
B.append(head_sec(6, 's6', 'Pertes et rendement', 'calculer le rendement à n\'importe quelle charge et trouver le rendement maximal.',
                  'calculer η pour une charge x et un FP donnés, x<sub>opt</sub> et η<sub>max</sub>.', 3))
B.append(mcq('À quelle charge un transformateur a-t-il son meilleur rendement ?', ['Toujours à pleine charge', 'Quand les pertes cuivre égalent les pertes fer', 'À vide', 'Quand le FP est nul'], 1,
             'Le rendement est maximal quand les pertes variables (cuivre, en x²) égalent les pertes fixes (fer). Les constructeurs placent souvent ce point vers 50 à 70 % de la charge.', first=True))
B.append('<p>Deux familles de pertes : les <b>pertes fer</b> p<sub>fer</sub> (constantes, mesurées par l\'essai à vide) et les <b>pertes cuivre</b>, proportionnelles au carré du courant, donc à x² où x = S/S<sub>n</sub> est le taux de charge (les pertes nominales P<sub>cc</sub> viennent de l\'essai en court-circuit à I<sub>n</sub>).</p>')
B.append(formule('P = x Sn cos φ\nη = P / (P + pfer + x² Pcc)\nη maximal quand x² Pcc = pfer   →   x_opt = √(pfer / Pcc)\nηmax = x_opt Sn cos φ / (x_opt Sn cos φ + 2 pfer)'))
B.append(box('trap', 'Piège', 'Si l\'essai en court-circuit n\'a pas été fait exactement à I<sub>n</sub>, corrige d\'abord : P<sub>cc,n</sub> = P<sub>cc</sub> × (I<sub>n</sub>/I<sub>cc</sub>)². Et le rendement maximal dépend du FP, mais x<sub>opt</sub> n\'en dépend pas.'))
xo = math.sqrt(450 / 1400)
etam = xo * 100e3 / (xo * 100e3 + 900)
B.append(fillq('Exemple 3.9 du cours : 100 kVA, p<sub>fer</sub> = 450 W, P<sub>cc</sub> = 1400 W, FP = 1.', [('x<sub>opt</sub>', ans(xo, 3), 0.01), ('η<sub>max</sub> (%)', ans(etam * 100, 2), 0.002),
                                                                                                     ('η à pleine charge, FP 0.8 (%)', ans(80000 / (80000 + 1850) * 100, 2), 0.002)],
               'x<sub>opt</sub> = √(450/1400) = %s ; à ce point P = %s kW et les pertes valent 2 × 450 = 900 W : η<sub>max</sub> = %s %%. À pleine charge FP 0.8 : 80 000/(80 000 + 450 + 1400) = %s %%.'
               % (fx(xo, 3), fx(xo * 100, 2), fx(etam * 100, 2), fx(80000 / 81850 * 100, 2))))
B.append(order('Remets dans l\'ordre le calcul du rendement pour une charge donnée en kVA.', ['x = S/S<sub>n</sub>', 'P = S cos φ', 'pertes cuivre = x² P<sub>cc</sub>', 'η = P/(P + p<sub>fer</sub> + x² P<sub>cc</sub>)'],
               'Le taux de charge vient en premier : c\'est lui qui fixe les pertes cuivre.'))

# ============================================================ 7. Compléments
zb1, zb2 = 0.05 * (100 / 150) * (13.8 / 13.2) ** 2, 0
B.append(head_sec(7, 's7', 'Compléments : refroidissement, per-unit, autotransformateur', 'connaître les notions secondaires du chapitre, qui peuvent sortir en choix multiples.',
                  'lire un code de refroidissement, changer la base d\'une impédance en ' + PU + ' et donner le rapport d\'un autotransformateur.', 2))
B.append(mcq('Que signifie le code de refroidissement ONAF ?', ['Huile, circulation naturelle ; air, circulation forcée (ventilateurs)', 'Huile forcée ; air naturel', 'Sans huile, air forcé', 'Huile, circulation naturelle ; air naturel'], 0,
             'Première lettre : fluide intérieur (O = huile minérale), deuxième : sa circulation (N naturelle, F forcée, D dirigée). Troisième et quatrième : fluide extérieur (A = air) et sa circulation. Les ventilateurs augmentent la puissance admissible (exemple 3.10 : ONAF 13.05 MVA).', first=True))
B.append('<p><b>Refroidissement.</b> Les pertes chauffent les enroulements ; la puissance nominale est celle qui respecte la température maximale de l\'isolant. Codes : ONAN, ONAF, OFAF, ODAF (du plus simple au plus puissant).</p>')
B.append('<p><b>Per-unit.</b> On exprime chaque grandeur en fraction de sa base : S<sub>b</sub> = S<sub>n</sub>, V<sub>b</sub> = V<sub>n</sub>, Z<sub>b</sub> = V<sub>b</sub>²/S<sub>b</sub>. Avantage : l\'impédance en p.u. est la même vue des deux côtés du transformateur (Zéq en p.u. = u<sub>cc</sub>).</p>')
B.append(formule('z (p.u.) = Z / Zb ,   Zb = Vb² / Sb\nchangement de base :  z_nouv = z_anc × (Sb_nouv / Sb_anc) × (Vb_anc / Vb_nouv)²'))
B.append('<p><b>Autotransformateur.</b> Un seul enroulement avec une prise : une partie de la puissance passe directement par conduction. Pour un rapport m proche de 1, il est plus petit et plus efficace qu\'un transformateur à deux enroulements, mais il n\'isole pas les deux circuits. Fraction de la puissance transmise par induction : k = 1 − 1/m.</p>')
zn = 0.05 * (150 / 100)
B.append(fillq('Changement de base.', [('Un transfo a z = 0.05 p.u. sur sa base 100 kVA. Valeur sur une base 150 kVA (même tension) en p.u.', ans(zn, 3), 0.01),
                                        ('Autotransformateur 600/480 V : fraction de la puissance transmise par induction', ans(1 - 480 / 600, 2), 0.01)],
               'z est proportionnelle à S<sub>b</sub> (Z<sub>b</sub> = V²/S diminue quand S<sub>b</sub> augmente) : 0.05 × 150/100 = 0.075 p.u. Pour l\'autotransformateur, m = 1.25 et k = 1 − 1/1.25 = 0.2 : seulement 20 % de la puissance est transformée.'))
B.append(match('Relie chaque code à sa description.', [('ONAN', 'huile et air en circulation naturelle'), ('ONAF', 'ventilateurs sur les radiateurs'), ('OFAF', 'pompe à huile et ventilateurs'), ('ODAF', 'huile dirigée dans les enroulements, air forcé')],
               'O = oil, A = air ; N = naturel, F = forcé, D = dirigé.'))

# ============================================================ 8. Exercices format examen
Sn, V1n, V2n = 25e3, 4160.0, 240.0
m = V1n / V2n
I1n, I2n = Sn / V1n, Sn / V2n
V0, I0, P0 = 240.0, 2.6, 160.0
c0 = P0 / (V0 * I0)
Ife, Imm = I0 * c0, I0 * math.sqrt(1 - c0 ** 2)
Rfe, Xm = V0 ** 2 / P0, V0 / Imm
Vc, Ic, Pc = 145.0, 6.01, 420.0
Zq, Rq = Vc / Ic, Pc / Ic ** 2
Xq = math.sqrt(Zq ** 2 - Rq ** 2)
ucc = Vc / V1n
Sl, fpl = 20e3, 0.85
sphi = math.sqrt(1 - fpl ** 2)
x = Sl / Sn
I2p = Sl / V1n
dV = (Rq * fpl + Xq * sphi) * I2p
V1 = m * V2n + dV
epsl = dV / V1n
Pccn = Pc * (I1n / Ic) ** 2
Pl = Sl * fpl
eta = Pl / (Pl + P0 + x ** 2 * Pccn)
xopt = math.sqrt(P0 / Pccn)
etamax = xopt * Sn / (xopt * Sn + 2 * P0)
B.append(head_sec(8, 's8', 'Exercices au format de l\'examen', 't\'entraîner dans les conditions de l\'examen : choix multiples puis problème à points.',
                  'faire la partie B en 25 minutes, sans ouvrir les indices.', 4))
B.append('<h3>Partie A : choix multiples (style Moodle)</h3>')
B.append(mcq('L\'essai à vide d\'un transformateur fournit…', ['R<sub>fe</sub> et X<sub>m</sub>', 'Réq et Xéq', 'R<sub>fe</sub> et Réq', 'm seulement', 'Aucune de ces réponses'], 0, 'Secondaire ouvert : seule la branche magnétisante consomme. On en tire R<sub>fe</sub> (P₀) et X<sub>m</sub> (Q₀).', label='A1'))
B.append(mcq('Un transformateur de 60 Hz est alimenté sous sa tension nominale à 50 Hz. Son courant magnétisant…', ['augmente', 'diminue', 'ne change pas', 'devient nul'], 0, 'B<sub>max</sub> ∝ V/f augmente de 20 % : le fer s\'approche de la saturation et le courant magnétisant augmente fortement.', label='A2'))
B.append(mcq('Le rendement d\'un transformateur est maximal à 60 % de sa charge nominale. Le rapport p<sub>fer</sub>/P<sub>cc</sub> vaut…', ['0.36', '0.60', '0.77', '1.67'], 0, 'x<sub>opt</sub>² = p<sub>fer</sub>/P<sub>cc</sub> = 0.6² = 0.36.', label='A3'))
B.append(mcq('Une impédance de 2 Ω au secondaire d\'un transformateur 6000/240 V vaut, ramenée au primaire…', ['50 Ω', '1250 Ω', '0.0032 Ω', '2 Ω'], 1, 'm = 25, m² = 625 : 2 × 625 = 1250 Ω.', label='A4'))
B.append('<h3>Partie B : problème (20 points, maximum 25 minutes)</h3>')
B.append('<div class="q"><h4>Énoncé</h4><div class="timer" data-min="25"></div>'
         '<div class="data"><p>Transformateur monophasé 25 kVA, 4160 / 240 V, 60 Hz.</p><p>Essai à vide (côté BT) : 240 V, 2.6 A, 160 W.</p><p>Essai en court-circuit (côté HT) : 145 V, 6.01 A, 420 W.</p>'
         '<p>Le transformateur alimente une charge de 20 kVA, FP 0.85 AR, sous 240 V.</p></div></div>')
B.append(partie('a', 2, '<p>Calcule le rapport de transformation m et les courants nominaux I<sub>1n</sub> et I<sub>2n</sub>.</p>',
                eq('m = 4160/240 = %s\nI1n = 25 000/4160 = %s A\nI2n = 25 000/240 = %s A' % (fx(m, 3), fx(I1n, 3), fx(I2n, 2))),
                [('m', ans(m, 3), 0.005), ('I<sub>1n</sub> (A)', ans(I1n, 3), 0.005), ('I<sub>2n</sub> (A)', ans(I2n, 2), 0.005)],
                'Les courants nominaux servent à vérifier que l\'essai en court-circuit a été fait au courant nominal (6.01 A ≈ 6.01 A : oui).'))
B.append(partie('b', 4, '<p>Calcule R<sub>fe</sub> et X<sub>m</sub> côté BT, puis ramène-les côté HT.</p>',
                eq('cos φ0 = 160/(240 × 2.6) = %s\nIfe = %s A   Im = %s A\nRfe = 240²/160 = %s Ω    Xm = 240/%s = %s Ω  (côté BT)\nm² = %s → Rfe′ = %s kΩ   Xm′ = %s kΩ (côté HT)'
                   % (fx(c0, 4), fx(Ife, 4), fx(Imm, 4), fx(Rfe, 1), fx(Imm, 4), fx(Xm, 2), fx(m * m, 2), fx(Rfe * m * m / 1e3, 2), fx(Xm * m * m / 1e3, 2))),
                [('R<sub>fe</sub> BT (Ω)', ans(Rfe, 1), 0.01), ('X<sub>m</sub> BT (Ω)', ans(Xm, 2), 0.01), ('R<sub>fe</sub> HT (kΩ)', ans(Rfe * m * m / 1e3, 2), 0.01), ('X<sub>m</sub> HT (kΩ)', ans(Xm * m * m / 1e3, 2), 0.01)],
                'L\'essai à vide se fait côté BT : ses résultats sont côté BT. On multiplie par m² pour passer côté HT.', 'Commence par l\'angle φ₀ pour séparer I₀ en ses deux composantes.'))
B.append(partie('c', 4, '<p>Calcule Zéq, Réq et Xéq côté HT, et la tension de court-circuit u<sub>cc</sub> en %.</p>',
                eq('Zéq = 145/6.01 = %s Ω\nRéq = 420/6.01² = %s Ω\nXéq = √(Zéq² − Réq²) = %s Ω\nucc = 145/4160 = %s %%' % (fx(Zq, 3), fx(Rq, 3), fx(Xq, 3), fx(ucc * 100, 2))),
                [('Zéq (Ω)', ans(Zq, 3), 0.01), ('Réq (Ω)', ans(Rq, 3), 0.01), ('Xéq (Ω)', ans(Xq, 3), 0.01), ('u<sub>cc</sub> (%)', ans(ucc * 100, 2), 0.01)],
                'L\'essai en court-circuit est côté HT : les paramètres série sont directement côté HT. Pas de m² ici.'))
B.append(partie('d', 5, '<p>Pour la charge de 20 kVA, FP 0.85 AR sous 240 V : calcule le courant I₂′ ramené au primaire, la tension V₁ à appliquer et la régulation ε.</p>',
                eq('I2′ = 20 000/4160 = %s A   (ou I2 = 83.33 A ÷ m)\nsin φ = %s\nΔV ≈ (Réq cos φ + Xéq sin φ) I2′ = (%s + %s) × %s = %s V\nV1 ≈ 4160 + %s = %s V\nε ≈ ΔV/V1n = %s %%'
                   % (fx(I2p, 3), fx(sphi, 4), fx(Rq * fpl, 3), fx(Xq * sphi, 3), fx(I2p, 3), fx(dV, 1), fx(dV, 1), fx(V1, 0), fx(epsl * 100, 2))),
                [('I₂′ (A)', ans(I2p, 3), 0.01), ('V₁ (V)', ans(V1, 0), 0.003), ('ε (%)', ans(epsl * 100, 2), 0.02)],
                'On ramène la tension de charge au primaire (240 × m = 4160 V) puis on ajoute la chute dans Réq + jXéq projetée sur la tension. Le terme en Xéq domine car la charge est inductive.', 'Utilise la formule approchée de la chute de tension avec cos φ et sin φ.'))
B.append(partie('e', 3, '<p>Calcule le rendement pour cette charge.</p>',
                eq('x = 20/25 = 0.8\nP = 20 000 × 0.85 = 17 000 W\npertes cuivre = 0.8² × %s = %s W\nη = 17 000/(17 000 + 160 + %s) = %s %%' % (fx(Pccn, 1), fx(x * x * Pccn, 1), fx(x * x * Pccn, 1), fx(eta * 100, 2))),
                [('η (%)', ans(eta * 100, 2), 0.002)], 'Pertes fer de l\'essai à vide (constantes), pertes cuivre de l\'essai en court-circuit multipliées par x².'))
B.append(partie('f', 2, '<p>Calcule la charge optimale x<sub>opt</sub> et le rendement maximal à FP unitaire.</p>',
                eq('x_opt = √(160/%s) = %s\nP = %s × 25 000 = %s W\nηmax = P/(P + 2 × 160) = %s %%' % (fx(Pccn, 1), fx(xopt, 4), fx(xopt, 4), fx(xopt * Sn, 0), fx(etamax * 100, 2))),
                [('x<sub>opt</sub>', ans(xopt, 3), 0.01), ('η<sub>max</sub> (%)', ans(etamax * 100, 2), 0.002)], 'Au rendement maximal, pertes cuivre = pertes fer : le total des pertes vaut 2 p<sub>fer</sub>.'))
B.append('<p>Ensuite, fais le problème 3 de <a href="%s#p3">l\'examen formatif corrigé</a> dans les mêmes conditions.</p>' % EXAM)

# ============================================================ 9-11
B.append(head_sec(9, 's9', 'Questions à réponse courte (2 ou 3 phrases)', 'expliquer avec tes mots, comme à l\'examen.', 'justifier un choix de méthode sans regarder tes notes.', 3))
B.append(write('Pourquoi fait-on l\'essai à vide du côté BT et l\'essai en court-circuit du côté HT ?',
               'L\'essai à vide se fait à la tension nominale : il est plus facile et plus sûr de fournir la tension BT. L\'essai en court-circuit se fait au courant nominal : le courant nominal du côté HT est le plus petit. Dans les deux cas, on choisit le côté qui demande la source la plus modeste.', 'C1'))
B.append(write('Pourquoi les pertes mesurées lors de l\'essai en court-circuit sont-elles presque uniquement des pertes cuivre ?',
               'L\'essai se fait sous une tension réduite (quelques % de V<sub>n</sub>). Le flux, proportionnel à V, est donc très faible, et les pertes fer, qui varient comme B², deviennent négligeables. Le courant est nominal : les pertes Joule sont les pertes cuivre nominales.', 'C2'))

B.append(head_sec(10, 's10', 'Pour ta feuille de notes', 'les formules à recopier à la main.', 'retrouver chaque formule et savoir quand l\'utiliser.', 1))
B.append(feuille(['ℱ = NI = ℛΦ     ℛ = ℓ/(μ0 μr S)     B = Φ/S     V = 4.44 f N Φmax',
                  'm = N1/N2 = V1/V2 = I2/I1     Z2′ = m² Z2',
                  'Réq = R1 + m²R2     Xéq = X1 + m²X2     Zn = Vn²/Sn',
                  'À vide : cos φ0 = P0/(V0 I0)   Rfe = V0²/P0   Im = I0 sin φ0   Xm = V0/Im',
                  'Court-circuit : Zéq = Vcc/Icc   Réq = Pcc/Icc²   Xéq = √(Zéq² − Réq²)   ucc = Vcc/Vn',
                  'ε ≈ (Réq cos φ + Xéq sin φ) I2′ / V1n     (sin φ < 0 en AV)',
                  'η = x Sn cos φ / (x Sn cos φ + pfer + x² Pcc)     x_opt = √(pfer/Pcc)',
                  'p.u. : Zb = Vb²/Sb     autotransfo : k = 1 − 1/m']))
B.append(head_sec(11, 's11', 'Liste de contrôle', 'faire le bilan : ce qui reste décoché est à revoir.', 'cocher honnêtement.', 1))
B.append(checklist('c3_', ['Je calcule une réluctance et un flux avec la loi de Hopkinson.', 'J\'utilise la formule de Boucherot pour trouver Φ<sub>max</sub> ou B<sub>max</sub>.',
                           'Je ramène une tension, un courant et une impédance d\'un côté à l\'autre.', 'Je dessine le schéma en T et le schéma de Kapp.',
                           'Je traite l\'essai à vide (R<sub>fe</sub>, X<sub>m</sub>) et l\'essai en court-circuit (Réq, Xéq, u<sub>cc</sub>).', 'Je sais de quel côté se trouvent les résultats de chaque essai.',
                           'Je calcule la régulation et la tension V₁ nécessaire, en AR comme en AV.', 'Je calcule le rendement, x<sub>opt</sub> et η<sub>max</sub>.',
                           'Je lis un code de refroidissement et je change la base d\'une impédance p.u.']))
B.append(lexique([('A·t', 'ampère-tour, unité de la force magnétomotrice'), ('AR, AV', 'facteur de puissance arrière (inductif), avant (capacitif)'), ('BT, HT', 'basse tension, haute tension'),
                  ('ε', 'régulation de tension'), ('FP', 'facteur de puissance cos φ'), ('f.m.m.', 'force magnétomotrice ℱ = NI'), ('m', 'rapport de transformation N₁/N₂'),
                  ('ONAN, ONAF, OFAF, ODAF', 'codes de refroidissement (huile, air ; naturel, forcé, dirigé)'), ('p.u.', 'per unit : valeur divisée par la valeur de base'),
                  ('p<sub>fer</sub>, P<sub>cc</sub>', 'pertes fer (à vide), pertes cuivre nominales (court-circuit)'), ('Réq, Xéq', 'résistance et réactance série équivalentes'),
                  ('R<sub>fe</sub>, X<sub>m</sub>', 'résistance des pertes fer, réactance magnétisante'), ('u<sub>cc</sub>', 'tension de court-circuit en % de V<sub>n</sub>'),
                  ('x', 'taux de charge S/S<sub>n</sub>'), ('Z<sub>n</sub>, Z<sub>b</sub>', 'impédance nominale, impédance de base')],
                 [('entrefer', 'mince couche d\'air dans un circuit magnétique ; il domine la réluctance totale'), ('flux de fuite', 'flux qui n\'embrasse qu\'un enroulement ; modélisé par X₁ et X₂'),
                  ('hystérésis', 'pertes dues au cycle d\'aimantation du fer, proportionnelles à f'), ('courants de Foucault', 'courants induits dans le fer, pertes proportionnelles à f²'),
                  ('réluctance', 'opposition d\'un circuit magnétique au flux'), ('régulation', 'variation relative de la tension secondaire entre vide et charge'),
                  ('schéma de Kapp', 'schéma simplifié : branche magnétisante en entrée, Réq + jXéq en série')]))

build(3, '\n'.join(B), 'ele3400-notes3')
