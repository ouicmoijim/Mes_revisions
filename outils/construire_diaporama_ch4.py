#!/usr/bin/env python3
"""Diaporama court d'introduction visuelle : chapitre 4, circuits triphasés équilibrés.
Contenu tiré uniquement des notes de cours du professeur (Chapitre 4.pdf)."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_intro import *  # noqa

CH = 'Chapitre 4 · Triphasé équilibré'
S = []

# ------------------------------------------------------------------ 1. Accueil
plan = [(2, 'Trois tensions à 120° : une somme nulle'), (3, 'Étoile ou triangle : où va le √3'), (4, 'L\'équivalent monophasé'),
        (5, 'Puissances et méthode de Boucherot'), (6, 'Mesurer : la méthode des deux wattmètres'), (7, 'Lexique')]
cards = (NAV_CARD
         + exam_card(['charge en étoile : chaque impédance voit V<sub>L</sub>/√3 ; en triangle : V<sub>L</sub>',
                      'P = 3RI², Q = 3XI² avec le signe de X (capacitif : Q &lt; 0)',
                      'bilan de Boucherot : ΣP, ΣQ, puis S, FP (AR ou AV)',
                      'courant de ligne I<sub>L</sub> = S/(√3 V<sub>L</sub>), pertes de ligne 3R<sub>ℓ</sub>I<sub>L</sub>²',
                      'tension de la source V<sub>Ls</sub> = S<sub>s</sub>/(√3 I<sub>L</sub>)'], 'Ce que l\'examen demande (problème P1)')
         + next_card('notes_ch4_triphase_equilibre.html', 'simulateur étoile-triangle, Boucherot pas à pas, exercices type examen.'))
S.append(accueil(2, TH, CH, 'Trois phases identiques décalées de 120°',
                 'comprendre pourquoi un circuit triphasé équilibré se résout sur une seule phase, et faire le bilan de puissance d\'une installation.',
                 plan, cards, '<b>V<sub>L</sub></b> = tension de ligne · <b>V<sub>ph</sub></b> = tension de phase · <b>FP</b> = facteur de puissance'))

# ------------------------------------------------------------------ 2. Trois tensions
f = mapper(40, 30, 600, 130, 0, 360, -1.25, 1.25)
g = axes(40, 30, 600, 130, 'ωt', 'v', [(120, '120°'), (240, '240°'), (360, '360°')], [], f)
for k, c in enumerate('abc'):
    g += curve(f, lambda t, k=k: math.cos(math.radians(t - 120 * k)), 0, 360, color=c)
g += T(70, 26, 'v'+sub('AN'), 13, 'start', fill=COL['a']) + T(170, 26, 'v'+sub('BN')+' (retard 120°)', 13, 'start', fill=COL['b']) + T(360, 26, 'v'+sub('CN')+' (retard 240°)', 13, 'start', fill=COL['c'])
C = (170, 330)
g += grp('1-', T(170, 215, 'Phaseurs (séquence directe A-B-C)', 13, 'middle', fill='#cfe3f7')
         + phasor(C[0], C[1], 100, 0, 'a', label='V̄AN') + phasor(C[0], C[1], 100, -120, 'b', label='V̄BN') + phasor(C[0], C[1], 100, 120, 'c', label='V̄CN')
         + node(C[0], C[1]))
P0 = (400, 300)
P1 = (P0[0] + 110, P0[1])
P2 = pol(P1[0], P1[1], 110, -120)
g += grp('2-', T(460, 215, 'Bout à bout : un triangle fermé', 13, 'middle', fill='#d4f5dc')
         + arrow(P0[0], P0[1], P1[0], P1[1], 'a') + arrow(P1[0], P1[1], P2[0], P2[1], 'b') + arrow(P2[0], P2[1], P0[0], P0[1], 'c')
         + T(460, 440, 'V̄AN + V̄BN + V̄CN = 0', 16, 'middle', 'mono', '#d4f5dc'))
right = (card('Système direct', '<div class="calc sm">V̄AN = V<sub>ph</sub>∠0° &nbsp; V̄BN = V<sub>ph</sub>∠−120°<br>V̄CN = V<sub>ph</sub>∠+120°</div>'
              '<p class="small">Même valeur efficace, décalage de 120° : c\'est un système <b>équilibré</b>.</p>', 'b')
         + zone(300,
                card('Pourquoi le triphasé', '<p class="small">Puissance instantanée totale <b>constante</b> (pas de vibration à 120 Hz), 75 % du cuivre d\'une ligne monophasée, champ tournant naturel (moteurs), deux tensions disponibles (347/600 V).</p>', 'g', s='0-1'),
                card('L\'opérateur a', '<div class="formula sm">a = 1∠120° &nbsp; 1 + a + a² = 0</div><p class="small">Multiplier par a fait tourner de +120°. Système direct : V̄, a²V̄, aV̄. La somme nulle vaut pour les courants d\'une charge équilibrée aussi : le neutre ne porte rien.</p>', 'v', s='2-2'),
                mcq('On permute deux des trois fils qui alimentent un moteur triphasé. Que se passe-t-il ?',
                    ['la séquence devient A-C-B et le moteur tourne à l\'envers', 'le moteur ne démarre plus', 'la puissance absorbée double', 'rien ne change'], 0,
                    'Permuter deux conducteurs inverse la séquence, donc le sens du champ tournant. Les modules et les puissances d\'une charge équilibrée ne changent pas.', 3)))
S.append(slide(3, 'Trois tensions à 120°',
    head(CH, 'Trois tensions décalées de 120°, et leur somme est nulle', 'visualiser le système direct et la propriété qui gouverne tout le chapitre.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Trois sinusoïdes de même amplitude, décalées d\'un tiers de période : A atteint son maximum, puis B, puis C.',
            'En phaseurs : trois flèches de même longueur à 120° (VAN pris comme référence).',
            'Mises bout à bout, elles forment un triangle fermé : la somme est nulle à chaque instant.',
            'À toi.'])
    + sig('<b>V<sub>ph</sub></b> = tension de phase (ligne-neutre) · <b>a</b> = opérateur de rotation de 120°')))

# ------------------------------------------------------------------ 3. Étoile ou triangle


def star(cx, cy, r, labs=('A', 'B', 'C')):
    h = ''
    for k, c in enumerate('abc'):
        x, y = pol(cx, cy, r, 90 - 120 * k)
        h += line(cx, cy, x, y, COL[c], 4) + T(x + (12 if k != 2 else -12), y + (0 if k == 0 else 14) - (6 if k == 0 else 0), labs[k], 14, 'middle', fill=COL[c])
    return h + node(cx, cy) + T(cx + 12, cy + 18, 'N', 13, 'start', 'q')


def delta(cx, cy, r):
    pts = [pol(cx, cy, r, 90 - 120 * k) for k in range(3)]
    h = ''
    for k, c in enumerate('abc'):
        (x1, y1), (x2, y2) = pts[k], pts[(k + 1) % 3]
        h += line(x1, y1, x2, y2, COL[c], 4)
    for k, nm in enumerate('ABC'):
        h += node(*pts[k]) + T(pts[k][0] + (14 if k == 1 else -14 if k == 2 else 0), pts[k][1] + (-8 if k == 0 else 16), nm, 14, 'middle')
    return h


g = T(110, 24, 'Étoile (Y)', 15, 'middle', fill='#e4dafa') + star(110, 110, 70)
g += T(110, 200, 'impédance sous V'+sub('ph'), 12, 'middle', 'q')
g += grp('3-', T(110, 250, 'Triangle (Δ)', 15, 'middle', fill='#d4f5dc') + delta(110, 345, 80) + T(110, 440, 'impédance sous V'+sub('L'), 12, 'middle', 'q'))
C = (300, 300)
R = 120
g += grp('1-', phasor(C[0], C[1], R, 0, 'a', label='V̄AN', loff=22) + phasor(C[0], C[1], R, -120, 'b', label='V̄BN') + node(C[0], C[1]))
A_ = pol(C[0], C[1], R, 0)
M_ = pol(A_[0], A_[1], R, 60)
g += grp('2-', arrow(A_[0], A_[1], M_[0], M_[1], 'b', 2.5, dash='6 4') + T(M_[0] + 8, (A_[1] + M_[1]) / 2 + 10, '−V̄BN', 13, 'start', fill=COL['b'])
         + arrow(C[0], C[1], M_[0], M_[1], 'g', 4) + T((C[0] + M_[0]) / 2 - 18, (C[1] + M_[1]) / 2 - 8, 'V̄AB', 16, 'end', fill=COL['g'])
         + '<path d="M%.1f,%.1f A60,60 0 0,0 %.1f,%.1f" fill="none" stroke="#f2cc60" stroke-width="2"/>' % (C[0] + 60, C[1], *pol(C[0], C[1], 60, 30))
         + T(C[0] + 70, C[1] - 12, '30°', 13, 'start', fill='#f6e3a8')
         + T(470, 120, 'V̄AB = V̄AN − V̄BN = √3 V'+sub('ph')+' ∠+30°', 14, 'middle', 'mono', '#d4f5dc'))
right = zone(460,
             card('Deux couplages', '<p class="small"><b>Étoile</b> : chaque impédance entre une ligne et le neutre, elle voit la <b>tension de phase</b>. <b>Triangle</b> : chaque impédance entre deux lignes, elle voit la <b>tension de ligne</b>.</p>', 'b', s='0-0'),
             card('Étoile : le √3 est sur la tension', '<div class="formula sm">V<sub>L</sub> = √3 V<sub>ph</sub> &nbsp; I<sub>L</sub> = I<sub>ph</sub></div><p class="small">Chaque tension de ligne est en <b>avance de 30°</b> sur la tension de phase de même premier indice (séquence directe). Réseau 347/600 V : 600/√3 = 346.4 V.</p>', 'v', s='1-2'),
             card('Triangle : le √3 est sur le courant', '<div class="formula sm">V<sub>ph</sub> = V<sub>L</sub> &nbsp; I<sub>L</sub> = √3 I<sub>ph</sub></div><p class="small">Chaque courant de ligne est en <b>retard de 30°</b> sur le courant de phase (I̅<sub>A</sub> = I̅<sub>AB</sub> − I̅<sub>CA</sub>). Ce que l\'étoile fait aux tensions, le triangle le fait aux courants.</p>', 'g', s='3-3'),
             fill('Une charge en triangle Z<sub>Δ</sub> = 30 + j40 Ω est branchée sur un réseau 480 V. Courant dans une impédance I<sub>ph</sub> (A) ?', '9.6',
                  'I<sub>ph</sub> = 480/50 = 9.6 A', 'En triangle, l\'impédance voit la tension de ligne : |Z| = 50 Ω, I<sub>ph</sub> = 480/50 = 9.6 A, et le courant de ligne vaut √3 × 9.6 = 16.6 A.', 4))
S.append(slide(4, 'Étoile ou triangle',
    head(CH, 'Étoile ou triangle : où va le facteur √3 ?', 'savoir quelle tension voit une impédance et relier grandeurs de ligne et de phase.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Une source ou une charge en étoile : trois branches reliées au neutre N.',
            'On prend V̄AN comme référence ; V̄BN est 120° plus loin.',
            'La tension de ligne est une différence : V̄AB = V̄AN − V̄BN. Le calcul donne √3 fois plus long, 30° plus tôt.',
            'En triangle, chaque branche est entre deux lignes : la tension est déjà une tension de ligne, mais le courant de ligne est la différence de deux courants de branche.',
            'À toi.'])
    + sig('<b>I<sub>L</sub></b> = courant de ligne · <b>I<sub>ph</sub></b> = courant dans une impédance (de phase)')))

# ------------------------------------------------------------------ 4. Équivalent monophasé
g = '<rect x="20" y="30" width="80" height="150" rx="6" class="bx b"/>' + T(60, 112, 'Source', 13, 'middle', fill='#cfe3f7') + T(60, 128, 'Y', 13, 'middle', fill='#cfe3f7')
for k, (yy, c) in enumerate([(55, 'a'), (105, 'b'), (155, 'c')]):
    g += line(100, yy, 470, yy, COL[c], 2.5) + zh(250, yy, 'Zℓ' if k == 0 else '', COL[c]) + T(110, yy - 6, 'ABC'[k], 13, 'start', fill=COL[c])
tri = [(500, 55), (640, 105), (500, 155)]
dl = line(470, 55, 500, 55, COL['a'], 2.5) + line(470, 105, 640, 105, COL['b'], 2.5) + line(470, 155, 500, 155, COL['c'], 2.5)
dl += poly([tri[0], tri[1], tri[2], tri[0]], '#7ee787', 3) + T(600, 40, 'charge Δ : Z'+sub('Δ'), 13, 'middle', fill='#d4f5dc')
g += grp('0-0', dl)
st = line(470, 55, 560, 55, COL['a'], 2.5) + line(470, 105, 560, 105, COL['b'], 2.5) + line(470, 155, 560, 155, COL['c'], 2.5)
st += zh(560, 55, '', COL['g'], w=50) + zh(560, 105, '', COL['g'], w=50) + zh(560, 155, '', COL['g'], w=50)
st += poly([(585, 55), (620, 55), (620, 155), (585, 155)], COL['g'], 2.5) + line(585, 105, 620, 105, COL['g'], 2.5) + node(620, 105, COL['g']) + T(636, 110, 'n', 14, 'start', fill=COL['g'])
st += T(560, 30, 'étoile équivalente : Z'+sub('Δ')+'/3', 13, 'middle', fill='#d4f5dc')
g += grp('1-', st)
g += grp('2-', '<path d="M60,180 V215 H620 V112" fill="none" stroke="#f2cc60" stroke-width="2" stroke-dasharray="7 5"/>'
         + T(340, 235, 'neutres au même potentiel : V̄nN = 0, on peut les relier', 13, 'middle', fill='#f6e3a8'))
low = (source(80, 360, 'V̄AN', COL['a']) + poly([(80, 342), (80, 300), (420, 300), (420, 330)], COL['a']) + zh(220, 300, 'Zℓ', COL['a'])
       + zv(420, 360, 'Z'+sub('Δ')+'/3', COL['g']) + poly([(80, 378), (80, 420), (420, 420), (420, 390)], '#f2cc60', 2.5, ' stroke-dasharray="7 5"')
       + T(250, 440, 'neutre (idéal)', 12, 'middle', fill='#f6e3a8') + arrow(130, 288, 175, 288, 'a', 2.5) + T(152, 280, 'ĪA', 13, 'middle', fill=COL['a'])
       + T(560, 330, 'puis : × 3 pour P et Q', 14, 'middle', fill='#e3e6eb') + T(560, 356, 'B et C : ∓120°', 14, 'middle', fill='#e3e6eb'))
g += grp('3-', T(250, 270, 'Équivalent monophasé (phase A seule)', 14, 'middle', fill='#cfe3f7') + low)
right = zone(460,
             card('Un circuit triphasé équilibré', '<p class="small">Source équilibrée, trois lignes identiques, charge équilibrée : les trois phases sont des copies décalées de 120°. Il suffit d\'en résoudre une.</p>', 'b', s='0-0'),
             card('Étape 1 : tout en étoile', '<div class="formula sm">Z<sub>Y</sub> = Z<sub>Δ</sub>/3</div><p class="small">Vue des lignes, une étoile de Z<sub>Δ</sub>/3 absorbe les mêmes courants et les mêmes puissances que le triangle. Piège : brancher <b>physiquement</b> les mêmes impédances en triangle triple le courant et la puissance.</p>', 'g', s='1-1'),
             card('Étape 2 : relier les neutres', '<p class="small">En équilibré, V̄<sub>nN</sub> = (V̄<sub>AN</sub> + V̄<sub>BN</sub> + V̄<sub>CN</sub>)/3 = 0. Un fil entre N et n ne porterait aucun courant : on peut le dessiner sans rien changer.</p>', 'y', s='2-2'),
             card('Étape 3 : la phase A seule', '<p class="small">Source V̄<sub>AN</sub> = V<sub>L</sub>/√3, ligne Z<sub>ℓ</sub>, charges en étoile en parallèle vers le neutre. On résout, puis : B et C par rotation, puissances × 3, courant réel d\'un triangle = I<sub>L</sub>/√3.</p>', 'v', s='3-3'),
             fill('Charge en étoile Z<sub>Y</sub> = 12 + j16 Ω sur un réseau 600 V. Courant de ligne I<sub>L</sub> (A) ?', '17.32',
                  'I<sub>L</sub> = 346.4/20 = 17.32 A', 'Phase A : V<sub>ph</sub> = 600/√3 = 346.4 V, |Z<sub>Y</sub>| = 20 Ω, donc I<sub>L</sub> = 17.32 A. Puissance : P = 3 × 12 × 17.32² = 10.8 kW.', 4))
S.append(slide(4, 'Équivalent monophasé',
    head(CH, 'L\'équivalent monophasé : résoudre une seule phase', 'réduire un circuit triphasé équilibré à la phase A, en trois étapes.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Une source en étoile alimente une charge en triangle par une ligne d\'impédance Zℓ par conducteur.',
            'On remplace le triangle par son étoile équivalente, d\'impédance trois fois plus petite.',
            'Les deux neutres sont au même potentiel : on peut les relier par un fil idéal.',
            'La phase A forme une maille indépendante : c\'est l\'équivalent monophasé.',
            'À toi.'])
    + sig('<b>Zℓ</b> = impédance de ligne par conducteur · <b>Z<sub>Y</sub>, Z<sub>Δ</sub></b> = impédance par phase en étoile, en triangle')))

# ------------------------------------------------------------------ 5. Boucherot
O = (60, 400)
k = 9
loads = [(24, 18, 'o', 'moteur : 24 kW, +18 kvar'), (10, -12, 'c', 'charge Δ capacitive : 10 kW, −12 kvar'), (16, 8, 'v', 'charge Y : 16 kW, +8 kvar')]
g = line(O[0], O[1], 640, O[1], '#4a5263', 1.5) + T(640, O[1] + 18, 'P (kW)', 13, 'end', 'q') + line(O[0], O[1], O[0], 140, '#4a5263', 1.5) + T(O[0] + 6, 150, 'Q (kvar)', 13, 'start', 'q')
x0, y0 = O
for i, (p, q, c, lab) in enumerate(loads):
    x1, y1 = x0 + k * p, y0 - k * q
    lx, ly, an = [(160, 300, 'end'), (380, 372, 'start'), (500, 255, 'end')][i]
    g += grp('%d-' % (i + 1), arrow(x0, y0, x1, y1, c, 3.5) + T(lx, ly, lab, 12.5, an, fill=COL[c]))
    x0, y0 = x1, y1
g += grp('4-', arrow(O[0], O[1], x0, y0, 'g', 4.5) + T(490, 150, 'S total : P = 50 kW, Q = +14 kvar', 14, 'middle', fill='#d4f5dc')
         + T(490, 172, 'S = 51.9 kVA, FP = 0.963 AR', 14, 'middle', fill='#d4f5dc'))
g += T(340, 40, 'On met les puissances bout à bout : P avec P, Q avec Q', 14, 'middle', fill='#cfe3f7')
right = (card('Formules universelles', '<div class="calc sm">P = √3 V<sub>L</sub>I<sub>L</sub> cos φ = 3 R I<sub>ph</sub>²<br>Q = √3 V<sub>L</sub>I<sub>L</sub> sin φ = 3 X I<sub>ph</sub>²<br>S = √3 V<sub>L</sub>I<sub>L</sub></div><p class="small">φ = angle de l\'impédance par phase (pas 30° de plus).</p>', 'b')
         + zone(250,
                card('Méthode de Boucherot', '<p class="small">On additionne les <b>P</b> entre eux et les <b>Q</b> entre eux, <b>avec leur signe</b> ; jamais les S. Puis S = √(P² + Q²), FP = P/S, I<sub>L</sub> = S/(√3 V<sub>L</sub>).</p>', 'g', s='1-4'),
                card('Corriger le facteur de puissance', '<div class="calc sm">Q<sub>C</sub> = P (tan φ₁ − tan φ₂)<br>C<sub>Y</sub> = Q<sub>C</sub>/(ωV<sub>L</sub>²) &nbsp; C<sub>Δ</sub> = C<sub>Y</sub>/3</div><p class="small">Des condensateurs en parallèle fournissent Q sur place : moins de courant de ligne, moins de pertes.</p>', 'y', s='5-5'),
                fill('Une usine absorbe 40 kW à FP 0.80 AR. Quelle Q<sub>C</sub> (kvar) faut-il pour monter à FP 0.95 AR ?', '16.85',
                     'Q<sub>C</sub> = 40 (0.75 − 0.3287) = 16.85 kvar', 'tan(arccos 0.8) = 0.75 et tan(arccos 0.95) = 0.3287 : Q passe de 30 kvar à 13.15 kvar, il faut fournir 16.85 kvar.', 6)))
S.append(slide(6, 'Boucherot',
    head(CH, 'Bilan de puissance : la méthode de Boucherot', 'faire le bilan d\'une installation à plusieurs charges sans calculer un seul phaseur.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Chaque charge est un vecteur (P, Q) : P horizontal, Q vertical (vers le haut si inductif).',
            'Le moteur absorbe de la puissance réactive : Q &gt; 0 (AR).',
            'Une charge capacitive fournit de la puissance réactive : Q &lt; 0, le vecteur descend.',
            'On ajoute la troisième charge, toujours bout à bout.',
            'Le total va de l\'origine au dernier point : la charge capacitive a compensé une partie de la réactive, d\'où un bon FP.',
            'On peut compenser volontairement avec un banc de condensateurs.',
            'À toi.'])
    + sig('<b>AR / AV</b> = arrière (inductif, Q &gt; 0) / avant (capacitif, Q &lt; 0) · <b>Q<sub>C</sub></b> = puissance réactive fournie par les condensateurs')))

# ------------------------------------------------------------------ 6. Deux wattmètres
g = ''
for i, (yy, c) in enumerate([(50, 'a'), (100, 'b'), (150, 'c')]):
    g += line(40, yy, 560, yy, COL[c], 2.5) + T(30, yy + 5, 'ABC'[i], 14, 'end', fill=COL[c])
g += '<rect x="560" y="30" width="90" height="140" rx="6" class="bx g"/>' + T(605, 105, 'charge', 13, 'middle', fill='#d4f5dc') + T(605, 122, '3 fils', 12, 'middle', 'q')
for (x, yy, yc, lab) in [(200, 50, 150, 'W₁'), (360, 100, 150, 'W₂')]:
    g += '<circle cx="%d" cy="%d" r="20" fill="#1d1729" stroke="#d2a8ff" stroke-width="2"/>' % (x, yy) + T(x, yy + 5, lab, 13, 'middle', fill='#e4dafa')
    g += line(x, yy + 20, x, yc, '#d2a8ff', 1.5, ' stroke-dasharray="4 3"') + node(x, yc, '#d2a8ff')
g += T(200, 190, 'W₁ : courant I'+sub('A')+', tension V'+sub('AC'), 12, 'middle', fill='#e4dafa') + T(400, 190, 'W₂ : courant I'+sub('B')+', tension V'+sub('BC'), 12, 'middle', fill='#e4dafa')
f = mapper(70, 240, 540, 180, -90, 90, -0.6, 1.05)
pl = axes(70, 240, 540, 180, 'φ', 'P/(V'+sub('L')+'I'+sub('L')+')', [(-60, '−60°'), (0, '0'), (60, '60°'), (90, '90°')], [(0, '0'), (0.5, '0.5'), (1, '1')], f)
pl += line(*f(-90, 0), *f(90, 0), '#3a4250', 1)
pl += curve(f, lambda p: math.cos(math.radians(30 - p)), -90, 90, color='a') + curve(f, lambda p: math.cos(math.radians(30 + p)), -90, 90, color='c')
pl += T(200, 226, 'P₁ = V'+sub('L')+'I'+sub('L')+' cos(30° − φ)', 12, 'start', fill=COL['a']) + T(420, 226, 'P₂ = V'+sub('L')+'I'+sub('L')+' cos(30° + φ)', 12, 'start', fill=COL['c'])
px, py = f(60, 0)
pl += node(px, py, '#f2cc60', 5) + T(px - 12, py + 20, 'P₂ = 0 à FP 0.5', 12, 'end', fill='#f6e3a8')
g += grp('2-', pl)
right = zone(460,
             card('Montage d\'Aron (trois fils)', '<p class="small">Deux wattmètres suffisent sur une ligne à trois fils, sans neutre. La ligne C sert de référence commune aux deux bobines de tension.</p>', 'b', s='0-0'),
             card('La somme : toujours vraie', '<div class="formula sm">P = P₁ + P₂</div><p class="small">Vraie même en déséquilibré : elle découle seulement de Ī<sub>A</sub> + Ī<sub>B</sub> + Ī<sub>C</sub> = 0.</p>', 'g', s='1-2'),
             card('La différence : équilibré seulement', '<div class="formula sm">Q = √3 (P₁ − P₂)</div><p class="small">tan φ = √3(P₁ − P₂)/(P₁ + P₂). Inductif : P₁ &gt; P₂, et P₂ &lt; 0 si FP &lt; 0.5. Capacitif : les rôles s\'échangent.</p>', 'y', s='3-3'),
             mcq('Charge équilibrée, séquence directe : W₁ indique 9 kW et W₂ indique −1 kW. Que conclure ?',
                 ['P = 8 kW, Q = 17.3 kvar, charge inductive avec FP &lt; 0.5', 'P = 10 kW et charge capacitive', 'P = 8 kW et charge résistive', 'le montage est forcément mal câblé'], 0,
                 'P = 9 − 1 = 8 kW ; Q = √3 × 10 = 17.3 kvar &gt; 0 : inductif. P₂ négatif signifie φ &gt; 60°, donc FP &lt; 0.5 (ici FP = 0.42).', 4))
S.append(slide(4, 'Deux wattmètres',
    head(CH, 'Mesurer la puissance : la méthode des deux wattmètres', 'lire P et Q (avec son signe) sur deux wattmètres.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['W₁ mesure le courant de la ligne A et la tension entre A et C ; W₂, le courant de B et la tension entre B et C.',
            'La somme des deux lectures donne toujours la puissance active totale.',
            'Les lectures dépendent de φ : égales seulement pour une charge résistive ; W₂ passe par zéro à φ = 60°.',
            'En équilibré, la différence donne la puissance réactive, avec son signe.',
            'À toi.'])
    + sig('<b>W₁, W₂</b> = wattmètres · <b>φ</b> = déphasage de la charge par phase')))

# ------------------------------------------------------------------ 7. Lexique
S.append(lexique([('a', 'opérateur de rotation 1∠120°'), ('AR, AV', 'arrière (inductif), avant (capacitif)'), ('C<sub>Y</sub>, C<sub>Δ</sub>', 'capacité par branche en étoile, en triangle'),
                  ('FP', 'facteur de puissance P/S'), ('I<sub>L</sub>, I<sub>ph</sub>', 'courant de ligne, courant de phase'), ('N, n', 'neutre de la source, de la charge'),
                  ('P, Q, S', 'puissances active (W), réactive (var), apparente (VA)'), ('Q<sub>C</sub>', 'puissance réactive fournie par les condensateurs'),
                  ('V<sub>L</sub>, V<sub>ph</sub>', 'tension de ligne, tension de phase'), ('W₁, W₂', 'wattmètres de la méthode d\'Aron'),
                  ('Y, Δ', 'couplage étoile, couplage triangle'), ('Zℓ', 'impédance de ligne par conducteur')]))

deck('diaporama_ch4_triphase_equilibre.html', 'ELE3400 – Diaporama ch. 4 : triphasé équilibré', CH, S)
