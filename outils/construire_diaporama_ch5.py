#!/usr/bin/env python3
"""Diaporama court d'introduction visuelle : chapitre 5, circuits triphasés déséquilibrés.
Contenu tiré uniquement des notes de cours du professeur (Chapitre 5.pdf)."""
import os
import sys
import cmath
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_intro import *  # noqa

CH = 'Chapitre 5 · Triphasé déséquilibré'
S = []


def P(m, deg):
    return cmath.rect(m, math.radians(deg))


def arr_c(x, y, z, k, c, w=3, dash=''):
    """Flèche depuis (x, y) pour le complexe z (échelle k px/unité) ; renvoie (svg, x2, y2)."""
    x2, y2 = x + k * z.real, y - k * z.imag
    return arrow(x, y, x2, y2, c, w, dash=dash), x2, y2


# ------------------------------------------------------------------ 1. Accueil
plan = [(2, 'Neutre présent : trois circuits indépendants'), (3, 'Neutre coupé : le point neutre se déplace'), (4, 'Charge en triangle et puissances'),
        (5, 'Composantes symétriques'), (6, 'Lexique')]
cards = (NAV_CARD
         + exam_card(['étoile 4 fils : Ī = V̄/Z phase par phase, puis Ī<sub>N</sub> = Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub>',
                      'composantes symétriques des courants (Ī₀, Ī₁, Ī₂) et Ī<sub>N</sub> = 3Ī₀',
                      'neutre ouvert : tension V̄<sub>nN</sub> par Millman, nouvelles tensions de phase',
                      'puissances P, Q, S phase par phase (méthode de Boucherot)'], 'Ce que l\'examen demande (problème P2)')
         + next_card('notes_ch5_triphase_desequilibre.html', 'simulateur du neutre coupé, calculateur de composantes symétriques, exercices type examen.'))
S.append(accueil(3, TH, CH, 'Quand les trois phases ne sont plus identiques',
                 'voir ce qui change quand les charges diffèrent d\'une phase à l\'autre : courant de neutre, déplacement du neutre, composantes symétriques.',
                 plan, cards, '<b>Ī<sub>N</sub></b> = courant dans le neutre · <b>V̄<sub>nN</sub></b> = tension entre le neutre de la charge et celui de la source'))

# ------------------------------------------------------------------ 2. Neutre présent
g = '<rect x="20" y="30" width="80" height="170" rx="6" class="bx b"/>' + T(60, 110, 'Source', 13, 'middle', fill='#cfe3f7') + T(60, 128, '120/208 V', 12, 'middle', fill='#cfe3f7')
rails = [(50, 'a', 'A'), (90, 'b', 'B'), (130, 'c', 'C')]
for yy, c, nm in rails:
    g += line(100, yy, 620, yy, COL[c], 2.5) + T(110, yy - 6, nm, 13, 'start', fill=COL[c])
g += line(100, 190, 620, 190, '#e3e6eb', 2.5) + T(110, 184, 'N', 13, 'start', 'q')
for (x, (yy, c, nm), lab) in zip([380, 480, 580], rails, ['8∠20° Ω', '6∠10° Ω', '12∠30° Ω']):
    g += line(x, yy, x, 190, COL[c], 2) + node(x, yy, COL[c]) + node(x, 190) + zv(x, 162, '', COL[c], h=36)
    g += T(x + 16, 158, 'Z' + sub(nm.lower()), 13, 'start', fill=COL[c]) + T(x + 16, 175, lab, 11.5, 'start', 'q')
