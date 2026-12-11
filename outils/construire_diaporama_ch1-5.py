#!/usr/bin/env python3
"""Construit « résumés Diaporama/diaporama_ch1-5_revision.html » : révision animée des chapitres 1 à 5 d'ELE3400."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'résumés Diaporama', 'diaporama_ch1-5_revision.html')
S = []
TH = THEMES
SQ3 = math.sqrt(3)


# =================================================================== 1. Accueil
plan = [(2, 'Ch. 1 · Sinusoïdes, phaseurs, impédances'), (3, 'Ch. 1 · Puissances P, Q, S et compensation'),
        (4, 'Ch. 2 · Méthodes d\'analyse et Boucherot'), (5, 'Ch. 3 · Circuits magnétiques (Hopkinson)'),
        (6, 'Ch. 3 · Transformateur : modèle de Kapp et essais'), (7, 'Ch. 3 · Régulation et rendement'),
        (8, 'Ch. 4 · Le système triphasé, VL = √3 Vph'), (9, 'Ch. 4 · Puissance triphasée et deux wattmètres'),
        (10, 'Ch. 5 · Neutre rompu : théorème de Millman'), (11, 'Ch. 5 · Composantes symétriques'),
        (12, 'Révision : quatre QCM'), (13, 'Révision : feuille de notes'), (14, 'Lexique')]
cards = (NAV_CARD
         + card('L\'idée', '<p>Une révision visuelle et rapide : une ou deux diapos par chapitre. Chaque schéma se construit pas à pas, puis une question ou un petit calcul vérifie que tu as compris.</p>', 'y')
         + card('Ce que l\'examen final demande', '<p>Selon l\'aide-mémoire : le <b>transformateur monophasé</b> (ch. 3, diapos 6 et 7) et les chapitres <b>4, 5, 7, 8</b>. Les chapitres 1, 2 et le reste du 3 sont « supposés connus » : ils servent partout, sans être questionnés directement.</p>', 'r'))
S.append(accueil(1, ['Ch. 1 à 5 (révision)', '6. Machine CC', '7. Machine asynchrone', '8. Transfos triphasés'],
                 'ELE3400 · Révision des chapitres 1 à 5', 'Les bases en images : du phaseur au triphasé déséquilibré',
                 'revoir en 20 minutes les outils dont dépendent les chapitres 6, 7 et 8 : phaseurs, puissances, transformateur, triphasé.',
                 plan, cards, '<b>CA</b> = courant alternatif · <b>FP</b> = facteur de puissance · <b>AR / AV</b> = arrière (inductif) / avant (capacitif)'))

# =================================================================== 2. Ch1 phaseurs
cx, cy, r = 120, 120, 92
g = '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#2c323d" stroke-dasharray="4 4"/>' % (cx, cy, r)
g += '<line x1="20" y1="%d" x2="690" y2="%d" class="ax"/>' % (cy, cy)
g += '<path d="%s" class="cv" stroke="#e3e6eb"/>' % sinpath(250, cy, 430, r, 1.5)
g += T(250, 20, 'v(t) = V<tspan baseline-shift="sub" font-size="11">max</tspan> sin(ωt + θ)', 15, fill='#e3e6eb')
g += '<line x1="351" y1="%d" x2="351" y2="%d" stroke="#f2cc60" stroke-dasharray="3 3"/>' % (cy - r, cy) + T(358, cy - r + 14, 'V<tspan baseline-shift="sub" font-size="10">max</tspan> = √2 V', 13, fill='#f6e3a8')
g += '<line x1="250" y1="%d" x2="537" y2="%d" stroke="#6cb6ff" stroke-width="2" marker-end="url(#ahb)" marker-start="url(#ahb)"/>' % (cy + r + 14, cy + r + 14) + T(393, cy + r + 32, 'période T = 1/f', 13, 'middle', fill='#cfe3f7')
g += grp(1, '<g class="spin" style="transform-origin:%dpx %dpx">%s</g>' % (cx, cy, arrow(cx, cy, cx + r, cy, 'g', 3.5)) + T(cx, cy + r + 28, 'phaseur tournant à ω', 13, 'middle', 'q'))
# trois mini-diagrammes R, L, C
for k, (name, z, ia, col_s, txt) in enumerate([('R', 'Z̄ = R', 0, 2, 'I en phase'), ('L', 'Z̄ = jωL', -90, 3, 'I en retard de 90°'), ('C', 'Z̄ = −j/(ωC)', 90, 4, 'I en avance de 90°')]):
    x0, y0 = 70 + k * 225, 360
    inner = box(x0 - 50, 260, 200, 195, 'b' if k == 0 else ('o' if k == 1 else 'v'))
    inner += T(x0 - 38, 284, name, 18, fill='#f6e3a8') + T(x0 + 140, 284, z, 14, 'end', 'mono')
    inner += arrow(x0, y0, x0 + 85, y0, 'w') + T(x0 + 90, y0 - 6, 'V̄', 15, fill='#e3e6eb')
    dy = 16 if ia == 0 else 0
    ix, iy = pol(x0, y0 + dy, 62, ia)
    inner += arrow(x0, y0 + dy, ix, iy, 'g') + T(ix + 8, iy + (14 if ia < 0 else -2), 'Ī', 15, fill='#7ee787')
    inner += T(x0 + 50, 445, txt, 13, 'middle', 'q')
    g += grp(col_s, inner)
right = (zone(150, card('À retenir', '<p class="mono">ω = 2πf · V<sub>max</sub> = √2 V</p><p>Le <b>phaseur</b> V̄ = V∠θ garde seulement la valeur <b>efficace</b> et la phase : le temps disparaît.</p>', 'b', s='0-1')
         , card('Impédance', '<p class="mono">Z̄ = R + jX = Z∠φ</p><p>φ = θ<sub>v</sub> − θ<sub>i</sub> · FP = cos φ<br>X &gt; 0 inductif (AR) · X &lt; 0 capacitif (AV)</p>', 'g', s='2-'))
         + zone(300, mcq('Une charge vaut Z̄ = 8 + j6 Ω. Le courant est…', ['en retard de 36.87° sur la tension', 'en avance de 36.87° sur la tension', 'en phase avec la tension', 'en retard de 53.13° sur la tension'], 0,
               'φ = arctan(6/8) = 36.87°. X &gt; 0 : charge inductive, le courant est en <b>retard</b> (AR). 53.13° serait arctan(8/6), l\'angle complémentaire.', 5, 5)
         , fill('Sous 120 V, quel courant efficace (A) traverse cette charge ?', '12', '12 A', '|Z̄| = √(8² + 6²) = 10 Ω, donc I = 120/10 = 12 A.', 6, 'en A')))
S.append(slide(6, 'Phaseurs et impédances',
    head('Chapitre 1 · Circuits monophasés en régime sinusoïdal', 'Du signal sinusoïdal au phaseur, puis à l\'impédance',
         'passer du temporel au phaseur et lire le déphasage de R, L et C.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Une tension alternative : amplitude V<sub>max</sub>, période T, phase θ. Au Québec, f = 60 Hz et ω ≈ 377 rad/s.',
            'Image mentale : une flèche qui tourne à ω. Sa projection verticale redonne v(t). On la fige à t = 0 : c\'est le phaseur V̄.',
            'Résistance : rien ne retarde le courant, Ī est en phase avec V̄.',
            'Inductance : elle s\'oppose aux variations du courant, Ī arrive 90° plus tard (retard, AR).',
            'Condensateur : il se charge d\'abord, le courant passe avant la tension (avance, AV).',
            'À toi : lis l\'angle d\'une impédance.',
            'Et calcule un module.'])
    + sig('<b>CA</b> = courant alternatif · <b>AR / AV</b> = facteur de puissance arrière (inductif) / avant (capacitif) · <b>FP</b> = facteur de puissance, cos φ')))

# =================================================================== 3. Ch1 puissances
ox, oy, k = 60, 410, 30.0
P, Q1, Q2 = 12.0, 12 * math.tan(math.acos(0.75)), 12 * math.tan(math.acos(0.95))
px, q1y, q2y = ox + P * k, oy - Q1 * k, oy - Q2 * k
g = '<line x1="%d" y1="%d" x2="%d" y2="%d" class="ax"/>' % (ox - 10, oy, 640, oy)
g += grp('0-', arrow(ox, oy, px, oy, 'g', 4) + T((ox + px) / 2, oy + 24, 'P = 12 kW (W)', 15, 'middle', fill='#7ee787'))
g += grp('1-', arrow(px, oy, px, q1y, 'o', 4) + T(px + 10, (oy + q1y) / 2, 'Q₁ = 10.58 kvar', 15, fill='#ffa657')
         + arrow(ox, oy, px, q1y, 'w', 3) + T(ox + 120, q1y + 120, 'S₁ = 16.0 kVA', 15, 'end', fill='#e3e6eb')
         + '<path d="M%d,%d A70,70 0 0,0 %.1f,%.1f" fill="none" stroke="#f2cc60"/>' % (ox + 70, oy, ox + 70 * 0.75, oy - 70 * math.sin(math.acos(0.75)))
         + T(*pol(ox, oy, 84, 30), 'φ₁', 15, fill='#f6e3a8'))
g += grp('2-', arrow(px + 40, q1y, px + 40, q2y, 'c', 4) + T(px + 50, (q1y + q2y) / 2 + 5, 'Q<tspan baseline-shift="sub" font-size="10">C</tspan> &lt; 0 : − 6.64 kvar', 15, fill='#6cb6ff')
         + '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#6cb6ff" stroke-dasharray="3 3"/>' % (px, q1y, px + 40, q1y))
g += grp('3-', arrow(ox, oy, px, q2y, 'b', 3.5) + T(ox + 230, q2y + 70, 'S₂ = 12.6 kVA', 15, fill='#f6e3a8')
         + T(px + 10, (oy + q2y) / 2 + 30, 'Q₂ = 3.94 kvar', 14, fill='#ffa657')
         + '<path d="M%d,%d A120,120 0 0,0 %.1f,%.1f" fill="none" stroke="#7ee787"/>' % (ox + 120, oy, ox + 120 * 0.95, oy - 120 * math.sin(math.acos(0.95)))
         + T(*pol(ox, oy, 132, 6), 'φ₂', 15, fill='#d4f5dc'))
g += T(30, 30, 'Triangle des puissances (échelle : 30 px par kW ou kvar)', 14, cls='q')
right = (card('Les trois puissances', '<p class="mono">P = VI cos φ  (W)<br>Q = VI sin φ  (var)<br>S = VI = √(P² + Q²)  (VA)<br>S̄ = V̄ Ī* = P + jQ</p>', 'b')
         + card('Compenser le FP', '<p class="mono">Q<sub>C</sub> = P (tan φ<sub>apc</sub> − tan φ<sub>avc</sub>) &lt; 0<br>C = |Q<sub>C</sub>| / (ω V²)</p><p class="small">P ne change pas : seul Q baisse, donc S et le courant baissent.</p>', 'g', s=2)
         + fill('P = 12 kW, FP 0.75 AR → 0.95 AR. Puissance du banc |Q<sub>C</sub>| (kvar) ?', '6.64', '6.64 kvar',
                'tan φ₁ = 0.882 et tan φ₂ = 0.329 : |Q<sub>C</sub>| = 12 × (0.882 − 0.329) = 6.64 kvar.', 4, 'en kvar', 0.02)
         + fill('Sous 600 V à 60 Hz, quelle capacité C (µF) ?', '48.9', '48.9 µF', 'C = 6640 / (377 × 600²) = 48.9 × 10⁻⁶ F.', 5, 'en µF', 0.02))
S.append(slide(5, 'Puissances et compensation',
    head('Chapitre 1 · Puissances en régime sinusoïdal', 'Le triangle des puissances et la compensation du facteur de puissance',
         'construire P, Q, S et voir pourquoi un condensateur réduit le courant sans changer P.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['P, la puissance active : celle qui chauffe, éclaire ou fait tourner. Elle se mesure en watts.',
            'Une charge inductive absorbe aussi Q (var) pour magnétiser. L\'hypoténuse S est ce que les câbles doivent porter.',
            'Un condensateur absorbe un Q négatif (convention récepteur) : il fournit le réactif à la place du réseau.',
            'Même P, mais S passe de 16.0 à 12.6 kVA : le courant de ligne baisse de 21 %, et les pertes de ligne de 38 %.',
            'À toi : dimensionne le banc de condensateurs.',
            'Puis la capacité.'])
    + sig('<b>FP</b> = facteur de puissance · <b>avc / apc</b> = avant / après compensation (notation du cours) · <b>var</b> = voltampère réactif · <b>VA</b> = voltampère')))

# =================================================================== 4. Ch2 analyse
g = ''
# circuit : nœuds 1 (90,90), 2 (330,90), 3 (570,90), référence 0 en bas (y=300)
g += '<path class="wire" d="M90,300 L90,90 L570,90 L570,300 L90,300"/><path class="wire" d="M330,90 L330,300"/>'
g += box(60, 165, 60, 60, 'y') + T(90, 200, 'V̄s', 15, 'middle', 'mono')
for x, y, t in [(180, 70, 'Z̄₁'), (420, 70, 'Z̄₃')]:
    g += box(x, y, 60, 40) + T(x + 30, y + 26, t, 15, 'middle', 'mono')
for x, t in [(300, 'Z̄₂'), (540, 'Z̄₄')]:
    g += box(x, 170, 60, 50) + T(x + 30, 200, t, 15, 'middle', 'mono')
nodes = [(90, 90, '1'), (330, 90, '2'), (570, 90, '3'), (330, 300, '0')]
for x, y, t in nodes:
    g += grp(1, '<circle cx="%d" cy="%d" r="10" fill="#f2cc60"/>' % (x, y) + T(x + 12, y - 12, t, 15, fill='#f6e3a8'))
g += grp(1, T(30, 360, 'n = 4 nœuds (le nœud 0 sert de référence)', 15, fill='#f6e3a8'))
g += grp(2, T(30, 386, 'B = 5 branches : V̄s, Z̄₁, Z̄₂, Z̄₃, Z̄₄', 15, fill='#cfe3f7'))
for (x, y), lab in [((210, 195), 'Ī₁'), ((450, 195), 'Ī₂')]:
    g += grp(3, '<path d="M%d,%d a42,42 0 1,1 -1,0" fill="none" stroke="#7ee787" stroke-width="2.5" marker-end="url(#ahg)"/>' % (x + 42, y) + T(x, y + 6, lab, 16, 'middle', fill='#7ee787'))
g += grp(3, T(30, 412, 'M = B − n + 1 = 5 − 4 + 1 = 2 courants de maille', 15, fill='#d4f5dc'))
g += grp(4, T(30, 445, 'Nodale : n − 1 = 3 potentiels, dont V̄₁ = V̄s connu → 2 équations seulement.', 14, cls='q'))
right = (card('Analyse nodale (LKC)', '<p>Inconnues : potentiels des nœuds. Somme des courants qui sortent d\'un nœud = 0. Forme matricielle Ȳ V̄ = Ī.</p>', 'b')
         + card('Analyse de maillage (LKT)', '<p>Inconnues : courants de maille. Somme des tensions sur une maille = 0. Forme Z̄ Ī = V̄.</p>', 'g', s=3)
         + card('Boucherot', '<p class="mono">P = ΣP<sub>k</sub> · Q = ΣQ<sub>k</sub> · S = √(P² + Q²)</p><p class="small">Jamais S = ΣS<sub>k</sub> : les S ne s\'additionnent pas.</p>', 'y', s=4)
         + fill('Charge 1 : 6 kW, 8 kvar. Charge 2 : 8 kW, −6 kvar. S totale (kVA) ?', '14.14', '14.14 kVA',
                'P = 14 kW, Q = 2 kvar, S = √(14² + 2²) = 14.14 kVA, et non 10 + 10 = 20 kVA : le réactif du condensateur compense celui de la bobine.', 5, 'en kVA', 0.01))
S.append(slide(5, 'Méthodes d\'analyse',
    head('Chapitre 2 · Méthodes d\'analyse des réseaux', 'Compter avant de calculer : nœuds, branches, mailles, puis Boucherot',
         'choisir la méthode qui demande le moins d\'équations et faire un bilan de puissance sans additionner les S.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Un réseau à une source et quatre impédances. Avant d\'écrire une équation, on compte.',
            'Les nœuds : points où se rejoignent au moins deux éléments. On en choisit un comme référence (0 V).',
            'Les branches : chaque élément entre deux nœuds.',
            'Mailles indépendantes : M = B − n + 1. Ici, deux courants de maille suffisent.',
            'L\'analyse nodale aurait aussi deux inconnues (la source fixe V̄₁). Pour un bilan global, Boucherot est encore plus rapide.',
            'À toi : additionne correctement deux charges.'])
    + sig('<b>LKC / LKT</b> = loi de Kirchhoff en courant (nœuds) / en tension (mailles) · <b>B, n, M</b> = branches, nœuds, mailles indépendantes')))

# =================================================================== 5. Ch3 magnétisme
g = ''
g += '<path d="M40,60 H340 V380 H40 Z M100,120 H280 V320 H100 Z" fill="#1e222b" fill-rule="evenodd" stroke="#4a5263" stroke-width="1.5"/>'
g += '<rect x="331" y="205" width="18" height="30" fill="#0f1115"/>'
g += grp('3-', '<rect x="331" y="205" width="18" height="30" fill="none" stroke="#f2cc60" stroke-width="2.5"/>')
g += T(358, 196, 'entrefer', 13, fill='#f6e3a8') + T(358, 252, 'e = 1 mm', 13, fill='#f6e3a8')
for i in range(6):
    g += '<rect x="28" y="%d" width="84" height="12" rx="4" fill="#3a2a14" stroke="#a8642a"/>' % (150 + i * 22)
g += T(20, 140, 'N = 500', 13, 'end', fill='#ffa657') + T(20, 300, 'I', 15, 'end', fill='#ffa657')
g += grp('1-', '<path class="flow" d="M70,90 H310 V350 H70 Z" fill="none"/>' + T(190, 50, 'flux Φ', 15, 'middle', fill='#f6e3a8'))
g += T(190, 410, 'ℓ = 40 cm, S = 4 cm², μr = 5000', 13, 'middle', 'q')
# circuit équivalent
e2 = '<path class="wire" d="M470,110 H650 V350 H470 Z"/>'
e2 += '<circle cx="470" cy="230" r="28" fill="#2a1d10" stroke="#ffa657" stroke-width="2"/>' + T(470, 236, 'NI', 15, 'middle', fill='#ffa657')
e2 += box(620, 150, 60, 50, 'b') + T(650, 181, 'ℛfe', 15, 'middle', 'mono')
e2 += box(620, 260, 60, 50, '', '3-') + T(650, 291, 'ℛe', 15, 'middle', 'mono')
e2 += T(560, 100, 'Φ →', 15, 'middle', fill='#f6e3a8') + T(560, 390, 'ℱ = (ℛfe + ℛe) Φ', 15, 'middle', 'mono')
g += grp('2-', e2)
g += grp('3-', T(470, 425, 'ℛfe = 0.159 MA·t/Wb', 14, fill='#cfe3f7') + T(470, 448, 'ℛe = 1.989 MA·t/Wb  (12.5 fois plus !)', 14, fill='#f6e3a8'))
right = (card('Analogie d\'Hopkinson', '<p class="mono">ℱ = NI  ⇄  V<br>Φ  ⇄  I<br>ℛ = ℓ/(μ₀ μr S)  ⇄  R<br>ℱ = ℛ Φ  ⇄  V = RI</p>', 'b')
         + zone(300, card('Faraday et Boucherot', '<p class="mono">e = N dΦ/dt<br>V = 4.44 f N B<sub>max</sub> S</p><p class="small">À tension imposée, le flux est imposé : c\'est la base du transformateur.</p>', 'g', s='2-3')
         , fill('Courant I (A) pour établir Φ = 0.5 mWb ?', '2.15', '2.15 A', 'ℱ = Φ (ℛfe + ℛe) = 0.5 × 10⁻³ × 2.148 × 10⁶ = 1074 A·t ; I = 1074 / 500 = 2.15 A.', 4, 'en A', 0.02, e=4)
         , mcq('On double l\'entrefer (2 mm). Le courant nécessaire…', ['reste presque le même', 'double presque (× 1.93)', 'est divisé par deux', 'est multiplié par quatre'], 1,
               'ℛe double et domine la somme : (0.159 + 3.979)/(0.159 + 1.989) = 1.93. L\'entrefer « commande » le circuit.', 5)))
S.append(slide(5, 'Circuits magnétiques',
    head('Chapitre 3 · Circuits magnétiques', 'Un circuit magnétique se calcule comme un circuit électrique',
         'appliquer la loi d\'Hopkinson et voir pourquoi l\'entrefer domine la réluctance.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Un noyau de fer, une bobine de N spires parcourue par I, et une fente d\'air : l\'entrefer.',
            'La bobine pousse un flux Φ qui suit le fer, comme un courant suit un fil.',
            'On dessine le circuit « électrique » équivalent : la f.m.m. NI joue la source, chaque tronçon une réluctance.',
            'L\'air est 5000 fois moins perméable que ce fer : 1 mm d\'air pèse 12.5 fois plus que 40 cm de fer.',
            'À toi : calcule le courant.',
            'Et prévois l\'effet d\'un entrefer doublé.'])
    + sig('<b>f.m.m.</b> = force magnétomotrice ℱ = NI, en ampères-tours (A·t) · <b>ℛ</b> = réluctance (A·t/Wb) · <b>μr</b> = perméabilité relative')))

# =================================================================== 6. Ch3 transfo Kapp + essais
g = ''
g += '<path class="wire" d="M40,120 H560"/><path class="wire" d="M40,320 H560"/>'
g += '<circle cx="40" cy="120" r="5" fill="#e3e6eb"/><circle cx="40" cy="320" r="5" fill="#e3e6eb"/>' + T(30, 226, 'V̄₁', 16, 'end', 'mono')
# transformateur idéal
tr = ''
for i in range(4):
    tr += '<path d="M560,%d a12,12 0 0,1 0,24" fill="none" stroke="#d2a8ff" stroke-width="2.5"/>' % (172 + i * 24 - 48 + 24)
    tr += '<path d="M610,%d a12,12 0 0,0 0,24" fill="none" stroke="#d2a8ff" stroke-width="2.5"/>' % (172 + i * 24 - 48 + 24)
tr += '<line x1="578" y1="150" x2="578" y2="290" stroke="#d2a8ff"/><line x1="592" y1="150" x2="592" y2="290" stroke="#d2a8ff"/>'
tr += '<path class="wire" d="M560,120 V172 M560,268 V320 M610,120 V172 M610,268 V320 M610,120 H660 M610,320 H660"/>'
tr += T(585, 140, 'm : 1', 14, 'middle', fill='#e4dafa') + T(585, 345, 'idéal', 12, 'middle', 'q')
tr += box(640, 180, 40, 80, 'g') + T(660, 225, 'Z̄₂', 14, 'middle', 'mono')
g += tr
g += grp(1, T(470, 400, 'Z̄₂′ = m² Z̄₂ · V̄₂′ = m V̄₂ · Ī₂′ = Ī₂/m', 15, 'middle', fill='#e4dafa'))
mag = '<path class="wire" d="M150,120 V320 M240,120 V320"/>' + box(125, 185, 50, 70, 'v', '4') + T(150, 225, 'Rfe', 14, 'middle', 'mono') + box(215, 185, 50, 70, 'v', '4') + T(240, 225, 'jXm', 14, 'middle', 'mono')
g += grp(2, mag)
ser = box(300, 100, 100, 40, 'o', '5') + T(350, 126, 'Réq', 14, 'middle', 'mono') + box(420, 100, 100, 40, 'o', '5') + T(470, 126, 'jXéq', 14, 'middle', 'mono')
g += grp(3, ser)
g += grp('4-4', T(195, 60, 'Essai à vide : I₀ petit, P₀ ≈ p<tspan baseline-shift="sub" font-size="10">fer</tspan>', 15, 'middle', fill='#e4dafa') + '<path class="flowg" d="M60,140 H195 V300 H60"/>')
g += grp(5, T(410, 60, 'Essai en court-circuit : V<tspan baseline-shift="sub" font-size="10">cc</tspan> petit, P<tspan baseline-shift="sub" font-size="10">cc</tspan> ≈ p<tspan baseline-shift="sub" font-size="10">cu</tspan>', 15, 'middle', fill='#ffa657')
         + '<path class="flow" d="M60,112 H630 M630,328 H60"/>' + T(660, 300, 'court-circuit', 12, 'middle', fill='#f6e3a8'))
right = (card('Transformateur idéal', '<p class="mono">m = N₁/N₂ = V₁/V₂ = I₂/I₁<br>S<sub>n</sub> = V₁ₙ I₁ₙ = V₂ₙ I₂ₙ</p>', 'v')
         + card('Essai à vide (tension nominale)', '<p class="mono">cos φ₀ = P₀/(V₀I₀)<br>Rfe = V₀²/P₀ · Xm = V₀/I<sub>m</sub></p>', 'b', s=4)
         + card('Essai en court-circuit (courant nominal)', '<p class="mono">Zéq = V<sub>cc</sub>/I<sub>cc</sub> · Réq = P<sub>cc</sub>/I<sub>cc</sub>²<br>Xéq = √(Zéq² − Réq²) · u<sub>cc</sub> = V<sub>cc</sub>/V<sub>n</sub></p>', 'y', s=5)
         + fill('25 kVA, 2400/240 V. Essai cc côté HT : 96 V, 10.42 A, 420 W. Xéq (Ω) ?', '8.36', '8.36 Ω',
                'Zéq = 96/10.42 = 9.21 Ω ; Réq = 420/10.42² = 3.87 Ω ; Xéq = √(9.21² − 3.87²) = 8.36 Ω, vus du côté HT (côté de l\'essai).', 6, 'en Ω', 0.02))
S.append(slide(6, 'Transformateur : modèle et essais',
    head('Chapitre 3 · Transformateur monophasé', 'Le schéma de Kapp se construit pièce par pièce, et deux essais le remplissent',
         'savoir ce que représente chaque élément du schéma et quel essai le mesure. Matière d\'examen.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Le transformateur idéal : il échange de la tension contre du courant, sans perte ni déphasage.',
            'Ramener au primaire : la charge vue du primaire vaut m² Z̄₂. Le prime (′) signale une grandeur ramenée.',
            'Le noyau réel : il faut un courant pour le magnétiser (jXm) et il chauffe (Rfe, pertes fer).',
            'Les enroulements réels : résistance (pertes cuivre) et flux de fuite, regroupés en Réq + jXéq.',
            'Essai à vide sous tension nominale : presque tout passe dans la branche magnétisante, P₀ ≈ pertes fer.',
            'Essai en court-circuit à courant nominal : la tension est faible, donc le flux aussi ; P<sub>cc</sub> ≈ pertes cuivre.',
            'À toi : exploite un essai en court-circuit.'])
    + sig('<b>HT / BT</b> = haute / basse tension · <b>Rfe, Xm</b> = résistance des pertes fer, réactance magnétisante · <b>Réq, Xéq</b> = résistance et réactance série équivalentes · <b>u<sub>cc</sub></b> = tension de court-circuit relative')))

# =================================================================== 7. Ch3 régulation et rendement
O = (40, 330)
A = (370, 330)  # noqa
B = (A[0] + 45 * 0.8, A[1] + 45 * 0.6)
C = (B[0] + 100 * 0.6, B[1] - 100 * 0.8)
g = '<line x1="20" y1="330" x2="470" y2="330" class="ax"/>'
g += arrow(O[0], O[1], A[0], A[1], 'w', 3.5) + T(200, 318, 'V̄₂′', 16, 'middle', fill='#e3e6eb')
g += arrow(O[0], O[1], O[0] + 150 * 0.8, O[1] + 150 * 0.6, 'g', 3) + T(O[0] + 150 * 0.8 + 6, O[1] + 150 * 0.6 + 4, 'Ī₂′ (AR, φ)', 14, fill='#7ee787')
g += grp('1-', arrow(A[0], A[1], B[0], B[1], 'o', 3) + T(B[0] + 10, B[1] + 14, 'Réq Ī₂′', 13, fill='#ffa657'))
g += grp('2-', arrow(B[0], B[1], C[0], C[1], 'c', 3) + T(C[0] + 8, (B[1] + C[1]) / 2 + 10, 'jXéq Ī₂′', 13, fill='#6cb6ff'))
g += grp('3-', arrow(O[0], O[1], C[0], C[1], 'b', 3.5) + T(260, 270, 'V̄₁', 16, 'middle', fill='#f6e3a8')
         + '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="330" stroke="#f2cc60" stroke-dasharray="4 4"/>' % (C[0], C[1], C[0])
         + '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="392" stroke="#f2cc60" stroke-dasharray="2 4"/>' % (A[0], A[1], A[0])
         + '<line x1="370" y1="392" x2="%.1f" y2="392" stroke="#f2cc60" stroke-width="2" marker-end="url(#ahy)" marker-start="url(#ahy)"/>' % C[0]
         + T((370 + C[0]) / 2, 412, 'ΔV', 14, 'middle', fill='#f6e3a8'))
g += T(20, 30, 'Diagramme de Kapp (chutes exagérées pour les voir)', 14, cls='q')
f = mapper(520, 40, 160, 150, 0, 1.25, 0.94, 0.99)
eta = lambda x: (x * 25000) / (x * 25000 + 120 + 420 * x * x) if x > 0 else 0.94
eg = axes(520, 40, 160, 150, 'x', 'η', [(0.535, 'x<tspan baseline-shift="sub" font-size="9">opt</tspan>'), (1, '1')], [(0.95, '95 %'), (0.98, '98 %')], f)
eg += curve(f, eta, 0.1, 1.25, 100, color='g')
mx, my = f(0.535, eta(0.535))
eg += '<circle cx="%.1f" cy="%.1f" r="6" fill="#f2cc60"/>' % (mx, my) + '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="190" stroke="#f2cc60" stroke-dasharray="3 3"/>' % (mx, my, mx)
eg += T(600, 232, 'p<tspan baseline-shift="sub" font-size="10">cu</tspan> = p<tspan baseline-shift="sub" font-size="10">fer</tspan> au maximum', 13, 'middle', fill='#f6e3a8')
g += grp('5-', eg)
right = (card('Régulation', '<p class="mono">ε = (V₂,vide − V₂,charge) / V₂,charge<br>ε ≈ (Réq cos φ + Xéq sin φ) I₂′ / V₁ₙ</p><p class="small">sin φ &gt; 0 inductif (AR), sin φ &lt; 0 capacitif (AV).</p>', 'b')
         + zone(330, mcq('Charge capacitive (FP 0.8 AV) : la régulation peut être…', ['négative : V₂ monte au-dessus de sa valeur à vide', 'toujours plus grande qu\'en inductif', 'nulle, car Réq = 0', 'impossible à calculer'], 0,
               'sin φ &lt; 0 rend le terme Xéq sin φ négatif : s\'il domine Réq cos φ, ε &lt; 0 et la tension secondaire remonte.', 4, 4)
         , wrap('5-', card('Rendement', '<p class="mono">η = P/(P + p<sub>fer</sub> + x² P<sub>cc</sub>) · x = S/S<sub>n</sub><br>η max : x<sub>opt</sub> = √(p<sub>fer</sub>/P<sub>cc</sub>)</p>', 'g', s=5)
         + fill('p<sub>fer</sub> = 120 W et P<sub>cc</sub> = 420 W. Taux de charge x<sub>opt</sub> ?', '0.535', '0.535', 'x<sub>opt</sub> = √(120/420) = 0.535 : rendement maximal à 53.5 % de la charge nominale.', 6, 'sans unité', 0.01))))
S.append(slide(6, 'Régulation et rendement',
    head('Chapitre 3 · Transformateur monophasé', 'Pourquoi la tension baisse en charge, et quand le rendement est maximal',
         'construire le diagramme de Kapp, en tirer la formule approchée de ε et trouver x<sub>opt</sub>. Matière d\'examen.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['On part de la tension secondaire ramenée V̄₂′ et du courant Ī₂′, en retard de φ (charge inductive).',
            'Première chute : Réq Ī₂′, parallèle au courant.',
            'Deuxième chute : jXéq Ī₂′, en avance de 90° sur le courant.',
            'V̄₁ ferme le triangle. Projeté sur V̄₂′, l\'écart donne ΔV ≈ (Réq cos φ + Xéq sin φ) I₂′.',
            'Et si la charge est capacitive ?',
            'Rendement : pertes fer constantes, pertes cuivre en x². Le maximum arrive quand les deux sont égales.',
            'À toi.'])
    + sig('<b>ε</b> = régulation de tension · <b>x</b> = taux de charge S/S<sub>n</sub> · <b>p<sub>fer</sub>, p<sub>cu</sub></b> = pertes fer, pertes cuivre')))

# =================================================================== 8. Ch4 système triphasé
cx, cy, r = 190, 230, 120
g = '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#20252e"/>' % (cx, cy, r)
g += grp('0-1', phasor(cx, cy, r, 0, 'a', label='V̄AN'))
g += '<g data-pos="0=0,0|1=120,0|2=0,0">' + phasor(cx, cy, r, -120, 'b', label='V̄BN') + '</g>'
g += '<g data-pos="0=0,0|1=60,103.9|2=0,0">' + phasor(cx, cy, r, 120, 'c', label='V̄CN') + '</g>'
g += grp('1', T(cx, 420, '1 + a + a² = 0 : la somme se referme', 15, 'middle', fill='#f6e3a8'), e='1')
g += grp('2-', phasor(cx, cy, r, 0, 'a', label='V̄AN'))
nbx, nby = pol(cx, cy, r, 60)
g += grp('2-', arrow(cx, cy, nbx, nby, 'b', 2.5, dash='6 4') + T(nbx + 4, nby - 8, '−V̄BN', 13, fill='#f2cc60')
         + '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#f2cc60" stroke-dasharray="3 4"/>' % (cx + r, cy, cx + r + nbx - cx, cy + nby - cy))
abx, aby = pol(cx, cy, r * SQ3, 30)
g += grp('2-', arrow(cx, cy, abx, aby, 'w', 3.5) + T(abx + 6, aby, 'V̄AB = √3 V̄AN ∠30°', 14, fill='#e3e6eb')
         + '<path d="M%d,%d A60,60 0 0,0 %.1f,%.1f" fill="none" stroke="#e3e6eb"/>' % (cx + 60, cy, *pol(cx, cy, 60, 30)) + T(cx + 66, cy - 10, '30°', 13, fill='#e3e6eb'))
# sinusoïdes
for k, (c, ph) in enumerate([('a', 0), ('b', -120), ('c', 120)]):
    g += '<path d="%s" class="cv" stroke="%s" stroke-width="2.2"/>' % (sinpath(430, 390, 260, 50, 1.5, ph), COL[c])
g += '<line x1="430" y1="390" x2="695" y2="390" class="ax"/>' + T(430, 322, 'v<tspan baseline-shift="sub" font-size="10">AN</tspan>, v<tspan baseline-shift="sub" font-size="10">BN</tspan>, v<tspan baseline-shift="sub" font-size="10">CN</tspan> : décalées de 120°', 13, cls='q')
tab = ('<table class="ex"><tr><th>Charge</th><th>V phase</th><th>I ligne</th></tr>'
       '<tr><td>Étoile</td><td>V<sub>L</sub>/√3</td><td>I<sub>L</sub> = I<sub>ph</sub></td></tr>'
       '<tr><td>Triangle</td><td>V<sub>L</sub></td><td>I<sub>L</sub> = √3 I<sub>ph</sub></td></tr></table>')
right = (zone(190, card('Opérateur a', '<p class="mono">a = 1∠120° = −0.5 + j0.866<br>V̄BN = a² V̄AN · V̄CN = a V̄AN</p><p class="small">Séquence directe : B en retard de 120° sur A.</p>', 'b', s='0-2')
         , card('Ligne et phase', '<p class="mono">V<sub>L</sub> = √3 V<sub>ph</sub></p>' + tab, 'y', s='3-'))
         + zone(270, fill('Charge en triangle, 12 + j16 Ω par branche, sur 600 V. Courant de ligne (A) ?', '51.96', '51.96 A',
                'Chaque branche reçoit 600 V : I<sub>ph</sub> = 600/20 = 30 A. En triangle, I<sub>L</sub> = √3 × 30 = 51.96 A.', 4, 'en A', 0.01, e=4)
         , mcq('Même impédance mais branchée en étoile : le courant de ligne devient…', ['3 fois plus petit', '√3 fois plus petit', 'le même', '3 fois plus grand'], 0,
               'En étoile : I<sub>L</sub> = (600/√3)/20 = 17.32 A = 51.96/3. C\'est la base du démarrage étoile-triangle du chapitre 7.', 5)))
S.append(slide(5, 'Le système triphasé',
    head('Chapitre 4 · Circuits triphasés équilibrés', 'Trois phaseurs à 120°, et d\'où vient le facteur √3',
         'manipuler l\'opérateur a, construire V̄AB et passer de l\'étoile au triangle. Matière d\'examen.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Trois tensions de même valeur, décalées de 120° : en séquence directe, A puis B puis C.',
            'Mises bout à bout, elles se referment : leur somme est nulle. C\'est pour ça qu\'une charge équilibrée n\'a pas de courant de neutre.',
            'V̄AB = V̄AN − V̄BN : la diagonale vaut √3 fois la tension de phase et elle est en avance de 30°.',
            'En étoile, chaque impédance voit la tension de phase ; en triangle, la tension de ligne.',
            'À toi : charge en triangle.',
            'Et la même en étoile.'])
    + sig('<b>V<sub>L</sub>, V<sub>ph</sub></b> = tension de ligne (entre deux lignes) / tension de phase (aux bornes d\'une branche) · <b>a</b> = opérateur de rotation de 120°')))

# =================================================================== 9. Ch4 puissance, deux wattmètres
g = ''
for k, (lab, y) in enumerate([('A', 50), ('B', 120), ('C', 190)]):
    g += '<path class="wire" d="M30,%d H560"/>' % y + T(22, y + 5, lab, 15, 'end', fill=COL['abc'[k]])
g += box(560, 30, 130, 180, 'g') + T(625, 115, 'charge', 14, 'middle') + T(625, 135, 'triphasée', 14, 'middle')
w = box(200, 32, 80, 36, 'b', '1') + T(240, 56, 'W₁', 15, 'middle', 'mono') + box(200, 102, 80, 36, 'b', '1') + T(240, 126, 'W₂', 15, 'middle', 'mono')
w += '<path d="M240,68 V82 M240,82 H360 V190" stroke="#6cb6ff" stroke-width="1.6" fill="none" stroke-dasharray="4 3"/>'
w += '<path d="M240,138 V160 H330 V190" stroke="#6cb6ff" stroke-width="1.6" fill="none" stroke-dasharray="4 3"/>'
w += T(380, 160, 'bobines tension vers C', 12, fill='#cfe3f7')
g += grp('1-', w)
f = mapper(70, 260, 560, 170, -90, 90, -0.6, 1.05)
cg = axes(70, 260, 560, 170, 'φ', 'P/(V<tspan baseline-shift="sub" font-size="9">L</tspan>I<tspan baseline-shift="sub" font-size="9">L</tspan>)', [(-60, '−60°'), (0, '0'), (60, '60°'), (90, '90°')], [(0, '0'), (1, '1')], f)
cg += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#4a5263" stroke-dasharray="3 3"/>' % (*f(-90, 0), *f(90, 0))
cg += curve(f, lambda p: math.cos(math.radians(30 - p)), -90, 90, color='c') + T(*f(20, 1.06), 'P₁', 15, fill='#6cb6ff')
cg += curve(f, lambda p: math.cos(math.radians(30 + p)), -90, 90, color='o') + T(*f(-82, 0.82), 'P₂', 15, fill='#ffa657')
cg += '<circle cx="%.1f" cy="%.1f" r="6" fill="#f2cc60"/>' % f(60, 0) + T(f(60, 0)[0] - 10, f(60, 0)[1] + 22, 'P₂ = 0 à φ = 60° (FP 0.5)', 13, 'end', fill='#f6e3a8')
g += grp('2-', cg)
g = svg(700, 460, g)
right = (card('Puissances (équilibré)', '<p class="mono">P = √3 V<sub>L</sub> I<sub>L</sub> cos φ<br>Q = √3 V<sub>L</sub> I<sub>L</sub> sin φ</p><p class="small">φ = angle de l\'impédance d\'une phase. Ligne : pertes 3R<sub>ℓ</sub>I<sub>L</sub>², réactif 3X<sub>ℓ</sub>I<sub>L</sub>². Triangle → étoile : Z<sub>Y</sub> = Z<sub>Δ</sub>/3.</p>', 'b')
         + zone(300, wrap('1-3', card('Deux wattmètres', '<p class="mono">P = P₁ + P₂<br>Q = √3 (P₁ − P₂)</p><p class="small">Q par cette formule : charge équilibrée seulement.</p>', 'y')
         + fill('W₁ = 8 kW, W₂ = 4 kW (équilibré). Q (kvar) ?', '6.93', '6.93 kvar', 'Q = √3 × (8 − 4) = 6.93 kvar ; P = 12 kW ; tan φ = 0.577, donc φ = 30° et FP = 0.866 AR.', 3, 'en kvar', 0.01))
         , mcq('W₂ indique une valeur négative. La charge a…', ['un FP inférieur à 0.5', 'un FP égal à 1', 'une erreur de branchement certaine', 'un FP capacitif obligatoirement'], 0,
               'P₂ = V<sub>L</sub>I<sub>L</sub> cos(30° + φ) &lt; 0 quand φ &gt; 60°, soit FP &lt; 0.5. Ce n\'est pas une erreur : on garde le signe dans P = P₁ + P₂.', 4)))
S.append(slide(4, 'Puissance triphasée',
    head('Chapitre 4 · Puissances en triphasé', 'Puissance triphasée et méthode des deux wattmètres',
         'calculer P et Q d\'une charge triphasée et interpréter les lectures de deux wattmètres. Matière d\'examen.')
    + '<div class="content">' + split(g, right) + '</div>'
    + caps(['Trois lignes, une charge triphasée. Équivalent monophasé : on calcule une seule phase (étoile équivalente), puis on multiplie par 3.',
            'Deux wattmètres suffisent sur trois fils : chacun mesure un courant de ligne et une tension par rapport à la troisième ligne.',
            'Leurs lectures dépendent de φ : égales à FP = 1, P₂ s\'annule à φ = 60° et devient négative au-delà.',
            'À toi : retrouve Q à partir des lectures.',
            'Interprète une lecture négative.'])
    + sig('<b>W₁, W₂</b> = wattmètres · <b>R<sub>ℓ</sub>, X<sub>ℓ</sub></b> = résistance et réactance d\'un conducteur de ligne · <b>FP</b> = facteur de puissance')))

# =================================================================== 10. Ch5 Millman
N = (220, 235)
sc = 1.25
g = ''
tips = {}
for c, ang in [('a', 0), ('b', -120), ('c', 120)]:
    tips[c] = pol(N[0], N[1], 120 * sc, ang)
    g += phasor(N[0], N[1], 120 * sc, ang, c, label='V̄' + c, loff=22)
g += '<g data-pos="0=0,0|3=37.5,0"><circle cx="%d" cy="%d" r="8" fill="#f2cc60" class="dot"/></g>' % N
g += grp('0-2', T(N[0] - 12, N[1] + 26, 'n = N', 14, 'end', fill='#f6e3a8'))
g += grp('3-', T(N[0] + 46, N[1] + 28, 'n', 15, fill='#f6e3a8') + T(N[0] - 14, N[1] + 26, 'N', 14, 'end', 'q')
         + arrow(N[0], N[1] + 4, N[0] + 37.5, N[1] + 4, 'o', 2.5) + T(N[0] + 18, N[1] - 10, 'V̄nN', 13, 'middle', fill='#ffa657'))
nn = (N[0] + 37.5, N[1])
for c in 'abc':
    g += grp('4-', '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2" stroke-dasharray="7 4"/>' % (nn[0], nn[1], tips[c][0], tips[c][1], COL[c]))
g += grp('4-', T(30, 445, 'V̄an = 90 V  ·  V̄bn = V̄cn = 137.5 V  (+15 % !)', 15, fill='#f6e3a8'))
# schéma
sch = ''
for k, (c, z) in enumerate([('a', 'Za = 10 Ω'), ('b', 'Zb = 20 Ω'), ('c', 'Zc = 20 Ω')]):
    y = 60 + k * 70
    sch += '<path class="wire" d="M470,%d H560"/>' % y + box(560, y - 16, 70, 32, 'v') + T(595, y + 5, z.split(' = ')[0], 13, 'middle', 'mono') + T(595, y + 31, z.split(' = ')[1], 12, 'middle', 'q')
    sch += T(462, y + 5, c, 14, 'end', fill=COL[c])
sch += '<path class="wire" d="M630,60 H680 V200 M630,130 H680 M630,200 H680"/><circle cx="680" cy="130" r="5" fill="#f2cc60"/>' + T(686, 120, 'n', 13, fill='#f6e3a8')
sch += '<path d="M680,200 V250 H470" stroke="#7ee787" stroke-width="3" fill="none" data-e="2" data-s="0"/>'
sch += '<g data-s="1" data-e="2">' + T(560, 270, 'neutre : Ī<tspan baseline-shift="sub" font-size="10">N</tspan> = Īa + Īb + Īc', 13, 'middle', fill='#7ee787') + '</g>'
sch += '<g data-s="3"><path d="M680,200 V225" stroke="#7ee787" stroke-width="3"/><path d="M470,250 H600" stroke="#7ee787" stroke-width="3"/>' + T(640, 254, '✕', 18, 'middle', fill='#ff8b80') + T(560, 280, 'neutre rompu', 13, 'middle', fill='#ffd2cc') + '</g>'
g += sch
right = (card('Avec neutre (4 fils)', '<p class="mono">Īk = V̄k / Z̄k · Ī<sub>N</sub> = Īa + Īb + Īc</p><p class="small">Chaque phase garde la tension de phase de la source.</p>', 'g')
         + fill('Va = 120∠0°, Za = 10 Ω, Zb = Zc = 20 Ω (résistances). |Ī<sub>N</sub>| (A) ?', '6', '6 A',
                'Īa = 12∠0°, Īb = 6∠−120°, Īc = 6∠120°. Īb + Īc = −6 A, donc Ī<sub>N</sub> = 12 − 6 = 6∠0° A.', 2, 'en A', 0.01)
         + card('Sans neutre : Millman', '<p class="mono">V̄nN = Σ V̄k Ȳk / Σ Ȳk<br>V̄kn = V̄k − V̄nN</p>', 'y', s=3)
         + fill('V̄nN (V) dans ce cas ?', '30', '30∠0° V', 'V̄nN = (12∠0° + 6∠−120° + 6∠120°)/(0.1 + 0.05 + 0.05) = 6/0.2 = 30∠0° V.', 5, 'en V', 0.01))
S.append(slide(5, 'Neutre rompu et Millman',
    head('Chapitre 5 · Triphasé déséquilibré', 'Le neutre tient les tensions en place ; rompu, le point neutre se déplace',
         'calculer Ī<sub>N</sub> avec neutre, puis V̄nN par Millman et les tensions de la charge sans neutre. Matière d\'examen.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Source équilibrée de 120 V par phase. La charge est déséquilibrée : la phase a consomme deux fois plus.',
            'Neutre relié : n est collé à N, chaque impédance reçoit 120 V. Le neutre ramène la différence des courants.',
            'À toi : calcule le courant de neutre.',
            'Le neutre se rompt : plus rien ne tient n en place. Il glisse vers la phase la plus chargée (la plus forte admittance).',
            'Les tensions de la charge se lisent du nouveau point n : la phase a tombe à 90 V, b et c montent à 137.5 V. Danger pour les appareils.',
            'À toi : retrouve le déplacement par Millman.'])
    + sig('<b>Ȳ</b> = admittance, 1/Z̄ (siemens) · <b>N, n</b> = neutre de la source, neutre de la charge (notation du chapitre 5)')))

# =================================================================== 11. Ch5 composantes symétriques
g = ''
sets = [('Homopolaire (0)', [(0, 0), (0, 0), (0, 0)], 20, 1, 'V̄₀ identiques'),
        ('Directe (1)', [(0, 0), (-120, 0), (120, 0)], 100, 2, 'ordre a → b → c'),
        ('Inverse (2)', [(0, 0), (120, 0), (-120, 0)], 30, 3, 'ordre a → c → b')]
for k, (t, angs, mag, st_, sub) in enumerate(sets):
    cx = 110 + k * 230
    inner = box(cx - 100, 10, 210, 205, ['g', 'b', 'v'][k]) + T(cx + 5, 34, t, 15, 'middle', fill='#e3e6eb') + T(cx + 5, 205, sub, 12, 'middle', 'q')
    for j, (ang, _) in enumerate(angs):
        if k == 0:
            inner += arrow(cx - 30, 95 + j * 22, cx - 30 + mag * 2.5, 95 + j * 22, 'abc'[j], 3)
        else:
            x, y = pol(cx + 5, 120, mag * (0.75 if k == 1 else 2.0), ang)
            inner += arrow(cx + 5, 120, x, y, 'abc'[j], 3)
    inner += T(cx + 5, 58, '|V̄%d| = %d V' % (k, mag), 13, 'middle', fill='#f6e3a8')
    g += grp(st_, inner)
# ensemble déséquilibré
res = [(150, 0), (75.5, -126.6), (75.5, 126.6)]
rc = (130, 345)
inner = T(20, 245, 'Ensemble déséquilibré V̄a, V̄b, V̄c', 14, cls='q')
for j, (m, a_) in enumerate(res):
    inner += phasor(rc[0], rc[1], m * 0.62, a_, 'abc'[j], label='V̄' + 'abc'[j], loff=16)
g += inner
# chaîne pour Vb
s0 = (560, 280)
p1 = (s0[0] + 20 * 1.4, s0[1])
p2 = (p1[0] - 50 * 1.4, p1[1] + 86.6 * 1.4)
p3 = (p2[0] - 15 * 1.4, p2[1] - 25.98 * 1.4)
ch = T(470, 255, 'V̄b = V̄₀ + a² V̄₁ + a V̄₂', 15, fill='#f6e3a8')
ch += arrow(s0[0], s0[1], p1[0], p1[1], 'g', 3) + arrow(p1[0], p1[1], p2[0], p2[1], 'c', 3) + arrow(p2[0], p2[1], p3[0], p3[1], 'v', 3)
ch += arrow(s0[0], s0[1], p3[0], p3[1], 'b', 3.5, dash='7 4') + T(p3[0] - 8, p3[1] + 4, 'V̄b', 15, 'end', fill='#f2cc60')
g += grp(4, ch)
right = (card('Théorème de Fortescue', '<p class="mono">V̄₀ = (V̄a + V̄b + V̄c)/3<br>V̄₁ = (V̄a + aV̄b + a²V̄c)/3<br>V̄₂ = (V̄a + a²V̄b + aV̄c)/3</p>', 'b', s=4)
         + card('Ce que chaque séquence fait', '<p class="small">Directe : le fonctionnement normal. Inverse : un champ qui tourne à l\'envers, qui chauffe les moteurs. Homopolaire : elle revient par le neutre, Ī<sub>N</sub> = 3Ī₀. Indice k₂ = |V̄₂|/|V̄₁|.</p>', 'y', s=5)
         + fill('Une seule phase chargée : Īa = 30 A, Īb = Īc = 0. |Ī₀| (A) ?', '10', '10 A', 'Ī₀ = (30 + 0 + 0)/3 = 10 A, et Ī<sub>N</sub> = 3Ī₀ = 30 A : tout le courant revient par le neutre. Ici Ī₁ = Ī₂ = 10 A aussi.', 6, 'en A', 0.01))
S.append(slide(6, 'Composantes symétriques',
    head('Chapitre 5 · Composantes symétriques', 'Tout ensemble déséquilibré = trois ensembles équilibrés superposés',
         'reconnaître les séquences 0, 1, 2 et appliquer les formules de Fortescue. Matière d\'examen.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Trois tensions de modules et d\'angles inégaux : impossible d\'utiliser l\'équivalent monophasé tel quel.',
            'Idée de Fortescue : un ensemble homopolaire, trois phaseurs identiques…',
            '… plus un ensemble direct, équilibré dans l\'ordre a, b, c…',
            '… plus un ensemble inverse, équilibré dans l\'ordre a, c, b.',
            'On additionne phase par phase : pour b, V̄₀ + a²V̄₁ + aV̄₂ redonne exactement V̄b. Ici V̄₀ = 20, V̄₁ = 100, V̄₂ = 30 V.',
            'Chaque séquence a un effet physique précis.',
            'À toi.'])
    + sig('<b>0, 1, 2</b> = séquences homopolaire, directe, inverse · <b>k₂</b> = taux de déséquilibre inverse, en % · <b>NEMA</b> = <i>National Electrical Manufacturers Association</i> (autre indice de déséquilibre)')))

# =================================================================== 12. Révision QCM
qs = ('<div class="qs" style="display:grid;grid-template-columns:1fr 1fr;gap:10px">'
      + mcq('1. L\'essai en court-circuit d\'un transformateur mesure surtout…', ['les pertes cuivre au courant nominal', 'les pertes fer', 'le courant magnétisant', 'le rapport m'], 0,
            'Sous tension réduite, le flux est faible : les pertes fer sont négligeables et P<sub>cc</sub> ≈ pertes cuivre nominales.')
      + mcq('2. Une impédance Z<sub>Δ</sub> en triangle équivaut, en étoile, à…', ['Z<sub>Δ</sub>/3', '3 Z<sub>Δ</sub>', 'Z<sub>Δ</sub>/√3', 'Z<sub>Δ</sub>'], 0,
            'Z<sub>Y</sub> = Z<sub>Δ</sub>/3 (cas équilibré de Kennelly). C\'est ce qu\'on fait avant l\'équivalent monophasé.')
      + mcq('3. P = W₁ + W₂ (deux wattmètres) est valable…', ['pour toute charge à trois fils, équilibrée ou non', 'seulement si la charge est équilibrée', 'seulement avec un neutre', 'seulement si FP &gt; 0.5'], 0,
            'Le bilan P = W₁ + W₂ vaut pour toute charge à trois fils. C\'est Q = √3 (W₁ − W₂) qui exige l\'équilibre.')
      + mcq('4. On ajoute un condensateur à une charge inductive. Que reste constant ?', ['P', 'Q', 'S', 'le courant de ligne'], 0,
            'Un condensateur idéal n\'absorbe pas de puissance active : P est inchangée, Q et S baissent, donc le courant aussi.')
      + '</div>')
S.append(slide(0, 'Révision QCM',
    head('Révision', 'Quatre QCM pour vérifier les pièges des chapitres 1 à 5', 'repérer les confusions les plus fréquentes avant d\'attaquer les machines.')
    + '<div class="content">' + qs + '</div>' + sig('')))

# =================================================================== 13. Feuille de notes
cols = [('Ch. 1 · Monophasé', '<p class="mono">V<sub>max</sub> = √2 V · ω = 2πf<br>Z̄ = R + jX · Ȳ = 1/Z̄ = G + jB<br>P = VI cos φ · Q = VI sin φ<br>S̄ = V̄Ī* = P + jQ<br>Q<sub>C</sub> = P(tan φ<sub>apc</sub> − tan φ<sub>avc</sub>)<br>C = |Q<sub>C</sub>|/(ωV²)</p>', 'b'),
        ('Ch. 2 · Analyse', '<p>Compter n, B → M = B − n + 1<br>Nodale : n − 1 potentiels (LKC)<br>Maillage : M courants (LKT)<br>Transfert max : Z̄<sub>C</sub> = Z̄<sub>th</sub>*, P<sub>max</sub> = V<sub>th</sub>²/(4R<sub>th</sub>)<br>Boucherot : ΣP, ΣQ, puis S</p>', 'g'),
        ('Ch. 3 · Magnétisme', '<p class="mono">ℛ = ℓ/(μ₀μr S) · NI = ℛΦ<br>V = 4.44 f N B<sub>max</sub> S</p><p>Entrefer → domine ℛ, linéarise.</p>', 'v'),
        ('Ch. 3 · Transformateur', '<p class="mono">m = N₁/N₂ = V₁/V₂ = I₂/I₁<br>Z₂′ = m²Z₂<br>Vide : Rfe = V₀²/P₀, Xm = V₀/I<sub>m</sub><br>CC : Zéq = V<sub>cc</sub>/I<sub>cc</sub>, Réq = P<sub>cc</sub>/I<sub>cc</sub>²<br>ε ≈ (Réq cos φ + Xéq sin φ) I₂′/V₁ₙ<br>x<sub>opt</sub> = √(p<sub>fer</sub>/P<sub>cc</sub>)</p>', 'y'),
        ('Ch. 4 · Équilibré', '<p class="mono">V<sub>L</sub> = √3 V<sub>ph</sub> (∠+30°)<br>Δ : I<sub>L</sub> = √3 I<sub>ph</sub> · Z<sub>Y</sub> = Z<sub>Δ</sub>/3<br>P = √3 V<sub>L</sub>I<sub>L</sub> cos φ<br>P = P₁ + P₂ · Q = √3(P₁ − P₂)<br>C<sub>Y</sub> = Q<sub>C</sub>/(ωV<sub>L</sub>²) · C<sub>Δ</sub> = C<sub>Y</sub>/3</p>', 'b'),
        ('Ch. 5 · Déséquilibré', '<p class="mono">Ī<sub>N</sub> = Īa + Īb + Īc<br>V̄nN = ΣV̄kȲk/ΣȲk<br>V̄₀,₁,₂ = (V̄a + {1,a,a²}V̄b + {1,a²,a}V̄c)/3<br>Ī<sub>N</sub> = 3Ī₀ · k₂ = |V̄₂|/|V̄₁|<br>Défaut phase-terre : Ī<sub>déf</sub> = 3V̄<sub>pré</sub>/(Z̄₁+Z̄₂+Z̄₀+3Z̄<sub>f</sub>)</p>', 'r')]
S.append(feuille('Les formules des chapitres 1 à 5 à recopier', cols))

# =================================================================== 14. Lexique
S.append(lexique([('AR / AV', 'facteur de puissance arrière (inductif) / avant (capacitif)'), ('avc / apc', 'avant / après compensation'),
                  ('B, n, M', 'branches, nœuds, mailles indépendantes d\'un réseau'), ('CA', 'courant alternatif'),
                  ('CC / cc', 'courant continu ; « cc » en indice : court-circuit (essai)'), ('ε', 'régulation de tension du transformateur'),
                  ('f.m.m.', 'force magnétomotrice ℱ = NI (ampères-tours)'), ('FP', 'facteur de puissance, cos φ'),
                  ('HT / BT', 'haute tension / basse tension'), ('k₂, k₀', 'taux de déséquilibre inverse, homopolaire'),
                  ('LKC / LKT', 'lois de Kirchhoff en courant / en tension'), ('NEMA', 'National Electrical Manufacturers Association'),
                  ('ℛ', 'réluctance, A·t/Wb'), ('Rfe, Xm', 'résistance des pertes fer, réactance magnétisante'),
                  ('Réq, Xéq', 'résistance et réactance série équivalentes'), ('u<sub>cc</sub>', 'tension de court-circuit relative, en %'),
                  ('V<sub>L</sub>, V<sub>ph</sub>', 'tension de ligne, tension de phase'), ('x, β', 'taux de charge S/S<sub>n</sub> (x au ch. 3, β au ch. 8)')]))

ecrire(OUT, 'ELE3400 – Révision des chapitres 1 à 5', 'Révision ch. 1 à 5', S)
