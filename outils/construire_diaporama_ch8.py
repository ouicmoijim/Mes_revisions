#!/usr/bin/env python3
"""Diaporama court d'introduction visuelle : chapitre 8, transformateurs triphasés.
Contenu tiré uniquement des notes de cours du professeur (Chapitre 8.pdf)."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_intro import *  # noqa

CH = 'Chapitre 8 · Transformateurs triphasés'
S = []


def mini(cx, cy, col1='#d2a8ff', col2='#f2cc60', r=16):
    """Symbole d'un transformateur : deux cercles qui se chevauchent."""
    return ('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="2.5"/>' % (cx - 9, cy, r, col1)
            + '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="2.5"/>' % (cx + 9, cy, r, col2))


def star(cx, cy, r, col='#d2a8ff', labs='ABC'):
    h = ''
    for k in range(3):
        x, y = pol(cx, cy, r, 90 - 120 * k)
        h += line(cx, cy, x, y, col, 3.5) + T(x + (0 if k == 0 else (12 if k == 1 else -12)), y + (-8 if k == 0 else 16), labs[k], 13, 'middle', fill=col)
    return h + node(cx, cy, col)


def delta(cx, cy, r, col='#f2cc60', labs='abc'):
    pts = [pol(cx, cy, r, 90 - 120 * k) for k in range(3)]
    h = poly(pts + [pts[0]], col, 3.5)
    for k in range(3):
        h += node(*pts[k], col) + T(pts[k][0] + (0 if k == 0 else (12 if k == 1 else -12)), pts[k][1] + (-8 if k == 0 else 16), labs[k], 13, 'middle', fill=col)
    return h


# ------------------------------------------------------------------ 1. Accueil
plan = [(2, 'Banc de trois transfos ou transfo à trois colonnes'), (3, 'Couplages et rapport global'), (4, 'L\'indice horaire sur un cadran'),
        (5, 'Trouver l\'indice à partir du schéma'), (6, 'Une installation complète'), (7, 'Lexique')]
cards = (NAV_CARD
         + exam_card(['rapport m (par enroulement) et rapport global m<sub>g</sub> (entre tensions de ligne)',
                      'puissance nominale du banc, taux de charge β, pertes p<sub>t</sub> = P₀ + β²P<sub>cc</sub>, rendement',
                      'courants de ligne HT et BT, courants dans les enroulements',
                      'pertes de la ligne et tension de la source (Boucherot)',
                      'indice horaire à partir d\'un schéma d\'enroulements (P5)'], 'Ce que l\'examen demande (problèmes P1 et P5)')
         + next_card('notes_ch8_transformateurs_triphases.html', 'outil d\'indice horaire, chaîne de calcul d\'une installation, exercices type examen.'))
S.append(accueil(5, TH, CH, 'Trois transformateurs qui travaillent ensemble',
                 'savoir lire une plaque de transformateur triphasé, trouver son indice horaire et faire le bilan d\'une installation.',
                 plan, cards, '<b>HT / BT</b> = haute tension / basse tension · <b>m<sub>g</sub></b> = rapport global · <b>h</b> = indice horaire'))

# ------------------------------------------------------------------ 2. Banc ou 3 colonnes
g = T(150, 28, 'Banc : 3 transformateurs monophasés', 13.5, 'middle', fill='#e4dafa')
for i, x in enumerate([70, 150, 230]):
    g += mini(x, 100) + T(x, 140, '50 kVA', 12, 'middle', 'q') + T(x, 156, '7200/600 V', 11, 'middle', 'q')
g += T(150, 186, 'S' + sub('n') + ' = 3 × 50 = 150 kVA', 13.5, 'middle', 'mono', '#d4f5dc')
core = '<rect x="350" y="50" width="290" height="150" rx="4" fill="none" stroke="#9aa4b2" stroke-width="10"/>'
core += '<rect x="400" y="60" width="0" height="0"/>'
for x in [355, 495, 635]:
    pass
