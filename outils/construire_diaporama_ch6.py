#!/usr/bin/env python3
"""Construit « résumés Diaporama/diaporama_ch6_machine_cc.html » : la machine à courant continu (chapitre 6 d'ELE3400)."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'résumés Diaporama', 'diaporama_ch6_machine_cc.html')
S = []
TH = ['Ch. 1 à 5 (révision)', '6. Machine CC', '7. Machine asynchrone', '8. Transfos triphasés']
CH = 'Chapitre 6 · Machine à courant continu'

# Données de la MCC-24 (tableau 6.4 du cours)
RA, KPHI, VN, IN, WN = 0.016, 0.1146, 24.0, 150.0, 188.5


def Ecurve(iexc):
    """Lissage de la caractéristique à vide à 1800 tr/min (cours, section 6.4.3)."""
    return 0.5 + 35.17 * iexc / (100 + iexc)


def rpm(w):
    return w * 60 / (2 * math.pi)


# =================================================================== 1. Accueil
plan = [(2, 'Familles, vocabulaire, angle électrique'), (3, 'Les rails de Laplace'), (4, 'De la spire au collecteur'),
        (5, 'E = kΦω et T = kΦIa'), (6, 'Équation de l\'induit : moteur ou génératrice ?'), (7, 'La caractéristique à vide'),
        (8, 'Trois modes d\'excitation'), (9, 'Bilan de puissance et rendement'), (10, 'Moteurs shunt et série'),
        (11, 'Réglage de vitesse : hacheur et défluxage'), (12, 'Démarrage par rhéostat à crans'), (13, 'Freinage et quatre quadrants'),
        (14, 'Génératrice shunt : l\'amorçage'), (15, 'Réaction d\'induit et commutation'), (16, 'Révision : un problème complet'),
        (17, 'Révision : feuille de notes'), (18, 'Lexique')]
cards = (NAV_CARD
         + card('La machine de référence : MCC-24', '<p class="small">Tous les exemples du cours portent sur elle : 3 kW à l\'arbre, 24 V, 150 A, 1800 tr/min, 4 pôles, Z = 72 conducteurs (imbriqué), R<sub>a</sub> = 0.016 Ω à 75 °C, inducteur de 150 A (10 spires), enroulement shunt 12 Ω (750 spires), P<sub>c</sub> = 180 W.</p>', 'y')
         + card('Attention : examen final', '<p class="small">L\'aide-mémoire de l\'examen final couvre le ch. 3 (transformateur) et les ch. 4, 5, 7, 8 : <b>le chapitre 6 n\'y est pas</b>. Il reste très utile : la machine asynchrone (ch. 7) reprend le même bilan, les mêmes essais et les mêmes idées de démarrage et de réglage.</p>', 'r'))
S.append(accueil(2, TH, CH, 'La machine à courant continu, pièce par pièce',
                 'comprendre comment la MCC convertit l\'énergie, prévoir sa vitesse, son couple et son rendement, la démarrer, la régler et la freiner.',
                 plan, cards, '<b>MCC</b> = machine à courant continu · <b>MCC-24</b> = la machine fictive de 24 V qui sert d\'exemple dans tout le chapitre'))

# =================================================================== 2. Familles et angle électrique
cx, cy = 220, 230
g = '<circle cx="%d" cy="%d" r="200" fill="#1a1d24" stroke="#4a5263" stroke-width="2"/>' % (cx, cy)
g += '<circle cx="%d" cy="%d" r="165" fill="#0f1115" stroke="#2c323d"/>' % (cx, cy)
poles = ''
for k, (ang, lab) in enumerate([(90, 'N'), (0, 'S'), (270, 'N'), (180, 'S')]):
    poles += '<g transform="rotate(%d %d %d)"><rect x="%d" y="%d" width="70" height="52" rx="6" class="bx %s"/></g>' % (-ang + 90, cx, cy, cx - 35, cy - 166, 'y' if lab == 'N' else 'b')
    lx, ly = pol(cx, cy, 140, ang)
    poles += T(lx, ly + 6, lab, 18, 'middle', fill='#f6e3a8' if lab == 'N' else '#cfe3f7')
g += grp('', poles, hl='')
g += '<circle cx="%d" cy="%d" r="108" class="bx v"/>' % (cx, cy)
for k in range(16):
    x, y = pol(cx, cy, 96, k * 22.5 + 11)
    g += '<circle cx="%.1f" cy="%.1f" r="5" fill="#ffa657"/>' % (x, y)
g += '<circle cx="%d" cy="%d" r="16" fill="#2c323d" stroke="#9aa4b2"/>' % (cx, cy)
g += '<g data-rot="0=0|3=-90" data-org="%dpx %dpx"><line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#7ee787" stroke-width="4" marker-end="url(#ahg)"/></g>' % (cx, cy, cx, cy, cx + 100, cy)
g += grp('3-', '<path d="M%d,%d A70,70 0 0,0 %d,%d" fill="none" stroke="#7ee787" stroke-width="2" marker-end="url(#ahg)"/>' % (cx + 70, cy, cx, cy - 70) + T(cx + 58, cy - 56, '90° méca.', 13, fill='#d4f5dc'))
g += T(cx, 452, 'stator · entrefer · rotor · arbre', 13, 'middle', 'q')
g += grp('1-', T(cx + 150, 40, 'inducteur (pôles du stator)', 13, fill='#f6e3a8') + T(cx + 70, 300, 'induit (rotor)', 13, fill='#e4dafa'))
# sinusoïde électrique
f = mapper(470, 140, 220, 160, 0, 360, -1.2, 1.2)
sg = axes(470, 140, 220, 160, 'θe', 'e', [(180, '180°'), (360, '360°')], [], f)
sg += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" class="grid"/>' % (*f(0, 0), *f(360, 0))
sg += curve(f, lambda t: math.sin(math.radians(t)), 0, 360, color='q', cls='cvt')
sg += grp('3-', curve(f, lambda t: math.sin(math.radians(t)), 0, 180, color='g'))
sg += grp('3-', T(580, 345, '¼ tour méca. = ½ cycle électrique', 13, 'middle', fill='#d4f5dc'))
g += grp('3-', sg)
right = (zone(250, card('Deux paires de mots', '<p><b>Stator / rotor</b> : partie fixe / mobile (position).<br><b>Inducteur / induit</b> : crée le flux / porte le courant converti (fonction).</p><p class="small">Dans la MCC : inducteur au stator, induit au rotor, avec collecteur et balais.</p>', 'b', s='0-2'),
                    card('Angle électrique', '<p class="mono">θ<sub>e</sub> = (p/2) θ<sub>m</sub><br>ω = 2πn/60</p><p class="small">p = nombre <b>total</b> de pôles (pas de paires). 1800 tr/min → ω = 188.5 rad/s.</p>', 'g', s='3-'))
         + zone(200, card('Plaque : puissance à l\'arbre', '<p class="small">Moteur : P<sub>n</sub> = puissance <b>mécanique</b> à l\'arbre. Un moteur de 3 kW à 80 % absorbe 3.75 kW. Calculer I = P<sub>n</sub>/V<sub>n</sub> sous-estime le courant.</p>', 'y', s='4-4'),
                    fill('Machine à 6 pôles : 30° mécaniques valent combien de degrés électriques ?', '90', '90°', 'θ<sub>e</sub> = (6/2) × 30° = 90°.', 5, 'en degrés')))
S.append(slide(5, 'Familles et angle électrique',
    head(CH, 'Stator, rotor, inducteur, induit, et pourquoi un quart de tour vaut un demi-cycle',
         'nommer les pièces d\'une machine et relier l\'angle mécanique à l\'angle électrique.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Coupe d\'une machine à 4 pôles : le stator (fixe), l\'entrefer (air), le rotor (mobile) et ses conducteurs (points orange).',
            'Fonctions : l\'inducteur crée le flux (ici les pôles du stator), l\'induit porte le courant qui fait la conversion (ici le rotor).',
            'Les balais (fixes) frottent sur le collecteur (tournant) : c\'est ce qui distingue la MCC des machines à champ tournant.',
            'Le rotor fait un quart de tour : un conducteur passe d\'un pôle N à un pôle S, donc sa f.é.m. fait un demi-cycle. θe = (p/2) θm.',
            'Piège de la plaque signalétique.',
            'À toi.'])
    + sig('<b>f.é.m.</b> = force électromotrice · <b>p</b> = nombre total de pôles · <b>θ<sub>e</sub>, θ<sub>m</sub></b> = angle électrique, mécanique')))

# =================================================================== 3. Rails de Laplace
g = ''
for x in range(140, 660, 50):
    for y in (95, 150, 205):
        g += '<circle cx="%d" cy="%d" r="3" fill="#2c323d"/><circle cx="%d" cy="%d" r="9" fill="none" stroke="#2c323d"/>' % (x, y, x, y)
g += T(650, 60, 'B ⊙ = 0.8 T', 13, 'end', 'q')
g += '<path class="wire" d="M90,70 H660 M90,230 H660"/><path class="wire" d="M40,70 H90 M40,230 H90 M40,70 V120 M40,180 V230"/>'
g += box(22, 120, 36, 60, 'y') + T(40, 155, 'V', 14, 'middle', 'mono') + T(40, 200, '24 V', 11, 'middle', 'q')
g += box(60, 58, 50, 24, 'o') + T(85, 75, 'R', 13, 'middle', 'mono') + T(85, 50, '0.1 Ω', 11, 'middle', 'q')
bar = '<rect x="174" y="62" width="14" height="176" rx="4" fill="#d2a8ff"/>' + T(181, 258, 'l = 0.5 m', 12, 'middle', 'q')
bar += '<g data-s="1" data-e="3">' + arrow(196, 150, 260, 150, 'g', 4) + T(228, 140, 'F', 15, 'middle', fill='#7ee787') + '</g>'
bar += '<g data-s="4">' + arrow(166, 150, 110, 150, 'a', 4) + T(138, 140, 'F', 15, 'middle', fill='#ff8b80') + '</g>'
g += '<g data-pos="0=0,0|1=0,0|2=190,0|3=240,0|4=290,0">' + bar + '</g>'
g += dyn(360, 290, '0=Au repos|1=Démarrage : v = 0, e = 0|2=Charge de 20 N : v = 47.5 m/s|3=À vide : v₀ = V/(Bl) = 60 m/s|4=Poussée de 20 N : v = 72.5 m/s', 15, fill='#e3e6eb', cls='')
g += dyn(360, 314, '0= |1=I = V/R = 240 A|2=I = F/(Bl) = 50 A · e = 19 V|3=I = 0 · e = V = 24 V|4=I = −50 A (inversé) · e = 29 V', 15)
f = mapper(80, 345, 560, 95, 0, 80, -90, 250)
pg = axes(80, 345, 560, 95, 'v (m/s)', 'I (A)', [(47.5, '47.5'), (60, '60'), (72.5, '72.5')], [(0, '0'), (240, '240')], f)
pg += '<path class="cv" stroke="#6cb6ff" d="%s"/>' % path_of(f, [(0, 240), (80, -80 * 4 + 240)])
for st_, (v, i) in [(1, (0, 240)), (2, (47.5, 50)), (3, (60, 0)), (4, (72.5, -50))]:
    pg += grp('%d-%d' % (st_, st_), '<circle cx="%.1f" cy="%.1f" r="7" fill="#f2cc60"/>' % f(v, i))
pg += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#4a5263" stroke-dasharray="4 4"/>' % (*f(0, 0), *f(80, 0))
pg += T(*f(30, 60), 'moteur (I &gt; 0)', 12, fill='#d4f5dc') + T(*f(62, -75), 'génératrice (I &lt; 0)', 12, 'end', fill='#ffd2cc')
g += pg
right = (card('Deux lois, une constante Bl', '<p class="mono">F = B I l   (Laplace)<br>e = B l v   (f.é.m. de mouvement)<br>I = (V − e)/R</p>', 'b')
         + zone(300, card('Bilan', '<p class="mono">VI = RI² + eI · eI = Fv</p><p class="small">En charge : 1200 W = 250 W (Joule) + 950 W (mécanique), η = e/V = 79 %. Le champ ne fournit rien : il transfère.</p>', 'g', s='2-3'),
                    card('Génératrice', '<p class="small">Poussée au-delà de v₀, la barre a e &gt; V : le courant s\'inverse, la barre renvoie de l\'énergie à la source. Même machine, autre mode.</p>', 'y', s='4-4'),
                    fill('On divise B par deux (0.4 T). Nouvelle vitesse à vide v₀ (m/s) ?', '120', '120 m/s', 'v₀ = V/(Bl) = 24/(0.4 × 0.5) = 120 m/s : moins de champ, plus de vitesse. On retrouvera ce piège avec le défluxage.', 5, 'en m/s')))
S.append(slide(5, 'Rails de Laplace',
    head(CH, 'Les rails de Laplace : un moteur et une génératrice en une seule barre',
         'voir F = BIl et e = Blv travailler ensemble, et comment la vitesse fixe le courant.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Une source de 24 V alimente deux rails dans un champ B. Une barre de 0.5 m peut rouler sur les rails.',
            'Au démarrage, rien ne s\'oppose au courant : I = 240 A, la force de Laplace lance la barre.',
            'En roulant, la barre crée une f.é.m. e = Blv qui s\'oppose à la source : le courant baisse jusqu\'à ce que BIl équilibre la charge.',
            'Sans charge, la barre accélère jusqu\'à e = V : plus de courant, plus de force. C\'est la vitesse à vide.',
            'Si on pousse la barre plus vite, e dépasse V : le courant change de sens. La barre est devenue génératrice.',
            'À toi.'])
    + sig('<b>F</b> = force de Laplace (N) · <b>e</b> = f.é.m. de mouvement (V) · <b>v₀</b> = vitesse à vide')))

# =================================================================== 4. Spire et collecteur
g = ''
# icône spire + collecteur
g += box(20, 40, 150, 120, 'b') + T(95, 60, 'une spire', 13, 'middle', fill='#cfe3f7')
g += '<rect x="30" y="80" width="22" height="60" fill="#2a2412" stroke="#8a7430"/><rect x="138" y="80" width="22" height="60" fill="#13202f" stroke="#3d6a9c"/>'
g += T(41, 115, 'N', 13, 'middle', fill='#f6e3a8') + T(149, 115, 'S', 13, 'middle', fill='#cfe3f7')
g += '<g class="spin" style="transform-origin:95px 110px"><rect x="65" y="100" width="60" height="20" fill="none" stroke="#ffa657" stroke-width="3"/></g>'
col = box(20, 190, 150, 120, 'v') + T(95, 210, 'collecteur', 13, 'middle', fill='#e4dafa')
col += '<g class="spin" style="transform-origin:95px 255px"><path d="M95,225 A30,30 0 0,1 95,285" fill="none" stroke="#f2cc60" stroke-width="7"/><path d="M95,285 A30,30 0 0,1 95,225" fill="none" stroke="#6cb6ff" stroke-width="7"/></g>'
col += '<rect x="48" y="248" width="14" height="14" fill="#9aa4b2"/><rect x="128" y="248" width="14" height="14" fill="#9aa4b2"/>' + T(95, 302, 'balais fixes', 11, 'middle', 'q')
g += grp('1-', col)
g += grp('2-', box(20, 340, 150, 100, 'g') + T(95, 375, 'plusieurs sections', 13, 'middle', fill='#d4f5dc') + T(95, 398, 'décalées autour', 13, 'middle', fill='#d4f5dc') + T(95, 421, 'du rotor', 13, 'middle', fill='#d4f5dc'))
# ondes
f1 = mapper(210, 40, 470, 120, 0, 720, -1.2, 1.2)
g += '<line x1="210" y1="100" x2="690" y2="100" class="ax"/>' + curve(f1, lambda t: math.sin(math.radians(t)), 0, 720, 200, color='o') + T(690, 50, 'tension d\'une spire : alternative', 13, 'end', 'q')
f2 = mapper(210, 190, 470, 110, 0, 720, -0.1, 1.2)
g += grp('1-', '<line x1="210" y1="290" x2="690" y2="290" class="ax"/>' + curve(f2, lambda t: abs(math.sin(math.radians(t))), 0, 720, 200, color='b') + T(690, 196, 'après le collecteur : redressée', 13, 'end', 'q'))
f3 = mapper(210, 340, 470, 100, 0, 720, -0.1, 1.2)
ssum = lambda t: sum(abs(math.sin(math.radians(t - k * 22.5))) for k in range(8)) / 5.13
g += grp('2-', '<line x1="210" y1="430" x2="690" y2="430" class="ax"/>' + curve(f3, ssum, 0, 720, 300, color='g') + T(690, 346, 'somme de 8 sections : presque continue', 13, 'end', 'q'))
right = (zone(240, card('Le problème', '<p class="small">La tension et le couple d\'une spire changent de signe à chaque demi-tour : sur une source continue, elle oscillerait au lieu de tourner.</p>', 'b', s='0-0'),
                    card('Le collecteur, redresseur mécanique', '<p class="small">Les deux lames échangent leur balai au moment où la tension de la spire s\'annule : la tension recueillie garde toujours le même signe.</p>', 'v', s='1-1'),
                    card('Conséquence clé', '<p class="small">Les courants de l\'induit gardent une répartition <b>fixe dans l\'espace</b> : champ de l\'induit sur l\'axe q, perpendiculaire au flux de l\'inducteur (axe d). Couple maximal par ampère, et flux indépendant du courant d\'induit.</p>', 'y', s='2-'))
         + zone(220, mcq('Aujourd\'hui, quel composant fait le travail du collecteur dans les moteurs sans balais ?', ['un pont de diodes ou un onduleur', 'un transformateur', 'un condensateur de filtrage', 'un rhéostat'], 0,
                         'Le collecteur commute les connexions en suivant la rotation. L\'électronique de puissance (onduleur commandé selon la position) le remplace dans les moteurs BLDC.', 3)))
S.append(slide(3, 'Spire et collecteur',
    head(CH, 'De la spire au collecteur : comment obtenir une tension continue',
         'comprendre le rôle du collecteur et pourquoi la f.é.m. de l\'induit est continue vue des balais.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Une spire qui tourne entre deux pôles : sa tension est alternative, son couple change de signe à chaque demi-tour.',
            'Le collecteur inverse les connexions au bon moment : redressement mécanique, mais la tension retombe à zéro deux fois par tour.',
            'Avec de nombreuses sections décalées et reliées en série, la somme ne garde qu\'une petite ondulation : vue des balais, E est continue.',
            'À toi.'])
    + sig('<b>BLDC</b> = <i>BrushLess Direct Current</i>, moteur sans balais · <b>axe d / axe q</b> = axe direct (flux de l\'inducteur) / en quadrature (champ de l\'induit)')))

# =================================================================== 5. E = kPhi w, T = kPhi Ia
g = ''


def chain(y, a, an, b, bn, s_, col):
    h = box(30, y, 170, 70, col) + T(115, y + 28, a, 15, 'middle') + T(115, y + 52, an, 15, 'middle', 'mono', '#f6e3a8')
    h += wire('M200,%d L268,%d' % (y + 35, y + 35), end='ahy', cls='flow')
    h += box(270, y + 5, 150, 60, 'y') + T(345, y + 32, '× kΦ', 16, 'middle', 'mono', '#f6e3a8') + T(345, y + 52, '0.1146', 13, 'middle', 'mono', '#9aa4b2')
    h += wire('M420,%d L488,%d' % (y + 35, y + 35), end='ahy', cls='flow')
    h += box(490, y, 180, 70, col) + T(580, y + 28, b, 15, 'middle') + T(580, y + 52, bn, 15, 'middle', 'mono', '#f6e3a8')
    return grp(s_, h)


g += chain(20, 'vitesse ω', '188.5 rad/s', 'f.é.m. E = kΦω', '21.60 V', '0-', 'b')
g += chain(110, 'courant Ia', '150 A', 'couple T = kΦIa', '17.19 N·m', '1-', 'g')
g += grp('2-', box(170, 200, 360, 50, 'v') + T(350, 231, 'P<tspan baseline-shift="sub" font-size="11">em</tspan> = E Ia = T ω = 3240 W', 16, 'middle', 'mono', '#e4dafa'))
# voies parallèles
vp = T(30, 290, 'Voies en parallèle entre les balais (2a voies) :', 14, fill='#cfe3f7')
for k, (title, nv, x0) in enumerate([('imbriqué : 2a = p = 4 voies', 4, 30), ('ondulé : 2a = 2 voies', 2, 380)]):
    vp += T(x0, 318, title, 13, fill='#f6e3a8')
    for j in range(nv):
        y = 335 + j * (100 / nv) + 8
        vp += '<path class="wire" d="M%d,%d H%d" stroke="%s"/>' % (x0 + 30, y, x0 + 270, y) + box(x0 + 110, y - 9, 80, 18, 'o')
    vp += '<path class="wire" d="M%d,335 V440 M%d,335 V440"/>' % (x0 + 30, x0 + 270) + T(x0 + 20, 395, '+', 18, 'end', fill='#ff8b80') + T(x0 + 280, 395, '−', 18, fill='#6cb6ff')
g += grp('3-', vp)
right = (card('Les deux équations', '<p class="mono">E = kΦω<br>T<sub>em</sub> = kΦ I<sub>a</sub><br>k = pZ/(4πa)</p><p class="small">kΦ en V·s/rad = N·m/A. k est sans unité, kΦ ne l\'est pas.</p>', 'b')
         + zone(260, card('On mesure kΦ à vide', '<p class="small">Machine entraînée, induit ouvert : kΦ = E/ω avec un voltmètre et un tachymètre. Puis on s\'en sert pour prévoir le couple : 0.1146 V par rad/s = 0.1146 N·m par ampère.</p>', 'g', s='2-3'),
                    fill('MCC-24 : p = 4, Z = 72, imbriqué (a = 2). Constante k ?', '11.46', '11.46', 'k = pZ/(4πa) = 4 × 72/(4π × 2) = 11.46. Avec kΦ = 0.1146 : Φ = 10.0 mWb par pôle.', 4, 'sans unité', 0.01, e=4),
                    fill('Même induit bobiné en ondulé simple (a = 1). k ?', '22.92', '22.92', 'Deux voies seulement : chaque voie a deux fois plus de conducteurs en série, k double (22.92). Plus de tension, deux fois moins de courant par voie.', 5, 'sans unité', 0.01)))
S.append(slide(5, 'E et T',
    head(CH, 'Une seule constante kΦ relie vitesse et f.é.m., courant et couple',
         'utiliser E = kΦω et T = kΦIa, et calculer k à partir du bobinage.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Point assigné de la MCC-24 : 1800 tr/min donnent ω = 188.5 rad/s. Multiplié par kΦ, on obtient E = 21.60 V.',
            'Le même kΦ multiplie le courant d\'induit pour donner le couple : 150 A → 17.19 N·m. Comme Bl pour la barre.',
            'Conséquence : la puissance électrique absorbée par la f.é.m. est exactement la puissance mécanique produite.',
            'La constante k dépend du bobinage : les conducteurs se répartissent en 2a voies parallèles entre les balais.',
            'À toi.',
            'Et en ondulé ?'])
    + sig('<b>Z</b> = nombre de conducteurs actifs de l\'induit · <b>a</b> = nombre de paires de voies en parallèle · <b>Φ</b> = flux par pôle (Wb) · <b>P<sub>em</sub></b> = puissance électromagnétique')))

# =================================================================== 6. Équation de l'induit et mode
g = ''
g += '<path class="wire" d="M80,80 H360 V140 M360,260 V320 H80 V260 M80,140 V80"/>'
g += box(55, 140, 50, 120, 'y') + T(80, 205, 'Va', 15, 'middle', 'mono')
g += box(180, 64, 100, 32, 'o') + T(230, 86, 'Ra = 0.016 Ω', 12, 'middle', 'mono')
g += '<circle cx="360" cy="200" r="58" fill="#211a2e" stroke="#d2a8ff" stroke-width="2"/>' + T(360, 196, 'E', 18, 'middle', 'mono', '#e4dafa') + T(360, 218, '21.60 V', 12, 'middle', 'mono', '#9aa4b2')
g += '<g data-s="0" data-e="1">' + arrow(110, 50, 190, 50, 'g', 3) + '</g><g data-s="3" data-e="3">' + arrow(110, 50, 190, 50, 'g', 3) + '</g><g data-s="2" data-e="2">' + arrow(190, 50, 110, 50, 'a', 3) + '</g>'
g += dyn(150, 36, '0=Ia = 150 A|1=Ia = 25 A|2=Ia = −37.5 A (débite 37.5 A)|3=Ia = 1500 A !', 15)
g += dyn(220, 370, '0=Va = 24 V &gt; E : MOTEUR|1=Va = 22 V &gt; E : MOTEUR (550 W absorbés)|2=Va = 21 V &lt; E : GÉNÉRATRICE (787.5 W rendus)|3=À l’arrêt : E = 0, seul Ra limite|4=Va = 23 V|5=Va = 23 V', 16, fill='#e3e6eb', cls='')
g += dyn(220, 398, '0=Ia = (24 − 21.60)/0.016|1=Ia = (22 − 21.60)/0.016|2=Ia = (21 − 21.60)/0.016 &lt; 0|3=Ia = 24/0.016 = 10 × In|4=|5=', 15)
# échelle des tensions
f = mapper(520, 40, 100, 380, 0, 1, 19.5, 25)
sc = '<line x1="560" y1="40" x2="560" y2="420" class="ax"/>'
for v in (20, 21, 22, 23, 24):
    sc += '<line x1="554" y1="%.1f" x2="566" y2="%.1f" stroke="#4a5263"/>' % (f(0, v)[1], f(0, v)[1]) + T(548, f(0, v)[1] + 4, '%d V' % v, 12, 'end', 'q')
ye = f(0, 21.6)[1]
sc += '<line x1="560" y1="%.1f" x2="690" y2="%.1f" stroke="#d2a8ff" stroke-width="2" stroke-dasharray="6 4"/>' % (ye, ye) + T(690, ye - 6, 'E = 21.60 V', 13, 'end', fill='#e4dafa')
sc += T(640, f(0, 23.5)[1], 'moteur', 14, 'middle', fill='#d4f5dc') + T(640, f(0, 20.4)[1], 'génératrice', 14, 'middle', fill='#ffd2cc')
y24, y22, y21, y23 = f(0, 24)[1], f(0, 22)[1], f(0, 21)[1], f(0, 23)[1]
sc += '<g data-pos="0=0,0|1=0,%.1f|2=0,%.1f|3=0,%.1f|4=0,%.1f"><path d="M566,%.1f l18,-9 v18 z" fill="#f2cc60"/>%s</g>' % (y22 - y24, y21 - y24, y21 - y24, y23 - y24, y24, T(588, y24 + 5, 'Va', 14, fill='#f6e3a8'))
g += sc
right = (card('Équation de l\'induit', '<p class="mono">moteur : Va = E + Ra Ia<br>génératrice : Va = E − Ra Ia</p><p class="small">En régime permanent, c\'est la comparaison de Va et E qui fixe le mode. Ra est minuscule : 1 V suffit pour changer de mode.</p>', 'b')
         + zone(260, card('Danger au démarrage', '<p class="small">E = 0 à l\'arrêt : 1500 A, dix fois le courant assigné, détruirait le collecteur. Il faut limiter le courant (diapo 12).</p>', 'r', s='3-3'),
                    fill('Même vitesse et même excitation, Va = 23 V. Courant d\'induit (A) ?', '87.5', '87.5 A', 'Ia = (23 − 21.60)/0.016 = 87.5 A, positif : moteur.', 4, 'en A', 0.01, e=4),
                    mcq('Qu\'est-ce qui décide si la MCC est moteur ou génératrice ?', ['le signe de Va − E', 'le sens du flux seulement', 'la valeur de Ra', 'le type de bobinage'], 0,
                        'Va &gt; E : le courant entre par la borne + (moteur). Va &lt; E : il sort (génératrice). La charge mécanique fixe la vitesse, donc E.', 5)))
S.append(slide(5, 'Équation de l\'induit',
    head(CH, 'Va = E + Ra Ia : un volt de différence et la machine change de mode',
         'calculer le courant d\'induit et reconnaître le mode de fonctionnement.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['L\'induit vu des balais : une f.é.m. E en série avec Ra. Vitesse et excitation fixes : E = 21.60 V.',
            'On baisse Va à 22 V : il reste 0.4 V pour pousser le courant dans Ra, soit 25 A. Toujours moteur.',
            'Va = 21 V : Va &lt; E, le courant s\'inverse. La machine renvoie de l\'énergie à la source : génératrice.',
            'Le pire cas : à l\'arrêt, E = 0. Seul Ra (16 mΩ) limite le courant.',
            'À toi.',
            'Et la règle générale.'])
    + sig('<b>Va, Ia, Ra</b> = tension, courant et résistance de l\'induit (balais compris) · <b>I<sub>n</sub></b> = courant assigné')))

# =================================================================== 7. Caractéristique à vide
tab = [(0, 0.50), (25, 7.53), (50, 12.22), (75, 15.57), (100, 18.09), (125, 20.04), (150, 21.60), (175, 22.88), (200, 23.95), (225, 24.85), (250, 25.62)]
f = mapper(70, 30, 590, 360, 0, 260, 0, 28)
g = axes(70, 30, 590, 360, 'I<tspan baseline-shift="sub" font-size="9">exc</tspan> (A)', 'E (V)', [(50, '50'), (100, '100'), (150, '150'), (200, '200'), (250, '250')], [(5, '5'), (10, '10'), (15, '15'), (20, '20'), (25, '25')], f)
for i, e in tab:
    g += '<circle cx="%.1f" cy="%.1f" r="5" fill="#e3e6eb"/>' % f(i, e)
g += grp('1-', curve(f, Ecurve, 0, 250, color='c'))
g += grp('1-', '<circle cx="%.1f" cy="%.1f" r="9" fill="none" stroke="#f2cc60" stroke-width="2"/>' % f(0, 0.5) + T(*[a + b for a, b in zip(f(0, 0.5), (14, -10))], 'rémanence 0.5 V', 13, fill='#f6e3a8'))
g += grp('2-', curve(f, lambda i: 0.5 + 0.3517 * i, 0, 72, color='g', cls='cvt') + T(*f(30, 20), 'droite d\'entrefer', 13, fill='#d4f5dc')
         + '<circle cx="%.1f" cy="%.1f" r="8" fill="#f2cc60"/>' % f(150, 21.6) + T(*[a + b for a, b in zip(f(150, 21.6), (-14, -14))], 'point assigné (150 A, 21.60 V)', 13, 'end', fill='#f6e3a8')
         + T(*f(190, 15), 'coude de saturation', 13, fill='#cfe3f7'))
g += grp('3-', curve(f, lambda i: Ecurve(i) * 1500 / 1800, 0, 250, color='o', cls='cvt') + T(*f(240, 19.0), '1500 tr/min', 13, 'end', fill='#ffa657') + T(*f(215, 26.6), '1800 tr/min', 13, fill='#6cb6ff'))
right = (card('Ce qu\'on lit', '<p class="small">Mesure : machine entraînée à vitesse constante, induit ouvert (Ia = 0, Va = E). On relève E en fonction de I<sub>exc</sub>. C\'est la courbe d\'aimantation du chapitre 3, vue par la f.é.m.</p>', 'b')
         + zone(290, card('À flux donné, E ∝ n', '<p class="mono">E₂/E₁ = n₂/n₁  (à I<sub>exc</sub> constant)</p><p class="small">Une seule courbe suffit pour toutes les vitesses.</p>', 'g', s='3-3'),
                    fill('E à 1500 tr/min avec I<sub>exc</sub> = 150 A (V) ?', '18', '18.0 V', 'E = 21.60 × 1500/1800 = 18.0 V.', 4, 'en V', 0.01, e=4),
                    mcq('On réduit I<sub>exc</sub> de 150 à 100 A (un tiers de moins). Le flux baisse d\'environ…', ['16 %', '33 %', '50 %', '0 %'], 0,
                        '18.09/21.60 = 0.837 : seulement 16 % de moins, car le point assigné est dans le coude. Le modèle linéaire (33 %) se tromperait beaucoup.', 5)))
S.append(slide(5, 'Caractéristique à vide',
    head(CH, 'La caractéristique à vide : le flux en fonction du courant d\'excitation',
         'lire rémanence, droite d\'entrefer et coude, et ramener la courbe à une autre vitesse.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Les mesures de la MCC-24 à 1800 tr/min (tableau du cours) : E en fonction du courant d\'excitation.',
            'Même à courant nul, il reste 0.5 V : le fer garde un flux rémanent.',
            'Au début, le flux suit la droite d\'entrefer (l\'air domine). Puis le fer sature : beaucoup d\'ampères pour peu de flux. Le point assigné est dans le coude.',
            'Le flux ne dépend que de I<sub>exc</sub> ; E est proportionnelle à la vitesse. À 1500 tr/min, toute la courbe est multipliée par 5/6.',
            'À toi.',
            'Conséquence pour le défluxage.'])
    + sig('<b>I<sub>exc</sub></b> = courant d\'excitation de l\'inducteur principal')))

# =================================================================== 8. Modes d'excitation


def machine(x, y):
    return '<circle cx="%d" cy="%d" r="30" fill="#211a2e" stroke="#d2a8ff" stroke-width="2"/>' % (x, y) + T(x, y + 6, 'E', 16, 'middle', 'mono', '#e4dafa')


def coil(x, y, vertical=True, n=4, col='#f2cc60'):
    h = ''
    for i in range(n):
        if vertical:
            h += '<path d="M%d,%d a10,10 0 0,1 0,20" fill="none" stroke="%s" stroke-width="2.5"/>' % (x, y + i * 20, col)
        else:
            h += '<path d="M%d,%d a10,10 0 0,1 20,0" fill="none" stroke="%s" stroke-width="2.5"/>' % (x + i * 20, y, col)
    return h


g = ''
# séparée
p = box(10, 10, 220, 300, 'b') + T(120, 34, 'Excitation séparée', 14, 'middle', fill='#cfe3f7')
p += '<path class="wire" d="M60,80 H160 V140 M160,200 V250 H60 V80"/>' + machine(160, 170) + box(40, 140, 40, 60, 'y') + T(60, 175, 'Va', 12, 'middle', 'mono')
p += coil(200, 120) + T(220, 112, 'I<tspan baseline-shift="sub" font-size="9">exc</tspan>', 12, 'end', fill='#f6e3a8') + T(120, 290, 'source séparée → flux réglable', 12, 'middle', 'q')
g += grp(0, p)
p = box(240, 10, 220, 300, 'g') + T(350, 34, 'Excitation shunt', 14, 'middle', fill='#d4f5dc')
p += '<path class="wire" d="M290,80 H420 V115 M420,195 V250 H290 V80 M380,80 V140 M380,220 V250"/>' + machine(380, 180).replace('cx="380"', 'cx="380"') + coil(415, 115, n=4, col='#7ee787')
p = box(240, 10, 220, 300, 'g') + T(350, 34, 'Excitation shunt', 14, 'middle', fill='#d4f5dc')
p += '<path class="wire" d="M280,70 H430 M280,270 H430 M280,70 V140 M280,200 V270 M360,70 V140 M360,200 V270 M430,70 V130 M430,210 V270"/>'
p += box(260, 140, 40, 60, 'y') + T(280, 175, 'V', 12, 'middle', 'mono') + machine(360, 170) + coil(430, 130, n=4, col='#7ee787')
p += T(450, 120, 'I<tspan baseline-shift="sub" font-size="9">sh</tspan>', 12, 'end', fill='#d4f5dc') + T(350, 295, 'inducteur en parallèle (fil fin)', 12, 'middle', 'q')
p += grp('3-', T(310, 60, 'I<tspan baseline-shift="sub" font-size="9">L</tspan> →', 13, fill='#f6e3a8') + T(350, 252, 'I<tspan baseline-shift="sub" font-size="9">L</tspan> = Ia + I<tspan baseline-shift="sub" font-size="9">sh</tspan>', 14, 'middle', 'mono', '#f6e3a8'))
g += grp(1, p)
p = box(470, 10, 220, 300, 'v') + T(580, 34, 'Excitation série', 14, 'middle', fill='#e4dafa')
p += '<path class="wire" d="M510,70 H530 M610,70 H640 V140 M640,200 V270 H510 V200 M510,140 V70"/>' + coil(530, 70, False, 4, '#ffa657')
p += box(490, 140, 40, 60, 'y') + T(510, 175, 'V', 12, 'middle', 'mono') + machine(640, 170) + T(570, 100, 'Rs, peu de spires', 12, 'middle', 'q') + T(580, 295, 'le courant d\'induit fait le flux', 12, 'middle', 'q')
g += grp(2, p)
g += grp('4-', T(350, 360, 'MCC-24 : 1 A dans l\'enroulement shunt (750 spires) = 75 A dans l\'inducteur principal (10 spires).', 14, 'middle', fill='#f6e3a8')
         + T(350, 386, 'Même nombre d\'ampères-tours → même flux : une seule courbe à vide sert aux trois modes.', 14, 'middle', fill='#cfe3f7'))
right = (zone(200, card('Séparée', '<p class="small">Flux réglé indépendamment, par sa propre source. Choisie pour les entraînements à vitesse variable.</p>', 'b', s='0-0'),
                    card('Shunt', '<p class="small">Même comportement que la séparée sous tension fixe : vitesse presque constante. Mais si on baisse V, le flux baisse aussi.</p>', 'g', s='1-1'),
                    card('Série', '<p class="small">Le flux grandit avec la charge : fort couple au démarrage, vitesse qui chute en charge… et emballement à vide.</p>', 'v', s='2-2'),
                    card('Piège : quel courant ?', '<p class="small">Moteur shunt : I<sub>L</sub> = Ia + I<sub>sh</sub>. Génératrice shunt : Ia = I<sub>L</sub> + I<sub>sh</sub>. Confondre I<sub>L</sub> et Ia fausse couple, pertes et rendement.</p>', 'r', s='3-'))
         + zone(250, fill('MCC-24 en shunt sur 24 V, R<sub>sh</sub> = 12 Ω. Courant équivalent dans l\'inducteur principal (A) ?', '150', '150 A',
                          'I<sub>sh</sub> = 24/12 = 2 A, qui valent 2 × 750/10 = 150 A de l\'inducteur principal : flux assigné. L\'excitation ne consomme que 48 W au lieu de 225 W.', 4, 'en A')))
S.append(slide(4, 'Modes d\'excitation',
    head(CH, 'Trois façons d\'alimenter l\'inducteur, trois comportements',
         'reconnaître les schémas séparé, shunt et série, et ne pas confondre courant de ligne et courant d\'induit.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Excitation séparée : l\'inducteur a sa propre source ; le flux ne dépend que de I<sub>exc</sub>.',
            'Excitation shunt : l\'inducteur (beaucoup de spires de fil fin) est branché en parallèle sur l\'induit.',
            'Excitation série : l\'inducteur (peu de spires, gros fil) est traversé par le courant d\'induit lui-même.',
            'En shunt, l\'ampèremètre de ligne mesure la somme des deux courants.',
            'À toi : le flux ne dépend que des ampères-tours.'])
    + sig('<b>I<sub>sh</sub>, R<sub>sh</sub></b> = courant et résistance de l\'enroulement shunt · <b>R<sub>s</sub></b> = résistance de l\'inducteur série · <b>I<sub>L</sub></b> = courant de ligne')))

# =================================================================== 9. Bilan de puissance
sc = 0.07
cols_x = [40, 200, 360, 520, 640]
top = 60
vals = [3825, 3600, 3240, 3060]
g = ''


def band(x1, h1, x2, h2, col, s_):
    return grp(s_, '<polygon points="%d,%.1f %d,%.1f %d,%.1f %d,%.1f" fill="%s" fill-opacity="0.35" stroke="%s"/>' % (x1, top, x2, top, x2, top + h2, x1, top + h1, col, col))


g += band(40, 3825 * sc, 140, 3825 * sc, '#6cb6ff', '0-')
g += T(90, 50, 'P<tspan baseline-shift="sub" font-size="10">abs</tspan> = 3825 W', 14, 'middle', fill='#cfe3f7')
g += band(140, 3825 * sc, 260, 3600 * sc, '#6cb6ff', '1-')
g += grp('1-', '<rect x="150" y="%.1f" width="40" height="%.1f" fill="#ff8b80" fill-opacity="0.4" stroke="#ff8b80"/>' % (top + 3600 * sc + 6, 225 * sc + 40) + T(170, top + 3600 * sc + 75, 'excitation 225 W', 12, 'middle', fill='#ffd2cc') + T(170, top + 3600 * sc + 92, 'R<tspan baseline-shift="sub" font-size="9">exc</tspan> I<tspan baseline-shift="sub" font-size="9">exc</tspan>²', 12, 'middle', fill='#ffd2cc'))
g += grp('1-', T(240, 50, 'Va Ia = 3600 W', 13, 'middle', fill='#cfe3f7'))
g += band(260, 3600 * sc, 400, 3240 * sc, '#d2a8ff', '2-')
g += grp('2-', '<rect x="300" y="%.1f" width="40" height="%.1f" fill="#ffa657" fill-opacity="0.4" stroke="#ffa657"/>' % (top + 3240 * sc + 6, 360 * sc + 30) + T(320, top + 3240 * sc + 70, 'Joule induit 360 W', 12, 'middle', fill='#ffa657') + T(320, top + 3240 * sc + 87, 'Ra Ia²', 12, 'middle', fill='#ffa657')
         + T(400, 50, 'P<tspan baseline-shift="sub" font-size="10">em</tspan> = E Ia = 3240 W', 13, 'middle', fill='#e4dafa'))
g += band(400, 3240 * sc, 560, 3060 * sc, '#7ee787', '3-')
g += grp('3-', '<rect x="460" y="%.1f" width="40" height="%.1f" fill="#f2cc60" fill-opacity="0.4" stroke="#f2cc60"/>' % (top + 3060 * sc + 6, 180 * sc + 26) + T(480, top + 3060 * sc + 60, 'pertes constantes 180 W', 12, 'middle', fill='#f6e3a8') + T(480, top + 3060 * sc + 77, 'fer + mécaniques', 12, 'middle', fill='#f6e3a8')
         + T(600, 50, 'P<tspan baseline-shift="sub" font-size="10">u</tspan> = 3060 W', 14, 'middle', fill='#d4f5dc') + band(560, 3060 * sc, 650, 3060 * sc, '#7ee787', '3-')
         + T(350, 440, 'η = 3060 / 3825 = 80.0 %   ·   T<tspan baseline-shift="sub" font-size="10">u</tspan> = 3060 / 188.5 = 16.23 N·m', 16, 'middle', 'mono', '#f6e3a8'))
right = (card('Le chemin de la puissance (moteur)', '<p class="mono">P<sub>abs</sub> = Va Ia + R<sub>exc</sub> I<sub>exc</sub>²<br>P<sub>em</sub> = E Ia = Va Ia − Ra Ia²<br>P<sub>u</sub> = P<sub>em</sub> − P<sub>c</sub> · η = P<sub>u</sub>/P<sub>abs</sub></p>', 'b')
         + zone(270, card('Deux essais suffisent', '<p class="small"><b>R<sub>a</sub></b> mesurée à froid (courant connu), puis corrigée en température. <b>Essai à vide</b> (Swinburne) : P<sub>c</sub> = E₀ Ia₀. Même structure qu\'au chapitre 3 : pertes constantes + pertes variables.</p>', 'g', s='3-3'),
                    fill('R<sub>a</sub> = 0.01316 Ω mesurée à 20 °C. Valeur à 75 °C (Ω) ?', '0.0160', '0.0160 Ω', 'R₂ = R₁ (235 + 75)/(235 + 20) = 0.01316 × 310/255 = 0.0160 Ω, soit 22 % de plus.', 4, 'en Ω', 0.02, e=4),
                    fill('Courant d\'induit du rendement maximal (approché), avec P<sub>c</sub> + P<sub>exc</sub> = 405 W (A) ?', '159', '159 A', 'Pertes variables = pertes constantes : Ia,opt = √(405/0.016) = 159 A. Le calcul exact donne 150 à 155 A : la courbe est très plate.', 5, 'en A', 0.02)))
S.append(slide(5, 'Bilan de puissance',
    head(CH, 'Où vont les 3825 W absorbés par la MCC-24 ?',
         'établir le bilan de puissance au point assigné et trouver le rendement maximal.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['La MCC-24 au point assigné (24 V, 150 A, excitation 150 A) absorbe 3825 W au total.',
            'L\'excitation (225 W) n\'est pas convertie : elle entretient le flux et chauffe l\'inducteur.',
            'Dans l\'induit, Ra prélève ses pertes Joule. Le reste, E Ia, est converti en puissance mécanique.',
            'Le fer du rotor et les frottements prélèvent les pertes constantes. À l\'arbre : 3060 W, η = 80 %.',
            'À toi : correction en température.',
            'Et le rendement maximal.'])
    + sig('<b>P<sub>abs</sub>, P<sub>em</sub>, P<sub>u</sub></b> = puissance absorbée, électromagnétique, utile · <b>P<sub>c</sub></b> = pertes constantes (fer + mécaniques) · <b>η</b> = rendement')))

# =================================================================== 10. Shunt et série
f = mapper(70, 30, 590, 380, 0, 45, 0, 6000)
g = axes(70, 30, 590, 380, 'T<tspan baseline-shift="sub" font-size="9">em</tspan> (N·m)', 'n (tr/min)', [(10, '10'), (17.19, '17.2'), (30, '30'), (40, '40')], [(1000, '1000'), (2000, '2000'), (3600, '3600'), (5000, '5000')], f)
g += grp('1-', curve(f, lambda t: rpm(VN / KPHI - RA / KPHI ** 2 * t), 0, 45, color='c') + T(*f(30, 2300), 'séparée / shunt', 14, fill='#6cb6ff'))
ser = []
for i in [24.4] + list(range(30, 320, 10)):
    kp = Ecurve(i) / WN
    ser.append((kp * i, rpm((VN - 0.026 * i) / kp)))
ser = [(t, n) for t, n in ser if t <= 45]
g += grp('2-', '<path class="cv" stroke="#ffa657" d="%s"/>' % path_of(f, ser) + T(*f(14, 4400), 'série', 14, fill='#ffa657'))
g += grp('3-', '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ff8b80" stroke-dasharray="6 4"/>' % (*f(0, 3600), *f(45, 3600)) + T(*f(44, 3700), 'limite mécanique 3600 tr/min', 13, 'end', fill='#ffd2cc')
         + '<circle cx="%.1f" cy="%.1f" r="7" fill="#ff8b80"/>' % f(0.955, 5690) + T(*[a + b for a, b in zip(f(0.955, 5690), (12, 4))], 'série à vide : 5690 tr/min → emballement', 13, fill='#ffd2cc'))
g += grp('1-', '<circle cx="%.1f" cy="%.1f" r="6" fill="#f2cc60"/>' % f(17.19, 1800))
right = (card('Vitesse à flux constant', '<p class="mono">ω = Va/kΦ − Ra T<sub>em</sub>/(kΦ)²</p><p class="small">Droite presque horizontale : 2000 tr/min à vide idéal, 1800 en charge assignée.</p>', 'b')
         + zone(280, card('Moteur série', '<p class="mono">kΦ ≈ c Ia → T<sub>em</sub> ≈ c Ia²</p><p class="small">Fort couple au démarrage (traction, treuils, démarreurs, moteur universel). La saturation réduit ce couple par rapport au modèle linéaire.</p>', 'v', s='2-2'),
                    card('Deux dangers', '<p class="small"><b>Série à vide</b> : courant et flux baissent ensemble, la vitesse explose. <b>Shunt qui perd son excitation</b> : en charge, il cale à 1500 A ; à vide, il s\'emballe (≈ 65 000 tr/min calculés). Jamais de fusible dans l\'excitation.</p>', 'r', s='3-3'),
                    mcq('Pourquoi ne couple-t-on jamais un moteur série à sa charge par une courroie ?', ['si elle casse, le moteur se retrouve à vide et s\'emballe', 'la courroie absorbe trop de puissance réactive', 'le couple série est trop faible', 'la courroie inverse le sens'], 0,
                        'Sans charge, le flux série s\'effondre avec le courant et la vitesse croît sans limite (5690 tr/min pour la MCC-24, 1.6 fois sa limite mécanique).', 4)))
S.append(slide(4, 'Moteurs shunt et série',
    head(CH, 'Couple-vitesse : le shunt garde sa vitesse, le série la troque contre du couple',
         'comparer les caractéristiques et repérer les deux situations dangereuses.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Vitesse en fonction du couple électromagnétique, MCC-24 sous 24 V.',
            'À flux constant (séparée ou shunt), la vitesse baisse à peine : 1989 à vide réel, 1800 tr/min au couple assigné.',
            'En série, le flux suit la charge : à faible couple, la vitesse grimpe ; à fort couple, elle chute. Couple de démarrage élevé.',
            'Zone interdite : au-dessus de 3600 tr/min. Un moteur série qui perd sa charge y arrive vite.',
            'À toi.'])
    + sig('<b>T<sub>em</sub></b> = couple électromagnétique · <b>c</b> = pente de kΦ en fonction de Ia (modèle linéaire du moteur série)')))

# =================================================================== 11. Réglage de vitesse
f = mapper(70, 40, 590, 170, 0, 3800, 0, 1.15)
g = axes(70, 40, 590, 170, 'n', 'pu', [(1800, 'n<tspan baseline-shift="sub" font-size="9">b</tspan> = 1800'), (3600, '3600')], [(1, '1')], f)
g += grp('1-', '<path class="cv" stroke="#7ee787" d="%s"/>' % path_of(f, [(0, 1), (1800, 1)]) + '<path class="cv" stroke="#ffa657" d="%s"/>' % path_of(f, [(0, 0), (1800, 1)]))
g += grp('2-', curve(f, lambda n: 1800 / n, 1800, 3600, color='g') + '<path class="cv" stroke="#ffa657" d="%s"/>' % path_of(f, [(1800, 1), (3600, 1)]))
g += T(*f(500, 1.06), 'couple max', 13, fill='#d4f5dc') + T(*f(1200, 0.52), 'puissance', 13, fill='#ffa657')
f2 = mapper(70, 270, 590, 150, 0, 3800, 0, 1.15)
g += axes(70, 270, 590, 150, 'n', 'pu', [(1800, '1800'), (3600, '3600')], [(1, '1')], f2)
g += grp('1-', '<path class="cv" stroke="#6cb6ff" d="%s"/>' % path_of(f2, [(0, 0.1), (1800, 1)]) + '<path class="cv" stroke="#d2a8ff" d="%s"/>' % path_of(f2, [(0, 1), (1800, 1)]))
g += grp('2-', '<path class="cv" stroke="#6cb6ff" d="%s"/>' % path_of(f2, [(1800, 1), (3600, 1)]) + curve(f2, lambda n: 1800 / n, 1800, 3600, color='v'))
g += T(*f2(300, 0.42), 'Va (hacheur)', 13, fill='#6cb6ff') + T(*f2(300, 1.07), 'flux Φ', 13, fill='#e4dafa')
g += grp('1-', '<rect x="%.1f" y="30" width="%.1f" height="400" fill="#7ee787" fill-opacity="0.05"/>' % (f(0, 0)[0], f(1800, 0)[0] - f(0, 0)[0]) + T(*f(900, 0.18), 'COUPLE CONSTANT', 12, 'middle', fill='#7ee787'))
g += grp('2-', '<rect x="%.1f" y="30" width="%.1f" height="400" fill="#ffa657" fill-opacity="0.05"/>' % (f(1800, 0)[0], f(3600, 0)[0] - f(1800, 0)[0]) + T(*f(2700, 0.18), 'PUISSANCE CONSTANTE', 12, 'middle', fill='#ffa657'))
right = (card('Trois leviers', '<p class="mono">ω = (Va − Ra Ia)/kΦ</p><p class="small">Va (hacheur) · résistance en série (gaspille : 45 % à 900 tr/min, réservée au démarrage) · flux Φ (défluxage).</p>', 'b')
         + zone(290, card('Hacheur', '<p class="mono">Va = α V<sub>bus</sub>, 0 ≤ α ≤ 1</p><p class="small">Interrupteurs à quelques kHz, presque sans pertes. Sous n<sub>b</sub> : flux nominal, couple assigné disponible.</p>', 'g', s='1-1'),
                    card('Défluxage', '<p class="small">Au-dessus de n<sub>b</sub>, Va est au maximum : on réduit Φ. La vitesse monte, le couple disponible baisse (P ≈ E<sub>n</sub>I<sub>n</sub>). <b>Piège</b> : à couple de charge constant, moins de flux = plus de courant. Flux trop faible → emballement.</p>', 'y', s='2-3'),
                    fill('Bus 24 V, couple assigné (Ia = 150 A), 900 tr/min. Rapport cyclique α ?', '0.55', '0.55', 'Va = kΦω + Ra In = 0.1146 × 94.25 + 2.4 = 13.2 V ; α = 13.2/24 = 0.55.', 4, 'entre 0 et 1', 0.02)))
S.append(slide(4, 'Réglage de vitesse',
    head(CH, 'Sous la vitesse de base on règle la tension, au-dessus on réduit le flux',
         'choisir le bon levier de réglage et calculer le rapport cyclique d\'un hacheur.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['La vitesse dépend de Va, de la résistance de l\'induit et du flux. Les entraînements modernes agissent sur Va et Φ.',
            'Zone à couple constant : flux nominal, le hacheur monte Va de 0 à 24 V. La vitesse suit la tension, le couple assigné reste disponible.',
            'Zone à puissance constante : Va ne peut plus monter, on réduit Φ. La vitesse augmente, le couple disponible baisse comme 1/n.',
            'Moins de flux fait accélérer, comme moins de B accélérait la barre. Il faut surveiller vitesse et courant.',
            'À toi.'])
    + sig('<b>α</b> = rapport cyclique du hacheur · <b>V<sub>bus</sub></b> = tension continue d\'alimentation du hacheur · <b>n<sub>b</sub></b> = vitesse de base · <b>pu</b> = valeur relative (1 = assigné)')))

# =================================================================== 12. Démarrage rhéostat
f = mapper(70, 50, 590, 340, 0, 2100, 0, 330)
g = axes(70, 50, 590, 340, 'n (tr/min)', 'Ia (A)', [(1000, '1000'), (1500, '1500'), (1750, '1750')], [(150, '150'), (187.5, '187.5'), (300, '300')], f)
g += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#4a5263" stroke-dasharray="4 4"/>' % (*f(0, 300), *f(2100, 300)) + '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#4a5263" stroke-dasharray="4 4"/>' % (*f(0, 150), *f(2100, 150))
segs = [(1, 0, 1000, 0.080), (2, 1000, 1500, 0.040), (3, 1500, 1750, 0.020)]
for st_, n1, n2, R in segs:
    pts = [(n, (VN - KPHI * n * 2 * math.pi / 60) / R) for n in (n1, n2)]
    jump = '' if st_ == 1 else '<path class="cv" stroke="#f2cc60" d="%s"/>' % path_of(f, [(n1, 150), (n1, 300)])
    g += grp('%d-' % st_, jump + '<path class="cv" stroke="#6cb6ff" d="%s"/>' % path_of(f, pts) + T(*[a + b for a, b in zip(f((n1 + n2) / 2, 240), (0, 0))], 'R = %.3f Ω' % R, 13, 'middle', fill='#cfe3f7'))
g += grp('4-', '<path class="cv" stroke="#f2cc60" d="%s"/>' % path_of(f, [(1750, 150), (1750, 187.5)]) + '<path class="cv" stroke="#7ee787" d="%s"/>' % path_of(f, [(1750, 187.5), (1989, 8.33)]) + T(*f(1900, 120), 'Ra seule', 13, fill='#d4f5dc'))
g += T(380, 30, 'Direct sur 24 V : Ia = 24/0.016 = 1500 A (hors du graphique !)', 14, 'middle', fill='#ffd2cc')
right = (card('Limiter le courant', '<p class="mono">I<sub>d</sub> = Va/(Ra + R<sub>dém</sub>)</p><p class="small">Courant maintenu entre I<sub>max</sub> = 300 A et I<sub>min</sub> = 150 A. À chaque cran, E ne change pas : résistances successives dans le rapport I<sub>min</sub>/I<sub>max</sub> = 0.5.</p>', 'b')
         + zone(280, card('Résultat MCC-24', '<p class="small">Résistances totales 0.080, 0.040, 0.020 Ω ; sections retirées à 1000, 1500 et 1750 tr/min ; 187.5 A au dernier cran. Toujours établir l\'excitation <b>avant</b> l\'induit.</p>', 'g', s='4-4'),
                    fill('Résistance du rhéostat au premier cran, R<sub>dém</sub> (Ω), pour 300 A au démarrage ?', '0.064', '0.064 Ω', 'Résistance totale 24/300 = 0.080 Ω, dont Ra = 0.016 Ω : R<sub>dém</sub> = 0.064 Ω.', 5, 'en Ω', 0.02)))
S.append(slide(5, 'Démarrage',
    head(CH, 'Démarrer sans détruire le collecteur : le rhéostat à crans',
         'calculer les résistances successives d\'un démarreur et les vitesses de commutation.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['À l\'arrêt, E = 0 : seul Ra limite le courant. Il faut ajouter une résistance.',
            'Cran 1 : 0.080 Ω au total, 300 A au départ. En accélérant, E monte et le courant tombe à 150 A vers 1000 tr/min.',
            'On retire une section : 0.040 Ω, le courant remonte à 300 A, puis redescend à 150 A vers 1500 tr/min.',
            'Cran 3 : 0.020 Ω, jusqu\'à 1750 tr/min.',
            'La résistance suivante (0.010 Ω) serait inférieure à Ra : on court-circuite tout. 187.5 A, puis le point de marche.',
            'À toi. (Aujourd\'hui, le hacheur fait une rampe de tension sans rien dissiper.)'])
    + sig('<b>R<sub>dém</sub></b> = résistance du rhéostat de démarrage · <b>I<sub>d</sub></b> = courant de démarrage')))

# =================================================================== 13. Freinage
g = ''
qx, qy = 150, 230
g += '<path class="ax" d="M20,%d H290 M%d,440 V20" marker-end="url(#ah)"/>' % (qy, qx)
g += T(292, qy - 8, 'T', 14, cls='q') + T(qx + 8, 30, 'n', 14, cls='q')
for (x, y, t, c) in [(220, 120, 'Q1 moteur avant', 'g'), (80, 120, 'Q2 frein avant', 'a'), (80, 340, 'Q3 moteur arrière', 'g'), (220, 340, 'Q4 frein arrière', 'a')]:
    g += box(x - 62, y - 22, 124, 44, 'g' if c == 'g' else 'r') + T(x, y + 5, t, 12, 'middle')
g += T(150, 460, 'frein : T opposé à n → génératrice', 12, 'middle', 'q')
f = mapper(370, 50, 300, 330, 0, 1900, 0, 40)
cg = axes(370, 50, 300, 330, 'n', 'T frein', [(900, '900'), (1800, '1800')], [(17.2, '17.2'), (34.4, '34.4')], f)
cg += grp('1-', '<path class="cv" stroke="#ffa657" d="%s"/>' % path_of(f, [(0, 0), (1800, 34.4)]) + T(*f(900, 12), 'rhéostatique', 12, fill='#ffa657'))
cg += grp('2-', '<path class="cv" stroke="#7ee787" d="%s"/>' % path_of(f, [(60, 17.2), (1800, 17.2)]) + T(*f(1000, 19.5), 'récupération', 12, fill='#7ee787'))
cg += grp('3-', '<path class="cv" stroke="#ff8b80" d="%s"/>' % path_of(f, [(0, 18.1), (1800, 34.4)]) + T(*f(200, 24), 'contre-courant', 12, fill='#ff8b80'))
g += cg
right = (zone(220, card('Rhéostatique', '<p class="small">Induit débranché, fermé sur une résistance : génératrice qui dissipe. Couple proportionnel à la vitesse : ne peut pas immobiliser.</p>', 'o', s='1-1'),
                    card('Récupération', '<p class="small">Convertisseur réversible : Va un peu inférieure à E, le courant s\'inverse et l\'énergie retourne au bus ou au réseau (métro MR-73). Couple maintenu jusqu\'aux faibles vitesses.</p>', 'g', s='2-2'),
                    card('Contre-courant', '<p class="small">On inverse Va avec une résistance : source et f.é.m. s\'ajoutent. Freine jusqu\'à l\'arrêt, mais tout est dissipé (13.7 kW au premier instant), et il faut couper à l\'arrêt sinon le moteur repart à l\'envers.</p>', 'r', s='3-'))
         + zone(240, card('Quatre quadrants', '<p class="small">Couple et vitesse peuvent chacun être positifs ou négatifs. Un treuil qui monte sa charge est en Q1 ; quand il la retient en descente, il est en Q4.</p>', 'b', s='0-0'),
                    fill('Freinage rhéostatique depuis 1800 tr/min (E = 21.60 V) avec 300 A au départ : R<sub>ext</sub> (Ω) ?', '0.056', '0.056 Ω', 'E = (Ra + R<sub>ext</sub>) Ia : R<sub>ext</sub> = 21.60/300 − 0.016 = 0.056 Ω. Couple initial 0.1146 × 300 = 34.4 N·m.', 4, 'en Ω', 0.02)))
S.append(slide(4, 'Freinage',
    head(CH, 'Freiner, c\'est fonctionner en génératrice : trois façons de gérer l\'énergie',
         'situer un fonctionnement dans les quatre quadrants et comparer les trois freinages.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['Plan couple-vitesse : en Q1 et Q3 la machine est motrice, en Q2 et Q4 elle freine (couple opposé à la vitesse).',
            'Freinage rhéostatique : l\'énergie cinétique chauffe une résistance. Le couple disparaît avec la vitesse.',
            'Récupération : l\'énergie retourne à la source. Le convertisseur garde le couple jusqu\'aux faibles vitesses.',
            'Contre-courant : couple jusqu\'à l\'arrêt (18.1 N·m à n = 0), au prix d\'une dissipation énorme.',
            'À toi.'])
    + sig('<b>Q1 à Q4</b> = quadrants du plan couple-vitesse · <b>R<sub>ext</sub></b> = résistance de freinage')))

# =================================================================== 14. Génératrice shunt
Esh = lambda i: 0.5 + 35.17 * 75 * i / (100 + 75 * i)
f = mapper(70, 30, 590, 380, 0, 2.4, 0, 28)
g = axes(70, 30, 590, 380, 'I<tspan baseline-shift="sub" font-size="9">sh</tspan> (A)', 'E, V (V)', [(0.5, '0.5'), (1, '1'), (1.5, '1.5'), (1.668, ''), (2, '2')], [(10, '10'), (20, '20')], f)
g += curve(f, Esh, 0, 2.4, color='c') + T(*f(2.0, 24), 'caractéristique à vide (1800 tr/min)', 13, 'end', fill='#6cb6ff')
g += grp('1-', '<path class="cv" stroke="#7ee787" d="%s"/>' % path_of(f, [(0, 0), (2.3, 27.6)]) + T(*f(2.05, 26.8), 'droite de champ V = 12 I<tspan baseline-shift="sub" font-size="9">sh</tspan>', 13, 'end', fill='#7ee787'))
pts = [(0, 0.5)]
i, e = 0.0, 0.5
for _ in range(14):
    i = e / 12
    pts.append((i, e))
    e = Esh(i)
    pts.append((i, e))
g += grp('2-', '<path fill="none" stroke="#f2cc60" stroke-width="2" d="%s"/>' % path_of(f, pts) + '<circle cx="%.1f" cy="%.1f" r="7" fill="#f2cc60"/>' % f(1.668, 20.02) + T(*[a + b for a, b in zip(f(1.668, 20.02), (-12, -12))], '20.0 V', 14, 'end', fill='#f6e3a8'))
g += grp('3-', '<path class="cvt" stroke="#ff8b80" d="%s"/>' % path_of(f, [(0, 0.5), (0.95, 0.5 + 26.4 * 0.95)]) + T(*f(0.55, 22), 'R<tspan baseline-shift="sub" font-size="9">c</tspan> = 26.4 Ω (pente à l\'origine)', 13, fill='#ffd2cc'))
right = (card('Amorçage', '<p class="small">La rémanence donne 0.5 V → un petit courant shunt → plus de flux → plus de tension… jusqu\'à l\'intersection avec la droite de champ V = R<sub>f</sub> I<sub>sh</sub>.</p>', 'b')
         + zone(290, card('Trois conditions', '<p class="small">1. un flux rémanent ; 2. un branchement qui <b>renforce</b> ce flux ; 3. R<sub>f</sub> &lt; R<sub>c</sub> (résistance critique, pente de la partie linéaire). En charge, la tension chute plus vite qu\'en excitation séparée (15.2 V contre 19.2 V sous 150 A).</p>', 'g', s='3-3'),
                    fill('Vitesse critique n<sub>c</sub> = n R<sub>f</sub>/R<sub>c</sub> (tr/min), avec R<sub>f</sub> = 12 Ω ?', '818', '818 tr/min', 'n<sub>c</sub> = 1800 × 12/26.4 = 818 tr/min : en dessous, la courbe passe sous la droite et la machine ne s\'amorce plus.', 4, 'en tr/min', 0.01, e=4),
                    mcq('La génératrice shunt reste à 0.5 V et ne s\'amorce pas. Cause possible ?', ['l\'inducteur est branché à l\'envers et détruit la rémanence', 'la vitesse est trop élevée', 'R<sub>f</sub> est trop petite', 'la charge est débranchée'], 0,
                        'Si le courant shunt s\'oppose au flux rémanent, la tension ne peut pas monter. Les autres causes : R<sub>f</sub> &gt; R<sub>c</sub> ou vitesse sous n<sub>c</sub>.', 5)))
S.append(slide(5, 'Génératrice shunt',
    head(CH, 'La génératrice shunt s\'excite elle-même, en escalier',
         'expliquer l\'amorçage, trouver la tension à vide et la vitesse critique.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['La courbe à vide de la MCC-24, exprimée en courant shunt (1 A shunt = 75 A de l\'inducteur principal).',
            'L\'enroulement shunt de 12 Ω impose V = 12 I<sub>sh</sub> : la droite de champ.',
            'Départ sur la rémanence, puis aller-retour entre la droite et la courbe : la tension monte par marches jusqu\'à l\'intersection, 20.0 V.',
            'Si R<sub>f</sub> dépassait la pente à l\'origine (26.4 Ω), la droite passerait au-dessus de la courbe : pas d\'amorçage.',
            'À toi.',
            'Et un dépannage.'])
    + sig('<b>R<sub>f</sub></b> = résistance totale du circuit shunt · <b>R<sub>c</sub></b> = résistance critique · <b>n<sub>c</sub></b> = vitesse critique')))

# =================================================================== 15. Réaction d'induit
f = mapper(40, 40, 620, 300, 0, 360, -1.3, 1.6)
g = '<line x1="40" y1="%.1f" x2="670" y2="%.1f" class="ax"/>' % (f(0, 0)[1], f(0, 0)[1]) + T(670, f(0, 0)[1] + 18, 'position le long de l\'entrefer', 12, 'end', 'q')


def bfield(t):
    tt = t % 180
    v = 1.0 if 20 <= tt <= 160 else (tt / 20 if tt < 20 else (180 - tt) / 20)
    return v if t < 180 else -v


def barm(t):
    tt = t % 180
    v = (tt - 90) / 90 * 0.6
    return v if t < 180 else -v


g += curve(f, bfield, 0, 359, 359, color='c') + T(*f(60, 1.1), 'inducteur seul', 13, 'middle', fill='#6cb6ff')
g += grp('1-', curve(f, barm, 0, 359, 359, color='o', cls='cvt') + T(*f(275, 0.75), 'induit seul (axe q)', 13, 'middle', fill='#ffa657'))
g += grp('2-', curve(f, lambda t: bfield(t) + barm(t), 0, 359, 359, color='q', cls='cvt') + T(*f(200, 1.5), 'somme sans saturation', 12, 'start', 'q'))
g += grp('3-', curve(f, lambda t: max(min(bfield(t) + barm(t), 1.22), -1.22), 0, 359, 359, color='a') + T(*f(200, 1.3), 'avec saturation : écrêtée', 13, 'start', fill='#ff8b80'))
g += grp('3-', T(350, 400, 'Le gain d\'un côté ne compense plus la perte de l\'autre : le flux total baisse.', 15, 'middle', fill='#f6e3a8') + T(350, 426, 'MCC-24 : ≈ 6 A d\'excitation « perdus » à 150 A d\'induit → kΦ − 1.6 %.', 15, 'middle', fill='#cfe3f7'))
right = (card('Réaction d\'induit', '<p class="mono">I<sub>exc,eff</sub> = I<sub>exc</sub> − ΔI<sub>RI</sub>(Ia)</p><p class="small">Le champ de l\'induit renforce une moitié de pôle et affaiblit l\'autre ; il déplace la ligne neutre.</p>', 'b')
         + zone(290, card('Commutation', '<p class="small">Sous un balai, une section est court-circuitée et son courant doit s\'inverser en quelques dizaines de µs. Sinon : étincelles, usure. Remèdes : <b>pôles de commutation</b> (sur l\'axe q, parcourus par Ia) et, sur les grosses machines, <b>enroulement de compensation</b> dans les pôles.</p>', 'g', s='4-4'),
                    mcq('En défluxage, l\'effet relatif de la réaction d\'induit…', ['augmente : 6 A pèsent plus sur 50 A que sur 150 A', 'diminue', 'disparaît', 'ne change pas'], 0, '6 A représentent 4 % de 150 A mais 12 % de 50 A : à faible flux, la réaction d\'induit et la commutation limitent la machine.', 5)))
S.append(slide(5, 'Réaction d\'induit',
    head(CH, 'Réaction d\'induit et commutation : les limites du modèle',
         'expliquer pourquoi le flux baisse un peu en charge et ce que font les pôles de commutation.')
    + '<div class="content">' + split(svg(700, 460, g), right) + '</div>'
    + caps(['L\'induction créée par l\'inducteur sous deux pôles : presque constante sous chaque pôle.',
            'Le courant d\'induit crée son propre champ, dirigé selon l\'axe des balais (axe q) : une rampe.',
            'Sans saturation, la somme est déformée mais le flux total est le même.',
            'Avec saturation (point assigné dans le coude), le renforcement est écrêté : le flux total diminue.',
            'La commutation est l\'autre limite.',
            'À toi.'])
    + sig('<b>ΔI<sub>RI</sub></b> = courant d\'excitation équivalent retiré par la réaction d\'induit')))

# =================================================================== 16. Révision : problème
en = ('<div class="card y"><div class="ct">Énoncé (inspiré de l\'exemple 6.4)</div><p class="small">La MCC-24 est branchée en <b>moteur shunt</b> sur 24 V (R<sub>sh</sub> = 12 Ω, donc flux assigné, kΦ = 0.1146 V·s/rad). R<sub>a</sub> = 0.016 Ω, couple de pertes constantes T<sub>c</sub> = 0.955 N·m. La charge demande un couple utile <b>T<sub>u</sub> = 8 N·m</b>.</p>'
      '<p class="small">Démarche : T<sub>em</sub> = T<sub>u</sub> + T<sub>c</sub> → Ia = T<sub>em</sub>/kΦ → E = Va − Ra Ia → ω = E/kΦ → I<sub>L</sub> = Ia + I<sub>sh</sub> → η = T<sub>u</sub> ω/(Va I<sub>L</sub>).</p></div>')
qs = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">'
      + fill('a) Courant d\'induit Ia (A) ?', '78.2', '78.2 A', 'T<sub>em</sub> = 8 + 0.955 = 8.955 N·m ; Ia = 8.955/0.1146 = 78.1 A.', 0, 'en A', 0.01)
      + fill('b) Vitesse n (tr/min) ?', '1896', '1896 tr/min', 'E = 24 − 0.016 × 78.1 = 22.75 V ; ω = 22.75/0.1146 = 198.5 rad/s, soit 1896 tr/min.', 0, 'en tr/min', 0.005)
      + fill('c) Courant de ligne I<sub>L</sub> (A) ?', '80.2', '80.2 A', 'I<sub>sh</sub> = 24/12 = 2 A ; I<sub>L</sub> = 78.1 + 2 = 80.1 A (piège : pas Ia).', 0, 'en A', 0.01)
      + fill('d) Rendement η (%) ?', '82.6', '82.6 %', 'P<sub>u</sub> = 8 × 198.5 = 1588 W ; P<sub>abs</sub> = 24 × 80.1 = 1923 W ; η = 82.6 %.', 0, 'en %', 0.01)
      + '</div>')
S.append(slide(0, 'Révision : problème',
    head('Révision · ' + CH, 'Un problème complet : la MCC-24 en moteur shunt',
         'enchaîner couple → courant → f.é.m. → vitesse → rendement, comme dans un problème d\'examen.')
    + '<div class="content">' + en + qs + '</div>' + sig('<b>T<sub>u</sub>, T<sub>c</sub></b> = couple utile, couple des pertes constantes')))

# =================================================================== 17. Feuille de notes
cols = [('Lois et constantes', '<p class="mono">F = BIl · e = Blv<br>θe = (p/2)θm · ω = 2πn/60<br>E = kΦω · T<sub>em</sub> = kΦIa<br>k = pZ/(4πa) (imbriqué 2a = p, ondulé 2a = 2)<br>P<sub>em</sub> = E Ia = T<sub>em</sub> ω</p>', 'b'),
        ('Induit et mode', '<p class="mono">moteur : Va = E + Ra Ia<br>génératrice : Va = E − Ra Ia<br>Va &gt; E moteur · Va &lt; E génératrice<br>E₂/E₁ = n₂/n₁ (I<sub>exc</sub> cst)</p>', 'g'),
        ('Bilan', '<p class="mono">P<sub>abs</sub> = Va Ia + R<sub>exc</sub> I<sub>exc</sub>²<br>P<sub>u</sub> = E Ia − P<sub>c</sub> · η = P<sub>u</sub>/P<sub>abs</sub><br>R₂ = R₁(235 + θ₂)/(235 + θ₁)<br>Swinburne : P<sub>c</sub> = E₀ Ia₀<br>Ia,opt = √((P<sub>c</sub> + P<sub>exc</sub>)/Ra)</p>', 'y'),
        ('Moteurs', '<p class="mono">ω = Va/kΦ − Ra T/(kΦ)²<br>série : T ≈ c Ia²<br>shunt : I<sub>L</sub> = Ia + I<sub>sh</sub></p><p class="small">Jamais : série à vide, excitation coupée en marche.</p>', 'v'),
        ('Réglage, démarrage, freinage', '<p class="mono">Va = α V<sub>bus</sub><br>n ≤ n<sub>b</sub> : T<sub>max</sub> = kΦ<sub>n</sub> I<sub>n</sub><br>n &gt; n<sub>b</sub> : P<sub>max</sub> ≈ E<sub>n</sub> I<sub>n</sub><br>I<sub>d</sub> = Va/(Ra + R<sub>dém</sub>), crans × I<sub>min</sub>/I<sub>max</sub><br>rhéo : E = (Ra + R<sub>ext</sub>) Ia</p>', 'o'),
        ('Génératrice shunt', '<p class="mono">V = R<sub>f</sub> I<sub>sh</sub> (droite de champ)<br>R<sub>f</sub> &lt; R<sub>c</sub> · n<sub>c</sub> = n R<sub>f</sub>/R<sub>c</sub><br>génér. shunt : Ia = I<sub>L</sub> + I<sub>sh</sub><br>ΔV = (V₀ − V<sub>n</sub>)/V<sub>n</sub></p>', 'r')]
S.append(feuille('Machine à courant continu : les relations à recopier', cols))

# =================================================================== 18. Lexique
S.append(lexique([('α', 'rapport cyclique du hacheur'), ('a', 'nombre de paires de voies en parallèle de l\'induit'), ('axe d / q', 'axe direct (flux inducteur) / en quadrature (champ d\'induit)'),
                  ('BLDC', 'BrushLess Direct Current : moteur sans balais'), ('E', 'force électromotrice de l\'induit'), ('f.é.m.', 'force électromotrice'),
                  ('I<sub>exc</sub>, I<sub>sh</sub>', 'courant d\'excitation principal, courant shunt'), ('I<sub>L</sub>', 'courant de ligne aux bornes'), ('k, kΦ', 'constante de bobinage (sans unité), constante de f.é.m. et de couple'),
                  ('MCC', 'machine à courant continu'), ('n<sub>b</sub>, n<sub>c</sub>', 'vitesse de base, vitesse critique'), ('P<sub>c</sub>', 'pertes constantes : fer + mécaniques'),
                  ('P<sub>em</sub>', 'puissance électromagnétique E Ia'), ('pu', 'valeur relative (rapportée à l\'assigné)'), ('Q1 à Q4', 'quadrants du plan couple-vitesse'),
                  ('R<sub>a</sub>', 'résistance d\'induit, balais compris'), ('R<sub>c</sub>, R<sub>f</sub>', 'résistance critique, résistance du circuit shunt'), ('Z', 'nombre de conducteurs actifs de l\'induit')]))

ecrire(OUT, 'ELE3400 – Diaporama 6 : machine à courant continu', 'Ch. 6 · Machine à courant continu', S)