g += grp('3-', arrow(300, 205, 220, 205, 'g', 3) + T(260, 225, 'Ī' + sub('N') + ' ≠ 0', 14, 'middle', fill='#d4f5dc'))
C0 = (200, 360)
k = 5.5
Ia, Ib, Ic = P(15, -20), P(20, -130), P(10, 90)
ph = T(160, 262, 'Courants (120 V par phase)', 13, 'middle', fill='#cfe3f7') + node(*C0)
for z, c, lb in [(Ia, 'a', 'Īa = 15∠−20°'), (Ib, 'b', 'Īb = 20∠−130°'), (Ic, 'c', 'Īc = 10∠90°')]:
    a_, x2, y2 = arr_c(C0[0], C0[1], z, k, c)
    ph += a_ + T(x2 + (8 if z.real >= 0 else -8), y2 + (16 if z.imag < 0 else -6), lb, 12, 'start' if z.real >= 0 else 'end', fill=COL[c])
g += grp('1-', ph)
x, y = 420, 280
ht = T(500, 262, 'Bout à bout', 13, 'middle', fill='#d4f5dc')
for z, c in [(Ia, 'a'), (Ib, 'b'), (Ic, 'c')]:
    a_, x, y = arr_c(x, y, z, k, c, 2.5)
    ht += a_
IN = Ia + Ib + Ic
a_, xe, ye = arr_c(420, 280, IN, k, 'g', 4)
ht += a_ + T(410, 322, 'Ī' + sub('N') + ' = 10.52∠−83.2° A', 13, 'end', fill='#d4f5dc')
g += grp('2-', ht)
right = zone(460,
             card('Étoile à 4 fils', '<p class="small">Le neutre impose V̄<sub>nN</sub> = 0 : chaque impédance reste sous sa tension de phase. Les trois phases sont <b>trois circuits monophasés indépendants</b>.</p><div class="formula sm">Ī<sub>a</sub> = V̄<sub>AN</sub>/Z<sub>a</sub> …</div>', 'b', s='0-1'),
             card('Le neutre ramène la différence', '<div class="formula sm">Ī<sub>N</sub> = Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub></div><p class="small">Les trois courants n\'ont plus le même module ni des écarts de 120° : leur somme ne se referme pas. L\'équivalent monophasé n\'existe plus.</p>', 'g', s='2-3'),
             fill('Réseau 120 V par phase, neutre présent : Z<sub>a</sub> = Z<sub>b</sub> = 10 Ω et Z<sub>c</sub> = 20 Ω (résistances). Module de Ī<sub>N</sub> (A) ?', '6',
                  '|Ī<sub>N</sub>| = 6 A', 'Ī<sub>a</sub> = 12∠0°, Ī<sub>b</sub> = 12∠−120°, Ī<sub>c</sub> = 6∠120°. Trois courants de 12 A s\'annuleraient : il reste (6 − 12)∠120° = 6∠−60° A.', 4))
S.append(slide(4, 'Neutre présent',
    head(CH, 'Neutre présent : trois circuits indépendants', 'calculer chaque courant de phase séparément et trouver le courant de neutre.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Trois charges différentes en étoile, avec le fil de neutre (exemple 5.1 du cours, 120 V par phase).',
            'Chaque courant vient de sa propre tension : Ī = V̄/Z. Modules et angles diffèrent.',
            'On les met bout à bout : la figure ne se referme pas, l\'écart est le courant de neutre.',
            'Ce courant circule dans le fil de neutre vers la source.',
            'À toi.'])
    + sig('<b>Z<sub>a</sub>, Z<sub>b</sub>, Z<sub>c</sub></b> = impédances des trois phases de la charge')))

# ------------------------------------------------------------------ 3. Neutre coupé
N = (230, 240)
kk = 1.55
src = {'A': P(120, 0), 'B': P(120, -120), 'C': P(120, 120)}
pts = {nm: (N[0] + kk * z.real, N[1] - kk * z.imag) for nm, z in src.items()}
cmap = {'A': 'a', 'B': 'b', 'C': 'c'}
VnN = P(28.33, -65.47)
n = (N[0] + kk * VnN.real, N[1] - kk * VnN.imag)
g = poly([pts['A'], pts['B'], pts['C'], pts['A']], '#3a4250', 1.5)
for nm, (x, y) in pts.items():
    g += node(x, y, COL[cmap[nm]], 5) + T(x + (14 if nm == 'A' else -10), y + (5 if nm == 'A' else (20 if nm == 'B' else -10)), nm, 15, 'middle', fill=COL[cmap[nm]])