for i, x in enumerate([395, 495, 595]):
    core += '<rect x="%d" y="55" width="14" height="140" fill="#9aa4b2"/>' % (x - 7) if i == 1 else ''
    core += '<rect x="%d" y="70" width="36" height="110" rx="4" fill="#2a2410" stroke="#f2cc60" stroke-width="2"/>' % (x - 18)
    core += '<rect x="%d" y="80" width="50" height="90" rx="4" fill="none" stroke="#d2a8ff" stroke-width="2.5"/>' % (x - 25)
    core += T(x, 222, 'ABC'[i] + ' / ' + 'abc'[i], 12, 'middle', 'q')
g += grp('1-', T(495, 28, 'Transfo triphasé à 3 colonnes', 13.5, 'middle', fill='#cfe3f7') + core
         + T(495, 244, 'violet : HT · jaune : BT, sur la même colonne', 11.5, 'middle', 'q'))
pl = ('<rect x="140" y="290" width="400" height="120" rx="10" fill="#1d1729" stroke="#8c6bc4" stroke-width="2"/>'
      + T(340, 318, 'Plaque signalétique', 13, 'middle', fill='#e4dafa')
      + T(340, 350, '500 kVA · 25 kV / 600 V · Dyn1', 18, 'middle', 'mono', '#f6e3a8'))
g += grp('2-', pl)
g += grp('3-', T(230, 385, 'S triphasé total', 12.5, 'middle', fill='#d4f5dc') + T(340, 385, 'tensions de LIGNE', 12.5, 'middle', fill='#d4f5dc')
         + T(470, 385, 'couplages + indice', 12.5, 'middle', fill='#d4f5dc')
         + arrow(230, 372, 230, 360, 'g', 2) + arrow(340, 372, 340, 360, 'g', 2) + arrow(470, 372, 470, 360, 'g', 2))
right = zone(460,
             card('Deux réalisations', '<p class="small"><b>Banc</b> : trois transfos monophasés identiques, un par phase ; pratique pour la réserve et le transport. <b>Trois colonnes</b> : un seul noyau, moins de fer, moins cher et plus compact.</p>', 'b', s='0-1'),
             card('Lire la plaque', '<p class="small">Sauf indication contraire, la puissance est la puissance <b>triphasée totale</b> et les tensions sont des tensions <b>de ligne</b>. Le reste du calcul se fait par enroulement ou par phase.</p>', 'y', s='2-3'),
             fill('Un transformateur triphasé 300 kVA, 13.8 kV / 480 V. Courant de ligne nominal côté BT (A) ?', '360.8',
                  'I<sub>L2</sub> = 300 000/(√3 × 480) = 360.8 A', 'On utilise S = √3 V<sub>L</sub> I<sub>L</sub> avec la tension de ligne de la plaque, quel que soit le couplage.', 4))
S.append(slide(4, 'Banc ou 3 colonnes',
    head(CH, 'Banc de trois transformateurs ou transformateur à trois colonnes', 'reconnaître les deux réalisations et lire correctement une plaque signalétique.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Un banc : trois transformateurs monophasés, chacun sur une phase. Leurs puissances s\'additionnent.',
            'Un transformateur triphasé : trois colonnes sur un même noyau, avec l\'enroulement HT et l\'enroulement BT de chaque phase sur la même colonne.',
            'La plaque résume tout en une ligne.',
            'Trois informations à lire correctement.',
            'À toi.'])
    + sig('<b>S<sub>n</sub></b> = puissance apparente nominale (triphasée) · <b>Dyn1</b> = primaire triangle, secondaire étoile avec neutre sorti, indice 1')))

