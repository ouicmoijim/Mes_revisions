#!/usr/bin/env python3
"""Construit « résumés Diaporama/diaporama_ch8_transformateurs_triphases.html » : les transformateurs triphasés (chapitre 8 d'ELE3400)."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'résumés Diaporama', 'diaporama_ch8_transformateurs_triphases.html')
S = []
TH = ['Ch. 1 à 5 (révision)', '6. Machine CC', '7. Machine asynchrone', '8. Transfos triphasés']
CH = 'Chapitre 8 · Transformateurs triphasés'


def sub(t):
    return '<tspan baseline-shift="sub" font-size="10">%s</tspan>' % t


def ph(cx, cy, r, deg, c, w=3, s='', e='', lab='', loff=16):
    x, y = pol(cx, cy, r, deg)
    h = arrow(cx, cy, x, y, c, w, s, e)
    if lab:
        lx, ly = pol(cx, cy, r + loff, deg)
        h += grp(s if s != '' else '', T(lx, ly + 5, lab, 13, 'middle', fill=COL[c]), e) if s != '' else T(lx, ly + 5, lab, 13, 'middle', fill=COL[c])
    return h


# =================================================================== 1. Accueil
plan = [(2, 'Banc de trois unités ou noyau à trois colonnes'), (3, 'Couplages et désignation'), (4, 'Rapport par colonne m, rapport global mg'),
        (5, 'Exemple : un Dyn1 de 500 kVA'), (6, 'Exemple : un banc Yd1 de 3 × 50 kVA'), (7, 'D\'où vient le 30° : le cadran horaire'),
        (8, 'Lire l\'indice : la méthode en quatre étapes'), (9, 'Désignation à partir d\'un schéma, règles de contrôle'), (10, 'Angle de la tension BT'),
        (11, 'Le transformateur dans une installation'), (12, 'Pertes, rendement et piège du courant de ligne'), (13, 'Révision : un problème complet'),
        (14, 'Révision : feuille de notes'), (15, 'Lexique')]
cards = (NAV_CARD
         + card('Les trois réflexes du chapitre', '<p class="small"><b>Rapports</b> : partir des grandeurs de ligne, descendre dans les enroulements selon le couplage, ne jamais confondre m et m<sub>g</sub>. <b>Indice</b> : V̄<sub>AB</sub> à 0°, suivre la colonne 1, lire l\'angle de V̄<sub>ab</sub>. <b>Installation</b> : Boucherot de la charge vers la source.</p>', 'y')
         + card('À l\'examen final', '<p class="small">Le chapitre 8 est couvert par l\'aide-mémoire. Il réutilise le transformateur monophasé (ch. 3), le triphasé (ch. 4) et Boucherot : c\'est un bon chapitre pour tout réviser d\'un coup.</p>', 'g'))
S.append(accueil(4, TH, CH, 'Le transformateur triphasé : trois colonnes, deux rapports, un indice',
                 'calculer les rapports et les courants d\'un transformateur triphasé, lire son indice horaire et l\'intégrer dans le bilan d\'une installation.',
                 plan, cards, '<b>HT</b> = haute tension · <b>BT</b> = basse tension'))

# =================================================================== 2. Banc vs colonnes
g = ''
banc = ''
for k, c in enumerate('abc'):
    x0 = 20 + k * 115
    banc += '<rect x="%d" y="40" width="95" height="140" rx="6" fill="none" stroke="#4a5263" stroke-width="14"/>' % x0
    banc += '<rect x="%d" y="70" width="18" height="80" rx="3" fill="%s" fill-opacity="0.6"/>' % (x0 - 9, COL[c]) + T(x0 + 47, 205, 'unité ' + c.upper(), 12, 'middle', fill=COL[c])
g += grp('0-', T(185, 24, 'Banc : trois circuits magnétiques', 14, 'middle', fill='#cfe3f7') + banc)
f = mapper(400, 40, 280, 150, 0, 360, -1.3, 1.3)
cg = axes(400, 40, 280, 150, 'ωt', 'Φ', [], [], f)
for k, c in enumerate('abc'):
    cg += curve(f, lambda t, k=k: math.cos(math.radians(t - 120 * k)), 0, 360, color=c)
cg += '<path class="cv" stroke="#7ee787" stroke-width="4" d="%s"/>' % path_of(f, [(0, 0), (360, 0)]) + T(*f(300, 0.25), 'somme = 0', 13, fill='#7ee787')
g += grp('1-', T(540, 24, 'Colonne commune : Φ' + sub('a') + ' + Φ' + sub('b') + ' + Φ' + sub('c'), 14, 'middle', fill='#d4f5dc') + cg)
core = '<rect x="120" y="250" width="460" height="190" rx="8" fill="none" stroke="#4a5263" stroke-width="22"/>'
core += '<rect x="339" y="250" width="22" height="190" fill="#4a5263"/>'
for k, (x, c) in enumerate([(131, 'a'), (350, 'b'), (569, 'c')]):
    core += '<rect x="%d" y="290" width="34" height="110" rx="4" fill="%s" fill-opacity="0.55"/>' % (x - 17, COL[c])
    core += '<rect x="%d" y="305" width="44" height="80" rx="4" fill="none" stroke="%s" stroke-width="2"/>' % (x - 22, COL[c])
    core += T(x, 430 if k != 1 else 430, c.upper() + ' : HT + BT', 12, 'middle', fill=COL[c])
g += grp('2-', T(350, 238, 'Noyau à trois colonnes : la colonne de retour disparaît', 14, 'middle', fill='#f6e3a8') + core)
right = (card('Deux constructions', '<p class="small"><b>Banc</b> : trois transformateurs monophasés, flux indépendants. <b>Noyau à trois colonnes</b> : chaque colonne porte la HT et la BT d\'une phase ; le flux d\'une colonne se referme par les deux autres.</p>', 'b')
         + zone(270, card('Pourquoi supprimer la colonne commune', '<p class="small">En régime équilibré, les trois flux font une somme nulle à chaque instant, comme les trois courants d\'une charge équilibrée (ch. 4) : la colonne de retour ne porterait rien.</p>', 'g', s='1-1'),
                    card('Avantages', '<p class="small"><b>Trois colonnes</b> : moins de fer et d\'huile, plus léger, moins cher, pertes à vide plus faibles (presque tous les transfos de distribution). <b>Banc</b> : unités transportables, une seule unité de rechange pour trois phases.</p>', 'y', s='2-2'),
                    mcq('Plaque : 500 kVA, 25 kV/600 V. Que désignent ces valeurs ?', ['la puissance des trois phases et des tensions de ligne', 'la puissance d\'une phase et des tensions de phase', 'la puissance d\'une colonne et des tensions d\'enroulement', 'la puissance d\'une phase et des tensions de ligne'], 0,
                        'Toujours triphasé et entre lignes, quel que soit le couplage : I<sub>L1</sub> = 500/(√3 × 25) = 11.55 A.', 3)))
S.append(slide(3, 'Banc ou trois colonnes',
    head(CH, 'Trois transformateurs monophasés, ou un seul noyau à trois colonnes',
         'comprendre pourquoi un noyau à trois colonnes suffit et ce qu\'indique la plaque.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Le banc : trois transformateurs monophasés identiques, un par phase. Chaque colonne se comporte comme au chapitre 3.',
            'Si l\'on accole les trois circuits avec une colonne commune, celle-ci porte la somme des trois flux. Elle est nulle à chaque instant.',
            'On supprime donc la colonne commune : il reste un noyau à trois colonnes, une phase par colonne.',
            'À toi : lecture de la plaque.'])
    + sig('<b>Φ<sub>a</sub>, Φ<sub>b</sub>, Φ<sub>c</sub></b> = flux des trois colonnes · <b>S<sub>n</sub></b> = puissance assignée (triphasée)')))

# =================================================================== 3. Couplages et désignation
g = ''


def star(cx, cy, r, n=True):
    h = ''
    for k, c in enumerate('abc'):
        x, y = pol(cx, cy, r, 90 - 120 * k)
        h += '<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="5"/>' % (cx, cy, x, y, COL[c])
    if n:
        h += '<circle cx="%d" cy="%d" r="6" fill="#e3e6eb"/>' % (cx, cy)
    return h


def delta(cx, cy, r):
    pts = [pol(cx, cy, r, 90 - 120 * k) for k in range(3)]
    h = ''
    for k, c in enumerate('abc'):
        (x1, y1), (x2, y2) = pts[k], pts[(k + 1) % 3]
        h += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="5"/>' % (x1, y1, x2, y2, COL[c])
    return h


def zig(cx, cy, r):
    h = ''
    for k in range(3):
        a = 90 - 120 * k
        x1, y1 = pol(cx, cy, r * 0.55, a)
        x2, y2 = pol(x1, y1, r * 0.55, a - 60)
        h += '<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="5"/>' % (cx, cy, x1, y1, COL['abc'[k]])
        h += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="5"/>' % (x1, y1, x2, y2, COL['abc'[(k + 1) % 3]])
    return h + '<circle cx="%d" cy="%d" r="6" fill="#e3e6eb"/>' % (cx, cy)


g += box(10, 10, 220, 220, 'v') + T(120, 36, 'Étoile : Y / y', 15, 'middle', fill='#e4dafa') + star(120, 125, 70) + T(120, 218, 'V' + sub('enr') + ' = V' + sub('L') + '/√3 · I' + sub('enr') + ' = I' + sub('L'), 12, 'middle', 'mono', '#e3e6eb')
g += grp('1-', box(240, 10, 220, 220, 'g') + T(350, 36, 'Triangle : D / d', 15, 'middle', fill='#d4f5dc') + delta(350, 135, 75) + T(350, 218, 'V' + sub('enr') + ' = V' + sub('L') + ' · I' + sub('enr') + ' = I' + sub('L') + '/√3', 12, 'middle', 'mono', '#e3e6eb'))
g += grp('2-', box(470, 10, 220, 220, 'o') + T(580, 36, 'Zigzag : Z / z', 15, 'middle', fill='#ffa657') + zig(580, 125, 90) + T(580, 218, 'demi-bobines sur 2 colonnes', 12, 'middle', 'q'))
des = box(10, 250, 680, 200, 'y')
for i, (ch, col, lab) in enumerate([('D', '#d4f5dc', 'HT en triangle (majuscule = plus haute tension)'), ('y', '#e4dafa', 'BT en étoile (minuscule)'), ('n', '#e3e6eb', 'neutre BT sorti (N pour la HT)'), ('1', '#f6e3a8', 'indice horaire : BT en retard de 1 × 30°')]):
    des += grp('%d-' % (3 + i), T(70 + i * 50, 320, ch, 44, 'middle', 'mono', col) + T(300, 290 + i * 34, '%s → %s' % (ch, lab), 14, 'start', fill=col))
des += T(40, 432, 'Autres : YNd11 (HT étoile + neutre, BT triangle, BT en avance de 30°) · Yy0 · Dd0', 13, 'start', 'q')
g += grp('3-', des)
right = (card('Ce que fixe le couplage', '<p class="small">Un enroulement en <b>étoile</b> supporte la tension de phase et porte le courant de ligne : bien pour la HT (57.7 % de V<sub>L</sub>, neutre à la terre). En <b>triangle</b> : tension de ligne, courant de ligne divisé par √3, pas de neutre.</p>', 'b')
         + zone(250, card('Désignation CEI 60076-1', '<p class="small">HT d\'abord, en majuscule (Y, D, Z) + N ; puis BT en minuscule (y, d, z) + n ; puis l\'indice 0 à 11.</p>', 'y', s='3-5'),
                    mcq('Que signifie YNd5 ?', ['HT étoile avec neutre, BT triangle, BT en retard de 150°', 'HT triangle, BT étoile avec neutre, BT en retard de 150°', 'HT étoile, BT triangle avec neutre, BT en avance de 150°', 'HT étoile avec neutre, BT triangle, BT en avance de 5°'], 0,
                        'Y majuscule + N : HT étoile à neutre sorti ; d : BT triangle ; 5 × 30° = 150° de retard de la BT.', 7)))
S.append(slide(7, 'Couplages et désignation',
    head(CH, 'Étoile, triangle, zigzag, et ce que veut dire « Dyn1 »',
         'reconnaître les couplages et décoder une désignation normalisée.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Étoile : une extrémité de chaque enroulement au neutre, l\'autre à une ligne. Chaque couleur = une colonne.',
            'Triangle : les trois enroulements en boucle, un sommet par ligne.',
            'Zigzag : chaque phase emprunte une demi-bobine sur deux colonnes voisines (usages particuliers, mise à la terre).',
            'La désignation : d\'abord la HT, en majuscule. Ici D : triangle.',
            'Puis la BT en minuscule : y, étoile.',
            'n : le neutre BT est sorti (on peut y brancher des charges monophasées).',
            'Enfin l\'indice horaire : 1, soit 30° de retard de la BT sur la HT.',
            'À toi.'])
    + sig('<b>CEI</b> = Commission électrotechnique internationale · <b>V<sub>enr</sub>, I<sub>enr</sub></b> = tension et courant d\'un enroulement')))

# =================================================================== 4. m et mg
rows = [('Yy', 'V<sub>L1</sub>/√3', 'V<sub>L2</sub>/√3', 'm<sub>g</sub> = m'), ('Dd', 'V<sub>L1</sub>', 'V<sub>L2</sub>', 'm<sub>g</sub> = m'),
        ('Yd', 'V<sub>L1</sub>/√3', 'V<sub>L2</sub>', 'm<sub>g</sub> = √3 m'), ('Dy', 'V<sub>L1</sub>', 'V<sub>L2</sub>/√3', 'm<sub>g</sub> = m/√3')]
tb = '<table class="ex"><tr><th>Couplage</th><th>enroulement HT</th><th>enroulement BT</th><th>rapport global</th></tr>'
for i, r in enumerate(rows):
    tb += '<tr data-s="%d"><td>%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % (i + 1, *r)
tb += '</table>'
left = (card('Deux rapports', '<p class="mono">m = N<sub>1</sub>/N<sub>2</sub> = V<sub>1</sub>/V<sub>2</sub> = I<sub>2</sub>/I<sub>1</sub>  (par colonne)<br>m<sub>g</sub> = V<sub>L1</sub>/V<sub>L2</sub> = I<sub>L2</sub>/I<sub>L1</sub>  (plaque)<br>S<sub>n</sub> = √3 V<sub>L1</sub> I<sub>L1</sub> = √3 V<sub>L2</sub> I<sub>L2</sub></p>', 'b')
        + '<div style="margin-top:10px">' + tb + '</div>')
right = (zone(150, card('Le réflexe', '<p class="small">Partir des grandeurs de <b>ligne</b> (plaque, S<sub>n</sub>), puis <b>descendre</b> dans les enroulements selon le couplage de chaque côté. Vérifier enfin I<sub>2</sub> = m I<sub>1</sub> sur une colonne.</p>', 'g', s='0-3'),
                    card('m<sub>g</sub> = m seulement si…', '<p class="small">… les deux côtés ont le même couplage. Dès qu\'un côté est en étoile et l\'autre en triangle, un facteur √3 apparaît, du côté de l\'étoile.</p>', 'y', s='4-4'))
         + zone(270, fill('Transformateur Dy, 13.8 kV/480 V. Rapport par colonne m ?', '49.8', '49.8', 'HT en triangle : V<sub>1</sub> = 13 800 V. BT en étoile : V<sub>2</sub> = 480/√3 = 277.1 V. m = 49.8, alors que m<sub>g</sub> = 28.75.', 5, 'sans unité', 0.01, e=5),
                    fill('Banc Yd de 3 unités 7200 V/240 V, raccordé côté HT en étoile. Tension de ligne HT (V) ?', '12471', '12 470 V', 'Chaque enroulement HT en étoile supporte la tension de phase : V<sub>L1</sub> = √3 × 7200 = 12 470 V. Le côté BT en triangle : V<sub>L2</sub> = 240 V.', 6, 'en V', 0.005)))
S.append(slide(6, 'Rapports m et mg',
    head(CH, 'Rapport par colonne m, rapport global m<sub>g</sub> : le facteur √3 du couplage',
         'passer des tensions de ligne aux tensions d\'enroulement selon le couplage.')
    + '<div class="content">' + split(left, right, 640) + '</div>'
    + caps(['Deux rapports coexistent : celui des spires (une colonne, un transformateur monophasé) et celui des tensions de ligne (la plaque).',
            'Yy : chaque enroulement supporte la tension de phase des deux côtés. Les √3 se simplifient : m<sub>g</sub> = m.',
            'Dd : tension de ligne des deux côtés : m<sub>g</sub> = m aussi.',
            'Yd : la HT voit V<sub>L1</sub>/√3, la BT voit V<sub>L2</sub> : m<sub>g</sub> = √3 m.',
            'Dy : l\'inverse, m<sub>g</sub> = m/√3.',
            'À toi.',
            'Et un banc décrit par ses unités.'])
    + sig('<b>m</b> = rapport par colonne (spires) · <b>m<sub>g</sub></b> = rapport global (tensions de ligne) · <b>V<sub>1</sub>, V<sub>2</sub>, I<sub>1</sub>, I<sub>2</sub></b> = grandeurs d\'enroulement HT, BT')))

# =================================================================== 5. Exemple Dyn1 500 kVA
g = ''
g += box(20, 20, 300, 360, 'g') + T(170, 46, 'HT : triangle, 25 kV', 15, 'middle', fill='#d4f5dc')
g += delta(170, 155, 85)
g += box(380, 20, 300, 360, 'v') + T(530, 46, 'BT : étoile, 600 V', 15, 'middle', fill='#e4dafa')
g += star(530, 150, 85)
g += grp('1-', T(170, 280, 'V' + sub('1') + ' = V' + sub('L1') + ' = 25 000 V', 14, 'middle', 'mono', '#e3e6eb') + T(530, 280, 'V' + sub('2') + ' = 600/√3 = 346.4 V', 14, 'middle', 'mono', '#e3e6eb'))
g += grp('2-', T(350, 412, 'm = 25 000/346.4 = 72.17   ·   m' + sub('g') + ' = 25 000/600 = 41.67 = m/√3', 14, 'middle', 'mono', '#f6e3a8'))
g += grp('3-', T(170, 315, 'I' + sub('L1') + ' = 500 k/(√3 × 25 k) = 11.55 A', 14, 'middle', 'mono', '#6cb6ff') + T(530, 315, 'I' + sub('L2') + ' = 500 k/(√3 × 600) = 481.1 A', 14, 'middle', 'mono', '#6cb6ff'))
g += grp('4-', T(170, 350, 'I' + sub('1') + ' = 11.55/√3 = 6.67 A', 14, 'middle', 'mono', '#7ee787') + T(530, 350, 'I' + sub('2') + ' = I' + sub('L2') + ' = 481.1 A', 14, 'middle', 'mono', '#7ee787'))
g += grp('5-', T(350, 445, 'contrôle : I' + sub('2') + ' = m I' + sub('1') + ' = 72.17 × 6.67 = 481 A', 14, 'middle', 'mono', '#ffa657'))
right = (card('Énoncé (exemple 8.1)', '<p class="small">Transformateur de distribution 500 kVA, 25 kV/600 V, Dyn1, à sa charge assignée. Rapports, courants de ligne et courants d\'enroulement des deux côtés.</p>', 'b')
         + zone(280, card('La démarche', '<p class="small">1. tensions d\'enroulement selon le couplage → m ; 2. tensions de ligne → m<sub>g</sub> ; 3. courants de ligne par S<sub>n</sub> ; 4. courants d\'enroulement selon le couplage ; 5. contrôle I<sub>2</sub> = m I<sub>1</sub>.</p>', 'g', s='1-5'),
                    fill('Même transformateur à 60 % de charge : courant dans un enroulement HT (A) ?', '4.0', '4.00 A', 'I<sub>L1</sub> = 0.6 × 11.55 = 6.93 A ; enroulement en triangle : 6.93/√3 = 4.00 A.', 6, 'en A', 0.01)))
S.append(slide(6, 'Exemple Dyn1',
    head(CH, 'Exemple : rapports et courants d\'un Dyn1 de 500 kVA',
         'appliquer la démarche ligne → enroulement des deux côtés.')
    + '<div class="content">' + split(svg(700, 470, g), right) + '</div>'
    + caps(['Côté HT en triangle, côté BT en étoile avec neutre.',
            'Tensions d\'enroulement : le triangle HT voit la tension de ligne ; l\'étoile BT voit la tension de phase.',
            'Les deux rapports : m par colonne, m<sub>g</sub> entre lignes. Ils diffèrent de √3.',
            'Courants de ligne : par la puissance assignée, de chaque côté.',
            'Courants d\'enroulement : divisés par √3 dans le triangle, égaux au courant de ligne dans l\'étoile.',
            'Contrôle sur une colonne : le rapport des courants est bien m.',
            'À toi.'])
    + sig('aucun nouveau sigle')))

# =================================================================== 6. Banc Yd1
g = ''
for k, c in enumerate('abc'):
    x = 30 + k * 225
    g += box(x, 20, 200, 110, 'b') + T(x + 100, 46, 'unité ' + c.upper(), 14, 'middle', fill=COL[c]) + T(x + 100, 76, '50 kVA', 14, 'middle', 'mono') + T(x + 100, 104, '7 200 V / 600 V', 14, 'middle', 'mono')
g += grp('1-', T(350, 170, 'HT en étoile : V' + sub('L1') + ' = √3 × 7 200 = 12 470 V', 15, 'middle', 'mono', '#e4dafa'))
g += grp('2-', T(350, 205, 'BT en triangle : V' + sub('L2') + ' = 600 V', 15, 'middle', 'mono', '#d4f5dc'))
g += grp('3-', T(350, 245, 'm = 7 200/600 = 12   ·   m' + sub('g') + ' = 12 470/600 = 20.78 = √3 m', 15, 'middle', 'mono', '#f6e3a8'))
g += grp('4-', T(350, 285, 'S' + sub('n') + ' = 3 × 50 = 150 kVA', 15, 'middle', 'mono', '#e3e6eb') + T(350, 320, 'I' + sub('L1') + ' = 150 k/(√3 × 12 470) = 6.944 A = I' + sub('1') + ' (étoile)', 15, 'middle', 'mono', '#6cb6ff'))
g += grp('5-', T(350, 355, 'I' + sub('L2') + ' = 150 k/(√3 × 600) = 144.3 A', 15, 'middle', 'mono', '#6cb6ff') + T(350, 390, 'I' + sub('2') + ' = 144.3/√3 = 83.33 A (triangle) = 50 k/600 ✓', 15, 'middle', 'mono', '#7ee787'))
right = (card('Partir de la plaque des unités', '<p class="small">Un banc est souvent décrit par ses unités : « 50 kVA, 7 200 V/600 V ». Ce sont des grandeurs d\'<b>enroulement</b> : on remonte aux grandeurs de ligne par le couplage.</p>', 'b')
         + zone(280, card('Contrôle', '<p class="small">Le courant d\'enroulement BT doit être le courant assigné d\'une unité : 50 000/600 = 83.33 A. Et I<sub>2</sub> = m I<sub>1</sub> = 12 × 6.944 = 83.33 A.</p>', 'g', s='5-5'),
                    fill('Ce banc alimente 120 kVA : courant de ligne BT (A) ?', '115.5', '115.5 A', 'I<sub>L2</sub> = 120 000/(√3 × 600) = 115.5 A (taux de charge 80 %).', 6, 'en A', 0.01)))
S.append(slide(6, 'Exemple banc Yd1',
    head(CH, 'Exemple : banc Yd1 de trois transformateurs de 50 kVA, 7 200 V/600 V',
         'remonter de la plaque des unités aux grandeurs de ligne du banc.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Trois unités monophasées identiques. Leurs valeurs nominales concernent chacune un enroulement.',
            'Côté HT en étoile : chaque enroulement de 7 200 V est sous une tension de phase.',
            'Côté BT en triangle : chaque enroulement de 600 V est entre deux lignes.',
            'Les deux rapports.',
            'Puissance du banc et courant de ligne HT (égal au courant d\'enroulement, étoile).',
            'Côté BT : courant de ligne, puis courant d\'enroulement, et le contrôle.',
            'À toi.'])
    + sig('aucun nouveau sigle')))

# =================================================================== 7. Cadran horaire
cx, cy, R = 200, 220, 160
g = '<circle cx="%d" cy="%d" r="%d" fill="#14171d" stroke="#4a5263" stroke-width="3"/>' % (cx, cy, R)
for hh in range(12):
    x, y = pol(cx, cy, R - 22, 90 - 30 * hh)
    g += T(x, y + 6, str(hh if hh else 12) if hh else '0/12', 15 if hh else 13, 'middle', fill='#9aa4b2')
g += arrow(cx, cy, cx, cy - 125, 'w', 4) + T(cx + 10, cy - 105, 'V̄' + sub('AN') + ' (HT)', 13, fill='#e3e6eb')
g += '<g data-rot="0=0|1=30|2=150|3=180|4=330" data-org="%dpx %dpx">%s</g>' % (cx, cy, arrow(cx, cy, cx, cy - 85, 'b', 6))
g += '<circle cx="%d" cy="%d" r="7" fill="#e3e6eb"/>' % (cx, cy)
g += dyn(cx, 420, '0=h = 0 : BT en phase (Yy0, Dd0)|1=h = 1 : BT en retard de 30° (Dyn1, Yd1)|2=h = 5 : retard de 150° (Dyn5)|3=h = 6 : opposition (Yy6)|4=h = 11 : BT en AVANCE de 30° (Dyn11)', 15)
# explication 30°
ox, oy = 520, 200
ex = ph(ox, oy, 90, -30, 'c', lab='V̄' + sub('AN'), loff=22) + ph(ox, oy, 90, 90, 'c') + ph(ox, oy, 90, 210, 'c')
ex += grp('1-', ph(ox, oy, 156, 0, 'g', 3, lab='V̄' + sub('AB'), loff=24))
ex += T(ox, 320, 'tension de ligne = √3 × phase, à +30°', 13, 'middle', 'q')
g += grp('1-', T(520, 40, 'Dy : la HT (triangle) voit V̄' + sub('AB') + ',', 13, 'middle', fill='#f6e3a8') + T(520, 60, 'la BT (étoile) voit V̄' + sub('an') + ' en phase avec elle', 13, 'middle', fill='#f6e3a8') + ex)
right = (card('L\'indice horaire h', '<p class="small">V̄<sub>AN</sub> (HT) = aiguille des minutes sur 12 h. V̄<sub>an</sub> (BT homologue) = aiguille des heures. Les phaseurs tournant dans le sens antihoraire, l\'heure lue compte le <b>retard</b> de la BT en multiples de 30°.</p><p class="mono">V̄<sub>ab</sub> = (V̄<sub>AB</sub>/m<sub>g</sub>) ∠(−h × 30°)</p>', 'b')
         + zone(220, card('Pair ou impair', '<p class="small">Yy et Dd : enroulements de même nature, h pair (0, 4, 6, 8…). Yd et Dy : une tension de ligne face à une tension de phase, h impair (1, 5, 7, 11).</p>', 'g', s='1-4'),
                    mcq('Un transformateur Dy peut-il avoir un indice 6 ?', ['non, un Dy a toujours un indice impair', 'oui, si on inverse la BT', 'oui, si m<sub>g</sub> = m', 'seulement à 50 Hz'], 0,
                        'Un Dy compare une tension de ligne HT (décalée de 30° d\'une tension de phase) à une tension de phase BT : le décalage est un multiple impair de 30°.', 5)))
S.append(slide(5, 'Cadran horaire',
    head(CH, 'Le cadran horaire : la HT sur 12 h, la BT indique l\'heure',
         'comprendre d\'où vient le décalage de 30° et ce que mesure l\'indice h.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Tension de phase HT sur 12 h. La tension de phase BT homologue, en phase : 0 h.',
            'Dans un Dy, l\'enroulement BT est en phase avec une tension de ligne HT, elle-même à 30° d\'une tension de phase : la BT tombe sur 1 h ou 11 h.',
            'h = 5 : 150° de retard (par exemple un Dyn11 dont on inverse les trois enroulements HT).',
            'h = 6 : opposition, obtenue en inversant un côté.',
            'h = 11 : 330° de retard, c\'est-à-dire 30° d\'avance. Dyn11 (CEI, Europe) et Dyn1 (IEEE, Amérique du Nord) ne diffèrent que par l\'étiquetage de deux phases.',
            'À toi.'])
    + sig('<b>h</b> = indice horaire (0 à 11) · <b>IEEE</b> = Institute of Electrical and Electronics Engineers')))

# =================================================================== 8. Méthode 4 étapes
ox, oy = 240, 240
g = ''
g += T(240, 30, 'Cas (a) : enroulement HT de la colonne A raccordé de A vers B', 14, 'middle', fill='#cfe3f7')
g += ph(ox, oy, 150, 0, 'w', 3, lab='V̄' + sub('AB') + ' 0°', loff=36) + ph(ox, oy, 150, -120, 'q', 2, lab='V̄' + sub('BC'), loff=20) + ph(ox, oy, 150, 120, 'q', 2, lab='V̄' + sub('CA'), loff=20)
g += grp('1-', ph(ox, oy, 87, -30, 'c', 2) + T(*pol(ox, oy, 100, -38), 'V̄' + sub('AN') + ' −30°', 12, 'middle', fill='#6cb6ff'))
g += grp('2-', '<rect x="%d" y="%d" width="150" height="12" fill="#f2cc60" fill-opacity="0.25"/>' % (ox, oy - 6) + T(ox + 75, oy + 46, 'colonne A : V̄' + sub('AB'), 12, 'middle', fill='#f6e3a8'))
g += grp('3-', ph(ox, oy, 100, 0, 'b', 5) + T(ox + 60, oy + 26, 'V̄' + sub('an') + ' 0° (même colonne)', 12, 'middle', fill='#f6e3a8'))
g += grp('4-', ph(ox, oy, 173, 30, 'g', 4) + T(*pol(ox, oy, 195, 30), 'V̄' + sub('ab') + ' 30°', 13, 'middle', fill='#7ee787'))
g += grp('5-', T(240, 440, 'h = (θ' + sub('AB') + ' − θ' + sub('ab') + ')/30° = (0 − 30)/30 = −1 → 11 : Dyn11', 15, 'middle', 'mono', '#f6e3a8'))
g += grp('6-', box(470, 60, 220, 330, 'o') + T(580, 86, 'Cas (b) : A vers C', 14, 'middle', fill='#ffa657')
         + T(580, 120, 'V̄' + sub('AC') + ' = −V̄' + sub('CA') + ' : −60°', 13, 'middle', 'mono', '#e3e6eb')
         + T(580, 150, 'V̄' + sub('an') + ' à −60°', 13, 'middle', 'mono', '#e3e6eb')
         + T(580, 180, 'V̄' + sub('ab') + ' = V̄' + sub('an') + ' + 30° : −30°', 13, 'middle', 'mono', '#e3e6eb')
         + T(580, 216, 'h = (0 + 30)/30 = 1', 13, 'middle', 'mono', '#f6e3a8') + T(580, 246, 'Dyn1', 22, 'middle', 'mono', '#7ee787')
         + T(580, 290, 'Un seul fil change', 12, 'middle', 'q') + T(580, 310, 'de borne, et l\'indice', 12, 'middle', 'q') + T(580, 330, 'passe de 11 à 1.', 12, 'middle', 'q'))
right = (card('La méthode (une seule propriété)', '<p class="small">Les deux enroulements d\'une même colonne ont des tensions <b>en phase</b>, chacune comptée de la borne marquée vers l\'autre.</p><p class="small"><b>1.</b> V̄<sub>AB</sub> à 0° (V̄<sub>AN</sub> à −30°). <b>2.</b> Tension de l\'enroulement HT de la colonne 1. <b>3.</b> Même angle pour l\'enroulement BT → angle de V̄<sub>ab</sub> (étoile : +30° depuis V̄<sub>an</sub>). <b>4.</b> h = (θ<sub>AB</sub> − θ<sub>ab</sub>)/30°, ramené entre 0 et 11.</p>', 'b')
         + zone(160, mcq('On trouve h = (0 − 210)/30 = −7. L\'indice vaut…', ['5', '7', '−7', '11'], 0, 'On ajoute 12 : −7 + 12 = 5. Impair : cohérent avec un Dy ou un Yd.', 7)))
S.append(slide(7, 'Méthode en 4 étapes',
    head(CH, 'Lire l\'indice horaire sur un schéma : la méthode en quatre étapes',
         'trouver l\'indice d\'un Dyn à partir du raccordement de la colonne 1.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Étape 1 : la référence. V̄<sub>AB</sub> à 0°, V̄<sub>BC</sub> à −120°, V̄<sub>CA</sub> à +120°.',
            'Si besoin, la tension de phase HT V̄<sub>AN</sub> est à −30°.',
            'Étape 2 : l\'enroulement HT de la colonne A est raccordé de A vers B. Sa tension est V̄<sub>AB</sub>, à 0°.',
            'Étape 3 : l\'enroulement BT de la même colonne va de a vers n. V̄<sub>an</sub> a le même angle : 0°.',
            'En étoile, la tension de ligne V̄<sub>ab</sub> est en avance de 30° sur V̄<sub>an</sub> : 30°.',
            'Étape 4 : l\'indice. La BT est en avance de 30° : 11 h.',
            'Cas (b) : on raccorde l\'enroulement HT de A vers C.',
            'À toi.'])
    + sig('<b>θ<sub>AB</sub>, θ<sub>ab</sub></b> = angles des tensions de ligne homologues HT et BT')))

# =================================================================== 9. Exemple 8.4 + règles
g = ''


def winding(x, y, top, bot, col):
    h = '<circle cx="%d" cy="%d" r="4" fill="#e3e6eb"/>' % (x, y - 4)
    for i in range(4):
        h += '<path d="M%d,%d a9,9 0 0,1 0,18" fill="none" stroke="%s" stroke-width="3"/>' % (x, y + i * 18, col)
    h += T(x - 14, y + 6, top, 13, 'end', 'mono') + T(x - 14, y + 70, bot, 13, 'end', 'mono')
    return h


g += box(10, 10, 330, 250, 'g') + T(175, 36, 'Schéma (a)', 15, 'middle', fill='#d4f5dc')
g += T(90, 64, 'HT col. 1', 12, 'middle', 'q') + T(250, 64, 'BT col. 1', 12, 'middle', 'q')
g += winding(110, 90, '• B', 'A', '#6cb6ff') + winding(270, 90, '• a', 'n', '#d2a8ff')
g += grp('1-', T(175, 200, 'V̄' + sub('BA') + ' = −V̄' + sub('AB') + ' : 180° → V̄' + sub('an') + ' 180°', 13, 'middle', 'mono', '#e3e6eb') + T(175, 224, 'V̄' + sub('ab') + ' = 210° → h = (0 − 210)/30 = −7', 13, 'middle', 'mono', '#e3e6eb') + T(175, 250, '−7 + 12 = 5 : Dyn5', 15, 'middle', 'mono', '#7ee787'))
g += box(360, 10, 330, 250, 'v') + T(525, 36, 'Schéma (b)', 15, 'middle', fill='#e4dafa')
g += T(440, 64, 'HT col. 1', 12, 'middle', 'q') + T(600, 64, 'BT col. 1', 12, 'middle', 'q')
g += winding(460, 90, '• A', 'N', '#6cb6ff') + winding(620, 90, '• b', 'a', '#d2a8ff')
g += grp('2-', T(525, 200, 'V̄' + sub('AN') + ' : −30° → V̄' + sub('ba') + ' −30°', 13, 'middle', 'mono', '#e3e6eb') + T(525, 224, 'V̄' + sub('ab') + ' = 150° → h = −5', 13, 'middle', 'mono', '#e3e6eb') + T(525, 250, '−5 + 12 = 7 : YNd7', 15, 'middle', 'mono', '#7ee787'))
rules = box(10, 280, 680, 170, 'y') + T(350, 306, 'Trois règles de contrôle', 15, 'middle', fill='#f6e3a8')
rules += grp('3-', T(30, 340, 'Inverser les 3 enroulements d\'un côté :  h + 6', 15, 'start', 'mono', '#e3e6eb') + T(670, 340, 'Dyn11 → Dyn5', 13, 'end', fill='#7ee787'))
rules += grp('4-', T(30, 375, 'Permutation circulaire a→b→c→a d\'un côté :  h ± 4', 15, 'start', 'mono', '#e3e6eb') + T(670, 375, 'Dyn1 → Dyn5 ou Dyn9', 13, 'end', fill='#7ee787'))
rules += grp('5-', T(30, 410, 'Permuter 2 lignes HT et les 2 BT homologues :  12 − h', 15, 'start', 'mono', '#e3e6eb') + T(670, 410, 'Dyn1 ↔ Dyn11', 13, 'end', fill='#7ee787'))
rules += grp('3-', T(350, 440, 'YNd1 (BT de a vers b) avec la BT inversée : 1 + 6 = 7 ✓', 12, 'middle', 'q'))
g += rules
right = (card('Exemple 8.4', '<p class="small">Chaque enroulement est repéré par ses deux bornes, la borne marquée (•) en haut. Les deux enroulements d\'une colonne ont des tensions en phase, comptées depuis la borne marquée. Reconnaître d\'abord le couplage : bornes communes n/N → étoile ; enroulements entre deux lignes → triangle.</p>', 'b')
         + zone(250, fill('Un YNd1 dont on inverse les trois enroulements BT : nouvel indice h ?', '7', '7', '1 + 6 = 7 : YNd7. Toujours impair.', 6, 'de 0 à 11', 0.001, e=6),
                    fill('Un Dyn11 dont on permute deux lignes HT et les deux lignes BT homologues : h ?', '1', '1', '12 − 11 = 1 : Dyn1. C\'est la différence entre habitude CEI et habitude IEEE.', 7, 'de 0 à 11', 0.001)))
S.append(slide(7, 'Désignation et règles',
    head(CH, 'Désignation complète à partir d\'un schéma d\'enroulements, et règles de contrôle',
         'appliquer la méthode à des schémas par colonne et vérifier le résultat par les règles.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Deux schémas par colonne. (a) : HT entre deux lignes (triangle), BT à neutre commun (étoile) → Dyn. (b) : YNd.',
            'Cas (a) : l\'enroulement HT va de B vers A. Sa tension, et donc V̄<sub>an</sub>, est à 180°.',
            'Cas (b) : l\'enroulement HT va de A vers N, à −30°. L\'enroulement BT va de b vers a : V̄<sub>ba</sub> à −30°, V̄<sub>ab</sub> à 150°.',
            'Contrôle : inverser un côté ajoute 6 h. Le Dyn5 est le Dyn11 aux enroulements HT inversés.',
            'Renommer circulairement les bornes d\'un côté décale de 4 h (120°).',
            'Échanger deux phases des deux côtés change h en 12 − h.',
            'À toi.',
            'Encore une.'])
    + sig('<b>•</b> = borne marquée (polarité, ch. 3)')))

# =================================================================== 10. Angle de Vab
ox, oy = 200, 240
g = ''
g += ph(ox, oy, 180, 0, 'w', 3)
g += T(ox + 180, oy + 24, 'V̄' + sub('AB') + ' = 240∠0°', 13, 'end', fill='#e3e6eb')
g += '<g data-rot="0=0|1=-30|2=30|3=150" data-org="%dpx %dpx">%s</g>' % (ox, oy, arrow(ox, oy, ox + 156, oy, 'g', 5))
g += dyn(ox, 430, '0=Module : 240/1.155 = 207.8 V|1=Dyn11 : −11 × 30° = −330° ≡ +30° → 207.8∠30°|2=Dyn1 : −30° → 207.8∠−30°|3=Dyn5 : −150° → 207.8∠−150°', 15)
g += '<path d="M%d,%d A60,60 0 0,0 %.1f,%.1f" fill="none" stroke="#7ee787" stroke-width="2" data-s="1" data-e="1"/>' % (ox + 60, oy, *pol(ox, oy, 60, 30))
g += T(560, 60, 'Exemple 8.3 : banc Dyn11', 14, 'middle', fill='#cfe3f7') + T(560, 84, '3 × 2 kVA, 240 V/120 V', 13, 'middle', 'mono', '#e3e6eb')
g += T(560, 116, 'm = 240/120 = 2', 13, 'middle', 'mono', '#e3e6eb') + T(560, 140, 'V' + sub('L2') + ' = √3 × 120 = 207.8 V', 13, 'middle', 'mono', '#e3e6eb') + T(560, 164, 'm' + sub('g') + ' = 240/207.8 = 1.155', 13, 'middle', 'mono', '#e3e6eb')
g += T(560, 210, 'charge Y de 9 Ω par phase :', 13, 'middle', 'q') + T(560, 234, 'I' + sub('L2') + ' = 120/9 = 13.33 A', 13, 'middle', 'mono', '#6cb6ff')
g += T(560, 258, 'I' + sub('1') + ' = 13.33/2 = 6.67 A', 13, 'middle', 'mono', '#6cb6ff') + T(560, 282, 'I' + sub('L1') + ' = √3 × 6.67 = 11.55 A', 13, 'middle', 'mono', '#6cb6ff') + T(560, 306, 'S = 4.80 kVA (80 % du banc)', 13, 'middle', 'mono', '#f6e3a8')
right = (card('Module et angle', '<p class="mono">V̄<sub>ab</sub> = (V̄<sub>AB</sub>/m<sub>g</sub>) ∠(−h × 30°)</p><p class="small">L\'indice ne change aucun module, aucune puissance. Il ne compte que si l\'on demande un angle, ou si l\'on met deux sources en parallèle (les indices doivent concorder).</p>', 'b')
         + zone(270, fill('Dyn1 25 kV/600 V, V̄<sub>AB</sub> = 25 000∠0° V. Angle de V̄<sub>ab</sub> (degrés) ?', '-30', '−30°', 'h = 1 : −30°. V̄<sub>ab</sub> = 600∠−30° V.', 4, 'en degrés', 0.01, e=4),
                    fill('YNd7, V̄<sub>AB</sub> à 0°. Angle de V̄<sub>ab</sub> entre −180° et 180° (degrés) ?', '150|-210', '150°', '−7 × 30° = −210°, soit +150°. On retrouve l\'exemple 8.4 (b).', 5, 'en degrés', 0.01)))
S.append(slide(5, 'Angle de la BT',
    head(CH, 'La tension BT : module par m<sub>g</sub>, angle par l\'indice',
         'calculer V̄<sub>ab</sub> à partir de V̄<sub>AB</sub>, de m<sub>g</sub> et de h.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Le banc de l\'exemple 8.3 sur 240 V : le module de la tension BT ne dépend que de m<sub>g</sub>.',
            'Dyn11 : la BT est en avance de 30° : V̄<sub>ab</sub> = 207.8∠30° V (1.389 ms d\'avance à 60 Hz).',
            'Le même banc câblé en Dyn1 : 30° de retard.',
            'En Dyn5 : 150° de retard.',
            'À toi.',
            'Et pour un YNd7.'])
    + sig('aucun nouveau sigle')))

# =================================================================== 11. Installation (exemple 8.5)
g = ''
g += '<circle cx="45" cy="120" r="28" fill="#13202f" stroke="#6cb6ff" stroke-width="2"/>' + T(45, 126, '~', 22, 'middle', fill='#cfe3f7') + T(45, 172, 'source', 12, 'middle', 'q')
g += '<path class="wire" d="M73,120 H120 M200,120 H260 M380,120 H430 V60 M430,120 V180 M430,60 H470 M430,120 H470 M430,180 H470"/>'
g += box(120, 105, 80, 30, 'o') + T(160, 125, '3 + j6 Ω', 12, 'middle', 'mono') + T(160, 92, 'ligne', 12, 'middle', 'q')
g += box(260, 90, 120, 60, 'v') + T(320, 116, 'banc Yd1', 13, 'middle', fill='#e4dafa') + T(320, 136, '150 kVA', 12, 'middle', 'mono')
g += T(190, 60, '12.47 kV', 12, 'middle', 'q') + T(410, 60, '600 V', 12, 'middle', 'q')
for i, (lab, c) in enumerate([('Y : 12 + j9 Ω', 'b'), ('Δ : 24 − j18 Ω', 'g'), ('moteur 75 kVA FP 0.8', 'y')]):
    g += box(470, 45 + i * 60, 210, 30, c) + T(575, 65 + i * 60, lab, 12, 'middle', 'mono')
tb = [('', 'charge', 'P (kW)', 'Q (kvar)'), ('1', 'étoile', '19.2', '14.4'), ('1', 'triangle', '28.8', '−21.6'), ('1', 'moteur', '60.0', '45.0'), ('2', 'atelier', '108.0', '37.8')]
rows = ''.join('<tr%s><td>%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % ((' data-s="%s"' % s_) if s_ else '', a, b, c) for s_, a, b, c in tb[1:])
g += '<foreignObject x="20" y="215" width="330" height="200"><table class="ex" xmlns="http://www.w3.org/1999/xhtml" style="width:100%%"><tr><th>charge</th><th>P (kW)</th><th>Q (kvar)</th></tr>%s</table></foreignObject>' % rows
steps = [('2', 'S = 114.4 kVA · FP 0.944 AR'), ('3', 'β = 114.4/150 = 0.763'), ('3', 'I' + sub('L2') + ' = 114 424/(√3 × 600) = 110.1 A'), ('4', 'I' + sub('L1') + ' = 110.1/20.78 = 5.297 A'),
         ('5', 'P' + sub('ℓ') + ' = 3 × 3 × 5.297² = 252.6 W'), ('5', 'Q' + sub('ℓ') + ' = 3 × 6 × 5.297² = 505.1 var'), ('6', 'S' + sub('s') + ' = √(108.25² + 38.31²) = 114.83 kVA'), ('6', 'V' + sub('Ls') + ' = 114 830/(√3 × 5.297) = 12 515 V')]
for i, (s_, t) in enumerate(steps):
    g += grp(s_ + '-', T(370, 240 + i * 27, t, 13, 'start', 'mono', '#f6e3a8' if s_ in '23' else ('#6cb6ff' if s_ == '4' else '#7ee787')))
right = (card('Boucherot, en traversant le transformateur', '<p class="mono">V<sub>L1</sub> = m<sub>g</sub> V<sub>L2</sub> · I<sub>L1</sub> = I<sub>L2</sub>/m<sub>g</sub><br>P<sub>1</sub> = P<sub>2</sub> · Q<sub>1</sub> = Q<sub>2</sub>  (idéal)<br>P<sub>ℓ</sub> = 3R<sub>ℓ</sub>I<sub>L1</sub>² · Q<sub>ℓ</sub> = 3X<sub>ℓ</sub>I<sub>L1</sub>²<br>V<sub>Ls</sub> = √(P<sub>s</sub>² + Q<sub>s</sub>²)/(√3 I<sub>L1</sub>)</p>', 'b')
         + zone(220, card('Cinq étapes', '<p class="small">1. P et Q de chaque charge, totaux ; 2. I<sub>L2</sub> et β côté BT ; 3. traverser : I<sub>L1</sub> ; 4. ajouter la ligne ; 5. bilan à la source, V<sub>Ls</sub>.</p>', 'g', s='0-5'),
                    card('Résultat', '<p class="small">La source doit fournir 12.52 kV pour garder 600 V à l\'atelier : 0.35 % de plus que 12.47 kV. Le banc est bien dimensionné (β = 0.763, réserve de 24 %).</p>', 'y', s='6-6')))
S.append(slide(6, 'Installation',
    head(CH, 'Le transformateur dans une installation : Boucherot de la charge vers la source',
         'faire le bilan d\'un atelier alimenté par une ligne HT et un transformateur.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Exemple 8.5 : un atelier de 600 V (trois charges) alimenté par le banc Yd1 de 150 kVA et une ligne de 3 + j6 Ω par phase.',
            'Puissances de chaque charge : étoile sous 346.4 V (23.09 A), triangle sous 600 V (20 A), moteur 75 kVA à 0.8.',
            'Totaux de l\'atelier, puissance apparente et facteur de puissance.',
            'Côté BT : courant de ligne et taux de charge du banc.',
            'Côté HT : on traverse par m<sub>g</sub>. Le courant de la ligne HT est 20.78 fois plus faible.',
            'La ligne absorbe des puissances active et réactive, calculées avec le courant qui la traverse.',
            'Bilan à la source et tension de la source.'])
    + sig('<b>β</b> = taux de charge S/S<sub>n</sub> · <b>R<sub>ℓ</sub>, X<sub>ℓ</sub></b> = résistance et réactance de ligne par phase · <b>P<sub>s</sub>, Q<sub>s</sub>, V<sub>Ls</sub></b> = puissances et tension de ligne à la source · <b>AR</b> = arrière')))

# =================================================================== 12. Pertes et piège
f = mapper(70, 40, 560, 260, 0, 1.3, 96, 99)
g = axes(70, 40, 560, 260, 'β', 'η (%)', [(0.25, '0.25'), (0.5, '0.5'), (0.598, ''), (0.763, '0.763'), (1, '1')], [(97, '97'), (98, '98'), (99, '99')], f)
P = lambda b: b * 108 / 0.763
eta = lambda b: 100 * P(b) / (P(b) + 0.75 + b * b * 2.1)
g += curve(f, eta, 0.14, 1.3, 200, color='c') + T(*f(1.25, 98.15), 'η(β) à FP 0.944', 12, 'end', fill='#6cb6ff')
g += grp('1-', '<circle cx="%.1f" cy="%.1f" r="7" fill="#f2cc60"/>' % f(0.763, eta(0.763)) + T(*[a + b for a, b in zip(f(0.763, eta(0.763)), (10, 26))], '98.2 %', 14, fill='#f6e3a8'))
g += grp('2-', '<circle cx="%.1f" cy="%.1f" r="6" fill="#7ee787"/>' % f(0.598, eta(0.598)) + T(*[a + b for a, b in zip(f(0.598, eta(0.598)), (-6, -16))], 'η max : β = √(P' + sub('0') + '/P' + sub('cc') + ') = 0.598', 13, 'end', fill='#d4f5dc'))
g += grp('3-', box(40, 330, 640, 120, 'r') + T(360, 358, 'Piège : la ligne HT est parcourue par I' + sub('L1') + ', pas par I' + sub('L2'), 15, 'middle', fill='#ffd2cc')
         + T(360, 392, 'avec I' + sub('L2') + ' = 110.1 A : 3 × 3 × 110.1² = 109 kW de « pertes » (absurde)', 14, 'middle', 'mono', '#e3e6eb')
         + T(360, 424, 'erreur d\'un facteur m' + sub('g') + '² = 20.78² = 432', 14, 'middle', 'mono', '#f6e3a8'))
right = (card('Pertes du transformateur (ch. 3)', '<p class="mono">p<sub>t</sub> = P<sub>0</sub> + β² P<sub>cc</sub><br>η = P/(P + p<sub>t</sub>)</p><p class="small">Banc de l\'exemple : P<sub>0</sub> = 750 W, P<sub>cc</sub> = 2.1 kW. À β = 0.763 : p<sub>t</sub> = 1972 W, η = 98.2 %. On les ajoute à la puissance demandée à la source, mais on les néglige pour la tension.</p>', 'b')
         + zone(250, card('Dimensionnement', '<p class="small">β &gt; 1 en régime permanent : transformateur trop petit. On choisit la puissance assignée normalisée immédiatement supérieure à S.</p>', 'g', s='2-2'),
                    fill('Même banc à β = 0.5 avec le même FP : pertes totales p<sub>t</sub> (W) ?', '1275', '1275 W', 'p<sub>t</sub> = 750 + 0.25 × 2100 = 1275 W.', 4, 'en W', 0.01)))
S.append(slide(4, 'Pertes et piège',
    head(CH, 'Pertes, rendement du poste, et le piège du courant de ligne',
         'calculer pertes et rendement du transformateur et éviter l\'erreur de courant sur la ligne HT.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Rendement du banc en fonction du taux de charge, au facteur de puissance de l\'atelier.',
            'Au point de l\'exemple 8.5 : 98.2 %. La source fournit en tout 108.25 + 1.97 = 110.2 kW.',
            'Le rendement est maximal quand pertes variables = pertes constantes, comme au chapitre 3.',
            'Le piège classique : les pertes d\'une ligne se calculent avec le courant qui la traverse.',
            'À toi.'])
    + sig('<b>P<sub>0</sub></b> = pertes à vide · <b>P<sub>cc</sub></b> = pertes en charge au courant assigné · <b>p<sub>t</sub></b> = pertes totales du transformateur')))

# =================================================================== 14. Problème
en = ('<div class="card y"><div class="ct">Énoncé</div><p class="small">Un transformateur <b>Dyn1, 300 kVA, 13.8 kV/480 V</b> alimente un atelier qui absorbe <b>200 kW et 150 kvar</b> sous 480 V. La ligne HT a une impédance de <b>4 + j8 Ω</b> par phase. Pertes : P<sub>0</sub> = 900 W, P<sub>cc</sub> = 3 kW. Transformateur idéal pour les tensions ; V̄<sub>AB</sub> à 0°.</p></div>')
qs = ('<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px">'
      + fill('a) m<sub>g</sub> et m : donne m', '49.8', '49.8', 'm<sub>g</sub> = 13 800/480 = 28.75 ; Dy : m = √3 m<sub>g</sub> = 49.8.', 0, 'sans unité', 0.01)
      + fill('b) Taux de charge β ?', '0.833', '0.833', 'S = √(200² + 150²) = 250 kVA ; β = 250/300 = 0.833.', 0, 'sans unité', 0.01)
      + fill('c) I<sub>L1</sub> (A) ?', '10.46', '10.46 A', 'I<sub>L2</sub> = 250 000/(√3 × 480) = 300.7 A ; I<sub>L1</sub> = 300.7/28.75 = 10.46 A.', 0, 'en A', 0.01)
      + fill('d) Tension de la source V<sub>Ls</sub> (V) ?', '13945', '13 945 V', 'P<sub>ℓ</sub> = 3 × 4 × 10.46² = 1313 W ; Q<sub>ℓ</sub> = 2626 var ; S<sub>s</sub> = √(201.31² + 152.63²) = 252.6 kVA ; V<sub>Ls</sub> = 252 629/(√3 × 10.46) = 13.95 kV.', 0, 'en V', 0.005)
      + fill('e) Rendement du transformateur (%) ?', '98.5', '98.5 %', 'p<sub>t</sub> = 900 + 0.833² × 3000 = 2983 W ; η = 200/(200 + 2.983) = 98.5 %.', 0, 'en %', 0.005)
      + fill('f) Angle de V̄<sub>ab</sub> (degrés) ?', '-30', '−30°', 'Dyn1 : −1 × 30° ; V̄<sub>ab</sub> = 480∠−30° V.', 0, 'en degrés', 0.01)
      + '</div>')
S.append(slide(0, 'Révision : problème',
    head('Révision · ' + CH, 'Un problème complet : rapports, installation, pertes et indice',
         'enchaîner toutes les étapes du chapitre comme dans un problème d\'examen.')
    + '<div class="content">' + en + qs + '</div>' + sig('aucun nouveau sigle')))

# =================================================================== 15. Feuille
cols = [('Rapports', '<p class="mono">m = N<sub>1</sub>/N<sub>2</sub> = V<sub>1</sub>/V<sub>2</sub> = I<sub>2</sub>/I<sub>1</sub><br>m<sub>g</sub> = V<sub>L1</sub>/V<sub>L2</sub> = I<sub>L2</sub>/I<sub>L1</sub><br>Yy, Dd : m<sub>g</sub> = m<br>Yd : m<sub>g</sub> = √3 m · Dy : m<sub>g</sub> = m/√3</p>', 'b'),
        ('Couplages', '<p class="mono">étoile : V<sub>enr</sub> = V<sub>L</sub>/√3, I<sub>enr</sub> = I<sub>L</sub><br>triangle : V<sub>enr</sub> = V<sub>L</sub>, I<sub>enr</sub> = I<sub>L</sub>/√3<br>S<sub>n</sub> = √3 V<sub>L</sub> I<sub>L</sub> (triphasé, ligne)</p><p class="small">Dyn1 : HT majuscule, n = neutre sorti, indice.</p>', 'g'),
        ('Indice horaire', '<p class="mono">h = (θ<sub>AB</sub> − θ<sub>ab</sub>)/30°, ±12<br>V̄<sub>ab</sub> = (V̄<sub>AB</sub>/m<sub>g</sub>)∠(−h·30°)<br>Yy, Dd : pair · Yd, Dy : impair</p>', 'y'),
        ('Méthode 4 étapes', '<p class="small">1. V̄<sub>AB</sub> à 0° (V̄<sub>AN</sub> −30°) ; 2. tension de l\'enroulement HT col. 1 (borne marquée → autre) ; 3. même angle en BT, étoile : V̄<sub>ab</sub> = V̄<sub>an</sub> + 30° ; 4. h.</p><p class="mono">+6 · ±4 · 12 − h</p>', 'v'),
        ('Installation', '<p class="mono">I<sub>L1</sub> = I<sub>L2</sub>/m<sub>g</sub> · P, Q conservées<br>P<sub>ℓ</sub> = 3R<sub>ℓ</sub>I<sub>L1</sub>² · Q<sub>ℓ</sub> = 3X<sub>ℓ</sub>I<sub>L1</sub>²<br>V<sub>Ls</sub> = √(P<sub>s</sub>² + Q<sub>s</sub>²)/(√3 I<sub>L1</sub>)</p>', 'o'),
        ('Pertes', '<p class="mono">β = S/S<sub>n</sub><br>p<sub>t</sub> = P<sub>0</sub> + β² P<sub>cc</sub><br>η = P/(P + p<sub>t</sub>)<br>η max : β = √(P<sub>0</sub>/P<sub>cc</sub>)</p>', 'r')]
S.append(feuille('Transformateurs triphasés : les relations à recopier', cols))

# =================================================================== 16. Lexique
S.append(lexique([('β', 'taux de charge S/S<sub>n</sub>'), ('AR', 'arrière (charge inductive)'), ('BT, HT', 'basse tension, haute tension'),
                  ('CEI', 'Commission électrotechnique internationale'), ('D, d', 'couplage triangle (HT, BT)'), ('h', 'indice horaire, 0 à 11'),
                  ('I<sub>1</sub>, I<sub>2</sub>', 'courants d\'enroulement HT, BT'), ('I<sub>L1</sub>, I<sub>L2</sub>', 'courants de ligne HT, BT'),
                  ('IEEE', 'Institute of Electrical and Electronics Engineers'), ('m', 'rapport par colonne (spires)'), ('m<sub>g</sub>', 'rapport global (tensions de ligne)'),
                  ('N, n', 'neutre sorti (HT, BT)'), ('P<sub>0</sub>, P<sub>cc</sub>', 'pertes à vide, pertes en charge assignée'), ('p<sub>t</sub>', 'pertes totales du transformateur'),
                  ('R<sub>ℓ</sub>, X<sub>ℓ</sub>', 'résistance et réactance de ligne'), ('S<sub>n</sub>', 'puissance assignée triphasée'), ('V<sub>Ls</sub>', 'tension de ligne de la source'),
                  ('Y, y', 'couplage étoile (HT, BT)'), ('Z, z', 'couplage zigzag (HT, BT)')]))

ecrire(OUT, 'ELE3400 – Diaporama 8 : transformateurs triphasés', 'Ch. 8 · Transfos triphasés', S)