g += grp('0-1', ''.join(line(N[0], N[1], x, y, COL[cmap[nm]], 2.5) for nm, (x, y) in pts.items()))
g += node(*N, r=5) + T(N[0] - 14, N[1] + 4, 'N', 14, 'end')
g += grp('2-', arrow(N[0], N[1], n[0], n[1], 'g', 3) + node(*n, COL['g'], 5) + T(n[0] + 10, n[1] + 14, 'n', 15, 'start', fill=COL['g'])
         + T(N[0] + 60, N[1] + 60, 'V̄' + sub('nN') + ' = 28.3∠−65.5° V', 13, 'start', fill='#d4f5dc'))
mods = {}
for nm, (x, y) in pts.items():
    mods[nm] = abs(src[nm] - VnN)
g += grp('3-', ''.join(line(n[0], n[1], x, y, COL[cmap[nm]], 3, ' stroke-dasharray="7 4"') for nm, (x, y) in pts.items()))
lbl = {'A': (pts['A'][0] - 70, pts['A'][1] - 28), 'B': (pts['B'][0] + 90, pts['B'][1] - 30), 'C': (pts['C'][0] + 95, pts['C'][1] + 60)}
g += grp('4-', ''.join(T(lbl[nm][0], lbl[nm][1], 'V' + sub(nm.lower() + 'n') + ' = %.0f V' % mods[nm], 14, 'middle', 'mono', COL[cmap[nm]]) for nm in 'ABC'))
g += T(560, 60, 'Même charge qu\'avant,', 13, 'middle', 'q') + T(560, 78, 'neutre coupé', 13, 'middle', 'q')
right = zone(460,
             card('Avant la coupure', '<p class="small">Avec le neutre, n est collé à N : chaque charge voit 120 V.</p>', 'b', s='0-1'),
             card('Méthode de Millman', '<div class="formula sm">V̄<sub>nN</sub> = (Y<sub>a</sub>V̄<sub>AN</sub> + Y<sub>b</sub>V̄<sub>BN</sub> + Y<sub>c</sub>V̄<sub>CN</sub>) / (Y<sub>a</sub> + Y<sub>b</sub> + Y<sub>c</sub>)</div><p class="small">Y = 1/Z. Sans fil de neutre, le point n se déplace vers la phase la plus chargée (la plus faible impédance).</p>', 'g', s='2-2'),
             card('Nouvelles tensions', '<div class="formula sm">V̄<sub>an</sub> = V̄<sub>AN</sub> − V̄<sub>nN</sub></div><p class="small">Une phase se retrouve en surtension, une autre en sous-tension : c\'est pourquoi on ne protège jamais le neutre par fusible.</p>', 'y', s='3-4'),
             mcq('Le neutre vient de se rompre (figure). Quelle charge subit la plus forte tension ?',
                 ['celle de la phase C, la plus éloignée du nouveau point n', 'celle de la phase B, la plus proche de n', 'les trois restent à 120 V', 'celle de la phase A, car V̄<sub>AN</sub> est la référence'], 0,
                 'La tension d\'une charge est la distance entre n et le sommet de sa phase. n s\'est rapproché de B : C, à l\'opposé, monte à 148 V.', 5))
S.append(slide(5, 'Neutre coupé',
    head(CH, 'Neutre coupé : le point neutre de la charge se déplace', 'comprendre la méthode de Millman et ses conséquences sur les tensions des charges.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Les trois sommets sont les tensions de la source ; N est son neutre.',
            'Avec le fil de neutre, la charge est branchée entre N et chaque sommet : trois tensions de 120 V.',
            'On coupe le neutre : le point commun n de la charge se déplace. Sa position est donnée par Millman (exemple 5.2 du cours).',
            'Chaque charge est maintenant branchée entre n et son sommet.',
            'Les longueurs ont changé : 111 V, 106 V et 148 V.',
            'À toi.'])
    + sig('<b>Y</b> = admittance 1/Z (en siemens, S) · <b>n, N</b> = neutre de la charge, de la source')))