# ------------------------------------------------------------------ 3. Couplages et rapport global
g = T(110, 28, 'Étoile : Y (HT) ou y (BT)', 13, 'middle', fill='#e4dafa') + star(110, 110, 62)
g += T(110, 200, 'enroulement sous V' + sub('L') + '/√3', 12, 'middle', 'q')
g += T(330, 28, 'Triangle : D (HT) ou d (BT)', 13, 'middle', fill='#f6e3a8') + delta(330, 120, 70)
g += T(330, 200, 'enroulement sous V' + sub('L'), 12, 'middle', 'q')
g += grp('1-', T(550, 28, 'Zigzag : Z / z', 13, 'middle', fill='#cfe3f7') + T(550, 110, 'chaque phase répartie', 12, 'middle', 'q')
         + T(550, 126, 'sur deux colonnes', 12, 'middle', 'q') + T(550, 150, '(peu utilisé)', 12, 'middle', 'q'))
tb = '<rect x="80" y="240" width="520" height="190" rx="10" fill="#171a21" stroke="#3a4250"/>'
tb += T(340, 266, 'm = N₁/N₂ (une colonne) · m' + sub('g') + ' = V' + sub('L1') + '/V' + sub('L2') + ' (lignes)', 13.5, 'middle', 'mono', '#cfe3f7')
for i, (cp, mg, why) in enumerate([('Yy', 'm' + sub('g') + ' = m', 'les deux côtés à V/√3'), ('Dd', 'm' + sub('g') + ' = m', 'les deux côtés à V'),
                                     ('Yd', 'm' + sub('g') + ' = √3 m', 'HT en étoile : V' + sub('L1') + ' = √3 V' + sub('enr')), ('Dy', 'm' + sub('g') + ' = m/√3', 'BT en étoile : V' + sub('L2') + ' = √3 V' + sub('enr'))]):
    y = 300 + 32 * i
    tb += grp('%d-' % (2 + (i >= 2)), T(130, y, cp, 16, 'middle', 'mono', '#f6e3a8') + T(270, y, mg, 15, 'middle', 'mono', '#d4f5dc') + T(470, y, why, 12.5, 'middle', 'q'))
g += grp('2-', tb)
right = zone(460,
             card('Les couplages', '<p class="small">Chaque côté est en étoile ou en triangle. Majuscule pour la HT, minuscule pour la BT, <b>n</b> si le neutre est sorti.</p>', 'b', s='0-1'),
             card('Deux rapports différents', '<p class="small"><b>m</b> compare les spires d\'une colonne (comme au ch. 3). <b>m<sub>g</sub></b> compare les tensions de ligne : c\'est lui qui sert à passer d\'un côté à l\'autre.</p>', 'g', s='2-3'),
             fill('Banc Dy formé de trois transfos 13 800 / 240 V. Tension de ligne BT (V) quand la ligne HT est à 13.8 kV ?', '415.7',
                  'V<sub>L2</sub> = √3 × 240 = 415.7 V (m<sub>g</sub> = 57.5/√3 = 33.2)', 'Le primaire D met 13 800 V sur chaque enroulement, le secondaire y donne 240 V par enroulement, donc √3 × 240 entre lignes.', 4))
S.append(slide(4, 'Couplages',
    head(CH, 'Couplages et rapport de transformation global', 'relier le rapport des spires m au rapport des tensions de ligne m<sub>g</sub>.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Les deux couplages de base : en étoile, un enroulement voit la tension de phase ; en triangle, la tension de ligne.',
            'Le zigzag existe aussi, mais il est rare.',
            'Si les deux côtés ont le même couplage, m<sub>g</sub> = m.',
            'Si les couplages diffèrent, un facteur √3 apparaît, du côté qui est en étoile.',
            'À toi.'])
    + sig('<b>m</b> = rapport de transformation par enroulement · <b>m<sub>g</sub></b> = rapport global (tensions de ligne) · <b>V<sub>enr</sub></b> = tension d\'un enroulement')))

# ------------------------------------------------------------------ 4. Cadran horaire
C = (230, 235)
R = 175
g = '<circle cx="%d" cy="%d" r="%d" fill="#171a21" stroke="#5a6273" stroke-width="3"/>' % (C[0], C[1], R)
for h in range(12):
    x, y = pol(C[0], C[1], R - 22, 90 - 30 * h)
    g += T(x, y + 5, str(h if h else 12), 15, 'middle', fill='#e3e6eb' if h % 3 == 0 else '#9aa4b2')
