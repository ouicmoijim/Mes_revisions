#!/usr/bin/env python3
"""Construit « résumés Diaporama/diaporama_ch7_machine_asynchrone.html » : la machine asynchrone (chapitre 7 d'ELE3400)."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'résumés Diaporama', 'diaporama_ch7_machine_asynchrone.html')
S = []
TH = ['Ch. 1 à 5 (révision)', '6. Machine CC', '7. Machine asynchrone', '8. Transfos triphasés']
CH = 'Chapitre 7 · Machine asynchrone'

# Modèle de la MAS-075 (essais du cours), schéma simplifié, valeurs par phase (étoile équivalente)
VPH, R1, R2, XEQ, XM = 230 / math.sqrt(3), 3.25, 2.533, 11.146, 103.94


def torque(n, f=60.0, r1=R1, v=None):
    ns = 1800 * f / 60
    s = (ns - n) / ns
    if abs(s) < 1e-6:
        return 0.0
    vv = (v if v else VPH) * f / 60
    x = XEQ * f / 60
    ws = 2 * math.pi * ns / 60
    return 3 * vv ** 2 * (R2 / s) / (ws * ((r1 + R2 / s) ** 2 + x ** 2))


def sub(t):
    return '<tspan baseline-shift="sub" font-size="10">%s</tspan>' % t


# =================================================================== 1. Accueil
plan = [(2, 'Le champ tournant'), (3, 'Vitesse synchrone et glissement'), (4, 'Constitution, couplage et plaque'),
        (5, 'La caractéristique couple-vitesse'), (6, 'Bilan de puissance'), (7, 'Le schéma équivalent'),
        (8, 'Les deux essais'), (9, 'Calcul complet avec le modèle'), (10, 'Le démarrage'),
        (11, 'Variation de vitesse : V/f constant'), (12, 'La machine synchrone en bref'), (13, 'Révision : un problème complet'),
        (14, 'Révision : feuille de notes'), (15, 'Lexique')]
cards = (NAV_CARD
         + card('La machine de référence : MAS-075', '<p class="small">Moteur à cage de 3/4 HP (560 W) du cours : 230 V, 2.4 A, 1725 tr/min, 60 Hz, 4 pôles, FP 0.72, η 81.5 %, classe B, code K. R<sub>LL</sub> = 6.5 Ω. On retrouve tous ses paramètres avec deux essais.</p>', 'y')
         + card('À l\'examen final', '<p class="small">Le chapitre 7 est couvert par l\'aide-mémoire : bilan de puissance, schéma équivalent, essais, démarrage et V/f sont des classiques. Garde une calculatrice à portée de main pour les questions de calcul.</p>', 'g'))
S.append(accueil(3, TH, CH, 'La machine asynchrone : un champ qui tourne, un rotor qui le suit',
                 'comprendre d\'où vient le couple, utiliser le glissement, faire le bilan de puissance, identifier le schéma équivalent par essais, puis démarrer et régler la vitesse.',
                 plan, cards, '<b>MAS</b> = machine asynchrone · <b>MAS-075</b> = le moteur de 3/4 HP qui sert d\'exemple dans tout le chapitre'))

# =================================================================== 2. Champ tournant
cx, cy, R = 230, 230, 150
g = '<circle cx="%d" cy="%d" r="%d" fill="#14171d" stroke="#2c323d" stroke-width="2"/>' % (cx, cy, R + 40)
for k, (c, lab) in enumerate([('a', 'a'), ('b', 'b'), ('c', 'c')]):
    ang = k * 120
    x1, y1 = pol(cx, cy, R + 38, ang)
    x2, y2 = pol(cx, cy, R + 38, ang + 180)
    g += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1" stroke-dasharray="3 5"/>' % (x1, y1, x2, y2, COL[c])
    lx, ly = pol(cx, cy, R + 56, ang)
    g += T(lx, ly + 5, 'axe ' + lab, 13, 'middle', fill=COL[c])
instants = [0, 30, 60, 90, 120]
for st_, wt in enumerate(instants):
    h = ''
    tot_x = tot_y = 0
    for k, c in enumerate('abc'):
        amp = math.cos(math.radians(wt - k * 120))
        ang = k * 120 if amp >= 0 else k * 120 + 180
        L = abs(amp) * R * 0.66
        x2, y2 = pol(cx, cy, L, ang)
        tot_x += x2 - cx
        tot_y += y2 - cy
        if L > 4:
            h += arrow(cx, cy, x2, y2, c, 3)
    h += arrow(cx, cy, cx + tot_x, cy + tot_y, 'g', 5)
    h += T(cx, cy + R + 70, 'ωt = %d°' % wt, 15, 'middle', 'mono', '#f6e3a8')
    g += grp('%d-%d' % (st_, st_) if st_ < 4 else '4-4', h)
spin = '<g class="spin" style="transform-origin:%dpx %dpx">%s</g>' % (cx, cy, arrow(cx, cy, cx + R, cy, 'g', 5))
g += grp('5-', spin + T(cx, cy + R + 70, 'résultante : 1.5 B' + sub('m') + ', vitesse ω', 15, 'middle', 'mono', '#d4f5dc'))
# courants dans le temps
f = mapper(470, 60, 220, 150, 0, 360, -1.2, 1.2)
cg = axes(470, 60, 220, 150, 'ωt', 'i', [(120, '120°'), (240, '240°')], [], f)
cg += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" class="grid"/>' % (*f(0, 0), *f(360, 0))
for k, c in enumerate('abc'):
    cg += curve(f, lambda t, k=k: math.cos(math.radians(t - k * 120)), 0, 360, color=c)
for st_, wt in enumerate(instants):
    x = f(wt, 0)[0]
    cg += grp('%d-%d' % (st_, st_), '<line x1="%.1f" y1="60" x2="%.1f" y2="210" stroke="#f2cc60" stroke-width="2"/>' % (x, x))
g += cg
g += grp('5-', T(580, 260, 'inverser 2 phases', 14, 'middle', fill='#f6e3a8') + T(580, 282, '= inverser le sens', 14, 'middle', fill='#f6e3a8'))
right = (card('Ferraris (1885), Tesla (1888)', '<p class="small">Trois bobines décalées de 120° dans l\'espace, alimentées par trois courants décalés de 120° dans le temps : le champ résultant a une amplitude <b>constante</b> et <b>tourne</b> à vitesse constante.</p>', 'b')
         + zone(270, card('Pourquoi ça marche', '<p class="mono">B = 1.5 B' + '<sub>m</sub> ∠ωt</p><p class="small">Chaque bobine pulse sur son axe. La somme vectorielle ne pulse plus : elle tourne. Avec 4 pôles, le champ fait un tour en deux périodes.</p>', 'g', s='4-4'),
                    mcq('On inverse les phases b et c à l\'alimentation. Que fait le champ ?', ['il tourne dans l\'autre sens', 'il s\'arrête', 'il tourne deux fois plus vite', 'il devient pulsant'], 0,
                        'La séquence devient a-c-b : le maximum passe d\'abord par l\'axe c, le champ tourne en sens inverse. C\'est ainsi qu\'on inverse un moteur triphasé.', 5)))
S.append(slide(5, 'Champ tournant',
    head(CH, 'Trois courants alternatifs fixes, un champ qui tourne',
         'voir comment trois bobines fixes créent un champ d\'amplitude constante qui tourne.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['À ωt = 0, ia est maximal : la contribution de a domine, b et c tirent à moitié en sens inverse. La résultante (vert) est sur l\'axe a.',
            'ωt = 30° : ia diminue, ic devient plus négatif. La résultante a tourné de 30°, sans changer de longueur.',
            'ωt = 60° : encore 30° de plus.',
            'ωt = 90° : ia = 0, seules b et c contribuent. La résultante a tourné de 90°.',
            'ωt = 120° : ib est maximal, la résultante est sur l\'axe b. Toujours la même longueur : 1.5 fois le maximum d\'une bobine.',
            'En continu : le champ tourne à la vitesse synchrone. À toi.'])
    + sig('<b>B<sub>m</sub></b> = amplitude du champ d\'une seule bobine · <b>ωt</b> = angle électrique dans le temps')))

# =================================================================== 3. Vitesse synchrone et glissement
g = ''
f = mapper(60, 40, 620, 60, 0, 1900, 0, 1)
g += '<line x1="60" y1="100" x2="680" y2="100" class="ax"/>'
for n in (0, 900, 1200, 1800):
    x = f(n, 0)[0]
    g += '<line x1="%.1f" y1="94" x2="%.1f" y2="106" stroke="#4a5263"/>' % (x, x) + T(x, 124, str(n), 12, 'middle', 'q')
g += T(680, 82, 'tr/min', 12, 'end', 'q')
xs = f(1800, 0)[0]
g += '<path d="M%.1f,70 l-8,-14 h16 z" fill="#7ee787"/>' % xs + T(xs, 48, 'n' + sub('s') + ' (champ)', 13, 'middle', fill='#d4f5dc')
xr = f(1725, 0)[0]
g += '<g data-pos="0=%.1f,0|1=0,0|2=0,0|3=%.1f,0|4=%.1f,0"><path d="M%.1f,130 l-8,14 h16 z" fill="#f2cc60"/>%s</g>' % (f(1795, 0)[0] - xr, f(0, 0)[0] - xr, f(1890, 0)[0] - xr, xr, T(xr, 162, 'n (rotor)', 13, 'middle', fill='#f6e3a8'))
g += dyn(350, 210, '0=Rotor presque synchrone : s ≈ 0, aucun courant induit|1=n = 1725 tr/min : s = 75/1800 = 4.17 %|2=fᵣ = s f = 2.5 Hz dans les barres du rotor|3=Rotor bloqué (démarrage) : s = 1, fᵣ = 60 Hz|4=n &gt; nₛ : s &lt; 0, génératrice asynchrone', 16, fill='#e3e6eb', cls='')
# tableau ns
rows = ''
for p, ns60, ns50 in [(2, 3600, 3000), (4, 1800, 1500), (6, 1200, 1000), (8, 900, 750), (12, 600, 500)]:
    rows += '<tr><td class="n">%d</td><td class="n">%d</td><td class="n">%d</td></tr>' % (p, ns60, ns50)
tab = '<foreignObject x="150" y="245" width="400" height="210"><table class="ex" xmlns="http://www.w3.org/1999/xhtml" style="width:100%%"><tr><th>p (pôles)</th><th>n<sub>s</sub> à 60 Hz</th><th>n<sub>s</sub> à 50 Hz</th></tr>%s</table></foreignObject>' % rows
g += grp('', tab)
right = (card('Les trois relations', '<p class="mono">n<sub>s</sub> = 120 f / p<br>s = (n<sub>s</sub> − n)/n<sub>s</sub><br>f<sub>r</sub> = s f</p><p class="small">p = nombre <b>total</b> de pôles. Le rotor ne peut pas atteindre n<sub>s</sub> en moteur : sans glissement, pas de f.é.m. induite, pas de courant, pas de couple.</p>', 'b')
         + zone(250, card('Reconnaître p sur une plaque', '<p class="small">La vitesse assignée est un peu sous une vitesse synchrone : 1725 tr/min → n<sub>s</sub> = 1800 → 4 pôles. 1150 tr/min → 6 pôles. 3450 → 2 pôles.</p>', 'g', s='1-2'),
                    fill('Moteur de 6 pôles à 60 Hz tournant à 1164 tr/min. Glissement (%) ?', '3', '3.0 %', 'n<sub>s</sub> = 120 × 60/6 = 1200 tr/min ; s = (1200 − 1164)/1200 = 0.030.', 3, 'en %', 0.02, e=3),
                    fill('Même moteur : fréquence des courants rotoriques (Hz) ?', '1.8', '1.8 Hz', 'f<sub>r</sub> = s f = 0.030 × 60 = 1.8 Hz.', 4, 'en Hz', 0.02)))
S.append(slide(4, 'Glissement',
    head(CH, 'Le rotor court toujours un peu derrière le champ : le glissement',
         'calculer la vitesse synchrone, le glissement et la fréquence rotorique.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Le champ tourne à n<sub>s</sub> = 1800 tr/min (4 pôles, 60 Hz). Si le rotor tournait à la même vitesse, ses barres ne verraient aucune variation de flux.',
            'En charge assignée, la MAS-075 tourne à 1725 tr/min : elle glisse de 75 tr/min, soit 4.17 %.',
            'Les barres voient le champ défiler à 75 tr/min : les courants rotoriques ont une fréquence de 2.5 Hz seulement.',
            'Au démarrage, le rotor est immobile : glissement unitaire, courants rotoriques à 60 Hz. C\'est un transformateur en court-circuit.',
            'Entraîné au-dessus de n<sub>s</sub>, le glissement devient négatif : la machine renvoie de la puissance au réseau (éoliennes).'])
    + sig('<b>n<sub>s</sub></b> = vitesse synchrone · <b>s</b> = glissement · <b>f<sub>r</sub></b> = fréquence des courants rotoriques')))

# =================================================================== 4. Constitution, couplage, plaque
g = ''
cx, cy = 150, 170
g += '<circle cx="%d" cy="%d" r="130" fill="#1a1d24" stroke="#4a5263" stroke-width="2"/><circle cx="%d" cy="%d" r="92" fill="#0f1115" stroke="#2c323d"/>' % (cx, cy, cx, cy)
for k in range(24):
    x, y = pol(cx, cy, 110, k * 15)
    g += '<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (x, y, COL['abc'[(k // 2) % 3]])
g += '<g class="spin" style="transform-origin:%dpx %dpx"><circle cx="%d" cy="%d" r="84" class="bx q"/>' % (cx, cy, cx, cy)
for k in range(16):
    x, y = pol(cx, cy, 72, k * 22.5)
    g += '<rect x="%.1f" y="%.1f" width="8" height="8" fill="#ffa657"/>' % (x - 4, y - 4)
g += '</g>' + T(cx, 325, 'stator triphasé · rotor à cage', 13, 'middle', 'q')
cage = box(20, 350, 260, 90, 'o') + T(150, 372, 'cage d\'écureuil', 13, 'middle', fill='#ffa657')
for k in range(9):
    cage += '<line x1="%d" y1="385" x2="%d" y2="430" stroke="#ffa657" stroke-width="3"/>' % (50 + k * 25, 50 + k * 25)
cage += '<rect x="44" y="380" width="212" height="6" fill="#ffa657"/><rect x="44" y="428" width="212" height="6" fill="#ffa657"/>'
g += grp('1-', cage)
# couplages
cp = box(310, 20, 380, 200, 'b') + T(500, 44, 'Plaque 230/400 V : quel couplage ?', 14, 'middle', fill='#cfe3f7')
cp += T(400, 72, 'réseau 230 V', 13, 'middle', fill='#f6e3a8') + T(600, 72, 'réseau 400 V', 13, 'middle', fill='#f6e3a8')
dx, dy = 400, 150
cp += '<polygon points="%d,%d %d,%d %d,%d" fill="none" stroke="#7ee787" stroke-width="3"/>' % (dx, dy - 55, dx - 50, dy + 30, dx + 50, dy + 30) + T(dx, dy + 55, 'TRIANGLE (Δ)', 13, 'middle', fill='#d4f5dc')
yx, yy = 600, 140
for a in (90, 210, 330):
    x, y = pol(yx, yy, 55, a)
    cp += '<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="#d2a8ff" stroke-width="3"/>' % (yx, yy, x, y)
cp += T(yx, dy + 55, 'ÉTOILE (Y)', 13, 'middle', fill='#e4dafa')
g += grp('2-', cp)
pl = box(310, 240, 380, 200, 'y') + T(500, 264, 'Plaque de la MAS-075', 14, 'middle', fill='#f6e3a8')
for i, l in enumerate(['3/4 HP · 230 V · 2.4 A · 60 Hz · 3 φ', '1725 tr/min · FP 0.72 · η 81.5 %', 'classe B · code K · service S1']):
    pl += T(500, 296 + 26 * i, l, 14, 'middle', 'mono')
pl += T(500, 400, 'P' + sub('n') + ' = puissance MÉCANIQUE à l\'arbre', 14, 'middle', fill='#ffd2cc')
pl += T(500, 424, 'I' + sub('L') + ' = P' + sub('n') + ' / (√3 V' + sub('L') + ' FP η)', 14, 'middle', 'mono', '#cfe3f7')
g += grp('3-', pl)
right = (zone(230, card('Stator et rotor', '<p class="small">Stator : enroulement triphasé dans des encoches (comme un transfo). Rotor : <b>à cage</b> (barres d\'aluminium court-circuitées, robuste, pas cher, 90 % des moteurs) ou <b>bobiné</b> (bagues, résistances externes).</p>', 'b', s='0-1'),
                    card('La règle du couplage', '<p class="small">Chaque bobine supporte la <b>petite</b> tension de la plaque. Réseau = petite tension → triangle. Réseau = grande tension (√3 fois) → étoile. Même puissance dans les deux cas.</p>', 'g', s='2-2'),
                    card('Code et classe', '<p class="small"><b>Code K</b> : 8.0 à 9.0 kVA par HP au démarrage (rotor bloqué). <b>Classe B</b> : isolation 130 °C, et répartition X<sub>1</sub>/X<sub>2</sub>\' = 40/60 utilisée par l\'essai à rotor bloqué.</p>', 'y', s='3-3'))
         + zone(230, fill('Vérifie le courant de plaque : 3/4 HP = 560 W, 230 V, FP 0.72, η 0.815. I<sub>L</sub> (A) ?', '2.4', '2.40 A', 'P<sub>abs</sub> = 560/0.815 = 687 W ; I<sub>L</sub> = 687/(√3 × 230 × 0.72) = 2.40 A. Diviser P<sub>n</sub> par √3VFP sans η sous-estime le courant.', 4, 'en A', 0.02)))
S.append(slide(4, 'Constitution et plaque',
    head(CH, 'Constitution, couplage et lecture de la plaque signalétique',
         'choisir le couplage selon le réseau et retrouver le courant à partir de la plaque.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Stator : trois enroulements répartis dans les encoches. Rotor : des barres court-circuitées, sans aucune connexion extérieure.',
            'La cage d\'écureuil : barres et anneaux d\'aluminium coulé. Pas de collecteur, pas de balais.',
            'Une plaque « 230/400 V » : chaque bobine est faite pour 230 V. Sur 230 V entre lignes : triangle. Sur 400 V : étoile.',
            'La plaque donne la puissance mécanique à l\'arbre : pour le courant, il faut le rendement et le facteur de puissance.',
            'À toi.'])
    + sig('<b>HP</b> = horsepower, 746 W · <b>FP</b> = facteur de puissance · <b>3 φ</b> = triphasé · <b>S1</b> = service continu')))

# =================================================================== 5. Couple-vitesse
f = mapper(70, 30, 600, 370, 0, 1900, 0, 10.5)
g = axes(70, 30, 600, 370, 'n (tr/min)', 'T (N·m)', [(600, '600'), (1200, '1200'), (1407, '1407'), (1800, '1800')], [(3.1, '3.10'), (4.51, '4.51'), (9.44, '9.44')], f)
g += curve(f, torque, 0, 1799.5, 300, color='c')
g += grp('1-', '<circle cx="%.1f" cy="%.1f" r="7" fill="#ffa657"/>' % f(0, 4.51) + T(*[a + b for a, b in zip(f(0, 4.51), (12, 22))], 'démarrage T' + sub('d') + ' = 4.51', 13, fill='#ffa657'))
g += grp('2-', '<circle cx="%.1f" cy="%.1f" r="7" fill="#ff8b80"/>' % f(1407, 9.44) + T(*[a + b for a, b in zip(f(1407, 9.44), (-12, -12))], 'couple max (décrochage) 9.44', 13, 'end', fill='#ffd2cc'))
g += grp('3-', '<path class="cvt" stroke="#7ee787" d="%s"/>' % path_of(f, [(1800, 0), (1690, 74.4 * 110 / 1800)]) + '<circle cx="%.1f" cy="%.1f" r="7" fill="#f2cc60"/>' % f(1725, 3.10) + T(*[a + b for a, b in zip(f(1725, 3.10), (-14, 26))], 'assigné 3.10 à 1725', 13, 'end', fill='#f6e3a8'))
g += grp('4-', '<path class="cv" stroke="#d2a8ff" d="%s"/>' % path_of(f, [(0, 1.0), (1800, 3.2)]) + T(*f(500, 1.0), 'charge (ventilateur, convoyeur…)', 13, fill='#e4dafa'))
g += grp('3-', '<rect x="%.1f" y="30" width="%.1f" height="370" fill="#7ee787" fill-opacity="0.06"/>' % (f(1407, 0)[0], f(1800, 0)[0] - f(1407, 0)[0]) + T(*f(1600, 10.1), 'zone stable', 12, 'middle', fill='#7ee787'))
right = (card('Lire la courbe', '<p class="small">De droite à gauche : à n<sub>s</sub>, couple nul ; le couple monte presque linéairement avec le glissement, passe par un maximum, puis redescend jusqu\'au couple de démarrage.</p>', 'b')
         + zone(290, card('Zone linéaire', '<p class="mono">T ≈ k s,  k = T<sub>n</sub>/s<sub>n</sub> = 74.4 N·m</p><p class="small">Près de n<sub>s</sub>, couple proportionnel au glissement. Rapports typiques : T<sub>d</sub>/T<sub>n</sub> ≈ 1.5, T<sub>max</sub>/T<sub>n</sub> ≈ 3.</p>', 'g', s='3-3'),
                    fill('Charge de 2 N·m sur la MAS-075 (zone linéaire). Vitesse (tr/min) ?', '1752', '1752 tr/min', 's = 2/74.4 = 2.69 % ; n = 1800 × (1 − 0.0269) = 1752 tr/min.', 4, 'en tr/min', 0.003, e=4),
                    mcq('Point de fonctionnement : intersection de la courbe moteur et de la courbe de charge. Le moteur démarre si…', ['T' + '<sub>d</sub> &gt; couple de charge à l\'arrêt', 'T<sub>max</sub> &gt; T<sub>n</sub>', 'n &lt; n<sub>s</sub>', 'le FP dépasse 0.7'], 0,
                        'L\'accélération vaut (T<sub>moteur</sub> − T<sub>charge</sub>)/J : elle doit être positive dès l\'arrêt, puis tout le long de la montée.', 5)))
S.append(slide(5, 'Couple-vitesse',
    head(CH, 'La caractéristique couple-vitesse de la MAS-075',
         'repérer couple de démarrage, couple maximal, zone stable et point de fonctionnement.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Couple en fonction de la vitesse, calculé avec le schéma équivalent de la MAS-075 identifié par les essais.',
            'À l\'arrêt, le moteur développe 4.51 N·m : environ 1.5 fois le couple assigné.',
            'Le couple maximal (décrochage) vaut 9.44 N·m vers 1407 tr/min. Si la charge le dépasse, le moteur cale.',
            'En fonctionnement normal, on est dans la partie presque droite près de n<sub>s</sub> : 3.10 N·m à 1725 tr/min.',
            'Le point de marche est l\'intersection avec la courbe de la charge. À toi.',
            'Et une condition de démarrage.'])
    + sig('<b>T<sub>d</sub>, T<sub>max</sub>, T<sub>n</sub></b> = couple de démarrage, maximal, assigné · <b>k</b> = pente couple/glissement')))

# =================================================================== 6. Bilan
steps = [('P' + sub('a') + ' = 688.4 W', 688.4, None, None),
         ('', 632.2, 'p' + sub('js') + ' = 56.2 W', '1.5 R' + sub('LL') + ' I' + sub('L') + '²'),
         ('P' + sub('tr') + ' = 604.7 W', 604.7, 'p' + sub('fer') + ' = 27.5 W', 'stator'),
         ('P' + sub('em') + ' = 579.5 W', 579.5, 'p' + sub('jr') + ' = 25.2 W', '= s P' + sub('tr')),
         ('P' + sub('u') + ' = 552.0 W', 552.0, 'p' + sub('méc') + ' = 27.5 W', 'frott., ventil.')]
sc = 0.36
xs_ = [30, 150, 270, 400, 530, 670]
top = 60
g = ''
prev = 688.4
lc = ['#ff8b80', '#ffa657', '#f2cc60', '#d2a8ff']
for i, (lab, val, loss, lsub) in enumerate(steps):
    x1, x2 = xs_[i], xs_[i + 1]
    poly = '<polygon points="%d,%d %d,%d %d,%.1f %d,%.1f" fill="#6cb6ff" fill-opacity="0.3" stroke="#6cb6ff"/>' % (x1, top, x2, top, x2, top + val * sc, x1, top + prev * sc)
    h = poly
    if lab:
        h += T((x1 + x2) / 2, 48, lab, 13, 'middle', fill='#cfe3f7')
    if loss:
        xm = (x1 + x2) / 2
        yb = top + val * sc + 8
        h += '<rect x="%.1f" y="%.1f" width="30" height="%.1f" fill="%s" fill-opacity="0.45" stroke="%s"/>' % (xm - 15, yb, (prev - val) * sc + 20, lc[i - 1], lc[i - 1])
        h += T(xm, yb + (prev - val) * sc + 40, loss, 12, 'middle', fill=lc[i - 1]) + T(xm, yb + (prev - val) * sc + 57, lsub, 11, 'middle', 'q')
    g += grp('%d-' % i, h)
    prev = val
g += grp('4-', T(350, 424, 'η = 552.0 / 688.4 = 80.2 %', 16, 'middle', 'mono', '#f6e3a8'))
g += grp('5-', T(350, 446, 'P' + sub('tr') + ' : p' + sub('jr') + ' : P' + sub('em') + ' = 1 : s : (1 − s)', 16, 'middle', 'mono', '#d4f5dc'))
right = (card('Le chemin de la puissance', '<p class="mono">P<sub>a</sub> = √3 V<sub>L</sub> I<sub>L</sub> FP<br>P<sub>tr</sub> = P<sub>a</sub> − p<sub>js</sub> − p<sub>fer</sub><br>p<sub>jr</sub> = s P<sub>tr</sub> · P<sub>em</sub> = (1 − s) P<sub>tr</sub><br>P<sub>u</sub> = P<sub>em</sub> − p<sub>méc</sub></p>', 'b')
         + zone(260, card('Puissance transmise et couple', '<p class="mono">T<sub>em</sub> = P<sub>tr</sub>/ω<sub>s</sub> = P<sub>em</sub>/ω</p><p class="small">P<sub>tr</sub> traverse l\'entrefer à la vitesse du champ. 604.7/188.5 = 3.21 N·m électromagnétiques.</p>', 'g', s='5-5'),
                    fill('MAS-075 : P<sub>tr</sub> = 604.7 W, s = 4.17 %. Pertes Joule rotor p<sub>jr</sub> (W) ?', '25.2', '25.2 W', 'p<sub>jr</sub> = s P<sub>tr</sub> = 0.0417 × 604.7 = 25.2 W. Plus le moteur glisse, plus il chauffe son rotor : à s = 1, toute P<sub>tr</sub> y passe.', 6, 'en W', 0.02)))
S.append(slide(6, 'Bilan de puissance',
    head(CH, 'Bilan de puissance : le glissement partage la puissance transmise',
         'faire le bilan pas à pas et utiliser p<sub>jr</sub> = s P<sub>tr</sub>.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['La MAS-075 au point assigné absorbe P<sub>a</sub> = √3 × 230 × 2.4 × 0.72 = 688.4 W.',
            'Le cuivre du stator : 1.5 R<sub>LL</sub> I<sub>L</sub>² (R<sub>LL</sub> mesurée entre deux bornes, valable en Y comme en Δ).',
            'Le fer du stator (hystérésis, Foucault). Le reste traverse l\'entrefer : la puissance transmise au rotor.',
            'Le rotor prélève exactement la fraction s de P<sub>tr</sub> en pertes Joule. Le reste devient mécanique.',
            'Frottements et ventilation : il reste 552 W à l\'arbre (plaque : 560 W). η = 80.2 %.',
            'La règle à retenir.',
            'À toi.'])
    + sig('<b>P<sub>a</sub>, P<sub>tr</sub>, P<sub>em</sub>, P<sub>u</sub></b> = puissance absorbée, transmise, électromagnétique (mécanique interne), utile · <b>p<sub>js</sub>, p<sub>jr</sub></b> = pertes Joule stator, rotor · <b>R<sub>LL</sub></b> = résistance entre deux bornes · <b>ω<sub>s</sub></b> = vitesse synchrone (rad/s)')))

# =================================================================== 7. Schéma équivalent
g = ''
y0, y1 = 80, 300
g += '<path class="wire" d="M40,%d H120 M200,%d H260 M340,%d H470 M40,%d H660" />' % (y0, y0, y0, y1)
g += '<circle cx="40" cy="%d" r="5" fill="#e3e6eb"/><circle cx="40" cy="%d" r="5" fill="#e3e6eb"/>' % (y0, y1) + T(30, 195, 'V̄' + sub('φ'), 15, 'end', 'mono')
g += box(120, y0 - 15, 80, 30, 'o') + T(160, y0 + 5, 'R' + sub('1'), 13, 'middle', 'mono')
g += box(260, y0 - 15, 80, 30, 'b') + T(300, y0 + 5, 'jX' + sub('1'), 13, 'middle', 'mono')
g += box(470, y0 - 15, 80, 30, 'b') + T(510, y0 + 5, 'jX' + sub('2') + '\'', 13, 'middle', 'mono')
g += '<path class="wire" d="M550,%d H620 V140 M620,240 V%d H600"/>' % (y0, y1)
g += grp('0-1', box(585, 140, 70, 100, 'g') + T(620, 196, 'R' + sub('2') + '\'/s', 14, 'middle', 'mono', '#d4f5dc'))
g += grp('2-', box(585, 115, 70, 50, 'r') + T(620, 145, 'R' + sub('2') + '\'', 13, 'middle', 'mono') + '<path class="wire" d="M620,165 V185"/>' + box(560, 185, 120, 55, 'g') + T(620, 212, 'R' + sub('2') + '\'(1−s)/s', 13, 'middle', 'mono', '#d4f5dc') + T(620, 232, 'charge méca.', 11, 'middle', 'q'))
g += '<path class="wire" d="M400,%d V150 M400,230 V%d M400,150 H370 M400,150 H430 M370,150 V160 M430,150 V160 M370,220 V230 H430 V220"/>' % (y0, y1)
g += box(350, 160, 40, 60, 'v') + T(370, 195, 'R' + sub('c'), 12, 'middle', 'mono') + box(410, 160, 40, 60, 'y') + T(430, 195, 'jX' + sub('m'), 12, 'middle', 'mono')
g += T(400, 250, 'magnétisation', 12, 'middle', 'q')
g += grp('1-', arrow(480, 50, 540, 50, 'g', 3) + T(510, 40, 'Ī' + sub('2') + '\'', 14, 'middle', fill='#7ee787') + T(160, 40, 'Ī' + sub('L'), 14, 'middle', fill='#e3e6eb'))
g += grp('3-', '<rect x="330" y="60" width="0" height="0"/>' + T(350, 360, 'Simplifié (cours) : branche de magnétisation déplacée aux bornes,', 14, 'middle', fill='#f6e3a8') + T(350, 384, 'avant R' + sub('1') + ' et X' + sub('1') + ' : Ī' + sub('L') + ' = Ī' + sub('m') + ' + Ī' + sub('2') + '\'', 14, 'middle', fill='#f6e3a8'))
g += grp('4-', T(350, 420, 's = 1 : R' + sub('2') + '\'/s petit → courant de démarrage élevé (6 × I' + sub('n') + ')', 14, 'middle', fill='#ffd2cc') + T(350, 444, 's → 0 : R' + sub('2') + '\'/s → ∞ → il ne reste que Ī' + sub('m') + ' (à vide)', 14, 'middle', fill='#cfe3f7'))
right = (card('Un transformateur qui tourne', '<p class="small">Stator = primaire, rotor = secondaire en court-circuit. Le mouvement est représenté par une résistance qui dépend du glissement. Valeurs <b>par phase</b>, étoile équivalente : V<sub>φ</sub> = V<sub>L</sub>/√3.</p>', 'b')
         + zone(260, card('Les puissances sur le schéma', '<p class="mono">P<sub>tr</sub> = 3 I<sub>2</sub>\'² R<sub>2</sub>\'/s<br>p<sub>jr</sub> = 3 I<sub>2</sub>\'² R<sub>2</sub>\'<br>P<sub>em</sub> = 3 I<sub>2</sub>\'² R<sub>2</sub>\'(1−s)/s</p>', 'g', s='2-3'),
                    mcq('Pourquoi le courant à vide d\'un moteur asynchrone (≈ 50 % de I<sub>n</sub>) est-il bien plus grand que celui d\'un transformateur (≈ 2 %) ?', ['à cause de l\'entrefer, qui exige beaucoup de courant magnétisant', 'à cause des pertes mécaniques', 'parce que le rotor est en court-circuit', 'à cause de R<sub>1</sub>'], 0,
                        'Comme au chapitre 3 : l\'air a une réluctance énorme. X<sub>m</sub> est faible, I<sub>m</sub> élevé, et le FP à vide est mauvais.', 4)))
S.append(slide(4, 'Schéma équivalent',
    head(CH, 'Le schéma équivalent : le transformateur de Kapp, avec R₂\'/s',
         'interpréter chaque élément et lire les puissances sur le schéma.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Comme le transformateur : résistance et fuite du stator, branche de magnétisation, fuite du rotor ramenée au stator. La charge est R<sub>2</sub>\'/s.',
            'Le courant rotorique ramené traverse R<sub>2</sub>\'/s : toute la puissance qu\'elle absorbe est P<sub>tr</sub>.',
            'On coupe R<sub>2</sub>\'/s en deux : R<sub>2</sub>\' (pertes Joule réelles du rotor) et R<sub>2</sub>\'(1−s)/s, qui représente la puissance mécanique.',
            'Le cours utilise le schéma simplifié, magnétisation aux bornes : les deux courants se calculent séparément.',
            'Les deux cas extrêmes. À toi.'])
    + sig('<b>R<sub>1</sub>, X<sub>1</sub></b> = résistance et réactance de fuite du stator · <b>R<sub>2</sub>\', X<sub>2</sub>\'</b> = rotor ramené au stator · <b>R<sub>c</sub>, X<sub>m</sub></b> = pertes fer, magnétisation · <b>V<sub>φ</sub></b> = tension de phase')))

# =================================================================== 8. Essais
g = ''
g += box(20, 20, 320, 200, 'b') + T(180, 46, 'Essai à vide (s ≈ 0)', 15, 'middle', fill='#cfe3f7')
for i, l in enumerate(['230 V · 1.29 A · 71.22 W', 'rotor libre, sans charge']):
    g += T(180, 76 + 24 * i, l, 13, 'middle', 'mono' if i == 0 else 'q')
g += grp('1-', T(180, 136, 'p' + sub('js0') + ' = 1.5 × 6.5 × 1.29² = 16.2 W', 13, 'middle', 'mono', '#ffa657')
         + T(180, 160, 'p' + sub('c') + ' = 71.22 − 16.2 = 55.0 W', 13, 'middle', 'mono', '#f6e3a8')
         + T(180, 184, 'Q' + sub('0') + ' = √(S' + sub('0') + '² − P' + sub('0') + '²) = 508.9 var', 13, 'middle', 'mono', '#cfe3f7')
         + T(180, 208, 'X' + sub('m') + ' = V' + sub('L') + '²/Q' + sub('0') + ' = 103.9 Ω', 13, 'middle', 'mono', '#d4f5dc'))
g += box(360, 20, 330, 200, 'o') + T(525, 46, 'Rotor bloqué (s = 1)', 15, 'middle', fill='#ffa657')
for i, l in enumerate(['57.2 V · 2.63 A · 120 W', 'tension réduite → courant assigné']):
    g += T(525, 76 + 24 * i, l, 13, 'middle', 'mono' if i == 0 else 'q')
g += grp('2-', T(525, 136, 'Z = (57.2/√3)/2.63 = 12.557 Ω', 13, 'middle', 'mono', '#e3e6eb')
         + T(525, 160, 'R' + sub('éq') + ' = 120/(3 × 2.63²) = 5.783 Ω', 13, 'middle', 'mono', '#f6e3a8')
         + T(525, 184, 'X' + sub('éq') + ' = √(Z² − R' + sub('éq') + '²) = 11.146 Ω', 13, 'middle', 'mono', '#cfe3f7'))
g += grp('3-', box(20, 240, 670, 120, 'g') + T(355, 266, 'Séparer stator et rotor', 15, 'middle', fill='#d4f5dc')
         + T(355, 296, 'R' + sub('1') + ' = R' + sub('LL') + '/2 = 3.25 Ω   →   R' + sub('2') + '\' = R' + sub('éq') + ' − R' + sub('1') + ' = 2.533 Ω', 14, 'middle', 'mono', '#e3e6eb')
         + T(355, 324, 'classe B : X' + sub('1') + ' = 0.4 X' + sub('éq') + ' = 4.458 Ω · X' + sub('2') + '\' = 0.6 X' + sub('éq') + ' = 6.688 Ω', 14, 'middle', 'mono', '#e3e6eb')
         + T(355, 350, '(classe A et D : 50/50 · classe C : 30/70)', 12, 'middle', 'q'))
g += grp('4-', T(355, 396, 'Même logique qu\'au ch. 3 : à vide → magnétisation et pertes fer ;', 14, 'middle', fill='#f6e3a8') + T(355, 420, 'court-circuit (rotor bloqué) → résistances et fuites.', 14, 'middle', fill='#f6e3a8'))
right = (card('Trois mesures', '<p class="small"><b>R<sub>LL</sub></b> en continu entre deux bornes (6.5 Ω). <b>À vide</b> : tension assignée, aucune charge. <b>Rotor bloqué</b> : rotor immobilisé, tension montée jusqu\'au courant assigné.</p>', 'b')
         + zone(280, card('Pertes constantes', '<p class="small">À vide, p<sub>c</sub> = p<sub>fer</sub> + p<sub>méc</sub>. Le cours les partage moitié-moitié faute de mieux : 27.5 W chacune.</p>', 'y', s='1-1'),
                    fill('Rotor bloqué : 60 V entre lignes, 3.0 A, 150 W (autre moteur). R<sub>éq</sub> par phase (Ω) ?', '5.556', '5.56 Ω', 'R<sub>éq</sub> = P/(3I²) = 150/(3 × 9) = 5.56 Ω. Toujours 3I² : trois phases.', 4, 'en Ω', 0.02, e=4),
                    fill('Même moteur : X<sub>éq</sub> (Ω) ?', '9.99', '9.99 Ω', 'Z = (60/√3)/3 = 11.55 Ω ; X<sub>éq</sub> = √(11.55² − 5.56²) = 10.1 Ω (selon les arrondis, 9.99 à 10.1).', 5, 'en Ω', 0.02)))
S.append(slide(5, 'Essais',
    head(CH, 'Deux essais pour identifier tout le schéma équivalent',
         'calculer X<sub>m</sub>, R<sub>2</sub>\', X<sub>1</sub>, X<sub>2</sub>\' à partir des essais à vide et à rotor bloqué.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Les relevés du cours sur la MAS-075.',
            'À vide, s ≈ 0 : R<sub>2</sub>\'/s est infinie, seule la magnétisation consomme. On retire le cuivre stator, il reste les pertes constantes.',
            'Rotor bloqué, s = 1 : la branche de magnétisation est négligeable à tension réduite. On mesure R<sub>éq</sub> et X<sub>éq</sub>.',
            'On sépare avec la mesure de R<sub>LL</sub> et la règle de la classe NEMA.',
            'Le parallèle avec le transformateur.',
            'À toi.'])
    + sig('<b>R<sub>éq</sub>, X<sub>éq</sub></b> = R<sub>1</sub> + R<sub>2</sub>\', X<sub>1</sub> + X<sub>2</sub>\' · <b>p<sub>c</sub></b> = pertes constantes · <b>NEMA</b> = National Electrical Manufacturers Association')))

# =================================================================== 9. Calcul complet
g = ''
lines = [('0-', 's = (1800 − 1742)/1800 = 3.22 %   →   R' + sub('2') + '\'/s = 78.6 Ω', '#e3e6eb'),
         ('1-', 'I' + sub('2') + '\' = 132.8 / |3.25 + 78.6 + j11.15| = 1.607 A ∠−7.8°', '#7ee787'),
         ('2-', 'I' + sub('m') + ' = 132.8 / 103.94 = 1.278 A ∠−90°', '#f2cc60'),
         ('3-', 'Ī' + sub('L') + ' = Ī' + sub('m') + ' + Ī' + sub('2') + '\' = 2.18 A   (FP = 0.73)', '#6cb6ff'),
         ('4-', 'P' + sub('tr') + ' = 3 × 1.607² × 78.6 = 609.3 W', '#d2a8ff'),
         ('5-', 'P' + sub('u') + ' = (1 − s) P' + sub('tr') + ' − p' + sub('méc') + ' = 562.1 W', '#d2a8ff'),
         ('6-', 'η = 562.1 / (609.3 + 3 × 3.25 × 1.607² + 27.5) = 84.9 %', '#ffa657')]
for i, (s_, t, c) in enumerate(lines):
    g += grp(s_, T(20, 40 + i * 34, t, 15, 'start', 'mono', c))
# phasor diagram
ox, oy, sc = 520, 300, 55
g += '<line x1="%d" y1="%d" x2="%d" y2="%d" class="grid"/>' % (ox - 20, oy, ox + 160, oy)
g += arrow(ox, oy, ox + 150, oy, 'w', 2) + T(ox + 152, oy - 8, 'V̄' + sub('φ'), 14, fill='#e3e6eb')
a2 = math.radians(-7.75)
p2 = (ox + 1.607 * sc * math.cos(a2), oy - 1.607 * sc * math.sin(a2))
g += grp('1-', arrow(ox, oy, p2[0], p2[1], 'g', 3) + T(p2[0] + 4, p2[1] + 18, 'Ī' + sub('2') + '\'', 13, fill='#7ee787'))
g += grp('2-', arrow(p2[0], p2[1], p2[0], p2[1] + 1.278 * sc, 'b', 3) + T(p2[0] + 8, p2[1] + 45, 'Ī' + sub('m'), 13, fill='#f6e3a8'))
g += grp('3-', arrow(ox, oy, p2[0], p2[1] + 1.278 * sc, 'c', 3) + T(ox + 20, oy + 70, 'Ī' + sub('L'), 13, fill='#6cb6ff'))
g += T(560, 420, 'diagramme des courants', 12, 'middle', 'q')
right = (card('Démarche type', '<p class="small">1. glissement → R<sub>2</sub>\'/s ; 2. I<sub>2</sub>\' par la branche série ; 3. I<sub>m</sub> par X<sub>m</sub> ; 4. somme <b>vectorielle</b> ; 5. P<sub>tr</sub>, P<sub>u</sub>, η. Tension par phase : 230/√3 = 132.8 V.</p>', 'b')
         + zone(260, card('Remarque', '<p class="small">À 1742 tr/min, le modèle donne 562 W et 2.18 A ; la plaque dit 560 W et 2.4 A à 1725. Le modèle simplifié surestime un peu η (pertes supplémentaires ignorées).</p>', 'y', s='6-6'),
                    fill('Couple électromagnétique T<sub>em</sub> = P<sub>tr</sub>/ω<sub>s</sub> à ce point (N·m) ?', '3.23', '3.23 N·m', 'T<sub>em</sub> = 609.3/188.5 = 3.23 N·m. Diviser par ω<sub>s</sub>, pas par ω : P<sub>tr</sub> traverse l\'entrefer à la vitesse du champ.', 7, 'en N·m', 0.02)))
S.append(slide(7, 'Calcul complet',
    head(CH, 'Calcul complet avec le schéma simplifié : la MAS-075 à 1742 tr/min',
         'enchaîner glissement, courants, puissances et rendement à partir du modèle.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['On fixe la vitesse : 1742 tr/min, d\'où le glissement et la résistance de charge R<sub>2</sub>\'/s.',
            'Courant rotorique ramené : la tension de phase sur la branche série. Presque en phase avec V : la charge est surtout résistive.',
            'Courant magnétisant : en retard de 90°, presque aussi grand que I<sub>2</sub>\'. C\'est lui qui dégrade le FP.',
            'Courant de ligne : somme vectorielle, pas arithmétique (2.18 A, pas 2.89 A).',
            'La puissance transmise, celle absorbée par R<sub>2</sub>\'/s.',
            'La puissance utile.',
            'Le rendement : P<sub>a</sub> = P<sub>tr</sub> + cuivre stator + fer.',
            'À toi.'])
    + sig('aucun nouveau sigle')))

# =================================================================== 10. Démarrage
f = mapper(70, 40, 600, 360, 0, 1900, 0, 320)
g = axes(70, 40, 600, 360, 'n (tr/min)', 'T (N·m)', [(900, '900'), (1800, '1800')], [(48.6, '48.6'), (101, ''), (145.7, '145.7'), (305, '305')], f)
k15 = 145.7 / 4.51
tD = lambda n: torque(n * 1800 / 1800) * k15 * (1 if n < 1799 else 0)
g += grp('0-', curve(f, lambda n: torque(min(n, 1799.5)) * k15 / 1.0, 0, 1795, 200, color='c') + T(*f(700, 275), 'direct (Δ)', 13, fill='#6cb6ff'))
g += grp('1-', curve(f, lambda n: torque(min(n, 1799.5)) * k15 / 3, 0, 1795, 200, color='o') + T(*f(1250, 118), 'étoile : ÷ 3', 13, fill='#ffa657'))
g += grp('2-', '<path class="cv" stroke="#d2a8ff" d="%s"/>' % path_of(f, [(0, 20), (1800, 80.9)]) + T(*f(1400, 58), 'charge', 13, fill='#e4dafa'))
g += grp('3-', '<path class="cv" stroke="#ff8b80" d="%s"/>' % path_of(f, [(0, 70), (1800, 85)]) + T(*f(200, 85), 'charge lourde', 13, fill='#ffd2cc'))
right = (card('Le problème', '<p class="small">À s = 1, seule l\'impédance de fuite limite le courant : I<sub>d</sub> ≈ 6 I<sub>n</sub> (ex. 15 kW, 600 V : I<sub>n</sub> = 18.4 A, I<sub>d</sub> = 110.7 A). Chutes de tension pour les voisins.</p>', 'b')
         + zone(290, card('Étoile-triangle', '<p class="small">Moteur prévu pour Δ, démarré en Y : chaque bobine voit V/√3. Courant de ligne et couple divisés par <b>3</b> (110.7 → 36.9 A ; 145.7 → 48.6 N·m). Puis passage en Δ.</p>', 'o', s='1-2'),
                    card('Autres méthodes', '<p class="small">Autotransformateur (I et T × k²), résistances statoriques, gradateur (démarreur progressif), variateur de fréquence (meilleur : couple assigné dès l\'arrêt à courant assigné), résistances rotoriques (rotor bobiné : augmente T<sub>d</sub>).</p>', 'g', s='4-4'),
                    mcq('La charge demande 70 N·m à l\'arrêt. Le démarrage étoile-triangle convient-il ?', ['non : 48.6 N·m en étoile &lt; 70 N·m, le moteur ne décolle pas', 'oui : 145.7 N·m &gt; 70 N·m', 'oui, le courant est plus faible', 'non, car le FP est mauvais'], 0,
                        'En étoile, le couple disponible n\'est plus que le tiers. Étoile-triangle est réservé aux démarrages à vide ou à faible couple (pompes centrifuges, ventilateurs).', 3, e=3),
                    fill('Autotransformateur à 65 % de la tension : couple de démarrage (N·m) à partir de 145.7 N·m ?', '61.6', '61.6 N·m', 'T ∝ V² : 0.65² × 145.7 = 61.6 N·m. Le courant de ligne baisse aussi de k² = 0.42.', 5, 'en N·m', 0.02)))
S.append(slide(5, 'Démarrage',
    head(CH, 'Démarrer sans écrouler le réseau : couple et courant varient comme V²',
         'comparer les méthodes de démarrage et vérifier qu\'une charge peut décoller.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Moteur de 15 kW, 600 V, couplé en triangle : en direct, 145.7 N·m et 110.7 A au démarrage.',
            'Démarré en étoile : chaque bobine voit 600/√3 V. Tension ÷ √3, donc couple et courant de ligne ÷ 3.',
            'Avec une charge légère, le moteur démarre en étoile ; on passe en triangle près de la vitesse finale.',
            'Avec une charge lourde au démarrage, le couple en étoile est insuffisant.',
            'Les autres méthodes.',
            'À toi.'])
    + sig('<b>I<sub>d</sub></b> = courant de démarrage · <b>k</b> = rapport de l\'autotransformateur')))

# =================================================================== 11. V/f
f = mapper(70, 30, 600, 360, 0, 1900, 0, 14)
g = axes(70, 30, 600, 360, 'n (tr/min)', 'T (N·m)', [(600, '600'), (900, '900'), (1200, '1200'), (1800, '1800')], [(3.1, '3.10'), (12.6, 'T' + sub('max'))], f)
for st_, fr, col in [(0, 60, 'c'), (1, 45, 'g'), (2, 30, 'o'), (3, 20, 'v')]:
    ns = 30 * fr
    cvx = curve(f, lambda n, fr=fr, ns=ns: torque(min(n, ns - 0.3), fr, r1=0), 0, ns - 0.5, 260, color=col)
    lbl = T(*[a + b for a, b in zip(f(ns, 0), (0, -8))], '%d Hz' % fr, 12, 'middle', fill=COL[col])
    g += grp('%d-' % st_, cvx + lbl)
g += grp('0-', '<path class="cvt" stroke="#f2cc60" d="%s"/>' % path_of(f, [(0, 3.1), (1850, 3.1)]) + T(*f(80, 3.6), 'charge à couple constant', 12, fill='#f6e3a8'))
for st_, n in [(0, 1749), (1, 1299), (2, 849), (3, 549)]:
    g += grp('%d-' % st_, '<circle cx="%.1f" cy="%.1f" r="6" fill="#f2cc60"/>' % f(n, 3.1))
right = (card('Garder le flux constant', '<p class="mono">Φ ∝ V/f  →  V/f = constante</p><p class="small">MAS-075 : 230/60 = 3.83 V/Hz. Le variateur (redresseur + onduleur MLI) impose f et V ensemble. Les courbes se translatent : même forme, même T<sub>max</sub> (en négligeant R<sub>1</sub>).</p>', 'b')
         + zone(260, card('Vitesse de glissement constante', '<p class="small">À couple donné, n<sub>s</sub> − n reste le même : 75 tr/min pour la MAS-075 à couple assigné. Au-dessus de 60 Hz, V ne peut plus monter : défluxage, comme pour la MCC.</p>', 'g', s='3-3'),
                    fill('MAS-075 à 40 Hz, couple assigné. Tension à appliquer V<sub>L</sub> (V) ?', '153.3', '153.3 V', 'V = 230 × 40/60 = 153.3 V : on garde 3.83 V/Hz.', 4, 'en V', 0.01, e=4),
                    fill('Même cas : vitesse du moteur (tr/min) ?', '1125', '1125 tr/min', 'n<sub>s</sub> = 120 × 40/4 = 1200 tr/min ; glissement constant de 75 tr/min → n = 1125 tr/min. Puissance utile ≈ 3.10 × 117.8 = 365 W.', 5, 'en tr/min', 0.005)))
S.append(slide(5, 'Variation de vitesse',
    head(CH, 'Varier la vitesse : changer f et V ensemble pour garder le flux',
         'comprendre la loi V/f et prévoir la vitesse à une autre fréquence.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['À 60 Hz, la charge à couple constant (3.10 N·m) fixe le point : environ 1750 tr/min sur ce modèle qui néglige R<sub>1</sub> (1725 en réalité).',
            'À 45 Hz et 172.5 V : même forme de courbe, décalée de 450 tr/min. Le point de marche suit, 450 tr/min plus bas.',
            'À 30 Hz et 115 V : encore 450 tr/min de moins.',
            'À 20 Hz : la courbe est toujours la même, translatée. En pratique, R<sub>1</sub> réduit T<sub>max</sub> à basse fréquence : on rehausse un peu V (« boost »).',
            'À toi.',
            'Et la vitesse.'])
    + sig('<b>V/f</b> = loi tension/fréquence constante · <b>MLI</b> = modulation de largeur d\'impulsion')))

# =================================================================== 12. Machine synchrone
g = ''
g += '<path class="wire" d="M40,90 H120 M220,90 H330"/>' + '<circle cx="80" cy="150" r="40" fill="#211a2e" stroke="#d2a8ff" stroke-width="2"/>' + T(80, 156, 'Ē' + sub('0'), 16, 'middle', 'mono', '#e4dafa')
g += '<path class="wire" d="M80,110 V90 M80,190 V220 H330"/>' + box(120, 75, 100, 30, 'b') + T(170, 95, 'jX' + sub('s'), 13, 'middle', 'mono') + T(345, 160, 'V̄' + sub('φ') + ' réseau', 13, 'start', fill='#e3e6eb')
g += '<circle cx="330" cy="90" r="5" fill="#e3e6eb"/><circle cx="330" cy="220" r="5" fill="#e3e6eb"/>'
ox, oy = 440, 260
g += arrow(ox, oy, ox + 220, oy, 'w', 2) + T(ox + 222, oy + 18, 'V̄' + sub('φ') + ' = 132.8 V', 13, 'end', fill='#e3e6eb')
g += '<g data-rot="0=0|1=-7.68|2=-90" data-org="%dpx %dpx">%s</g>' % (ox, oy, arrow(ox, oy, ox + 184, oy, 'v', 3) + T(ox + 186, oy - 6, 'Ē' + sub('0'), 14, fill='#e4dafa'))
g += dyn(550, 330, '0=δ = 0 : aucune puissance|1=δ = 7.68° : P = 1200 W|2=δ = 90° : Pmax = 8982 W (décrochage)', 15)
f = mapper(60, 280, 320, 150, 0, 180, 0, 1.1)
g += axes(60, 280, 320, 150, 'δ', 'P', [(90, '90°'), (180, '180°')], [(1, 'P' + sub('max'))], f) + curve(f, lambda d: math.sin(math.radians(d)), 0, 180, color='v')
g += grp('1-', '<circle cx="%.1f" cy="%.1f" r="6" fill="#f2cc60"/>' % f(7.68, 0.1336))
g += grp('2-', '<circle cx="%.1f" cy="%.1f" r="6" fill="#ff8b80"/>' % f(90, 1))
right = (card('Synchrone : n = n<sub>s</sub> exactement', '<p class="small">Rotor à aimants permanents (MSAP) ou bobiné en continu. Il tourne <b>avec</b> le champ, sans glissement. La f.é.m. E<sub>0</sub> est proportionnelle à la vitesse, comme dans la MCC.</p><p class="mono">P = 3 E<sub>0</sub> V sin δ / X<sub>s</sub></p>', 'b')
         + zone(270, card('MSAP-3 du cours', '<p class="small">E<sub>0</sub> = 110.7 V par phase à 1800 tr/min, X<sub>s</sub> = 4.91 Ω, 4 pôles, sur 230 V : P<sub>max</sub> = 3 × 110.7 × 132.8/4.91 = 8982 W.</p>', 'g', s='1-2'),
                    fill('MSAP-3 entraînée à 1200 tr/min (sans réseau) : f.é.m. de phase E<sub>0</sub> (V) ?', '73.8', '73.8 V', 'E<sub>0</sub> ∝ n : 110.7 × 1200/1800 = 73.8 V, à la fréquence f = p n/120 = 4 × 1200/120 = 40 Hz.', 3, 'en V', 0.01)))
S.append(slide(3, 'Machine synchrone',
    head(CH, 'La machine synchrone en bref : un angle δ au lieu d\'un glissement',
         'relier puissance et angle interne, et distinguer synchrone et asynchrone.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Modèle par phase : la f.é.m. E<sub>0</sub> derrière la réactance synchrone X<sub>s</sub>, branchée au réseau.',
            'Pour fournir de la puissance (alternateur), le rotor prend un peu d\'avance : l\'angle interne δ apparaît. 1200 W demandent 7.68°.',
            'La puissance est maximale à δ = 90°. Au-delà, la machine décroche et perd le synchronisme.',
            'À toi.'])
    + sig('<b>MSAP</b> = machine synchrone à aimants permanents · <b>E<sub>0</sub></b> = f.é.m. à vide · <b>X<sub>s</sub></b> = réactance synchrone · <b>δ</b> = angle interne')))

# =================================================================== 14. Problème
en = ('<div class="card y"><div class="ct">Énoncé</div><p class="small">Un moteur asynchrone triphasé de 4 pôles, 460 V, 60 Hz absorbe <b>20 A</b> sous un FP de <b>0.85</b> en tournant à <b>1746 tr/min</b>. R<sub>LL</sub> = 0.8 Ω ; pertes fer 300 W ; pertes mécaniques 300 W.</p>'
      '<p class="small">Démarche : P<sub>a</sub> → p<sub>js</sub> = 1.5 R<sub>LL</sub> I<sub>L</sub>² → P<sub>tr</sub> → s → p<sub>jr</sub> = s P<sub>tr</sub> → P<sub>u</sub> → η, T<sub>u</sub>.</p></div>')
qs = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">'
      + fill('a) Puissance transmise P<sub>tr</sub> (W) ?', '12765', '12 765 W', 'P<sub>a</sub> = √3 × 460 × 20 × 0.85 = 13 545 W ; p<sub>js</sub> = 1.5 × 0.8 × 400 = 480 W ; P<sub>tr</sub> = 13 545 − 480 − 300 = 12 765 W.', 0, 'en W', 0.01)
      + fill('b) Pertes Joule rotor p<sub>jr</sub> (W) ?', '383', '383 W', 's = 54/1800 = 0.030 ; p<sub>jr</sub> = 0.030 × 12 765 = 383 W.', 0, 'en W', 0.01)
      + fill('c) Rendement η (%) ?', '89.2', '89.2 %', 'P<sub>u</sub> = 12 765 − 383 − 300 = 12 082 W ; η = 12 082/13 545 = 89.2 %.', 0, 'en %', 0.01)
      + fill('d) Couple utile T<sub>u</sub> (N·m) ?', '66.1', '66.1 N·m', 'ω = 2π × 1746/60 = 182.8 rad/s ; T<sub>u</sub> = 12 082/182.8 = 66.1 N·m.', 0, 'en N·m', 0.01)
      + '</div>')
S.append(slide(0, 'Révision : problème',
    head('Révision · ' + CH, 'Un problème complet : bilan de puissance d\'un moteur de 15 kW',
         'enchaîner le bilan comme dans un problème d\'examen.')
    + '<div class="content">' + en + qs + '</div>' + sig('aucun nouveau sigle')))

# =================================================================== 15. Feuille
cols = [('Champ et glissement', '<p class="mono">n<sub>s</sub> = 120 f/p (p total)<br>s = (n<sub>s</sub> − n)/n<sub>s</sub> · f<sub>r</sub> = s f<br>ω<sub>s</sub> = 2π n<sub>s</sub>/60<br>inverser 2 phases → sens inverse</p>', 'b'),
        ('Bilan', '<p class="mono">P<sub>a</sub> = √3 V<sub>L</sub> I<sub>L</sub> FP<br>p<sub>js</sub> = 1.5 R<sub>LL</sub> I<sub>L</sub>²<br>P<sub>tr</sub> = P<sub>a</sub> − p<sub>js</sub> − p<sub>fer</sub><br>p<sub>jr</sub> = s P<sub>tr</sub> · P<sub>em</sub> = (1−s) P<sub>tr</sub><br>P<sub>u</sub> = P<sub>em</sub> − p<sub>méc</sub><br>T<sub>em</sub> = P<sub>tr</sub>/ω<sub>s</sub></p>', 'g'),
        ('Schéma (par phase, Y éq.)', '<p class="mono">V<sub>φ</sub> = V<sub>L</sub>/√3<br>Ī<sub>2</sub>\' = V̄<sub>φ</sub>/(R<sub>1</sub> + R<sub>2</sub>\'/s + jX<sub>éq</sub>)<br>Ī<sub>m</sub> = V̄<sub>φ</sub>/jX<sub>m</sub> · Ī<sub>L</sub> = Ī<sub>m</sub> + Ī<sub>2</sub>\'<br>P<sub>tr</sub> = 3 I<sub>2</sub>\'² R<sub>2</sub>\'/s</p>', 'y'),
        ('Essais', '<p class="mono">vide : p<sub>c</sub> = P<sub>0</sub> − 1.5 R<sub>LL</sub> I<sub>0</sub>²<br>X<sub>m</sub> = V<sub>L</sub>²/Q<sub>0</sub><br>bloqué : Z = V<sub>φ</sub>/I · R<sub>éq</sub> = P/(3I²)<br>X<sub>éq</sub> = √(Z² − R<sub>éq</sub>²)<br>R<sub>1</sub> = R<sub>LL</sub>/2 · R<sub>2</sub>\' = R<sub>éq</sub> − R<sub>1</sub><br>classe B : X<sub>1</sub>/X<sub>2</sub>\' = 0.4/0.6</p>', 'v'),
        ('Couple et démarrage', '<p class="mono">zone linéaire : T ≈ k s<br>T, I<sub>d</sub> ∝ V²<br>Y-Δ : I<sub>L</sub> et T ÷ 3<br>autotransfo : × k²<br>plaque Y/Δ : bobine = petite tension</p>', 'o'),
        ('Vitesse et synchrone', '<p class="mono">V/f = constante (flux constant)<br>n<sub>s</sub> − n constant à couple donné<br>E<sub>0</sub> ∝ n · f = p n/120<br>P = 3 E<sub>0</sub> V sin δ / X<sub>s</sub></p>', 'r')]
S.append(feuille('Machine asynchrone : les relations à recopier', cols))

# =================================================================== 16. Lexique
S.append(lexique([('δ', 'angle interne de la machine synchrone'), ('η', 'rendement'), ('f<sub>r</sub>', 'fréquence des courants rotoriques'), ('FP', 'facteur de puissance'),
                  ('HP', 'horsepower = 746 W'), ('I<sub>d</sub>', 'courant de démarrage'), ('k', 'pente couple/glissement, ou rapport d\'autotransformateur'),
                  ('MAS', 'machine asynchrone'), ('MLI', 'modulation de largeur d\'impulsion'), ('MSAP', 'machine synchrone à aimants permanents'),
                  ('n<sub>s</sub>, ω<sub>s</sub>', 'vitesse synchrone (tr/min, rad/s)'), ('NEMA', 'National Electrical Manufacturers Association (classes A à D)'),
                  ('P<sub>tr</sub>', 'puissance transmise au rotor (entrefer)'), ('P<sub>em</sub>', 'puissance électromagnétique (mécanique interne)'),
                  ('p<sub>js</sub>, p<sub>jr</sub>', 'pertes Joule stator, rotor'), ('p<sub>c</sub>', 'pertes constantes : fer + mécaniques'),
                  ('R<sub>LL</sub>', 'résistance mesurée entre deux bornes'), ('R<sub>2</sub>\', X<sub>2</sub>\'', 'rotor ramené au stator'),
                  ('s', 'glissement'), ('V/f', 'loi tension/fréquence constante'), ('X<sub>m</sub>', 'réactance magnétisante'), ('X<sub>s</sub>', 'réactance synchrone')]))

ecrire(OUT, 'ELE3400 – Diaporama 7 : machine asynchrone', 'Ch. 7 · Machine asynchrone', S)