# ------------------------------------------------------------------ 4. Triangle déséquilibré
tri = [(110, 40), (230, 220), (-10 + 0, 220)]
tri = [(130, 40), (240, 210), (20, 210)]
g = ''
for (p1, p2, c, lab, xo, yo, an) in [(tri[0], tri[1], 'a', 'Z' + sub('AB') + ' = 20 Ω', 196, 116, 'start'), (tri[1], tri[2], 'b', 'Z' + sub('BC') + ' = 15∠−40° Ω', 130, 238, 'middle'),
                                     (tri[2], tri[0], 'c', 'Z' + sub('CA') + ' = 12∠30° Ω', 64, 116, 'end')]:
    g += line(*p1, *p2, COL[c], 4) + T(xo, yo, lab, 12.5, an, fill=COL[c])
for (x, y), nm in zip(tri, 'ABC'):
    g += node(x, y, r=5) + T(x, y - 12 if nm == 'A' else y + 22, nm, 14, 'middle')
g += T(130, 270, 'V' + sub('L') + ' = 240 V', 13, 'middle', 'q')
O = (430, 170)
k = 6
IAB, ICA = P(12, 0), P(20, 90)
s1, x1, y1 = arr_c(O[0], O[1], IAB, k, 'a')
g += grp('1-', node(*O) + s1 + T(x1 - 20, y1 - 12, 'Ī' + sub('AB') + ' = 12∠0°', 12.5, 'middle', fill=COL['a'])
         + T(560, 40, 'Ī' + sub('AB') + ' = V̄' + sub('AB') + '/Z' + sub('AB'), 13, 'middle', 'mono', '#ffd6d1'))
s2, x2, y2 = arr_c(O[0], O[1], ICA, k, 'c')
s3, x3, y3 = arr_c(x1, y1, -ICA, k, 'c', 2.5, '6 4')
s4, x4, y4 = arr_c(O[0], O[1], IAB - ICA, k, 'g', 4)
g += grp('2-', s2 + T(x2 - 8, y2 + 4, 'Ī' + sub('CA') + ' = 20∠90°', 12.5, 'end', fill=COL['c']) + s3 + T(x3 + 10, (y1 + y3) / 2, '−Ī' + sub('CA'), 12.5, 'start', fill=COL['c'])
         + s4 + T((O[0] + x4) / 2 - 12, (O[1] + y4) / 2 + 10, 'Ī' + sub('A'), 15, 'end', fill=COL['g'])
         + T(560, 400, 'Ī' + sub('A') + ' = Ī' + sub('AB') + ' − Ī' + sub('CA') + ' = 23.3∠−59°', 13, 'middle', 'mono', '#d4f5dc')
         + T(560, 422, 'plus de √3 ni de 30° fixes', 12, 'middle', 'q'))
g += grp('3-', T(130, 320, 'Puissance de chaque branche', 13, 'middle', fill='#f6e3a8')
         + T(130, 345, 'P' + sub('AB') + ' = R' + sub('AB') + ' I' + sub('AB') + '² = 2880 W', 12.5, 'middle', 'mono', COL['a'])
         + T(130, 368, 'P' + sub('CA') + ' = 10.39 × 20² = 4157 W', 12.5, 'middle', 'mono', COL['c'])
         + T(130, 391, 'Q' + sub('CA') + ' = 6 × 20² = +2400 var', 12.5, 'middle', 'mono', COL['c'])
         + T(130, 420, 'puis on additionne (Boucherot)', 12, 'middle', 'q'))