g += node(*C, r=5)
g += grp('1-', phasor(C[0], C[1], 140, 90, 'v', 5) + T(C[0] + 10, C[1] - 120, 'V̄' + sub('AB') + ' (HT)', 14, 'start', fill=COL['v']))
xb, yb = pol(C[0], C[1], 105, 60)
g += grp('2-', phasor(C[0], C[1], 105, 60, 'b', 4) + T(xb + 8, yb + 16, 'V̄' + sub('ab') + ' (BT)', 14, 'start', fill=COL['b'])
         + '<path d="M%.1f,%.1f A60,60 0 0,1 %.1f,%.1f" fill="none" stroke="#7ee787" stroke-width="2.5"/>' % (*pol(C[0], C[1], 60, 90), *pol(C[0], C[1], 60, 60))
         + T(C[0] + 30, C[1] - 70, '30°', 13, 'start', fill='#d4f5dc'))
ghost = ''
for h, lab in [(5, 'Dy5 / Yd5'), (11, 'Dyn11 / Yd11')]:
    ghost += phasor(C[0], C[1], 105, 90 - 30 * h, 'q', 2.5, dash='6 4')
    x, y = pol(C[0], C[1], 120, 90 - 30 * h)
    ghost += T(x + (10 if h == 5 else -10), y + (14 if h == 5 else 0), lab, 12.5, 'start' if h == 5 else 'end', fill='#9aa4b2')
g += grp('3-', ghost + T(C[0], C[1] + 60, 'Yy0 : aiguilles superposées', 12.5, 'middle', 'q'))
g += T(570, 120, 'h = (θ' + sub('AB') + ' − θ' + sub('ab') + ') / 30°', 16, 'middle', 'mono', '#f6e3a8')
g += T(570, 146, 'avec V̄' + sub('AB') + ' à 0°', 13, 'middle', 'q')
right = zone(460,
             card('Une montre', '<p class="small">La tension de ligne HT est la grande aiguille, placée sur <b>12</b>. La tension de ligne BT homologue est la petite aiguille : l\'heure qu\'elle indique est l\'<b>indice horaire</b>.</p>', 'b', s='0-1'),
             card('Dyn1', '<p class="small">V̄<sub>ab</sub> est en <b>retard</b> de 30° sur V̄<sub>AB</sub> : la petite aiguille est sur 1 h. Chaque heure = 30° de retard de la BT sur la HT.</p>', 'y', s='2-3'),
             mcq('Avec V̄<sub>AB</sub> à 0°, on trouve V̄<sub>ab</sub> à −150°. Quel est l\'indice horaire ?',
                 ['5', '7', '11', '1'], 0, 'h = (0 − (−150))/30 = 5 : la BT est en retard de 150°, la petite aiguille est sur 5 h.', 4))
S.append(slide(4, 'Cadran horaire',
    head(CH, 'L\'indice horaire : une lecture sur un cadran', 'traduire un déphasage entre tensions de ligne HT et BT en une heure.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Un cadran de montre : 12 heures de 30° chacune.',
            'La tension de ligne HT V̄AB sert de référence : elle pointe sur 12.',
            'La tension de ligne BT homologue V̄ab indique l\'heure. Ici 1 h : couplage Dyn1, comme dans l\'exemple 8.1 du cours.',
            'Les indices les plus courants : 0, 1, 5, 6, 11. Pour un Yd ou un Dy, l\'indice est toujours impair.',
            'À toi.'])
    + sig('<b>h</b> = indice horaire (0 à 11) · <b>θ<sub>AB</sub>, θ<sub>ab</sub></b> = angles des tensions de ligne HT et BT')))

