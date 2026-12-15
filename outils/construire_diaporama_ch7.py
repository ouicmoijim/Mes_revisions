#!/usr/bin/env python3
"""Diaporama court d'introduction visuelle : chapitre 7, machine asynchrone (et aperçu de la machine synchrone).
Contenu tiré uniquement des notes de cours du professeur (Chapitre 7.pdf)."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_intro import *  # noqa

CH = 'Chapitre 7 · Machine asynchrone'
S = []


def spin(inner, cx, cy, dur, s_='', sens=-360):
    """Groupe tournant en continu autour de (cx, cy)."""
    a = '<g>%s<animateTransform attributeName="transform" type="rotate" from="0 %s %s" to="%s %s %s" dur="%ss" repeatCount="indefinite"/></g>' % (
        inner, cx, cy, sens, cx, cy, dur)
    return grp(s_, a) if s_ != '' else a


# ------------------------------------------------------------------ 1. Accueil
plan = [(2, 'Le champ tournant et la vitesse de synchronisme'), (3, 'Le glissement : le rotor ne rattrape jamais le champ'), (4, 'Le bilan de puissance'),
        (5, 'Le schéma équivalent et les essais'), (6, 'La courbe couple-vitesse'), (7, 'Aperçu : la machine synchrone'), (8, 'Lexique')]
cards = (NAV_CARD
         + exam_card(['n<sub>s</sub> = 120f/p, glissement s, fréquence rotorique f<sub>r</sub> = sf',
                      'bilan : P<sub>a</sub>, p<sub>js</sub>, P<sub>tr</sub>, p<sub>jr</sub> = sP<sub>tr</sub>, P<sub>em</sub>, P<sub>u</sub>, η, couple utile',
                      'schéma équivalent : courant et couple de démarrage (s = 1)',
                      'alimentation à V/f constant : nouvelle vitesse'], 'Ce que l\'examen demande (problème P4)')
         + next_card('notes_ch7_machine_asynchrone.html', 'simulateur du bilan de puissance en fonction du glissement, courbe couple-vitesse, exercices type examen.'))
S.append(accueil(4, TH, CH, 'Un champ qui tourne, un rotor qui le suit',
                 'comprendre d\'où vient le couple d\'un moteur asynchrone et suivre la puissance du réseau jusqu\'à l\'arbre.',
                 plan, cards, '<b>MAS</b> = machine asynchrone · <b>n<sub>s</sub></b> = vitesse de synchronisme · <b>s</b> = glissement'))

# ------------------------------------------------------------------ 2. Champ tournant
C = (210, 230)
g = '<circle cx="%d" cy="%d" r="170" fill="#171a21" stroke="#5a6273" stroke-width="3"/><circle cx="%d" cy="%d" r="120" fill="#0f1115" stroke="#5a6273" stroke-width="2"/>' % (C + C)
for ang, c, nm in [(90, 'a', 'A'), (-30, 'b', 'B'), (210, 'c', 'C')]:
    for sgn, tag in [(1, ''), (-1, '′')]:
        x, y = pol(C[0], C[1], 145, ang if sgn == 1 else ang + 180)
        g += '<rect x="%.1f" y="%.1f" width="28" height="28" rx="5" fill="%s" fill-opacity=".25" stroke="%s" stroke-width="2"/>' % (x - 14, y - 14, COL[c], COL[c])
        g += T(x, y + 5, nm + tag, 13, 'middle', fill=COL[c])
g += T(C[0], 28, 'Stator : 3 enroulements décalés de 120°', 13, 'middle', fill='#cfe3f7')
g += '<circle cx="%d" cy="%d" r="70" fill="#1e222b" stroke="#9aa4b2" stroke-width="2"/>' % C + T(C[0], C[1] + 95, 'rotor', 12, 'middle', 'q')
x2, y2 = C[0], C[1] - 105
fld = arrow(C[0], C[1] + 105, x2, y2, 'g', 5) + T(C[0] + 10, y2 + 20, 'N', 15, 'start', fill='#d4f5dc') + T(C[0] + 10, C[1] + 98, 'S', 15, 'start', fill='#d4f5dc')
g += grp('1-', spin(fld, C[0], C[1], 3, sens=360))
g += grp('1-', T(C[0], 440, 'champ résultant : amplitude constante, tourne à n_s', 13, 'middle', fill='#d4f5dc').replace('n_s', 'n' + sub('s')))
tab = T(560, 60, 'À 60 Hz', 14, 'middle', fill='#f6e3a8')
for i, (p, ns) in enumerate([(2, 3600), (4, 1800), (6, 1200), (8, 900)]):
    tab += T(510, 92 + 26 * i, 'p = %d' % p, 13.5, 'start', 'mono', '#e3e6eb') + T(640, 92 + 26 * i, '%d tr/min' % ns, 13.5, 'end', 'mono', '#d4f5dc')
g += grp('2-', '<rect x="490" y="38" width="160" height="160" rx="8" fill="#2a2410" stroke="#a8862a"/>' + tab)
right = zone(460,
             card('Le stator', '<p class="small">Trois enroulements identiques, décalés de 120° dans l\'espace, alimentés par trois courants décalés de 120° dans le temps.</p>', 'b', s='0-0'),
             card('Champ tournant (Ferraris)', '<p class="small">La somme des trois champs a une amplitude constante et tourne à la <b>vitesse de synchronisme</b> :</p><div class="formula sm">n<sub>s</sub> = 120 f / p &nbsp; (tr/min)</div><p class="small">p = nombre <b>total</b> de pôles. Inverser deux phases inverse le sens.</p>', 'g', s='1-2'),
             fill('Moteur à 10 pôles alimenté à 50 Hz. Vitesse de synchronisme n<sub>s</sub> (tr/min) ?', '600', 'n<sub>s</sub> = 120 × 50/10 = 600 tr/min',
                  'Plus il y a de pôles, plus le champ tourne lentement : chaque paire de pôles ajoute une période électrique par tour.', 3))
S.append(slide(3, 'Champ tournant',
    head(CH, 'Le champ tournant et la vitesse de synchronisme', 'voir comment trois courants fixes créent un champ qui tourne.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Le stator porte trois enroulements (A-A′, B-B′, C-C′) décalés de 120°.',
            'Alimentés en triphasé, ils créent un champ unique qui tourne à vitesse constante : un aimant tournant, sans pièce mobile.',
            'Sa vitesse dépend de la fréquence et du nombre de pôles.',
            'À toi.'])
    + sig('<b>n<sub>s</sub></b> = vitesse de synchronisme (tr/min) · <b>p</b> = nombre total de pôles · <b>f</b> = fréquence du réseau')))

# ------------------------------------------------------------------ 3. Glissement
C = (170, 190)
g = '<circle cx="%d" cy="%d" r="130" fill="#171a21" stroke="#5a6273" stroke-width="3"/>' % C
g += spin(arrow(C[0], C[1], C[0], C[1] - 120, 'g', 5), C[0], C[1], 2.0, sens=360)
g += grp('1-', spin('<circle cx="%d" cy="%d" r="60" fill="#1e222b" stroke="#ffa657" stroke-width="2"/>' % C + arrow(C[0], C[1], C[0], C[1] - 58, 'o', 4), C[0], C[1], 2.25, sens=360))
g += T(C[0], 345, 'vert : champ (n_s) · orange : rotor (n)'.replace('n_s', 'n' + sub('s')), 13, 'middle', 'q')
x0, x1, yb = 360, 640, 120
g += line(x0, yb, x1, yb, '#5a6273', 6) + T(x0, yb + 24, '0', 12, 'middle', 'q') + T(x1, yb + 24, 'n' + sub('s'), 13, 'middle', fill='#d4f5dc')
xn = x0 + (x1 - x0) * 0.94
g += grp('1-', node(xn, yb, COL['o'], 7) + T(xn - 4, yb - 14, 'n', 14, 'middle', fill=COL['o']))
g += grp('2-', '<path d="M%.1f,%d V%d H%d V%d" fill="none" stroke="#f2cc60" stroke-width="2"/>' % (xn, yb + 30, yb + 38, x1, yb + 30)
         + T((xn + x1) / 2, yb + 58, 'n' + sub('s') + ' − n', 13, 'middle', fill='#f6e3a8')
         + T(500, 210, 's = (n' + sub('s') + ' − n) / n' + sub('s'), 17, 'middle', 'mono', '#f6e3a8')
         + T(500, 240, 'quelques % en charge nominale', 13, 'middle', 'q'))
g += grp('3-', T(500, 300, 'Le rotor voit le champ défiler à n' + sub('s') + ' − n :', 13, 'middle', fill='#e3e6eb')
         + T(500, 330, 'f' + sub('r') + ' = s f', 17, 'middle', 'mono', '#d4f5dc')
         + T(500, 360, 's = 1 : démarrage (n = 0)', 13, 'middle', 'q') + T(500, 382, 's = 0 : synchronisme, aucun couple', 13, 'middle', 'q')
         + T(500, 404, 's < 0 : génératrice', 13, 'middle', 'q'))
right = zone(460,
             card('Pourquoi « asynchrone »', '<p class="small">Le couple vient des courants <b>induits</b> dans le rotor (à cage ou bobiné). S\'il tournait aussi vite que le champ, il ne verrait plus de variation de flux : plus de courant, plus de couple.</p>', 'b', s='0-1'),
             card('Le glissement', '<p class="small">Écart relatif entre le champ et le rotor ; n = (1 − s) n<sub>s</sub>.</p>', 'y', s='2-3'),
             fill('Moteur à 4 pôles, 60 Hz, qui tourne à 1746 tr/min. Fréquence des courants rotoriques f<sub>r</sub> (Hz) ?', '1.8',
                  's = (1800 − 1746)/1800 = 0.03, f<sub>r</sub> = 0.03 × 60 = 1.8 Hz', 'n<sub>s</sub> = 1800 tr/min, s = 0.03. Le rotor « voit » un champ très lent : 1.8 Hz.', 4))
S.append(slide(4, 'Glissement',
    head(CH, 'Le glissement : le rotor ne rattrape jamais le champ', 'définir s et f<sub>r</sub>, et savoir ce que valent s au démarrage et au synchronisme.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Le champ tourne à la vitesse de synchronisme.',
            'Le rotor l\'entraîne derrière lui, un peu moins vite : n &lt; n<sub>s</sub>.',
            'L\'écart relatif est le glissement s.',
            'C\'est cet écart qui induit les courants rotoriques, à la fréquence sf.',
            'À toi.'])
    + sig('<b>s</b> = glissement · <b>f<sub>r</sub></b> = fréquence des courants rotoriques · <b>n</b> = vitesse du rotor')))

# ------------------------------------------------------------------ 4. Bilan de puissance
xs = [30, 190, 360, 520]
labs = [('P' + sub('a'), 'absorbée', '√3 V' + sub('L') + 'I' + sub('L') + ' cos φ'), ('P' + sub('tr'), 'transmise', 'au rotor'),
        ('P' + sub('em'), 'électromagnétique', '(1 − s) P' + sub('tr')), ('P' + sub('u'), 'utile', 'sur l\'arbre')]
cols = ['c', 'g', 'v', 'o']
g = ''
for i, ((nm, d1, d2), x, c) in enumerate(zip(labs, xs, cols)):
    h = '<rect x="%d" y="70" width="130" height="80" rx="8" fill="#171a21" stroke="%s" stroke-width="2.5"/>' % (x, COL[c])
    h += T(x + 65, 100, nm, 18, 'middle', fill=COL[c]) + T(x + 65, 120, d1, 12, 'middle', 'q') + T(x + 65, 138, d2, 11.5, 'middle', 'q')
    if i:
        h += '<path class="flow" d="M%d,110 H%d"/>' % (xs[i - 1] + 130, x - 6) + arrow(x - 12, 110, x - 2, 110, 'b', 3)
    g += grp('%d-' % i, h)
losses = [(165, 'p' + sub('js') + ' + p' + sub('fer'), 'stator : Joule 1.5 R' + sub('LL') + 'I' + sub('L') + '², fer'),
          (335, 'p' + sub('jr') + ' = s P' + sub('tr'), 'Joule du rotor'),
          (495, 'p' + sub('méc'), 'frottements, ventilation')]
for i, (x, nm, d) in enumerate(losses):
    g += grp('%d-' % (i + 1), '<path class="flow" d="M%d,110 C%d,150 %d,190 %d,230"/>' % (x, x, x, x) + arrow(x, 222, x, 236, 'a', 3)
             + '<rect x="%d" y="240" width="150" height="52" rx="8" fill="#2d1414" stroke="#a8423a" stroke-width="2"/>' % (x - 75)
             + T(x, 262, nm, 14, 'middle', fill='#ffd6d1') + T(x, 281, d, 10.5, 'middle', fill='#ffd6d1'))
g += grp('4-', '<rect x="40" y="330" width="600" height="110" rx="10" fill="#1d1729" stroke="#8c6bc4"/>'
         + T(340, 356, 'Les relations à retenir', 14, 'middle', fill='#e4dafa')
         + T(340, 382, 'p' + sub('jr') + ' : P' + sub('em') + ' : P' + sub('tr') + ' = s : (1 − s) : 1', 15, 'middle', 'mono', '#e4dafa')
         + T(340, 406, 'T' + sub('em') + ' = P' + sub('tr') + ' / ω' + sub('s') + ' = P' + sub('em') + ' / ω', 15, 'middle', 'mono', '#e4dafa')
         + T(340, 428, 'T' + sub('u') + ' = P' + sub('u') + ' / ω  (ω en rad/s = 2πn/60)', 13, 'middle', 'q'))
right = zone(460,
             card('Du réseau à l\'arbre', '<p class="small">La puissance traverse l\'entrefer (P<sub>tr</sub>), puis une partie seulement devient mécanique : le reste chauffe le rotor.</p>', 'b', s='0-3'),
             card('Le cœur du chapitre', '<p class="small">Grand glissement = beaucoup de pertes rotoriques : un moteur qui tourne lentement a un mauvais rendement. η = P<sub>u</sub>/P<sub>a</sub>.</p>', 'v', s='4-4'),
             fill('Un moteur reçoit P<sub>tr</sub> = 12 kW à travers l\'entrefer avec s = 0.035. Pertes Joule rotoriques p<sub>jr</sub> (W) ?', '420',
                  'p<sub>jr</sub> = 0.035 × 12 000 = 420 W', 'p<sub>jr</sub> = s P<sub>tr</sub>, puis P<sub>em</sub> = 12 000 − 420 = 11 580 W.', 5))
S.append(slide(5, 'Bilan de puissance',
    head(CH, 'Le bilan de puissance', 'suivre la puissance du réseau jusqu\'à l\'arbre, perte par perte.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Le moteur absorbe P<sub>a</sub> au réseau.',
            'Le stator en garde une partie : Joule du stator (R<sub>LL</sub> = résistance mesurée entre deux bornes) et pertes fer. Le reste traverse l\'entrefer : P<sub>tr</sub>.',
            'Le rotor perd une fraction s de P<sub>tr</sub> par effet Joule ; le reste devient puissance mécanique interne P<sub>em</sub>.',
            'Les frottements et la ventilation laissent la puissance utile P<sub>u</sub> sur l\'arbre.',
            'Ces rapports fixes rendent les calculs rapides.',
            'À toi.'])
    + sig('<b>P<sub>tr</sub></b> = puissance transmise au rotor · <b>p<sub>js</sub>, p<sub>jr</sub></b> = pertes Joule stator, rotor · <b>R<sub>LL</sub></b> = résistance ligne-ligne · <b>ω<sub>s</sub></b> = vitesse de synchronisme en rad/s')))

# ------------------------------------------------------------------ 5. Schéma équivalent
yt, yb = 100, 300
g = line(40, yt, 640, yt, GRIS, 2.5) + line(40, yb, 640, yb, GRIS, 2.5) + term(40, yt) + term(40, yb)
g += source(40, 200, '', COL['c']) + line(40, yt, 40, 182, GRIS, 2.5) + line(40, 218, 40, yb, GRIS, 2.5) + T(30, 205, 'V̄', 15, 'end', fill=COL['c'])
g += T(30, 225, 'phase', 11, 'end', 'q')
g += zh(300, yt, 'R₁', COL['b']) + zh(420, yt, 'jXéq', COL['b'])
g += grp('0-1', zh(560, yt, '', COL['o']) + T(560, yt - 18, 'R₂′/s', 14, 'middle', fill=COL['o']) + line(640, yt, 640, yb, GRIS, 2.5)
         + '<line x1="540" y1="%d" x2="582" y2="%d" stroke="#ffa657" stroke-width="2" marker-end="url(#aho)"/>' % (yt + 20, yt - 20))
g += grp('2-', zh(530, yt, 'R₂′', COL['o'], w=50) + zv(640, 200, 'R₂′(1 − s)/s', COL['v'], right=False)
         + T(530, yt + 36, 'p' + sub('jr'), 13, 'middle', fill=COL['o']) + T(560, 245, 'charge', 12, 'end', fill=COL['v']) + T(560, 260, 'mécanique', 12, 'end', fill=COL['v']))
g += zv(150, 200, '', COL['g']) + line(150, yt, 150, 170, GRIS, 2.5) + line(150, 230, 150, yb, GRIS, 2.5) + T(168, 205, 'jXm', 14, 'start', fill=COL['g'])
g += node(150, yt) + node(150, yb)
g += grp('1-1', arrow(470, 140, 470, 160, 'b', 2) + T(470, 180, 'branche série', 12, 'middle', fill='#f6e3a8'))
g += grp('3-3', '<rect x="250" y="60" width="400" height="80" rx="8" fill="none" stroke="#ff8b80" stroke-width="2" stroke-dasharray="6 4" opacity=".7"/>'
         + T(450, 340, 'À vide : s ≈ 0, R₂′/s très grand → seule la branche jXm compte', 13, 'middle', fill='#d4f5dc'))
g += grp('4-', T(340, 340, 'Rotor bloqué (et démarrage) : s = 1', 14, 'middle', fill='#ffd6d1')
         + T(340, 362, 'Ī' + sub('d') + ' = V̄ / (R₁ + R₂′ + jXéq) : 5 à 8 fois I' + sub('n'), 13, 'middle', 'mono', '#ffd6d1')
         + T(340, 384, 'on mesure Réq = R₁ + R₂′ et Xéq ; on déduit R₂′ = Réq − R₁', 12.5, 'middle', 'q'))
right = zone(460,
             card('Un transformateur qui tourne', '<p class="small">Stator = primaire, rotor = secondaire en court-circuit. Le schéma <b>en L</b> du cours place jX<sub>m</sub> aux bornes ; tout est par phase (étoile équivalente).</p><div class="formula sm">I₂′ = V / √((R₁ + R₂′/s)² + Xéq²)</div>', 'b', s='0-2'),
             card('Essai à vide', '<p class="small">P₀ ≈ p<sub>fer</sub> + p<sub>méc</sub> + 3R₁I₀² ; X<sub>m</sub> ≈ V²/(Q₀/3) avec V par phase.</p>', 'g', s='3-3'),
             mcq('Pourquoi démarre-t-on souvent un gros moteur en étoile, puis en triangle ?',
                 ['pour diviser par 3 le courant de ligne au démarrage', 'pour doubler le couple de démarrage', 'pour réduire le glissement nominal', 'pour inverser le sens de rotation'], 0,
                 'En étoile, chaque enroulement reçoit V<sub>L</sub>/√3 : le courant de ligne <b>et</b> le couple de démarrage sont divisés par 3. On passe en triangle une fois lancé.', 5))
S.append(slide(5, 'Schéma équivalent',
    head(CH, 'Le schéma équivalent et les deux essais', 'lire le schéma en L par phase et voir ce que mesure chaque essai.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Schéma en L par phase : branche magnétisante jXm, puis R₁, jXéq et une résistance qui dépend du glissement, R₂′/s.',
            'Le courant I₂′ traverse toute la branche série.',
            'On coupe R₂′/s en deux : R₂′ (Joule du rotor) et R₂′(1 − s)/s, qui représente la puissance mécanique.',
            'Essai à vide : le rotor tourne presque au synchronisme, la branche série est quasi ouverte.',
            'Essai à rotor bloqué : s = 1, comme au démarrage. Le courant n\'est limité que par les petites impédances série.',
            'À toi.'])
    + sig('<b>R₁</b> = résistance du stator par phase · <b>R₂′</b> = résistance du rotor ramenée au stator · <b>X<sub>m</sub></b> = réactance magnétisante · <b>I<sub>d</sub></b> = courant de démarrage')))

# ------------------------------------------------------------------ 6. Couple-vitesse
R1, R2, Xe, V, f0, pp = 3.25, 2.533, 11.146, 230 / math.sqrt(3), 60, 4


def torque(n, f=60.0):
    k = f / f0
    ns = 120 * f / pp
    s = (ns - n) / ns
    if abs(s) < 1e-6:
        return 0.0
    ws = 2 * math.pi * ns / 60
    Vk, Xk = V * k, Xe * k
    return 3 * Vk ** 2 * (R2 / s) / (ws * ((R1 + R2 / s) ** 2 + Xk ** 2))


f = mapper(70, 50, 560, 330, 0, 1900, 0, 11)
g = axes(70, 50, 560, 330, 'n (tr/min)', 'T (N·m)', [(0, '0'), (600, '600'), (1200, '1200'), (1800, '1800')], [(0, '0'), (5, '5'), (10, '10')], f)
g += curve(f, lambda n: torque(n), 0, 1800, n=240, color='g')
nm_ = max(range(0, 1800, 2), key=torque)
pts = [(0, torque(0), 'T' + sub('d') + ' = 4.51', 'start', 10, 22), (nm_, torque(nm_), 'T' + sub('max') + ' = 9.44 à 1407 tr/min', 'end', -10, -6),
       (1725, torque(1725), 'point nominal (1725 tr/min)', 'end', -14, 30)]
lab = ''
for n, t, txt, an, dx, dy in pts:
    x, y = f(n, t)
    lab += node(x, y, '#f2cc60', 5) + T(x + dx, y + dy, txt, 12.5, an, fill='#f6e3a8')
g += grp('1-', lab)
x1, y1 = f(1680, torque(1680))
x2, y2 = f(1800, 0)
g += grp('2-2', '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ffa657" stroke-width="7" opacity=".45"/>' % (x1, y1, x2, y2)
         + T(x2 - 4, y2 - 120, 'zone utile : T ≈ k s', 13, 'end', fill='#ffd8b0'))
g += grp('3-', curve(f, lambda n: torque(n, 40.0), 0, 1200, n=200, color='c') + T(*f(1215, 1.0), '40 Hz, V/f constant', 12.5, 'start', fill=COL['c']))
right = zone(460,
             card('La courbe de la MAS-075', '<p class="small">Moteur de référence du cours : 3/4 HP, 230 V, 4 pôles. Couple calculé avec le schéma en L :</p><div class="formula sm">T = 3V²(R₂′/s) / (ω<sub>s</sub>[(R₁ + R₂′/s)² + Xéq²])</div>', 'b', s='0-1'),
             card('Près du synchronisme', '<p class="small">Pour s petit, T est presque proportionnel à s : le moteur ralentit un peu quand la charge augmente. Couple maximal pour R₂′/s = √(R₁² + Xéq²).</p>', 'y', s='2-2'),
             mcq('On alimente le moteur à V/f constant à une fréquence plus basse. Que devient la courbe dans la zone utile ?',
                 ['elle glisse vers la gauche presque parallèlement : même écart n<sub>s</sub> − n pour un même couple', 'elle s\'aplatit : le couple maximal devient nul', 'elle ne bouge pas : la vitesse reste 1725 tr/min', 'elle s\'inverse : le moteur freine'], 0,
                 'Garder V/f constant garde le flux constant. La vitesse de synchronisme baisse avec f, mais n<sub>s</sub> − n reste à peu près le même pour un même couple : on règle ainsi la vitesse.', 4))
S.append(slide(4, 'Couple-vitesse',
    head(CH, 'La courbe couple-vitesse', 'situer démarrage, couple maximal, point nominal et l\'effet d\'une variation de fréquence.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Couple de la MAS-075 en fonction de la vitesse, de l\'arrêt jusqu\'au synchronisme.',
            'Trois points clés : couple de démarrage, couple maximal (décrochage), point nominal.',
            'Près de n<sub>s</sub>, la courbe est presque une droite : c\'est là que le moteur fonctionne.',
            'Avec un variateur à V/f constant, la courbe se déplace vers la gauche avec n<sub>s</sub>.',
            'À toi.'])
    + sig('<b>T<sub>d</sub></b> = couple de démarrage · <b>T<sub>max</sub></b> = couple maximal · <b>V/f</b> = commande à tension proportionnelle à la fréquence')))

# ------------------------------------------------------------------ 7. Machine synchrone
O = (120, 300)
k = 1.0
E0 = (O[0] + 300 * math.cos(math.radians(28)), O[1] - 300 * math.sin(math.radians(28)))
Vt = (O[0] + 260, O[1])
g = T(250, 40, 'Diagramme d\'un alternateur (par phase)', 13.5, 'middle', fill='#cfe3f7')
g += arrow(O[0], O[1], Vt[0], Vt[1], 'c', 4) + T(Vt[0] - 20, O[1] + 24, 'V̄', 15, 'middle', fill=COL['c'])
g += grp('1-', arrow(Vt[0], Vt[1], E0[0], E0[1], 'b', 3) + T((Vt[0] + E0[0]) / 2 + 16, (Vt[1] + E0[1]) / 2 + 8, 'jX' + sub('s') + 'Ī', 14, 'start', fill=COL['b']))
g += grp('2-', arrow(O[0], O[1], E0[0], E0[1], 'g', 4) + T(E0[0] + 10, E0[1] - 6, 'Ē₀', 16, 'start', fill=COL['g'])
         + '<path d="M%.1f,%.1f A90,90 0 0,0 %.1f,%.1f" fill="none" stroke="#f2cc60" stroke-width="2"/>' % (O[0] + 90, O[1], *pol(O[0], O[1], 90, 28))
         + T(O[0] + 100, O[1] - 18, 'δ', 15, 'start', fill='#f6e3a8'))
fp = mapper(430, 330, 210, 100, 0, 180, 0, 1.1)
g += grp('3-', axes(430, 330, 210, 100, 'δ', 'P', [(90, '90°'), (180, '180°')], [], fp, 11)
         + curve(fp, lambda d: math.sin(math.radians(d)), 0, 180, color='o') + T(545, 298, 'P = 3VE₀ sin δ / X' + sub('s'), 13, 'middle', 'mono', '#ffd8b0'))
right = zone(460,
             card('Le rotor tourne au synchronisme', '<p class="small">Rotor alimenté en continu (électroaimant) : il tourne <b>exactement</b> à n<sub>s</sub>, sans glissement. Il induit E₀ dans chaque phase du stator.</p>', 'b', s='0-1'),
             card('Angle de charge δ', '<div class="formula sm">Ē₀ = V̄ + jX<sub>s</sub>Ī</div><p class="small">δ = angle entre Ē₀ et V̄. La puissance échangée croît avec δ jusqu\'à 90° (limite de stabilité).</p>', 'g', s='2-3'),
             mcq('Que se passe-t-il si on augmente la charge d\'un moteur synchrone ?',
                 ['δ augmente, la vitesse reste exactement n<sub>s</sub>', 'la vitesse baisse comme pour une MAS', 'δ diminue', 'le moteur accélère'], 0,
                 'La vitesse d\'une machine synchrone est fixée par la fréquence. La charge se traduit par l\'angle δ, tant qu\'il reste sous 90°.', 4))
S.append(slide(4, 'Machine synchrone',
    head(CH, 'Aperçu : la machine synchrone', 'distinguer machine synchrone et asynchrone, et lire le diagramme par phase.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['On part de la tension V̄ aux bornes d\'une phase.',
            'La réactance synchrone X<sub>s</sub> ajoute une chute jX<sub>s</sub>Ī, en quadrature avec le courant.',
            'La force électromotrice interne Ē₀ est la somme ; elle est en avance de δ sur V̄ en alternateur.',
            'La puissance suit une sinusoïde de δ : maximale à 90°.',
            'À toi.'])
    + sig('<b>E₀</b> = force électromotrice interne · <b>X<sub>s</sub></b> = réactance synchrone · <b>δ</b> = angle de charge')))

# ------------------------------------------------------------------ 8. Lexique
S.append(lexique([('f<sub>r</sub>', 'fréquence des courants rotoriques = sf'), ('MAS', 'machine asynchrone (moteur à induction)'), ('n, n<sub>s</sub>', 'vitesse du rotor, de synchronisme (tr/min)'),
                  ('p', 'nombre total de pôles'), ('P<sub>a</sub>, P<sub>tr</sub>, P<sub>em</sub>, P<sub>u</sub>', 'puissances absorbée, transmise, électromagnétique, utile'),
                  ('p<sub>js</sub>, p<sub>jr</sub>', 'pertes Joule stator, rotor'), ('p<sub>fer</sub>, p<sub>méc</sub>', 'pertes fer, mécaniques'),
                  ('R<sub>LL</sub>', 'résistance mesurée entre deux bornes du stator'), ('R₁, R₂′, Xéq, X<sub>m</sub>', 'paramètres du schéma en L (par phase)'),
                  ('s', 'glissement (n<sub>s</sub> − n)/n<sub>s</sub>'), ('T<sub>d</sub>, T<sub>max</sub>, T<sub>u</sub>', 'couples de démarrage, maximal, utile'),
                  ('V/f', 'commande à flux constant'), ('E₀, X<sub>s</sub>, δ', 'f.é.m. interne, réactance synchrone, angle de charge')]))

deck('diaporama_ch7_machine_asynchrone.html', 'ELE3400 – Diaporama ch. 7 : machine asynchrone', CH, S)