right = zone(460,
             card('Branche par branche', '<p class="small">En triangle, chaque impédance est sous une tension de ligne connue : on calcule les trois courants de branche indépendamment, puis les courants de ligne par différence.</p>', 'b', s='0-2'),
             card('Puissances : phase par phase', '<div class="calc sm">P = Σ R I² &nbsp; Q = Σ X I²<br>S̄ = Σ V̄ Ī*</div><p class="small">P et Q s\'additionnent toujours ; S total = √(P² + Q²). Le FP global n\'est plus celui d\'une phase.</p>', 'g', s='3-3'),
             mcq('Une charge déséquilibrée est mesurée par deux wattmètres (montage d\'Aron, 3 fils). Qu\'est-ce qui reste valable ?',
                 ['P = P₁ + P₂ seulement', 'P = P₁ + P₂ et Q = √3(P₁ − P₂)', 'Q = √3(P₁ − P₂) seulement', 'aucune des deux formules'], 0,
                 'La somme vient seulement de Ī<sub>A</sub> + Ī<sub>B</sub> + Ī<sub>C</sub> = 0 (3 fils) : elle reste vraie. La formule de Q suppose des tensions et courants équilibrés.', 4))
S.append(slide(4, 'Triangle déséquilibré',
    head(CH, 'Charge en triangle déséquilibrée et puissances', 'calculer courants de branche, courants de ligne et puissances sans équivalent monophasé.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Trois impédances différentes en triangle sur un réseau 240 V.',
            'Chaque branche suit la loi d\'Ohm avec sa tension de ligne (V̄AB pris comme référence).',
            'Le courant de ligne est une différence de deux courants de branche : on la construit graphiquement.',
            'Les puissances se calculent branche par branche, puis s\'additionnent.',
            'À toi.'])
    + sig('<b>S̄</b> = puissance complexe P + jQ · <b>Ī*</b> = conjugué du courant')))

# ------------------------------------------------------------------ 5. Composantes symétriques
k = 0.75
V1, V2, V0 = P(100, 0), P(40, -60), P(25, 30)
a = P(1, 120)
panels = [(95, 'Directe (A-B-C)', [(V1, 'a'), (a * a * V1, 'b'), (a * V1, 'c')], 0, '#d4f5dc'),
          (275, 'Inverse (A-C-B)', [(V2, 'a'), (a * V2, 'b'), (a * a * V2, 'c')], 1, '#e4dafa'),
          (455, 'Homopolaire', [(V0, 'a'), (V0, 'b'), (V0, 'c')], 2, '#ffd8b0')]
g = ''
for cx, ttl, vs, st, tc in panels:
    h = T(cx, 22, ttl, 13.5, 'middle', fill=tc) + node(cx, 115)
    for j, (z, c) in enumerate(vs):
        off = (j - 1) * 6 if st == 2 else 0
        s_, x2, y2 = arr_c(cx + off, 115 + off, z, k, c, 3)
        h += s_
    g += grp('%d-' % st, h)
g += grp('0-', T(95, 208, 'V̄₁ = 100∠0°', 12.5, 'middle', 'mono', '#d4f5dc'))
g += grp('1-', T(275, 208, 'V̄₂ = 40∠−60°', 12.5, 'middle', 'mono', '#e4dafa'))
g += grp('2-', T(455, 208, 'V̄₀ = 25∠30°', 12.5, 'middle', 'mono', '#ffd8b0'))
g += grp('1-', T(185, 120, '+', 22, 'middle', fill='#e3e6eb')) + grp('2-', T(365, 120, '+', 22, 'middle', fill='#e3e6eb'))
O = (300, 350)
kb = 0.85
res = T(300, 236, 'Somme phase par phase : un système déséquilibré', 13.5, 'middle', fill='#cfe3f7') + node(*O)
for c, nm, comps in [('a', 'a', [V0, V1, V2]), ('b', 'b', [V0, a * a * V1, a * V2]), ('c', 'c', [V0, a * V1, a * a * V2])]:
    x, y = O
    for z, cc in zip(comps, ['o', 'g', 'v']):
        s_, x, y = arr_c(x, y, z, kb, cc, 1.8)
        res += s_
    tot = sum(comps)
    s_, xe, ye = arr_c(O[0], O[1], tot, kb, c, 4)
    res += s_ + T(xe + (10 if tot.real >= 0 else -10), ye + (16 if tot.imag < 0 else -6), 'V̄' + sub(nm) + ' = %.0f V' % abs(tot), 13, 'start' if tot.real >= 0 else 'end', 'mono', COL[c])