# ------------------------------------------------------------------ 5. Méthode sur un schéma
g = T(190, 24, 'Schéma : Dyn (une colonne par phase)', 13, 'middle', fill='#cfe3f7')
for i, x in enumerate([80, 190, 300]):
    c = 'abc'[i]
    ht = ['A → B', 'B → C', 'C → A'][i]
    bt = ['a → n', 'b → n', 'c → n'][i]
    g += '<rect x="%d" y="40" width="12" height="150" fill="#5a6273"/>' % (x - 6)
    g += '<rect x="%d" y="52" width="70" height="44" rx="6" fill="#1d1729" stroke="#d2a8ff" stroke-width="2"/>' % (x - 35) + T(x, 80, ht, 13, 'middle', 'mono', '#e4dafa')
    g += '<rect x="%d" y="128" width="70" height="44" rx="6" fill="#2a2410" stroke="#f2cc60" stroke-width="2"/>' % (x - 35) + T(x, 156, bt, 13, 'middle', 'mono', '#f6e3a8')
    g += node(x - 30, 58, '#e3e6eb', 3.5) + node(x - 30, 134, '#e3e6eb', 3.5)
g += T(190, 205, 'points : bornes homologues (même polarité)', 11.5, 'middle', 'q')
O = (130, 340)
ht = ''
for ang, c, nm in [(0, 'a', 'V̄AB'), (-120, 'b', 'V̄BC'), (120, 'c', 'V̄CA')]:
    ht += phasor(O[0], O[1], 85, ang, 'v' if c == 'a' else 'q', 3, label=nm, lsize=13, loff=20)
g += grp('1-', T(130, 238, '1. Tensions des enroulements HT', 12.5, 'middle', fill='#e4dafa') + ht + node(*O))
O2 = (420, 340)
bt = ''
tips = {}
for ang, nm in [(0, 'a'), (-120, 'b'), (120, 'c')]:
    bt += phasor(O2[0], O2[1], 70, ang, 'b' if nm != 'c' else 'q', 3, label='V̄' + nm + 'n', lsize=13, loff=22)
    tips[nm] = pol(O2[0], O2[1], 70, ang)
g += grp('2-', T(420, 238, '2. BT parallèle à la HT de sa colonne', 12.5, 'middle', fill='#f6e3a8') + bt + node(*O2))
g += grp('3-', arrow(tips['b'][0], tips['b'][1], tips['a'][0], tips['a'][1], 'g', 4)
         + T(tips['a'][0] + 10, (tips['a'][1] + tips['b'][1]) / 2 + 8, 'V̄' + sub('ab') + ' = V̄' + sub('an') + ' − V̄' + sub('bn'), 13, 'start', fill='#d4f5dc')
         + T(560, 440, '3. V̄' + sub('ab') + ' = √3 V' + sub('enr') + ' ∠+30°', 12.5, 'middle', 'mono', '#d4f5dc'))
g += grp('4-', '<rect x="470" y="30" width="190" height="80" rx="10" fill="#14261a" stroke="#3fae5b" stroke-width="2"/>'
         + T(565, 58, '4. h = (0 − 30)/30 = −1', 13, 'middle', 'mono', '#d4f5dc') + T(565, 88, '→ 11 : Dyn11', 18, 'middle', 'mono', '#7ee787'))
right = zone(460,
             card('La méthode en 4 étapes', '<p class="small">1. Tracer les tensions des enroulements HT (V̄<sub>AB</sub> à 0°).<br>2. Chaque enroulement BT est <b>parallèle</b> à l\'enroulement HT de sa colonne (même sens si les points sont du même côté).<br>3. Construire la tension de ligne BT V̄<sub>ab</sub>.<br>4. h = (θ<sub>AB</sub> − θ<sub>ab</sub>)/30°.</p>', 'b', s='0-4'),
             card('Raccourcis du cours', '<p class="small">Inverser les bornes d\'un côté : h + 6. Permutation circulaire des bornes BT (a→b→c) : h ± 4. Séquence inverse : 12 − h.</p>', 'v', s='5-5'),
             mcq('Même schéma, mais on inverse le sens des trois enroulements BT (points de l\'autre côté). Nouvel indice ?',
                 ['5', '11', '1', '7'], 0, 'Inverser un côté fait tourner V̄<sub>ab</sub> de 180°, soit 6 heures : 11 + 6 = 17 → 5. Couplage Dyn5.', 6))
