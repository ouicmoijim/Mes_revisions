#!/usr/bin/env python3
"""Construit « exercices/examen_formatif_final_corrige.html » : l'examen formatif du prof, recopié, avec corrigé intégré."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doc_commun import *  # noqa

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'exercices', 'examen_formatif_final_corrige.html')
N3 = '../notes%20de%20cours/notes_ch3_transformateur_monophase.html'
N4 = '../notes%20de%20cours/notes_ch4_triphase_equilibre.html'
N5 = '../notes%20de%20cours/notes_ch5_triphase_desequilibre.html'
N7 = '../notes%20de%20cours/notes_ch7_machine_asynchrone.html'
N8 = '../notes%20de%20cours/notes_ch8_transformateurs_triphases.html'

SIG = {
    'HT': 'haute tension', 'BT': 'basse tension', 'FP': 'facteur de puissance : P/S, entre 0 et 1',
    'AR': 'arrière : le courant est en retard sur la tension (charge inductive, Q &gt; 0)',
    'AV': 'avant : le courant est en avance sur la tension (charge capacitive, Q &lt; 0)',
}


def s(k):
    return vt(k, SIG[k])


def ang_tol(a):
    return round(max(0.01, 0.6 / abs(a)), 4) if a else 1


def fld(label, ans, tol=0.01, show=None):
    return (label, ans, tol, show)


def sq(sid, titre, pts, enonce, fields, corrige, why, revoir, claude=False, work=True):
    f = ''
    if fields:
        f = '<div class="fields">' + ''.join(
            '<span>%s</span><span><input class="ans" data-ans="%s" data-tol="%s"%s></span>' % (l, a, t, (' data-show="%s"' % sh) if sh else '')
            for l, a, t, sh in fields) + '</div>'
    w = '<textarea class="work" placeholder="Ta démarche (sauvegardée dans le navigateur)"></textarea>' if work else ''
    rv = '<div class="revoir"><b>Pour revoir cette matière :</b> ' + ' · '.join('<a href="%s" target="_blank">%s</a>' % (h, t) for t, h in revoir) + '</div>'
    return ('<div class="sq" id="%s" data-pts="%s"%s>\n<h4>%s <span class="pts">[%s points]</span></h4>\n%s\n%s%s\n'
            '<details class="sol"><summary>Corrigé</summary>%s</details>\n<details class="wh"><summary>Explication de la démarche</summary>%s</details>\n%s\n</div>\n'
            % (sid, pts, ' data-claude="1"' if claude else '', titre, pts, enonce, f, w, corrige, why, rv))


def prob(pid, titre, chap, pts, minutes, enonce, fig, cap, donnees, bareme):
    b = ''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s points</td></tr>' % x for x in bareme)
    return ('<div class="prob"><h2 id="%s">Problème %s · %s</h2><div class="meta">%s · <b>%s points</b> · durée conseillée <b>%d min</b></div></div>\n'
            '<div class="timer" data-min="%d"></div>\n%s\n<div class="fig">%s<div class="cap">%s</div></div>\n<div class="data">%s</div>\n'
            '<table class="bareme"><tr><th colspan="3">Barème du problème %s</th></tr>%s</table>\n'
            % (pid.lower(), pid, titre, chap, pts, minutes, minutes, enonce, fig, cap, donnees, pid, b))


def T(x, y, t, size=13, anchor='middle', fill='#e3e6eb', weight=''):
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s" fill="%s"%s style="font-family:system-ui,sans-serif">%s</text>' % (
        x, y, size, anchor, fill, (' font-weight="%s"' % weight) if weight else '', t)


def coil(x, y, n=4, r=7, col='#e3e6eb', vertical=False):
    h = ''
    for i in range(n):
        if vertical:
            h += '<path d="M%d,%d a%d,%d 0 0,1 0,%d" fill="none" stroke="%s" stroke-width="2"/>' % (x, y + 2 * r * i, r, r, 2 * r, col)
        else:
            h += '<path d="M%d,%d a%d,%d 0 0,1 %d,0" fill="none" stroke="%s" stroke-width="2"/>' % (x + 2 * r * i, y, r, r, 2 * r, col)
    return h


def res(x, y, w=40, col='#e3e6eb', vertical=False):
    pts = []
    n = 6
    for i in range(n + 1):
        if vertical:
            pts.append('%s,%s' % (x + (0 if i in (0, n) else (6 if i % 2 else -6)), y + w * i / n))
        else:
            pts.append('%s,%s' % (x + w * i / n, y + (0 if i in (0, n) else (6 if i % 2 else -6))))
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>' % (' '.join(pts), col)


W = 'stroke="#c9d1d9" stroke-width="2" fill="none"'

# ---------- Figure P1 ----------
f1 = '<svg viewBox="0 0 760 250" width="760">'
f1 += '<rect x="20" y="70" width="110" height="60" rx="8" fill="#13202f" stroke="#6cb6ff"/>' + T(75, 96, 'Réseau', 14, fill='#cfe3f7', weight='600') + T(75, 116, 'V<tspan baseline-shift="sub" font-size="9">Ls</tspan> = ?', 13)
f1 += '<path d="M130,100 H185 M245,100 H285 M355,100 H420" %s/>' % W
f1 += '<rect x="185" y="86" width="60" height="28" rx="4" fill="#2a1d10" stroke="#ffa657"/>' + T(215, 105, 'Z<tspan baseline-shift="sub" font-size="9">ℓ</tspan>', 13) + T(215, 76, '4 + j5 Ω par phase', 11, fill='#9aa4b2')
f1 += '<circle cx="307" cy="100" r="20" fill="none" stroke="#d2a8ff" stroke-width="2"/><circle cx="333" cy="100" r="20" fill="none" stroke="#d2a8ff" stroke-width="2"/>'
f1 += T(320, 60, 'Banc Dy', 14, fill='#e4dafa', weight='600') + T(290, 135, 'HT', 11, fill='#9aa4b2') + T(350, 135, 'BT', 11, fill='#9aa4b2') + T(320, 152, '3 unités de 25 kVA', 11, fill='#9aa4b2') + T(320, 166, '2 400 V/347 V', 11, fill='#9aa4b2')
f1 += T(200, 130, 'I<tspan baseline-shift="sub" font-size="9">L1</tspan> →', 12, fill='#ff8b80') + T(395, 125, 'I<tspan baseline-shift="sub" font-size="9">L2</tspan> →', 12, fill='#ff8b80')
f1 += '<line x1="420" y1="100" x2="740" y2="100" stroke="#e3e6eb" stroke-width="5"/>' + T(680, 88, 'Barre BT de l\'atelier', 12, fill='#cfe3f7', weight='600')
for x, lab, l1, l2, c in [(480, 'Y', 'Charge en étoile', 'Z<tspan baseline-shift="sub" font-size="9">Y</tspan> = 16 + j12 Ω', '#f2cc60'), (590, 'Δ', 'Charge en triangle', 'Z<tspan baseline-shift="sub" font-size="9">Δ</tspan> = 30 − j40 Ω', '#7ee787'), (700, 'M', 'Moteur', '25 kVA, FP 0.80 AR', '#6cb6ff')]:
    f1 += '<path d="M%d,100 V160" %s/>' % (x, W)
    f1 += ('<circle cx="%d" cy="180" r="20" fill="#16263a" stroke="%s" stroke-width="2"/>' % (x, c) if lab == 'M' else '<rect x="%d" y="160" width="40" height="40" fill="#1a1d24" stroke="%s" stroke-width="2"/>' % (x - 20, c))
    f1 += T(x, 186, lab, 15, fill=c, weight='700') + T(x, 222, l1, 11, fill=c) + T(x, 238, l2, 11, fill='#9aa4b2')
f1 += '</svg>'

# ---------- Figure P2 ----------
f2 = '<svg viewBox="0 0 640 300" width="640">'
srcs = [(70, 'V̄<tspan baseline-shift="sub" font-size="9">a</tspan>'), (150, 'V̄<tspan baseline-shift="sub" font-size="9">b</tspan>'), (230, 'V̄<tspan baseline-shift="sub" font-size="9">c</tspan>')]
f2 += T(90, 30, 'Source (étoile)', 13, fill='#cfe3f7', weight='600') + T(520, 30, 'Charge (étoile)', 13, fill='#cfe3f7', weight='600')
for i, (y, lab) in enumerate(srcs):
    f2 += '<circle cx="100" cy="%d" r="16" fill="none" stroke="#6cb6ff" stroke-width="2"/>' % y + T(100, y + 5, '~', 16, fill='#cfe3f7') + T(70, y + 5, lab, 13, 'end')
    f2 += '<path d="M116,%d H440" %s/>' % (y, W)
    f2 += '<rect x="440" y="%d" width="80" height="26" rx="4" fill="#1a1d24" stroke="#f2cc60"/>' % (y - 13)
    f2 += T(480, y + 5, ['Z<tspan baseline-shift="sub" font-size="9">a</tspan> = 10', 'Z<tspan baseline-shift="sub" font-size="9">b</tspan> = 8 + j6', 'Z<tspan baseline-shift="sub" font-size="9">c</tspan> = 6 − j8'][i], 12)
    f2 += '<path d="M520,%d H560" %s/>' % (y, W)
    f2 += T(300, y - 6, ['I<tspan baseline-shift="sub" font-size="9">a</tspan> →', 'I<tspan baseline-shift="sub" font-size="9">b</tspan> →', 'I<tspan baseline-shift="sub" font-size="9">c</tspan> →'][i], 12, fill='#ff8b80')
f2 += '<path d="M560,70 V230 M60,70 V230" %s/>' % W
f2 += '<path d="M60,70 H84 M60,150 H84 M60,230 H84" %s/>' % W
f2 += '<circle cx="60" cy="270" r="4" fill="#e3e6eb"/>' + T(46, 274, 'N', 13, 'end') + '<path d="M60,230 V270" %s/>' % W
f2 += '<circle cx="560" cy="270" r="4" fill="#e3e6eb"/>' + T(574, 274, 'n', 13, 'start') + '<path d="M560,230 V270" %s/>' % W
f2 += '<path d="M60,270 H290 M330,270 H560" %s/><line x1="290" y1="270" x2="325" y2="255" stroke="#ff8b80" stroke-width="2.5"/>' % W + T(310, 250, 'K', 13, fill='#ff8b80', weight='700') + T(420, 288, 'neutre (impédance négligeable)', 11, fill='#9aa4b2')
f2 += '</svg>'

# ---------- Figure P3 ----------
f3 = '<svg viewBox="0 0 640 230" width="640">'
f3 += '<path d="M40,50 H240 M300,50 H360 M440,50 H600 M40,190 H600" %s/>' % W
f3 += '<circle cx="40" cy="50" r="4" fill="#e3e6eb"/><circle cx="40" cy="190" r="4" fill="#e3e6eb"/><circle cx="600" cy="50" r="4" fill="#e3e6eb"/><circle cx="600" cy="190" r="4" fill="#e3e6eb"/>'
f3 += T(28, 125, 'V̄<tspan baseline-shift="sub" font-size="9">1</tspan>', 14, 'end') + T(612, 125, 'V̄<tspan baseline-shift="sub" font-size="9">2</tspan>\' = m V̄<tspan baseline-shift="sub" font-size="9">2</tspan>', 13, 'start')
f3 += '<path d="M100,50 V95 M100,145 V190 M170,50 V95 M170,151 V190" %s/>' % W + res(100, 95, 50, '#ffa657', True) + coil(170, 95, 4, 7, '#d2a8ff', True)
f3 += T(84, 125, 'R<tspan baseline-shift="sub" font-size="9">fe</tspan>\'', 12, 'end', '#ffa657') + T(186, 125, 'jX<tspan baseline-shift="sub" font-size="9">m</tspan>\'', 12, 'start', '#d2a8ff')
f3 += res(250, 50, 50, '#f2cc60') + T(275, 34, 'R<tspan baseline-shift="sub" font-size="9">éq</tspan>', 12, fill='#f2cc60')
f3 += coil(360, 50, 5, 8, '#6cb6ff') + T(400, 34, 'jX<tspan baseline-shift="sub" font-size="9">éq</tspan>', 12, fill='#6cb6ff')
f3 += T(530, 40, 'Ī<tspan baseline-shift="sub" font-size="9">2</tspan>\' →', 12, fill='#ff8b80') + T(70, 40, 'Ī<tspan baseline-shift="sub" font-size="9">1</tspan> →', 12, fill='#ff8b80')
f3 += '<rect x="520" y="95" width="40" height="60" fill="#1a1d24" stroke="#7ee787"/>' + T(540, 130, 'charge', 10, fill='#7ee787') + '<path d="M540,50 V95 M540,155 V190" %s/>' % W
f3 += T(320, 218, 'paramètres ramenés au primaire (HT)', 11, fill='#9aa4b2') + '</svg>'

# ---------- Figure P4 ----------
f4 = '<svg viewBox="0 0 640 230" width="640">'
f4 += '<path d="M40,50 H300 M360,50 H420 M500,50 H560 V85 M560,155 V190 H40" %s/>' % W
f4 += '<circle cx="40" cy="50" r="4" fill="#e3e6eb"/><circle cx="40" cy="190" r="4" fill="#e3e6eb"/>' + T(28, 125, 'V̄', 15, 'end') + T(28, 45, '+', 13, 'end') + T(28, 200, '−', 13, 'end')
f4 += '<path d="M130,50 V95 M130,151 V190" %s/>' % W + coil(130, 95, 4, 7, '#d2a8ff', True) + T(148, 125, 'jX<tspan baseline-shift="sub" font-size="9">m</tspan>', 12, 'start', '#d2a8ff')
f4 += res(305, 50, 50, '#f2cc60') + T(330, 34, 'R<tspan baseline-shift="sub" font-size="9">1</tspan>', 12, fill='#f2cc60')
f4 += coil(420, 50, 5, 8, '#6cb6ff') + T(460, 34, 'jX<tspan baseline-shift="sub" font-size="9">eq</tspan>', 12, fill='#6cb6ff')
f4 += res(560, 85, 70, '#7ee787', True) + '<line x1="540" y1="150" x2="582" y2="92" stroke="#7ee787" stroke-width="1.5"/>' + T(590, 125, 'R<tspan baseline-shift="sub" font-size="9">2</tspan>\'/s', 13, 'start', '#7ee787')
f4 += T(70, 40, 'Ī<tspan baseline-shift="sub" font-size="9">L</tspan> →', 12, fill='#ff8b80') + T(220, 40, 'Ī<tspan baseline-shift="sub" font-size="9">2</tspan>\' →', 12, fill='#ff8b80')
f4 += T(320, 218, 'V = V<tspan baseline-shift="sub" font-size="9">L</tspan>/√3 ; les pertes fer et mécaniques sont comptées à part', 11, fill='#9aa4b2') + '</svg>'


# ---------- Figure P5 (recopie fidèle du raccordement) ----------
def p5(case, x0, y0):
    s_ = 0.62
    def P(x, y):
        return '%.1f,%.1f' % (x0 + x * s_, y0 + y * s_)
    def line(*pts):
        return '<polyline points="%s" %s/>' % (' '.join(P(x, y) for x, y in pts), W)
    def dot(x, y, r=7):
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#e3e6eb"/>' % (x0 + x * s_, y0 + y * s_, r * s_ * 1.3)
    def small(x, y):
        return '<circle cx="%.1f" cy="%.1f" r="3" fill="#e3e6eb"/>' % (x0 + x * s_, y0 + y * s_)
    rows = [128, 250, 372] if case == 1 else [123, 245, 366]
    h = '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#e3e6eb" stroke-width="3"/>' % (x0 + 395 * s_, y0 + (rows[0] - 90) * s_, 170 * s_, (rows[2] - rows[0] + 180) * s_)
    for i, y in enumerate(rows):
        # HT : bobine de 145 à 240, point marqué à droite
        h += '<g transform="translate(%.1f,%.1f) scale(%.2f)">%s</g>' % (x0 + 145 * s_, y0 + y * s_, s_, coil(0, 0, 4, 12, '#6cb6ff'))
        h += line((240, y), (395, y)) + small(322, y) + small(395, y) + dot(272, y - 28)
        h += T(x0 + 418 * s_, y0 + y * s_ + 6, 'ABC'[i], 15, 'start')
        # BT : bobine de 715 à 815, point marqué à gauche
        h += '<g transform="translate(%.1f,%.1f) scale(%.2f)">%s</g>' % (x0 + 715 * s_, y0 + y * s_, s_, coil(0, 0, 4, 12.5, '#d2a8ff'))
        h += T(x0 + 543 * s_, y0 + y * s_ + 6, 'cab'[i], 15, 'end') + small(565, y) + dot(682, y - 28)
    if case == 1:
        h += line((103, rows[0]), (103, rows[2]))
        for y in rows:
            h += line((103, y), (145, y)) + line((565, y), (715, y)) + small(637, y)
        h += small(103, rows[1])
        h += line((815, 128), (855, 128), (855, 190), (637, 190), (637, 250))
        h += line((815, 250), (855, 250), (855, 310), (637, 310), (637, 372))
        h += line((815, 372), (900, 372), (900, 68), (637, 68), (637, 128))
    else:
        h += line((145, 123), (60, 123), (60, 428), (322, 428), (322, 366))
        h += line((145, 245), (103, 245), (103, 185), (322, 185), (322, 123))
        h += line((145, 366), (103, 366), (103, 305), (322, 305), (322, 245))
        h += line((637, 123), (637, 366))
        for y, yt in [(123, 78), (245, 200), (366, 322)]:
            h += line((637, y), (715, y)) + small(637, y)
            h += line((815, y), (900, y), (900, yt), (590, yt), (590, y), (565, y))
    return h


f5 = ('<svg viewBox="0 0 600 640" width="600">' + T(30, 40, '1er cas', 16, 'start', weight='700') + p5(1, 0, 20)
      + '<line x1="20" y1="318" x2="580" y2="318" stroke="#30363d" stroke-dasharray="4 4"/>'
      + T(30, 345, '2e cas', 16, 'start', weight='700') + p5(2, 0, 320))
f5 += T(300, 630, 'A, B, C : bornes HT · a, b, c : bornes BT · même rangée = même colonne · • = borne marquée', 11, fill='#9aa4b2') + '</svg>'

# =================================================================== CONTENU
B = []
B.append('<h1>Examen formatif de l\'examen final · corrigé intégré</h1>')
B.append('<div class="byline">ELE3400 · Électrotechnique · Polytechnique Montréal · professeur Alex Mouapi · automne 2026 · recopié et corrigé pour la révision</div>')
B.append(VTNOTE)
B.append('''<div class="cover"><table>
<tr><td>Examen officiel</td><td>samedi 19 décembre 2026, 13 h 30 · durée 2 h 30 (150 min)</td></tr>
<tr><td>Documentation</td><td>une feuille de notes personnelles recto verso (format A4), <b>sans exemple ni exercice résolu</b> · un aide-mémoire accompagne le cahier</td></tr>
<tr><td>Calculatrice</td><td>non programmable (AEP) · appareils électroniques personnels interdits</td></tr>
<tr><td>Matière</td><td>transformateur monophasé (ch. 3) et chapitres 4, 5, 7 et 8 · 5 problèmes</td></tr>
<tr><td>Pondération</td><td>0 % (examen formatif, non noté)</td></tr>
</table></div>''')
B.append('''<div class="box key"><strong>Directives particulières (recopiées)</strong>
<ul style="margin:4px 0">
<li>Lorsque cela s'applique, conserve <b>trois (03) chiffres après la virgule</b> dans tous tes calculs.</li>
<li>Précise toujours l'unité et, le cas échéant, le sens ''' + s('AR') + ''' ou ''' + s('AV') + '''.</li>
<li>Les durées conseillées totalisent 135 minutes : réserve 15 minutes pour lire l'ensemble du questionnaire et vérifier tes résultats.</li>
</ul></div>''')
B.append('''<div class="box tip"><strong>Comment utiliser ce document</strong>
Fais chaque problème avec son chrono, en écrivant ta démarche dans la case prévue, puis entre tes résultats numériques dans les cases (le point ou la virgule sont acceptés, à environ 1 % près ; pour un angle, environ ±0.5°). « Vérifier mes cases » corrige, ajoute tes points au compteur du haut et ouvre le corrigé. Si tu manques de temps, ouvre le corrigé tout de suite : chaque numéro a sa solution détaillée, l'explication de la démarche et des liens vers la bonne section des notes de cours. « Exporter mes réponses » produit un bilan à coller dans une conversation avec Claude.</div>''')
B.append('''<table class="bareme"><tr><th>Problème</th><th>Thème</th><th>Points</th></tr>
<tr><td><a href="#p1">P1</a></td><td>Atelier alimenté par une ligne et un banc de transformateurs (ch. 4 et 8) · 35 min</td><td>25</td></tr>
<tr><td><a href="#p2">P2</a></td><td>Charge déséquilibrée et rupture du neutre (ch. 5) · 25 min</td><td>20</td></tr>
<tr><td><a href="#p3">P3</a></td><td>Transformateur monophasé d'un poste de distribution (ch. 3) · 25 min</td><td>20</td></tr>
<tr><td><a href="#p4">P4</a></td><td>Moteur asynchrone d'une pompe (ch. 7) · 35 min</td><td>25</td></tr>
<tr><td><a href="#p5">P5</a></td><td>Couplage et indice horaire de deux transformateurs triphasés (ch. 8) · 15 min</td><td>10</td></tr>
<tr><td colspan="2"><b>Total</b></td><td><b>100</b></td></tr></table>''')
B.append('<div class="timer" data-min="150"></div><p class="small" style="color:var(--quiet)">Chrono de l\'examen complet (150 min).</p>')
B.append('<textarea id="exportbox" readonly></textarea>')

# ------------------------------------------------------------------ P1
B.append(prob('P1', 'Atelier alimenté par une ligne et un banc de transformateurs', 'Ch. 4 et 8 · circuits triphasés et transformateurs triphasés', 25, 35,
    '<p>Un atelier est alimenté par le réseau à travers une ligne triphasée, puis par un banc de trois transformateurs monophasés identiques (Figure P1). Les enroulements ' + s('HT') + ' du banc sont couplés en triangle et les enroulements ' + s('BT') + ' en étoile (banc Dy). Le banc est supposé idéal pour le passage des tensions, des courants et des puissances ; ses pertes ne servent qu\'au calcul de son rendement (P1.e).</p>'
    '<p>L\'atelier comprend trois charges triphasées équilibrées raccordées à la barre BT. La tension de ligne de cette barre est maintenue à sa valeur assignée.</p>',
    f1, 'Figure P1 : alimentation de l\'atelier (schéma unifilaire : chaque trait représente les trois phases).',
    '<p>Chaque unité : 2 400 V/347 V, 25 kVA, 60 Hz ; pertes par unité : P<sub>0</sub> = 120 W à vide et P<sub>cc</sub> = 420 W en charge au courant assigné</p>'
    '<p>Ligne d\'alimentation HT : Z̄<sub>ℓ</sub> = 4 + j5 Ω par phase</p><p>Charge en étoile : Z̄<sub>Y</sub> = 16 + j12 Ω par phase ; charge en triangle : Z̄<sub>Δ</sub> = 30 − j40 Ω par phase</p>'
    '<p>Moteur : 25 kVA absorbés, ' + s('FP') + ' = 0.80 AR</p>',
    [('P1.a', 'Tensions HT et BT, rapports m et m<sub>g</sub>, puissance du banc', 4), ('P1.b', 'Puissances P et Q de chacune des trois charges', 5),
     ('P1.c', 'Bilan de l\'atelier, FP et taux de charge du banc', 4), ('P1.d', 'Courants de ligne BT et HT, courants d\'enroulement', 4),
     ('P1.e', 'Pertes et rendement du banc', 3), ('P1.f', 'Ligne et tension de la source (méthode de Boucherot)', 5)]))

B.append(sq('p1a', 'P1.a) Tensions, rapports et puissance du banc', 4,
    '<p>Déterminer les tensions de ligne assignées du banc côté HT et côté BT et la tension aux bornes d\'un enroulement de chaque côté. Calculer le rapport de transformation par colonne m, le rapport global m<sub>g</sub> et la puissance assignée S<sub>n</sub> du banc.</p>',
    [fld('V<sub>L1</sub> (V)', '2400'), fld('V<sub>L2</sub> (V)', '601.0'), fld('m', '6.916'), fld('m<sub>g</sub>', '3.993'), fld('S<sub>n</sub> (kVA)', '75')],
    '<p><b>Côté HT, triangle</b> : chaque enroulement est entre deux lignes, il supporte la tension de ligne. V<sub>enr,1</sub> = 2 400 V, donc <b>V<sub>L1</sub> = 2 400 V</b>.</p>'
    '<p><b>Côté BT, étoile</b> : chaque enroulement est entre une ligne et le neutre. V<sub>enr,2</sub> = 347 V, donc <b>V<sub>L2</sub> = √3 × 347 = 601.022 V</b> (la tension normalisée de 600 V).</p>'
    '<span class="eq">m = V<sub>enr,1</sub>/V<sub>enr,2</sub> = 2 400/347 = 6.916\nm<sub>g</sub> = V<sub>L1</sub>/V<sub>L2</sub> = 2 400/601.022 = 3.993 = m/√3   (Dy)\nS<sub>n</sub> = 3 × 25 = 75 kVA</span>'
    '<div class="res">V<sub>L1</sub> = 2 400 V (enroulement 2 400 V) ; V<sub>L2</sub> = 601.0 V (enroulement 347 V) ; m = 6.916 ; m<sub>g</sub> = 3.993 ; S<sub>n</sub> = 75 kVA.</div>',
    '<p>La plaque d\'une <b>unité</b> donne des grandeurs d\'<b>enroulement</b>. On remonte aux grandeurs de ligne par le couplage : le triangle ne change pas la tension, l\'étoile la multiplie par √3. Le rapport global n\'est égal au rapport des spires que si les deux côtés ont le même couplage ; ici Dy, donc m<sub>g</sub> = m/√3. Enfin, la puissance d\'un banc est la somme des trois unités.</p>',
    [('Notes 8 · banc et plaque', N8 + '#s1'), ('Notes 8 · m et m<sub>g</sub>', N8 + '#s2')]))

B.append(sq('p1b', 'P1.b) Puissances de chaque charge', 5,
    '<p>Calculer les puissances active et réactive absorbées par chacune des trois charges de l\'atelier, en respectant le signe de la puissance réactive.</p>',
    [fld('P<sub>Y</sub> (kW)', '14.449'), fld('Q<sub>Y</sub> (kvar)', '10.837'), fld('P<sub>Δ</sub> (kW)', '13.004'), fld('Q<sub>Δ</sub> (kvar)', '-17.339'), fld('P<sub>moteur</sub> (kW)', '20'), fld('Q<sub>moteur</sub> (kvar)', '15')],
    '<p><b>Charge en étoile</b> : chaque impédance est sous la tension de phase 601.022/√3 = 347 V. |Z<sub>Y</sub>| = √(16² + 12²) = 20 Ω.</p>'
    '<span class="eq">I<sub>Y</sub> = 347/20 = 17.350 A\nP<sub>Y</sub> = 3 × 16 × 17.350² = 14 449 W = 14.449 kW\nQ<sub>Y</sub> = 3 × 12 × 17.350² = 10 837 var = 10.837 kvar</span>'
    '<p><b>Charge en triangle</b> : chaque impédance est sous la tension de ligne 601.022 V. |Z<sub>Δ</sub>| = √(30² + 40²) = 50 Ω.</p>'
    '<span class="eq">I<sub>Δ</sub> = 601.022/50 = 12.020 A (courant de branche)\nP<sub>Δ</sub> = 3 × 30 × 12.020² = 13 004 W = 13.004 kW\nQ<sub>Δ</sub> = −3 × 40 × 12.020² = −17 339 var = −17.339 kvar (capacitif)</span>'
    '<p><b>Moteur</b> : S = 25 kVA, FP = 0.80 AR, donc sin φ = 0.60 (positif, inductif).</p><span class="eq">P<sub>M</sub> = 25 × 0.80 = 20.000 kW · Q<sub>M</sub> = 25 × 0.60 = 15.000 kvar</span>'
    '<div class="res">Étoile : 14.449 kW, +10.837 kvar · Triangle : 13.004 kW, −17.339 kvar · Moteur : 20.000 kW, +15.000 kvar.</div>',
    '<p>Pour une impédance, P = 3RI² et Q = 3XI² avec I le courant <b>dans l\'impédance</b> : il faut donc savoir quelle tension elle voit. En étoile, c\'est la tension de phase ; en triangle, la tension de ligne. Le signe de Q suit celui de X : la partie −j40 rend la charge en triangle capacitive, elle <b>fournit</b> de la puissance réactive. Pour le moteur, on part de S et du FP : sin φ = √(1 − 0.8²).</p>',
    [('Notes 4 · Boucherot', N4 + '#s4'), ('Notes 4 · étoile et triangle', N4 + '#s2')]))

B.append(sq('p1c', 'P1.c) Bilan de l\'atelier et taux de charge', 4,
    '<p>Établir le bilan de l\'atelier : P, Q, S et facteur de puissance (préciser AR ou AV). Calculer le taux de charge β du banc. Le banc est-il suffisant ? Justifier.</p>',
    [fld('P (kW)', '47.453'), fld('Q (kvar)', '8.498'), fld('S (kVA)', '48.208'), fld('FP', '0.984'), fld('β', '0.643')],
    '<span class="eq">P = 14.449 + 13.004 + 20.000 = 47.453 kW\nQ = 10.837 − 17.339 + 15.000 = 8.498 kvar\nS = √(47.453² + 8.498²) = 48.208 kVA\nFP = 47.453/48.208 = 0.984 AR   (Q &gt; 0 : globalement inductif)\nβ = S/S<sub>n</sub> = 48.208/75 = 0.643</span>'
    '<div class="res">P = 47.453 kW ; Q = 8.498 kvar ; S = 48.208 kVA ; FP = 0.984 AR ; β = 0.643 : le banc est suffisant (64.3 % de sa puissance, réserve de 36 %).</div>',
    '<p>Boucherot : on additionne les P entre elles et les Q entre elles (avec leur signe), jamais les S. La charge capacitive compense presque toute la réactive du moteur et de l\'étoile, d\'où un FP très bon. Le taux de charge compare la puissance <b>apparente</b> demandée à la puissance assignée : c\'est S qui fixe le courant, donc l\'échauffement.</p>',
    [('Notes 4 · Boucherot', N4 + '#s4'), ('Notes 8 · installation', N8 + '#s6')]))

B.append(sq('p1d', 'P1.d) Courants de ligne et d\'enroulement', 4,
    '<p>Calculer le courant de ligne côté BT I<sub>L2</sub> et le courant de ligne côté HT I<sub>L1</sub>, puis le courant qui parcourt un enroulement HT et un enroulement BT du banc.</p>',
    [fld('I<sub>L2</sub> (A)', '46.309'), fld('I<sub>L1</sub> (A)', '11.597'), fld('I<sub>enr,HT</sub> (A)', '6.696'), fld('I<sub>enr,BT</sub> (A)', '46.309')],
    '<span class="eq">I<sub>L2</sub> = S/(√3 V<sub>L2</sub>) = 48 208/(√3 × 601.022) = 46.309 A\nI<sub>L1</sub> = I<sub>L2</sub>/m<sub>g</sub> = 46.309/3.993 = 11.597 A\nenroulement HT (triangle) : I<sub>1</sub> = I<sub>L1</sub>/√3 = 6.696 A\nenroulement BT (étoile)   : I<sub>2</sub> = I<sub>L2</sub> = 46.309 A</span>'
    '<p>Contrôle sur une colonne : m I<sub>1</sub> = 6.916 × 6.696 = 46.31 A = I<sub>2</sub>. Le courant assigné d\'un enroulement BT est 25 000/347 = 72.05 A : on est bien à 64 %.</p>'
    '<div class="res">I<sub>L2</sub> = 46.309 A ; I<sub>L1</sub> = 11.597 A ; I<sub>enr,HT</sub> = 6.696 A ; I<sub>enr,BT</sub> = 46.309 A.</div>',
    '<p>On calcule d\'abord les courants de <b>ligne</b> (par S, ou en traversant par m<sub>g</sub>), puis on descend dans les enroulements selon le couplage : un triangle divise le courant de ligne par √3, une étoile le laisse tel quel. La vérification I<sub>2</sub> = m I<sub>1</sub> attrape la plupart des erreurs de √3.</p>',
    [('Notes 8 · courants de ligne et d\'enroulement', N8 + '#s3')]))

B.append(sq('p1e', 'P1.e) Pertes et rendement du banc', 3,
    '<p>Calculer les pertes p<sub>t</sub> du banc et son rendement η dans ces conditions.</p>',
    [fld('p<sub>t</sub> (W)', '880.6'), fld('η (%)', '98.18', 0.002)],
    '<p>Pour le banc complet : P<sub>0</sub> = 3 × 120 = 360 W et P<sub>cc</sub> = 3 × 420 = 1 260 W.</p>'
    '<span class="eq">p<sub>t</sub> = P<sub>0</sub> + β² P<sub>cc</sub> = 360 + 0.643² × 1 260 = 360 + 520.6 = 880.6 W\nη = P/(P + p<sub>t</sub>) = 47 453/(47 453 + 880.6) = 0.9818 = 98.18 %</span>'
    '<div class="res">p<sub>t</sub> = 880.6 W ; η = 98.18 %.</div>',
    '<p>Les pertes à vide (fer) sont constantes ; les pertes en charge (cuivre) varient comme le carré du courant, donc comme β². Piège : les pertes de la plaque sont <b>par unité</b>, il faut les multiplier par trois pour le banc (ou, ce qui revient au même, faire le calcul par unité avec le même β).</p>',
    [('Notes 8 · pertes et rendement', N8 + '#s6'), ('Notes 3 · rendement', N3 + '#s6')]))

B.append(sq('p1f', 'P1.f) Ligne et tension de la source', 5,
    '<p>Calculer les puissances active et réactive absorbées par la ligne, puis la tension de ligne V<sub>Ls</sub> que doit fournir le réseau pour maintenir la tension assignée à la barre de l\'atelier. Le banc est supposé idéal pour ce calcul.</p>',
    [fld('P<sub>ℓ</sub> (W)', '1613.9'), fld('Q<sub>ℓ</sub> (var)', '2017.4'), fld('S<sub>s</sub> (kVA)', '50.181'), fld('V<sub>Ls</sub> (V)', '2498.2', 0.003)],
    '<p>La ligne est côté HT : elle est parcourue par I<sub>L1</sub> = 11.597 A (pas par I<sub>L2</sub>).</p>'
    '<span class="eq">P<sub>ℓ</sub> = 3 R<sub>ℓ</sub> I<sub>L1</sub>² = 3 × 4 × 11.597² = 1 613.9 W\nQ<sub>ℓ</sub> = 3 X<sub>ℓ</sub> I<sub>L1</sub>² = 3 × 5 × 11.597² = 2 017.4 var\nP<sub>s</sub> = 47.453 + 1.614 = 49.067 kW · Q<sub>s</sub> = 8.498 + 2.017 = 10.515 kvar\nS<sub>s</sub> = √(49.067² + 10.515²) = 50.181 kVA\nV<sub>Ls</sub> = S<sub>s</sub>/(√3 I<sub>L1</sub>) = 50 181/(√3 × 11.597) = 2 498.2 V</span>'
    '<div class="res">P<sub>ℓ</sub> = 1.614 kW ; Q<sub>ℓ</sub> = 2.017 kvar ; S<sub>s</sub> = 50.181 kVA ; V<sub>Ls</sub> = 2 498 V, soit 4.1 % au-dessus des 2 400 V assignés.</div>',
    '<p>Méthode de Boucherot jusqu\'à la source : on ajoute les puissances de la ligne à celles de l\'atelier (le banc idéal conserve P et Q), puis on divise la puissance apparente à la source par √3 fois le courant qui sort de la source. Le courant est le même dans la ligne et à la source : c\'est I<sub>L1</sub>.</p>',
    [('Notes 8 · installation', N8 + '#s6'), ('Notes 4 · ligne et équivalent monophasé', N4 + '#s3')]))

# ------------------------------------------------------------------ P2
B.append(prob('P2', 'Charge déséquilibrée et rupture du neutre', 'Ch. 5 · circuits triphasés déséquilibrés', 20, 25,
    '<p>Une source triphasée équilibrée, couplée en étoile et de séquence directe, alimente une charge déséquilibrée couplée en étoile (Figure P2). Le neutre n de la charge est relié au neutre N de la source par un conducteur de neutre d\'impédance négligeable, muni d\'un interrupteur K. Les impédances des lignes sont négligeables.</p>',
    f2, 'Figure P2 : charge en étoile à quatre fils ; K ouvert simule la rupture du neutre.',
    '<p>Tensions de phase de la source : V̄<sub>a</sub> = 120∠0° V, V̄<sub>b</sub> = 120∠−120° V, V̄<sub>c</sub> = 120∠120° V</p><p>Charge : Z̄<sub>a</sub> = 10 Ω, Z̄<sub>b</sub> = 8 + j6 Ω, Z̄<sub>c</sub> = 6 − j8 Ω ; opérateur a = 1∠120°</p>',
    [('P2.a', 'K fermé : courants de ligne et courant de neutre', 5), ('P2.b', 'K fermé : composantes symétriques des courants', 5),
     ('P2.c', 'K ouvert : déplacement du neutre (Millman) et tensions de la charge', 6), ('P2.d', 'Puissances dans les deux cas et commentaire', 4)]))

B.append(sq('p2a', 'P2.a) K fermé : courants de ligne et de neutre', 5,
    '<p>L\'interrupteur K est fermé. Déterminer les courants de ligne Ī<sub>a</sub>, Ī<sub>b</sub>, Ī<sub>c</sub> et le courant de neutre Ī<sub>N</sub>, sous forme polaire.</p>',
    [fld('|I<sub>b</sub>| (A)', '12'), fld('angle de Ī<sub>b</sub> (°)', '-156.87', ang_tol(156.87)), fld('angle de Ī<sub>c</sub> (°)', '173.13', ang_tol(173.13)),
     fld('|I<sub>N</sub>| (A)', '11.430'), fld('angle de Ī<sub>N</sub> (°)', '-163.33|196.67', ang_tol(163.33))],
    '<p>Avec le neutre, chaque phase de la charge est sous la tension de phase de la source : on calcule chaque courant séparément.</p>'
    '<span class="eq">Z̄<sub>b</sub> = 8 + j6 = 10∠36.870° Ω · Z̄<sub>c</sub> = 6 − j8 = 10∠−53.130° Ω\nĪ<sub>a</sub> = 120∠0°/10 = 12.000∠0° A\nĪ<sub>b</sub> = 120∠−120°/10∠36.870° = 12.000∠−156.870° A = −11.035 − j4.714\nĪ<sub>c</sub> = 120∠120°/10∠−53.130° = 12.000∠173.130° A = −11.914 + j1.435\nĪ<sub>N</sub> = Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub> = −10.949 − j3.278 = 11.430∠−163.33° A</span>'
    '<div class="res">Ī<sub>a</sub> = 12∠0° A ; Ī<sub>b</sub> = 12∠−156.87° A ; Ī<sub>c</sub> = 12∠173.13° A ; Ī<sub>N</sub> = 11.430∠−163.33° A.</div>',
    '<p>Les trois impédances ont le même module (10 Ω), donc les trois courants ont le même module (12 A) ; mais leurs angles ne sont plus décalés de 120°, et leur somme n\'est pas nulle. C\'est cette somme qui revient par le neutre. Pour additionner, on passe en forme rectangulaire.</p>',
    [('Notes 5 · neutre et Millman', N5 + '#s2')]))

B.append(sq('p2b', 'P2.b) K fermé : composantes symétriques', 5,
    '<p>K fermé. Calculer les composantes symétriques Ī<sub>0</sub>, Ī<sub>1</sub> et Ī<sub>2</sub> des courants de ligne. Vérifier que Ī<sub>N</sub> = 3 Ī<sub>0</sub>.</p>',
    [fld('|I<sub>0</sub>| (A)', '3.810'), fld('|I<sub>1</sub>| (A)', '9.633'), fld('angle de Ī<sub>1</sub> (°)', '4.76', ang_tol(4.76)), fld('|I<sub>2</sub>| (A)', '6.057'), fld('angle de Ī<sub>2</sub> (°)', '2.77', ang_tol(2.77))],
    '<span class="eq">Ī<sub>0</sub> = (Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub>)/3 = 11.430∠−163.33°/3 = 3.810∠−163.33° A\nĪ<sub>1</sub> = (Ī<sub>a</sub> + a Ī<sub>b</sub> + a² Ī<sub>c</sub>)/3 = 9.633∠4.76° A\nĪ<sub>2</sub> = (Ī<sub>a</sub> + a² Ī<sub>b</sub> + a Ī<sub>c</sub>)/3 = 6.057∠2.77° A\n3 Ī<sub>0</sub> = 11.430∠−163.33° A = Ī<sub>N</sub>  ✓</span>'
    '<p>Détail de Ī<sub>1</sub> : a Ī<sub>b</sub> = 12∠(−156.87° + 120°) = 12∠−36.87° ; a² Ī<sub>c</sub> = 12∠(173.13° + 240°) = 12∠53.13°. Somme : 12 + (9.600 − j7.200) + (7.200 + j9.600) = 28.800 + j2.400, divisée par 3 : 9.600 + j0.800 = 9.633∠4.76°.</p>'
    '<div class="res">Ī<sub>0</sub> = 3.810∠−163.33° A ; Ī<sub>1</sub> = 9.633∠4.76° A ; Ī<sub>2</sub> = 6.057∠2.77° A ; 3Ī<sub>0</sub> = Ī<sub>N</sub>.</div>',
    '<p>Multiplier par a fait tourner un phaseur de +120°, par a² de +240° (soit −120°). La composante directe regroupe ce qui tourne « dans le bon sens », l\'inverse ce qui tourne à l\'envers, et l\'homopolaire ce qui est commun aux trois phases. Seule l\'homopolaire peut circuler dans le neutre : les deux autres font une somme nulle sur les trois phases, d\'où Ī<sub>N</sub> = 3Ī<sub>0</sub>.</p>',
    [('Notes 5 · composantes symétriques', N5 + '#s5')]))

B.append(sq('p2c', 'P2.c) K ouvert : Millman et tensions de la charge', 6,
    '<p>Le conducteur de neutre se rompt (K ouvert). Calculer la tension V̄<sub>nN</sub> du point neutre de la charge par le théorème de Millman, puis les tensions V̄<sub>an</sub>, V̄<sub>bn</sub> et V̄<sub>cn</sub> aux bornes des trois phases de la charge.</p>',
    [fld('|V<sub>nN</sub>| (V)', '47.458'), fld('angle de V̄<sub>nN</sub> (°)', '-168.09|191.91', ang_tol(168.09)), fld('|V<sub>an</sub>| (V)', '166.725'), fld('|V<sub>bn</sub>| (V)', '95.105'), fld('|V<sub>cn</sub>| (V)', '114.519')],
    '<span class="eq">Ȳ<sub>a</sub> = 0.1 S · Ȳ<sub>b</sub> = 1/(8 + j6) = 0.08 − j0.06 S · Ȳ<sub>c</sub> = 1/(6 − j8) = 0.06 + j0.08 S\nΣȲ = 0.24 + j0.02 = 0.2408∠4.76° S\nΣV̄Ȳ = Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub> (du P2.a) = −10.949 − j3.278 = 11.430∠−163.33° A\nV̄<sub>nN</sub> = ΣV̄Ȳ/ΣȲ = 11.430∠−163.33°/0.2408∠4.76° = 47.458∠−168.09° V = −46.438 − j9.790\nV̄<sub>an</sub> = V̄<sub>a</sub> − V̄<sub>nN</sub> = 166.438 + j9.790 = 166.725∠3.37° V\nV̄<sub>bn</sub> = V̄<sub>b</sub> − V̄<sub>nN</sub> = −13.562 − j94.133 = 95.105∠−98.20° V\nV̄<sub>cn</sub> = V̄<sub>c</sub> − V̄<sub>nN</sub> = −13.562 + j113.713 = 114.519∠96.80° V</span>'
    '<p>Contrôle : les nouveaux courants (16.673∠3.37°, 9.510∠−135.07°, 11.452∠149.93° A) font bien une somme nulle, puisqu\'il n\'y a plus de neutre.</p>'
    '<div class="res">V̄<sub>nN</sub> = 47.458∠−168.09° V ; V̄<sub>an</sub> = 166.725∠3.37° V ; V̄<sub>bn</sub> = 95.105∠−98.20° V ; V̄<sub>cn</sub> = 114.519∠96.80° V.</div>',
    '<p>Sans neutre, la somme des courants est forcée à zéro : le point n de la charge se déplace jusqu\'à ce que ce soit vrai. Millman donne ce déplacement : la moyenne des tensions de source pondérée par les admittances. Remarque utile : le numérateur ΣV̄Ȳ est exactement le courant de neutre du cas K fermé. Chaque phase voit ensuite la tension de source moins le déplacement du neutre.</p>',
    [('Notes 5 · Millman', N5 + '#s2')]))

B.append(sq('p2d', 'P2.d) Puissances et phase la plus exposée', 4,
    '<p>Calculer les puissances active P et réactive Q absorbées par la charge, K fermé puis K ouvert. Quelle phase est la plus exposée lorsque le neutre est rompu ? Justifier.</p>',
    [fld('P K fermé (W)', '3456'), fld('Q K fermé (var)', '-288'), fld('P K ouvert (W)', '4290.2'), fld('Q K ouvert (var)', '-506.5')],
    '<p><b>K fermé</b> (12 A dans chaque phase) :</p><span class="eq">P = 10 × 12² + 8 × 12² + 6 × 12² = 1 440 + 1 152 + 864 = 3 456 W\nQ = 0 + 6 × 12² − 8 × 12² = 864 − 1 152 = −288 var</span>'
    '<p><b>K ouvert</b> (courants 16.673, 9.510, 11.452 A) :</p><span class="eq">P = 10 × 16.673² + 8 × 9.510² + 6 × 11.452² = 2 779.7 + 723.6 + 786.9 = 4 290.2 W\nQ = 6 × 9.510² − 8 × 11.452² = 542.7 − 1 049.2 = −506.5 var</span>'
    '<p><b>Phase la plus exposée : la phase a.</b> Sa tension passe de 120 V à 166.7 V (+39 %) et sa puissance de 1 440 W à 2 780 W (presque le double) : surchauffe et claquage possibles des appareils qu\'elle alimente. Les phases b et c sont au contraire en sous-tension (95 et 115 V).</p>'
    '<div class="res">K fermé : P = 3 456 W, Q = −288 var (AV) · K ouvert : P = 4 290 W, Q = −506 var (AV) · phase a la plus exposée (166.7 V au lieu de 120 V).</div>',
    '<p>P = ΣRI² et Q = ΣXI² phase par phase, avec le courant réel de chaque phase. La phase la plus exposée est celle dont la tension monte le plus : le neutre s\'est déplacé à l\'opposé de V̄<sub>a</sub> (angle −168°), ce qui allonge V̄<sub>an</sub>. C\'est pour cela qu\'on ne met jamais de fusible ni d\'interrupteur sur le neutre d\'une installation à charges déséquilibrées.</p>',
    [('Notes 5 · neutre et Millman', N5 + '#s2')], claude=True))

# ------------------------------------------------------------------ P3
B.append(prob('P3', 'Transformateur monophasé d\'un poste de distribution', 'Ch. 3 · transformateur monophasé', 20, 25,
    '<p>Un transformateur monophasé alimente un petit bâtiment commercial. Pour le caractériser, on a réalisé l\'essai à vide côté basse tension et l\'essai en court-circuit côté haute tension. On utilise ensuite le schéma équivalent simplifié de ' + vt('Kapp', 'schéma simplifié du transformateur : branche magnétisante aux bornes du primaire, puis R<sub>éq</sub> et X<sub>éq</sub> en série', True) + ' de la Figure P3, dont les paramètres sont ramenés au primaire (HT).</p>',
    f3, 'Figure P3 : schéma équivalent simplifié (Kapp) ramené au primaire.',
    '<p>Plaque : 50 kVA, 7 200 V/240 V, 60 Hz</p><p>Essai à vide (côté BT, HT ouvert) : V<sub>0</sub> = 240 V, I<sub>0</sub> = 4.1 A, P<sub>0</sub> = 310 W</p>'
    '<p>Essai en court-circuit (côté HT, BT en court-circuit) : V<sub>cc</sub> = 252 V, I<sub>cc</sub> = 6.944 A, P<sub>cc</sub> = 720 W</p><p>Charge du bâtiment : 40 kVA, FP = 0.80 AR, sous V<sub>2</sub> = 240 V</p>',
    [('P3.a', 'Rapport m et courants nominaux', 3), ('P3.b', 'Essai à vide : R<sub>fe</sub> et X<sub>m</sub>, côté BT puis ramenés au primaire', 5),
     ('P3.c', 'Essai en court-circuit : Z<sub>éq</sub>, R<sub>éq</sub>, X<sub>éq</sub> et u<sub>cc</sub>', 4), ('P3.d', 'Tension primaire et régulation en charge', 4), ('P3.e', 'Rendement en charge et rendement maximal', 4)]))

B.append(sq('p3a', 'P3.a) Rapport et courants nominaux', 3,
    '<p>Calculer le rapport de transformation m et les courants nominaux I<sub>1n</sub> et I<sub>2n</sub>. L\'essai en court-circuit a-t-il été réalisé au courant nominal ?</p>',
    [fld('m', '30'), fld('I<sub>1n</sub> (A)', '6.944'), fld('I<sub>2n</sub> (A)', '208.333')],
    '<span class="eq">m = 7 200/240 = 30\nI<sub>1n</sub> = 50 000/7 200 = 6.944 A · I<sub>2n</sub> = 50 000/240 = 208.333 A</span>'
    '<p>I<sub>cc</sub> = 6.944 A = I<sub>1n</sub> : <b>oui</b>, l\'essai est fait au courant nominal, donc P<sub>cc</sub> = 720 W sont directement les pertes cuivre nominales.</p>'
    '<div class="res">m = 30 ; I<sub>1n</sub> = 6.944 A ; I<sub>2n</sub> = 208.333 A ; essai au courant nominal.</div>',
    '<p>Le courant nominal découle de la puissance apparente et de la tension de chaque côté. Vérifier que l\'essai en court-circuit est fait à I<sub>n</sub> est important : sinon il faudrait ramener P<sub>cc</sub> au courant nominal par le rapport des carrés des courants.</p>',
    [('Notes 3 · essais', N3 + '#s4')]))

B.append(sq('p3b', 'P3.b) Essai à vide', 5,
    '<p>À partir de l\'essai à vide, calculer le facteur de puissance à vide, les courants I<sub>fe</sub> et I<sub>m</sub>, puis R<sub>fe</sub> et X<sub>m</sub> vus du côté BT. Ramener ces deux paramètres au primaire.</p>',
    [fld('FP<sub>0</sub>', '0.315'), fld('I<sub>fe</sub> (A)', '1.292'), fld('I<sub>m</sub> (A)', '3.891'), fld('R<sub>fe</sub> BT (Ω)', '185.806'), fld('X<sub>m</sub> BT (Ω)', '61.677'),
     fld('R<sub>fe</sub>\' (kΩ)', '167.226'), fld('X<sub>m</sub>\' (kΩ)', '55.510')],
    '<span class="eq">FP<sub>0</sub> = P<sub>0</sub>/(V<sub>0</sub> I<sub>0</sub>) = 310/(240 × 4.1) = 0.315  (φ<sub>0</sub> = 71.64°)\nI<sub>fe</sub> = P<sub>0</sub>/V<sub>0</sub> = 310/240 = 1.292 A\nI<sub>m</sub> = √(I<sub>0</sub>² − I<sub>fe</sub>²) = √(4.1² − 1.292²) = 3.891 A\nR<sub>fe</sub> = V<sub>0</sub>/I<sub>fe</sub> = 240/1.292 = 185.806 Ω · X<sub>m</sub> = V<sub>0</sub>/I<sub>m</sub> = 240/3.891 = 61.677 Ω   (côté BT)\nau primaire (× m² = 900) : R<sub>fe</sub>\' = 167.226 kΩ · X<sub>m</sub>\' = 55.510 kΩ</span>'
    '<div class="res">FP<sub>0</sub> = 0.315 ; I<sub>fe</sub> = 1.292 A ; I<sub>m</sub> = 3.891 A ; R<sub>fe</sub> = 185.806 Ω et X<sub>m</sub> = 61.677 Ω (BT) ; 167.226 kΩ et 55.510 kΩ ramenés au primaire.</div>',
    '<p>À vide, le courant ne traverse que la branche magnétisante : sa partie en phase avec la tension (I<sub>fe</sub>) porte les pertes fer, sa partie en quadrature (I<sub>m</sub>) crée le flux. L\'essai est fait côté BT, donc les valeurs trouvées sont vues du côté BT ; une impédance se ramène d\'un côté à l\'autre par le <b>carré</b> du rapport.</p>',
    [('Notes 3 · essais', N3 + '#s4')]))

B.append(sq('p3c', 'P3.c) Essai en court-circuit', 4,
    '<p>À partir de l\'essai en court-circuit, calculer Z<sub>éq</sub>, R<sub>éq</sub> et X<sub>éq</sub> ramenés au primaire, ainsi que la tension de court-circuit relative u<sub>cc</sub> en %.</p>',
    [fld('Z<sub>éq</sub> (Ω)', '36.290'), fld('R<sub>éq</sub> (Ω)', '14.932'), fld('X<sub>éq</sub> (Ω)', '33.076'), fld('u<sub>cc</sub> (%)', '3.5')],
    '<span class="eq">Z<sub>éq</sub> = V<sub>cc</sub>/I<sub>cc</sub> = 252/6.944 = 36.290 Ω\nR<sub>éq</sub> = P<sub>cc</sub>/I<sub>cc</sub>² = 720/6.944² = 14.932 Ω\nX<sub>éq</sub> = √(Z<sub>éq</sub>² − R<sub>éq</sub>²) = 33.076 Ω\nu<sub>cc</sub> = V<sub>cc</sub>/V<sub>1n</sub> = 252/7 200 = 3.5 %</span>'
    '<div class="res">Z<sub>éq</sub> = 36.290 Ω ; R<sub>éq</sub> = 14.932 Ω ; X<sub>éq</sub> = 33.076 Ω (au primaire) ; u<sub>cc</sub> = 3.5 %.</div>',
    '<p>En court-circuit, la tension appliquée est très faible (3.5 %) : le flux, donc le courant magnétisant et les pertes fer, sont négligeables. Toute la puissance mesurée est dissipée dans R<sub>éq</sub>, et toute la tension sert à pousser le courant dans Z<sub>éq</sub>. L\'essai étant fait côté HT, les valeurs sont directement ramenées au primaire.</p>',
    [('Notes 3 · essais', N3 + '#s4')]))

B.append(sq('p3d', 'P3.d) Tension primaire et régulation', 4,
    '<p>Le transformateur alimente la charge du bâtiment (40 kVA, FP = 0.80 AR, V<sub>2</sub> = 240 V). À l\'aide du schéma de la Figure P3, calculer le courant Ī<sub>2</sub>\' ramené au primaire, la tension V̄<sub>1</sub> à appliquer au primaire (module et angle) et la régulation ε en %. Comparer avec la formule approchée.</p>',
    [fld('|I<sub>2</sub>\'| (A)', '5.556'), fld('|V<sub>1</sub>| (V)', '7377.3', 0.002), fld('angle de V̄<sub>1</sub> (°)', '0.76', 0.15), fld('ε (%)', '2.462', 0.02), fld('ε approchée (%)', '2.453', 0.02)],
    '<span class="eq">V̄<sub>2</sub>\' = m V̄<sub>2</sub> = 7 200∠0° V\nĪ<sub>2</sub>\' = 40 000/7 200 = 5.556 A ∠−36.870° (AR) = 4.444 − j3.333\nV̄<sub>1</sub> = V̄<sub>2</sub>\' + (R<sub>éq</sub> + jX<sub>éq</sub>) Ī<sub>2</sub>\'\n    = 7 200 + (14.932 + j33.076)(4.444 − j3.333) = 7 376.6 + j97.2 = 7 377.3∠0.76° V\nε = (V<sub>1</sub>/m − V<sub>2</sub>)/V<sub>2</sub> = (7 377.3 − 7 200)/7 200 = 2.462 %\napprochée : ε ≈ (R<sub>éq</sub> cos φ + X<sub>éq</sub> sin φ) I<sub>2</sub>\'/V<sub>1n</sub> = (14.932 × 0.8 + 33.076 × 0.6) × 5.556/7 200 = 2.453 %</span>'
    '<div class="res">Ī<sub>2</sub>\' = 5.556∠−36.87° A ; V̄<sub>1</sub> = 7 377.3∠0.76° V ; ε = 2.462 % (formule approchée : 2.453 %, écart négligeable).</div>',
    '<p>On part de ce qu\'on connaît au secondaire (tension et charge), on ramène au primaire, puis on remonte le schéma : la tension primaire est la tension secondaire ramenée plus la chute dans Z<sub>éq</sub> (diagramme de Kapp). La régulation compare la tension à vide (V<sub>1</sub>/m, car à vide il n\'y a pas de chute) à la tension en charge. La formule approchée ne garde que la projection de la chute sur V̄<sub>2</sub>\' : excellente tant que u<sub>cc</sub> est petit.</p>',
    [('Notes 3 · régulation', N3 + '#s5'), ('Notes 3 · rendement', N3 + '#s6')]))

B.append(sq('p3e', 'P3.e) Rendement et rendement maximal', 4,
    '<p>Calculer le rendement à cette charge. Déterminer ensuite le taux de charge x<sub>opt</sub> qui donne le rendement maximal, la puissance apparente correspondante et la valeur de ce rendement maximal pour le même facteur de puissance.</p>',
    [fld('η (%)', '97.65', 0.002), fld('x<sub>opt</sub>', '0.656'), fld('S<sub>opt</sub> (kVA)', '32.808'), fld('η<sub>max</sub> (%)', '97.69', 0.002)],
    '<span class="eq">x = 40/50 = 0.8 · P = 40 × 0.8 = 32 kW\np<sub>fer</sub> = 310 W · p<sub>cu</sub> = x² P<sub>cc</sub> = 0.64 × 720 = 460.8 W\nη = 32 000/(32 000 + 310 + 460.8) = 97.65 %\nx<sub>opt</sub> = √(p<sub>fer</sub>/P<sub>cc</sub>) = √(310/720) = 0.656 → S<sub>opt</sub> = 0.656 × 50 = 32.808 kVA\nP<sub>opt</sub> = 32.808 × 0.8 = 26.247 kW ; pertes = 2 × 310 = 620 W\nη<sub>max</sub> = 26 247/(26 247 + 620) = 97.69 %</span>'
    '<div class="res">η = 97.65 % ; x<sub>opt</sub> = 0.656 ; S<sub>opt</sub> = 32.808 kVA ; η<sub>max</sub> = 97.69 %.</div>',
    '<p>Le rendement est maximal quand les pertes variables (cuivre, ∝ x²) égalent les pertes constantes (fer). On prend les pertes fer de l\'essai à vide et les pertes cuivre nominales de l\'essai en court-circuit (fait au courant nominal). À 80 % de charge on est déjà très près du maximum : la courbe du rendement est très plate.</p>',
    [('Notes 3 · régulation', N3 + '#s5'), ('Notes 3 · rendement', N3 + '#s6')]))

# ------------------------------------------------------------------ P4
B.append(prob('P4', 'Moteur asynchrone d\'une pompe', 'Ch. 7 · machine asynchrone', 25, 35,
    '<p>Un moteur asynchrone triphasé à cage entraîne une pompe. Les mesures au point nominal et les essais donnent les valeurs ci-dessous. Le schéma équivalent par phase du moteur (étoile équivalente, modèle en L) est celui de la Figure P4.</p>',
    f4, 'Figure P4 : schéma équivalent par phase en L (étoile équivalente).',
    '<p>Plaque : 600 V, 60 Hz, 6 pôles (p = 6), couplage étoile</p><p>Point nominal : I<sub>L</sub> = 28 A, FP = 0.85 AR, n = 1 176 tr/min</p>'
    '<p>Résistance mesurée entre deux bornes du stator : R<sub>LL</sub> = 0.50 Ω ; pertes fer p<sub>fer</sub> = 420 W ; pertes mécaniques p<sub>méc</sub> = 300 W</p>'
    '<p>Schéma équivalent par phase : R<sub>1</sub> = 0.25 Ω, R<sub>2</sub>\' = 0.28 Ω, X<sub>eq</sub> = 2.4 Ω, X<sub>m</sub> = 40 Ω</p>',
    [('P4.a', 'Vitesse de synchronisme, glissement, fréquence rotorique', 3), ('P4.b', 'Puissance absorbée, pertes Joule au stator, puissance transmise', 5),
     ('P4.c', 'Fin du bilan : p<sub>jr</sub>, P<sub>em</sub>, P<sub>u</sub>, η et T<sub>u</sub>', 6), ('P4.d', 'Démarrage direct : modèle simplifié, courant et couple', 6), ('P4.e', 'Variateur à V/f constant', 5)]))

B.append(sq('p4a', 'P4.a) Vitesse de synchronisme, glissement, fréquence rotorique', 3,
    '<p>Calculer la vitesse de synchronisme n<sub>s</sub>, le glissement nominal s et la fréquence f<sub>r</sub> des courants rotoriques.</p>',
    [fld('n<sub>s</sub> (tr/min)', '1200'), fld('s', '0.02'), fld('f<sub>r</sub> (Hz)', '1.2')],
    '<span class="eq">n<sub>s</sub> = 120 f/p = 120 × 60/6 = 1 200 tr/min\ns = (n<sub>s</sub> − n)/n<sub>s</sub> = (1 200 − 1 176)/1 200 = 0.020 (2 %)\nf<sub>r</sub> = s f = 0.020 × 60 = 1.2 Hz</span><div class="res">n<sub>s</sub> = 1 200 tr/min ; s = 0.020 ; f<sub>r</sub> = 1.2 Hz.</div>',
    '<p>p est ici le nombre <b>total</b> de pôles (6), d\'où 120 f/p. Le rotor glisse de 24 tr/min derrière le champ : ses barres voient le champ défiler lentement, d\'où des courants rotoriques de très basse fréquence.</p>',
    [('Notes 7 · glissement', N7 + '#s2')]))

B.append(sq('p4b', 'P4.b) Puissance absorbée, pertes Joule stator, puissance transmise', 5,
    '<p>Calculer la puissance absorbée P<sub>a</sub>, les pertes Joule au stator p<sub>js</sub> et la puissance transmise au rotor P<sub>tr</sub> au point nominal.</p>',
    [fld('P<sub>a</sub> (W)', '24733.7', 0.003), fld('p<sub>js</sub> (W)', '588'), fld('P<sub>tr</sub> (W)', '23725.7', 0.003)],
    '<span class="eq">P<sub>a</sub> = √3 V<sub>L</sub> I<sub>L</sub> FP = √3 × 600 × 28 × 0.85 = 24 733.7 W\np<sub>js</sub> = 1.5 R<sub>LL</sub> I<sub>L</sub>² = 1.5 × 0.50 × 28² = 588.0 W   (= 3 R<sub>1</sub> I<sub>L</sub>² avec R<sub>1</sub> = R<sub>LL</sub>/2)\nP<sub>tr</sub> = P<sub>a</sub> − p<sub>js</sub> − p<sub>fer</sub> = 24 733.7 − 588.0 − 420 = 23 725.7 W</span>'
    '<div class="res">P<sub>a</sub> = 24.734 kW ; p<sub>js</sub> = 588 W ; P<sub>tr</sub> = 23.726 kW.</div>',
    '<p>On suit le chemin de la puissance : ce qui entre au stator, moins le cuivre du stator, moins le fer du stator, traverse l\'entrefer. R<sub>LL</sub> est mesurée entre deux bornes : en étoile, elle vaut deux résistances de phase, d\'où le facteur 1.5 (valable aussi en triangle).</p>',
    [('Notes 7 · bilan de puissance', N7 + '#s3')]))

B.append(sq('p4c', 'P4.c) Fin du bilan nominal', 6,
    '<p>Poursuivre le bilan nominal : pertes Joule au rotor p<sub>jr</sub>, puissance électromagnétique P<sub>em</sub>, puissance utile P<sub>u</sub>, rendement η et couple utile T<sub>u</sub>.</p>',
    [fld('p<sub>jr</sub> (W)', '474.5'), fld('P<sub>em</sub> (W)', '23251.2', 0.003), fld('P<sub>u</sub> (W)', '22951.2', 0.003), fld('η (%)', '92.79', 0.002), fld('T<sub>u</sub> (N·m)', '186.37')],
    '<span class="eq">p<sub>jr</sub> = s P<sub>tr</sub> = 0.020 × 23 725.7 = 474.5 W\nP<sub>em</sub> = (1 − s) P<sub>tr</sub> = 23 251.2 W\nP<sub>u</sub> = P<sub>em</sub> − p<sub>méc</sub> = 23 251.2 − 300 = 22 951.2 W\nη = P<sub>u</sub>/P<sub>a</sub> = 22 951.2/24 733.7 = 92.79 %\nω = 2π × 1 176/60 = 123.150 rad/s → T<sub>u</sub> = P<sub>u</sub>/ω = 186.37 N·m</span>'
    '<div class="res">p<sub>jr</sub> = 474.5 W ; P<sub>em</sub> = 23.251 kW ; P<sub>u</sub> = 22.951 kW ; η = 92.79 % ; T<sub>u</sub> = 186.37 N·m.</div>',
    '<p>Le glissement partage la puissance transmise : la fraction s part en pertes Joule dans le rotor, le reste devient mécanique. Le couple utile se calcule avec la vitesse <b>réelle</b> du rotor (P<sub>u</sub>/ω), alors que le couple électromagnétique peut se calculer comme P<sub>tr</sub>/ω<sub>s</sub>.</p>',
    [('Notes 7 · bilan de puissance', N7 + '#s3')]))

B.append(sq('p4d', 'P4.d) Démarrage direct', 6,
    '<p>Démarrage direct sous 600 V (s = 1). Comparer l\'impédance de la branche de magnétisation à celle de la branche série au démarrage. En déduire un schéma équivalent simplifié pour le démarrage et justifier la simplification : quelles grandeurs change-t-elle, et de combien ? Avec ce schéma, calculer le courant de démarrage, son rapport au courant nominal et le couple de démarrage T<sub>d</sub>. Le moteur pourrait-il démarrer s\'il devait fournir dès l\'arrêt son couple utile nominal ? Justifier.</p>',
    [fld('|Z<sub>série</sub>| à s = 1 (Ω)', '2.458'), fld('I<sub>d</sub> (A)', '140.94'), fld('I<sub>d</sub>/I<sub>n</sub>', '5.03'), fld('T<sub>d</sub> (N·m)', '132.79')],
    '<span class="eq">V = 600/√3 = 346.410 V\nbranche série à s = 1 : Z̄ = R<sub>1</sub> + R<sub>2</sub>\' + jX<sub>eq</sub> = 0.53 + j2.4 = 2.458∠77.55° Ω\nbranche de magnétisation : X<sub>m</sub> = 40 Ω, soit 16.3 fois plus grande</span>'
    '<p><b>Simplification</b> : on néglige la branche de magnétisation (I<sub>m</sub> = 346.410/40 = 8.660 A, contre environ 141 A dans la branche série). Dans le modèle en L, X<sub>m</sub> est directement aux bornes : la négliger ne change <b>ni Ī<sub>2</sub>\' ni le couple</b>, seulement le courant de ligne. Exact : Ī<sub>L</sub> = Ī<sub>2</sub>\' + Ī<sub>m</sub> = 149.41∠−78.26° A ; simplifié : 140.94 A, soit environ 6 % de moins.</p>'
    '<span class="eq">I<sub>d</sub> = 346.410/2.458 = 140.94 A  → I<sub>d</sub>/I<sub>n</sub> = 140.94/28 = 5.03\nω<sub>s</sub> = 2π × 1 200/60 = 125.664 rad/s\nT<sub>d</sub> = 3 I<sub>d</sub>² R<sub>2</sub>\'/ω<sub>s</sub> = 3 × 140.94² × 0.28/125.664 = 132.79 N·m</span>'
    '<p><b>Démarrage à couple nominal ?</b> Non : T<sub>d</sub> = 132.8 N·m &lt; T<sub>u,n</sub> = 186.4 N·m. Le moteur ne décollerait pas. Il démarre ici parce qu\'une pompe centrifuge demande un couple presque nul à l\'arrêt (couple ∝ n²).</p>'
    '<div class="res">|Z<sub>série</sub>| = 2.458 Ω ≪ X<sub>m</sub> = 40 Ω ; I<sub>d</sub> = 140.94 A (5.03 I<sub>n</sub>) ; T<sub>d</sub> = 132.79 N·m &lt; 186.37 N·m : pas de démarrage à couple nominal.</div>',
    '<p>À s = 1, R<sub>2</sub>\'/s vaut seulement 0.28 Ω : la branche série devient petite et le courant énorme. La branche magnétisante, en parallèle, ne prend alors qu\'une petite fraction du courant, d\'où la simplification. Le couple vient de la puissance transmise, P<sub>tr</sub> = 3 I<sub>2</sub>\'² R<sub>2</sub>\'/s, divisée par la vitesse synchrone. Pour démarrer, il faut T<sub>d</sub> supérieur au couple de la charge à l\'arrêt.</p>',
    [('Notes 7 · schéma équivalent', N7 + '#s4'), ('Notes 7 · démarrage', N7 + '#s5')], claude=True))

B.append(sq('p4e', 'P4.e) Variateur à V/f constant', 5,
    '<p>Le moteur est alimenté par un variateur à V/f constant pour réduire le débit. À 45 Hz et au même couple (même vitesse de glissement), calculer la tension de ligne appliquée, la nouvelle vitesse de synchronisme et la vitesse du moteur.</p>',
    [fld('V<sub>L</sub> (V)', '450'), fld('n<sub>s</sub> (tr/min)', '900'), fld('n (tr/min)', '876', 0.003)],
    '<span class="eq">V<sub>L</sub> = 600 × 45/60 = 450 V   (10 V/Hz)\nn<sub>s</sub> = 120 × 45/6 = 900 tr/min\nvitesse de glissement inchangée : n<sub>s</sub> − n = 1 200 − 1 176 = 24 tr/min → n = 900 − 24 = 876 tr/min</span>'
    '<div class="res">V<sub>L</sub> = 450 V ; n<sub>s</sub> = 900 tr/min ; n = 876 tr/min.</div>',
    '<p>Garder V/f constant garde le flux constant : la courbe couple-vitesse se translate sans changer de forme. À couple égal, l\'écart n<sub>s</sub> − n (la vitesse de glissement) reste le même, alors que le glissement relatif augmente (24/900 = 2.7 %).</p>',
    [('Notes 7 · V/f', N7 + '#s6')]))

# ------------------------------------------------------------------ P5
B.append(prob('P5', 'Couplage et indice horaire de deux transformateurs triphasés', 'Ch. 8 · transformateurs triphasés', 10, 15,
    '<p>Déterminer la dénomination complète des deux transformateurs triphasés de la Figure P5. Le système est triphasé, équilibré, en séquence directe.</p>'
    '<p>Sur chaque schéma, A, B et C sont les bornes de ligne HT et a, b, c les bornes de ligne BT. Les deux enroulements d\'une même rangée sont bobinés sur la même colonne du noyau : leurs tensions, comptées de la borne marquée (•) vers l\'autre borne, sont en phase. Aucun neutre n\'est sorti.</p><p><b>Des détails de ton analyse sur la détermination de l\'indice horaire doivent être fournis.</b></p>',
    f5, 'Figure P5 : raccordement des enroulements des deux transformateurs (redessiné ; HT en bleu, BT en violet).',
    '<p>Système triphasé équilibré, séquence directe</p>',
    [('P5.a', '1er cas : dénomination complète', 5), ('P5.b', '2e cas : dénomination complète', 5)]))

B.append(sq('p5a', 'P5.a) 1er cas', 5,
    '<p>Donner la dénomination complète du transformateur du 1er cas (lettres et indice horaire). Justifier l\'indice par la lecture d\'une colonne : angle de la tension de l\'enroulement HT, angle de la tension de l\'enroulement BT de la même colonne, angle de V̄<sub>ab</sub>, puis calcul de h.</p>',
    [fld('angle de V̄<sub>ab</sub> (°)', '-150|210', 0.004), fld('indice h', '5', 0.001), fld('dénomination (ex. Dyn1)', 'yd5', 0, 'Yd5')],
    '<p><b>Couplages.</b> HT : les extrémités gauches des trois enroulements sont reliées entre elles (point commun non sorti), les extrémités marquées vont à A, B, C → <b>étoile, Y</b>. BT : l\'enroulement de la rangée 1 va de c (marqué) vers a, celui de la rangée 2 de a vers b, celui de la rangée 3 de b vers c → boucle fermée, <b>triangle, d</b>.</p>'
    '<p><b>Étape 1</b> : V̄<sub>AB</sub> à 0°, donc V̄<sub>AN</sub> à −30°, V̄<sub>BN</sub> à −150°, V̄<sub>CN</sub> à +90°.</p>'
    '<p><b>Étape 2</b> : colonne 1 (rangée A) : l\'enroulement HT va de A (marqué) vers le neutre : sa tension est V̄<sub>AN</sub>, à <b>−30°</b>.</p>'
    '<p><b>Étape 3</b> : l\'enroulement BT de la même colonne va de c (marqué) vers a : V̄<sub>ca</sub> est en phase, à <b>−30°</b>. En séquence directe, V̄<sub>ca</sub> = V̄<sub>ab</sub>∠+120°, donc V̄<sub>ab</sub> = V̄<sub>ca</sub>∠−120° = <b>−150°</b>.</p>'
    '<p><b>Étape 4</b> : h = (θ<sub>AB</sub> − θ<sub>ab</sub>)/30° = (0 − (−150))/30 = <b>5</b>. Impair, cohérent avec un Yd.</p>'
    '<p>Contrôle sur la colonne 2 : HT V̄<sub>BN</sub> à −150° ; BT de a vers b : V̄<sub>ab</sub> à −150°. Même résultat.</p>'
    '<div class="res">1er cas : <b>Yd5</b> (HT étoile sans neutre sorti, BT triangle, BT en retard de 150° sur la HT).</div>',
    '<p>On reconnaît d\'abord le couplage de chaque côté : une borne commune à trois enroulements = étoile ; enroulements raccordés bout à bout entre lignes = triangle. Puis on suit une seule colonne : la tension de l\'enroulement HT, comptée depuis la borne marquée, donne l\'angle de l\'enroulement BT de la même colonne. Pour passer d\'une tension de ligne BT à V̄<sub>ab</sub>, on tourne de ±120°. Ramener h entre 0 et 11 et vérifier la parité.</p>',
    [('Notes 8 · méthode en 4 étapes', N8 + '#s5'), ('Notes 8 · indice horaire et règles', N8 + '#s4')], claude=True))

B.append(sq('p5b', 'P5.b) 2e cas', 5,
    '<p>Même question pour le transformateur du 2e cas.</p>',
    [fld('angle de V̄<sub>ab</sub> (°)', '30', 0.02), fld('indice h', '11', 0.001), fld('dénomination', 'dy11', 0, 'Dy11')],
    '<p><b>Couplages.</b> HT : l\'enroulement de la rangée 1 va de A (marqué) vers C, celui de la rangée 2 de B vers A, celui de la rangée 3 de C vers B → <b>triangle, D</b>. BT : les extrémités marquées des trois enroulements sont reliées à une barre commune (neutre non sorti), les autres vont à c, a, b → <b>étoile, y</b>.</p>'
    '<p><b>Étape 1</b> : V̄<sub>AB</sub> à 0°, V̄<sub>BC</sub> à −120°, V̄<sub>CA</sub> à +120°.</p>'
    '<p><b>Étape 2</b> : colonne 1 : l\'enroulement HT va de A vers C : V̄<sub>AC</sub> = −V̄<sub>CA</sub>, à 120° − 180° = <b>−60°</b>.</p>'
    '<p><b>Étape 3</b> : l\'enroulement BT de la colonne 1 va du neutre n (marqué) vers c : V̄<sub>nc</sub> = −V̄<sub>cn</sub> à −60°, donc V̄<sub>cn</sub> à +120°. En séquence directe V̄<sub>an</sub> = V̄<sub>cn</sub>∠−120° = 0°, et en étoile V̄<sub>ab</sub> est en avance de 30° : <b>V̄<sub>ab</sub> à +30°</b>.</p>'
    '<p><b>Étape 4</b> : h = (0 − 30)/30 = −1 → −1 + 12 = <b>11</b>. Impair, cohérent avec un Dy.</p>'
    '<p>Contrôle colonne 2 : HT de B vers A, V̄<sub>BA</sub> à 180° ; BT de n vers a, V̄<sub>na</sub> à 180°, donc V̄<sub>an</sub> à 0°. Même résultat.</p>'
    '<div class="res">2e cas : <b>Dy11</b> (HT triangle, BT étoile sans neutre sorti, BT en avance de 30° sur la HT).</div>',
    '<p>Le piège de ce cas : la borne marquée de chaque enroulement BT est du côté du <b>neutre</b>. La tension en phase avec l\'enroulement HT est donc V̄<sub>nc</sub>, pas V̄<sub>cn</sub> : il faut inverser (+180°). Sans neutre sorti, on écrit « y » sans « n ».</p>',
    [('Notes 8 · méthode en 4 étapes', N8 + '#s5'), ('Notes 8 · indice horaire', N8 + '#s4')], claude=True))

B.append('''<h2 id="bilan">Bilan</h2>
<div class="box key"><strong>Après l'examen</strong>
Clique sur « Exporter mes réponses » (barre du haut) : le bilan [JUSTE] / [FAUX] / [VIDE] / [À CORRIGER PAR CLAUDE] est copié ; colle-le dans une conversation avec Claude pour analyser tes erreurs par concept et compléter ta feuille de notes. Le compteur du haut ne compte que les cases numériques vérifiées : les justifications (P2.d, P4.d, P5) se corrigent avec le corrigé ou avec le bouton « Demander à Claude ».</div>''')

B.append(lexique([('AR, AV', 'arrière (inductif, Q &gt; 0), avant (capacitif, Q &lt; 0)'), ('BT, HT', 'basse tension, haute tension'), ('FP', 'facteur de puissance P/S'),
                  ('m, m<sub>g</sub>', 'rapport par colonne (spires), rapport global (tensions de ligne)'), ('β, x', 'taux de charge S/S<sub>n</sub>'),
                  ('u<sub>cc</sub>', 'tension de court-circuit relative V<sub>cc</sub>/V<sub>n</sub>'), ('R<sub>fe</sub>, X<sub>m</sub>', 'résistance des pertes fer, réactance magnétisante'),
                  ('R<sub>LL</sub>', 'résistance mesurée entre deux bornes'), ('p<sub>js</sub>, p<sub>jr</sub>', 'pertes Joule stator, rotor'), ('P<sub>tr</sub>, P<sub>em</sub>', 'puissance transmise, électromagnétique'),
                  ('h', 'indice horaire'), ('V̄<sub>nN</sub>', 'déplacement du point neutre de la charge')],
                 [('Kapp', 'schéma simplifié du transformateur, branche magnétisante aux bornes'), ('Millman', 'théorème : tension d\'un nœud = ΣV̄Ȳ/ΣȲ'),
                  ('composantes symétriques', 'décomposition d\'un système déséquilibré en directe, inverse et homopolaire'), ('Boucherot', 'méthode : on additionne les P et les Q séparément')]))

if __name__ == '__main__':
    tb = '<span id="examtop"><span id="ptsbox">Points vérifiés : <b id="ptsnum">0</b> / <span id="ptstot">100</span></span></span>'
    ecrire(OUT, page('ELE3400 – Examen formatif final, corrigé intégré', 'Examen formatif final (corrigé)', '\n'.join(B), 'ele3400-examen-formatif', exam=True, toolbar_extra=tb))