g += grp('3-', res)
right = zone(460,
             card('Théorème de Fortescue', '<p class="small">Tout système triphasé déséquilibré est la somme de trois systèmes <b>équilibrés</b> : direct, inverse (séquence inversée) et homopolaire (trois phaseurs identiques).</p>', 'b', s='0-2'),
             card('Calcul (a = 1∠120°)', '<div class="calc sm">V̄₀ = (V̄<sub>a</sub> + V̄<sub>b</sub> + V̄<sub>c</sub>)/3<br>V̄₁ = (V̄<sub>a</sub> + aV̄<sub>b</sub> + a²V̄<sub>c</sub>)/3<br>V̄₂ = (V̄<sub>a</sub> + a²V̄<sub>b</sub> + aV̄<sub>c</sub>)/3</div>'
                  '<p class="small">Mêmes formules pour les courants : Ī<sub>N</sub> = 3Ī₀. Taux de déséquilibre k₂ = V₂/V₁ (inverse), k₀ = V₀/V₁.</p>', 'g', s='3-3'),
             mcq('Une charge en étoile <b>sans fil de neutre</b> est déséquilibrée. Que vaut la composante homopolaire Ī₀ des courants de ligne ?',
                 ['zéro, car Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub> = 0', 'le tiers du courant de la phase la plus chargée', 'la même valeur que Ī₁', 'on ne peut rien dire'], 0,
                 'Ī₀ = (Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub>)/3 et, sans neutre, la loi des nœuds impose une somme nulle. Seul un fil de neutre (ou la terre) laisse passer du courant homopolaire : Ī<sub>N</sub> = 3Ī₀.', 4))
S.append(slide(4, 'Composantes symétriques',
    head(CH, 'Les composantes symétriques', 'voir un système déséquilibré comme la somme de trois systèmes équilibrés.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Un système direct : trois phaseurs égaux, séquence A-B-C (celle de la source).',
            'Un système inverse : trois phaseurs égaux, séquence A-C-B. Il crée un champ qui tourne à l\'envers dans les moteurs (échauffement).',
            'Un système homopolaire : trois phaseurs identiques, en phase. Il ne peut circuler que par le neutre.',
            'Pour chaque phase, on additionne ses trois composantes (orange, vert, violet) : on obtient trois tensions inégales, sans 120° entre elles.',
            'À toi.'])
    + sig('<b>V̄₀, V̄₁, V̄₂</b> = composantes homopolaire, directe, inverse · <b>k₂</b> = taux de déséquilibre inverse')))

# ------------------------------------------------------------------ 6. Lexique
S.append(lexique([('a', 'opérateur de rotation 1∠120°'), ('Ī<sub>N</sub>', 'courant dans le fil de neutre (= 3Ī₀)'), ('k₂, k₀', 'taux de déséquilibre inverse V₂/V₁ et homopolaire V₀/V₁'),
                  ('n, N', 'neutre de la charge, de la source'), ('S̄', 'puissance complexe P + jQ = V̄Ī*'),
                  ('V̄<sub>nN</sub>', 'tension de déplacement du neutre (Millman)'), ('V̄₀, V̄₁, V̄₂', 'composantes homopolaire, directe, inverse'),
                  ('Y', 'admittance 1/Z (S)'), ('Z<sub>a</sub>, Z<sub>b</sub>, Z<sub>c</sub>', 'impédances de phase d\'une charge en étoile'),
                  ('Z<sub>AB</sub>, Z<sub>BC</sub>, Z<sub>CA</sub>', 'impédances de branche d\'une charge en triangle')]))

deck('diaporama_ch5_triphase_desequilibre.html', 'ELE3400 – Diaporama ch. 5 : triphasé déséquilibré', CH, S)