S.append(slide(6, 'Indice par la méthode',
    head(CH, 'Trouver l\'indice horaire à partir du schéma', 'appliquer la méthode en 4 étapes à un schéma d\'enroulements.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Chaque colonne porte un enroulement HT (ici entre deux lignes : primaire en triangle) et un enroulement BT (entre une ligne et le neutre : étoile).',
            'Étape 1 : les tensions des enroulements HT, avec V̄AB comme référence.',
            'Étape 2 : chaque tension BT est parallèle à la tension HT de la même colonne.',
            'Étape 3 : la tension de ligne BT est une différence de deux tensions d\'enroulement.',
            'Étape 4 : on lit l\'angle et on le convertit en heures.',
            'Les règles de transformation évitent de tout refaire.',
            'À toi.'])
    + sig('<b>V̄<sub>an</sub></b> = tension d\'un enroulement BT en étoile (ligne-neutre)')))

# ------------------------------------------------------------------ 6. Installation complète
yl = 80
g = source(50, yl, '', COL['c']) + T(50, yl + 36, 'source', 12, 'middle', 'q') + line(68, yl, 150, yl, GRIS)
g += zh(185, yl, 'ligne Zℓ', COL['a'], w=70) + line(220, yl, 320, yl, GRIS)
g += mini(345, yl) + T(345, yl - 26, 'transfo', 12, 'middle', 'q') + line(370, yl, 470, yl, GRIS)
g += line(470, yl - 30, 470, yl + 30, '#e3e6eb', 5)
for i, (yy, lab) in enumerate([(yl - 22, 'charge Y'), (yl, 'moteur'), (yl + 22, 'charge Δ')]):
    g += line(470, yy, 540, yy, GRIS, 2) + arrow(540, yy, 556, yy, 'w', 2) + T(564, yy + 4, lab, 12, 'start', 'q')
g += T(120, yl - 24, 'HT', 13, 'middle', fill=COL['v']) + T(420, yl - 24, 'BT', 13, 'middle', fill=COL['b'])
steps = [(570, 175, '1. Charges', 'ΣP, ΣQ (Boucherot)', 'S₂ = √(P² + Q²)'),
         (385, 175, '2. Côté BT', 'I' + sub('L2') + ' = S₂/(√3 V' + sub('L2') + ')', 'β = S₂/S' + sub('n')),
         (200, 175, '3. Transfo', 'p' + sub('t') + ' = P₀ + β²P' + sub('cc'), 'I' + sub('L1') + ' = I' + sub('L2') + '/m' + sub('g')),
         (200, 292, '4. Ligne HT', 'P' + sub('ℓ') + ' = 3R' + sub('ℓ') + 'I' + sub('L1') + '²', 'Q' + sub('ℓ') + ' = 3X' + sub('ℓ') + 'I' + sub('L1') + '²'),
         (200, 409, '5. Source', 'S' + sub('s') + ' de ΣP, ΣQ', 'V' + sub('Ls') + ' = S' + sub('s') + '/(√3 I' + sub('L1') + ')')]
cc = ['g', 'b', 'v', 'a', 'c']
prev = None
for i, ((x, y, t1, t2, t3), c) in enumerate(zip(steps, cc)):
    h = '<rect x="%d" y="%d" width="170" height="70" rx="8" fill="#171a21" stroke="%s" stroke-width="2"/>' % (x - 85, y - 30, COL[c])
    h += T(x, y - 10, t1, 13.5, 'middle', fill=COL[c]) + T(x, y + 12, t2, 12.5, 'middle', 'mono', '#e3e6eb') + T(x, y + 31, t3, 12.5, 'middle', 'mono', '#e3e6eb')
    if prev:
        if prev[1] == y:
            h += '<path class="flowg" d="M%d,%d L%d,%d"/>' % (prev[0] - 85, y + 5, x + 85, y + 5)
        else:
            h += '<path class="flowg" d="M%d,%d L%d,%d"/>' % (x, prev[1] + 40, x, y - 30)
    g += grp('%d-' % (i + 1), h)
    prev = (x, y)
g += grp('6-', T(470, 330, 'η = P' + sub('charges') + ' / (P' + sub('charges') + ' + p' + sub('t') + ')', 13, 'middle', 'mono', '#d4f5dc')
         + T(470, 352, 'rendement du transfo seul', 12, 'middle', 'q'))
right = zone(460,
             card('On remonte de la charge vers la source', '<p class="small">On connaît la tension aux charges : on calcule tout côté BT, on traverse le transformateur, puis la ligne HT, en ajoutant à chaque fois les P et les Q consommés (méthode de Boucherot).</p>', 'b', s='0-3'),
             card('Le piège classique', '<p class="small">Les pertes de la ligne se calculent avec le courant <b>qui la traverse</b> : I<sub>L1</sub> côté HT, pas I<sub>L2</sub>. Et V<sub>Ls</sub> se calcule avec la puissance <b>totale</b> à la source.</p>', 'y', s='4-6'),
             fill('Un transformateur 500 kVA, 25 kV / 600 V fonctionne à pleine charge. Courant de ligne côté HT I<sub>L1</sub> (A) ?', '11.55',
                  'I<sub>L1</sub> = 500 000/(√3 × 25 000) = 11.55 A', 'Côté BT, le courant serait 481 A : le rapport des courants de ligne est l\'inverse de m<sub>g</sub> = 41.67.', 7))
S.append(slide(7, 'Installation',
    head(CH, 'Une installation complète : de la charge à la source', 'enchaîner les calculs d\'un problème type examen.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Une source alimente, par une ligne HT, un transformateur qui dessert plusieurs charges BT.',
            'On part des charges : on additionne P et Q.',
            'Côté BT : courant de ligne et taux de charge du transformateur.',
            'Le transformateur ajoute ses pertes (fer constantes, cuivre en β²) et change le courant de ligne.',
            'La ligne HT ajoute ses pertes avec le courant HT.',
            'À la source : on refait le total P, Q, puis la tension nécessaire.',
            'Le rendement du transformateur vient des mêmes nombres.',
            'À toi.'])
    + sig('<b>β</b> = taux de charge S/S<sub>n</sub> · <b>P₀, P<sub>cc</sub></b> = pertes à vide (fer) et en court-circuit nominales (cuivre) · <b>V<sub>Ls</sub></b> = tension de ligne de la source')))

# ------------------------------------------------------------------ 7. Lexique
S.append(lexique([('β', 'taux de charge S/S<sub>n</sub>'), ('D, d / Y, y / Z, z', 'triangle / étoile / zigzag (majuscule : HT, minuscule : BT)'),
                  ('h', 'indice horaire : retard de la BT sur la HT, en multiples de 30°'), ('HT, BT', 'haute tension, basse tension'),
                  ('I<sub>L1</sub>, I<sub>L2</sub>', 'courants de ligne côté HT, côté BT'), ('m, m<sub>g</sub>', 'rapport par enroulement, rapport global (tensions de ligne)'),
                  ('n', 'neutre sorti (ex. Dyn1)'), ('P₀, P<sub>cc</sub>', 'pertes à vide, pertes en court-circuit nominales'),
                  ('p<sub>t</sub>', 'pertes totales du transformateur P₀ + β²P<sub>cc</sub>'), ('S<sub>n</sub>', 'puissance nominale triphasée'),
                  ('V<sub>Ls</sub>', 'tension de ligne de la source'), ('Zℓ = Rℓ + jXℓ', 'impédance de la ligne par conducteur')]))

deck('diaporama_ch8_transformateurs_triphases.html', 'ELE3400 – Diaporama ch. 8 : transformateurs triphasés', CH, S)
