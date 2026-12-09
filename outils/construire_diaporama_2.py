#!/usr/bin/env python3
"""Construit 1_mes_documents/diaporama_2_decimaux.html (diaporama animé du thème 2)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(__file__), '..', '1_mes_documents', 'diaporama_2_decimaux.html')
S = []


# ---------------------------------------------------------------- 1. Accueil
plan = [(2, 'Virgule fixe ou flottante : où tombent les valeurs'), (3, 'Lire un format UQm.n / Qm.n, bit par bit'),
        (4, 'Encoder un nombre négatif'), (5, 'Additionner deux formats différents (décalages)'),
        (6, 'Multiplier : où va la virgule ?'), (7, 'Décoder un float IEEE 754'),
        (8, 'Valeurs spéciales et sous-normaux'), (9, 'La FPU du Cortex-M4 en action'),
        (10, 'Révision : le format flottant « jouet » de l\'examen'), (11, 'Révision : pour ta feuille de notes'),
        (12, 'Lexique des sigles')]
planh = ''.join('<li><a href="#" data-go="%d"><span class="pn">%d</span>%s</a></li>' % (n, n, t) for n, t in plan)
S.append(slide(0, 'Accueil du diaporama',
    head('Thème 2 sur 7 · Diaporama', 'Les nombres décimaux, en images',
         'voir comment un processeur range et calcule des nombres à virgule : bits, virgule imaginaire, exposant.')
    + '<div class="content">' + chips(2, THEMES) + '<div class="cols2">'
    '<div><div class="card b"><div class="ct">Comment avancer</div>'
    '<p><span class="key">→</span> ou <span class="key">Espace</span> : étape suivante (les schémas se construisent). <span class="key">←</span> : revenir. <span class="key">R</span> : recommencer la diapo.</p></div>'
    '<div class="card y"><div class="ct">Ce que l\'examen demande</div><p>Décoder / encoder en virgule fixe, additionner des formats différents en assembleur (Q4 d\'un ancien examen), décoder un float, et le format flottant « jouet » de 8 bits (Q3, diapo 10).</p></div>'
    '<div class="card"><div class="ct">À quoi sert ce diaporama</div><p>À <b>visualiser</b> la matière. Les explications détaillées et les exercices sont dans <a href="revision_2_decimaux.html">revision_2_decimaux.html</a>.</p></div></div>'
    '<div class="card"><div class="ct">Plan (clique pour y aller)</div><ol class="plan">' + planh + '</ol></div>'
    '</div></div>'
    + sig('<b>UQm.n / Qm.n</b> : formats en virgule fixe (U = <i>Unsigned</i>, non signé ; m bits entiers, n bits de fraction) · '
          '<b>IEEE</b> = <i>Institute of Electrical and Electronics Engineers</i>, auteur de la norme 754 des float · '
          '<b>FPU</b> = <i>Floating-Point Unit</i>, unité de calcul des float · <b>Q3, Q4</b> = questions 3 et 4 d\'un ancien examen')))

# ---------------------------------------------------------------- 2. Fixe vs flottant
def xv(v):
    return 60 + v * 135
ax = ''
for y, lab in ((70, 'virgule fixe UQ3.2'), (190, 'virgule flottante (jouet)')):
    ax += '<line x1="60" y1="%d" x2="1140" y2="%d" stroke="#6b7280" stroke-width="2"/>' % (y, y)
    ax += T(1140, y - 34, lab, 15, 'end', 'q') if y > 100 else T(60, y - 34, lab, 15, cls='q')
    for v in range(9):
        ax += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#6b7280"/>' % (xv(v), y - 6, xv(v), y + 6)
        ax += T(xv(v), y + 26, str(v), 13, 'middle', 'mono q')
fx = ''.join('<circle cx="%.1f" cy="70" r="5" fill="#6cb6ff"/>' % xv(k * 0.25) for k in range(32))
fl = []
for e in range(-2, 3):
    for m in range(4):
        fl.append((1 + m / 4) * 2 ** e)
flh = ''.join('<circle cx="%.1f" cy="190" r="5" fill="#d2a8ff"/>' % xv(v) for v in fl)
S.append(slide(4, 'Fixe ou flottant',
    head('Fixe ou flottant', 'Où tombent les valeurs représentables ?',
         'voir la différence entre virgule fixe (écart constant) et virgule flottante (écart qui grandit avec le nombre).')
    + '<div class="content"><svg viewBox="0 0 1200 240" width="1200" height="240">' + ax +
    '<g data-s="1">' + fx + '</g>'
    '<g data-s="1">' + T(1140, 30, 'écart constant : 2⁻² = 0,25', 14, 'end', fill='#cfe3f7') + '</g>'
    '<g data-s="2">' + flh + '</g>'
    '<g data-s="2"><path d="M%.1f,160 L%.1f,160" stroke="#d2a8ff" stroke-width="2"/>' % (xv(0.25), xv(0.5)) +
    T(xv(0.37), 152, 'écart 0,0625', 12, 'middle', fill='#e4dafa') +
    '<path d="M%.1f,160 L%.1f,160" stroke="#d2a8ff" stroke-width="2"/>' % (xv(4), xv(5)) +
    T(xv(4.5), 152, 'écart 1', 12, 'middle', fill='#e4dafa') + '</g>'
    '</svg>'
    '<div class="stack" style="margin-top:10px;height:140px"><div class="cols2" data-s="3" data-e="3">'
    '<div class="card b"><div class="ct">Virgule fixe : un entier et une virgule imaginaire</div><p>Rapide (calcul entier), pas besoin de FPU. Il faut connaître la plage des valeurs à l\'avance.</p></div>'
    '<div class="card v"><div class="ct">Virgule flottante : mantisse × 2<sup>exposant</sup></div><p>Très grande plage, précision relative constante. Demande une FPU (ou un calcul logiciel lent).</p></div>'
    '</div>'
    '<div class="mcq" data-s="4"><div class="qq">Capteur entre 0 et 3,3 V, microcontrôleur sans FPU, calcul rapide : quel choix ?</div>'
    '<div class="opts"><button class="opt" data-ok>Virgule fixe</button><button class="opt">Virgule flottante</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : la plage est connue et petite, et sans FPU chaque opération float serait une fonction logicielle lente. La virgule fixe fait le calcul avec des instructions entières.</div></div>'
    '</div></div>'
    + caps(['Deux façons de ranger un nombre à virgule dans un nombre fini de bits. Regardons où tombent les valeurs possibles entre 0 et 8.',
            'Virgule fixe UQ3.2 : toutes les valeurs sont espacées de 0,25, de 0 jusqu\'à 7,75. Écart constant, plage limitée.',
            'Virgule flottante : beaucoup de valeurs près de 0, de moins en moins quand le nombre grandit. L\'écart double à chaque puissance de 2.',
            'Résultat : la virgule fixe est simple et rapide, la flottante couvre une très grande plage.',
            'À toi : quel choix pour ce cas ?'])))

# ---------------------------------------------------------------- 3. Lire un format
bits = '10101101'
w_uq = ['2⁴ = 16', '2³ = 8', '2² = 4', '2¹ = 2', '2⁰ = 1', '2⁻¹ = 0,5', '2⁻² = 0,25', '2⁻³ = 0,125']
g = ''
for i, b in enumerate(bits):
    x = 140 + i * 115 + (30 if i >= 5 else 0)
    hl = ' data-hl="1-2,4-"' if b == '1' else ''
    cls = 'bx'
    g += '<g%s><rect class="%s" x="%d" y="40" width="95" height="70" rx="8"/></g>' % (hl, cls, x)
    if i == 0:
        g += '<rect data-s="3" x="%d" y="40" width="95" height="70" rx="8" fill="none" stroke="#d2a8ff" stroke-width="3"/>' % x
    g += T(x + 47, 88, b, 32, 'middle', 'mono')
    wt = w_uq[i] if i else '0=2⁴ = 16|3=−2⁴ = −16'
    if i == 0:
        g += '<text x="%d" y="140" font-size="14" text-anchor="middle" class="mono" fill="#f6e3a8" data-s="1" data-txt="%s">2⁴ = 16</text>' % (x + 47, wt)
    else:
        g += '<text x="%d" y="140" font-size="14" text-anchor="middle" class="mono" fill="#f6e3a8" data-s="1">%s</text>' % (x + 47, wt)
g += '<g data-s="1"><circle cx="%d" cy="100" r="7" fill="#f2cc60"/>' % (140 + 5 * 115 + 2) + T(140 + 5 * 115 + 2, 30, 'virgule', 13, 'middle', fill='#f2cc60') + '</g>'
g += T(140, 22, 'les mêmes 8 bits rangés dans un registre', 14, cls='q')
S.append(slide(5, 'Lire un format',
    head('Les formats UQm.n et Qm.n', 'Lire un nombre en virgule fixe, bit par bit',
         'décoder le même motif 10101101 en UQ5.3 (21,625) puis en Q4.3 (−10,375).')
    + '<div class="content"><svg viewBox="0 0 1200 160" width="1200" height="160">' + g + '</svg>'
    '<div class="cols2" style="margin-top:6px">'
    '<div>'
    '<div class="stack" style="height:70px"><div class="calc" data-s="0" data-e="1">Comme entier : 10101101 = 128 + 32 + 8 + 4 + 1 = <b>173</b></div>'
    '<div class="calc" data-s="2"><b>UQ5.3</b> : 16 + 4 + 1 + 0,5 + 0,125 = <b>21,625</b><br>raccourci : 173 / 2³ = 173 / 8 = 21,625</div></div>'
    '<div class="calc" data-s="4"><b>Q4.3</b> : −16 + 4 + 1 + 0,5 + 0,125 = <b>−10,375</b><br>raccourci : (173 − 256) / 8 = −83 / 8 = −10,375</div>'
    '<div class="fill" data-s="5" style="margin-top:8px"><div class="qq">Combien de bits au total pour Q3.12 ?</div>'
    '<input data-ans="16" placeholder="nombre de bits"><button class="chk">Vérifier</button><button class="rst">Recommencer</button><span class="sol">Réponse : 16</span>'
    '<div class="why">Explication : 1 bit de signe + 3 bits entiers + 12 bits de fraction = 16. En Qm.n, le bit de signe ne compte pas dans m.</div></div>'
    '</div>'
    '<div>'
    '<div class="card b"><div class="ct">UQm.n (non signé)</div><p>m bits entiers + n bits de fraction = m + n bits. Valeur = entier / 2<sup>n</sup>. Écart (résolution) : 2<sup>−n</sup>.</p></div>'
    '<div class="card v" data-s="3"><div class="ct">Qm.n (signé, complément à 2)</div><p>1 bit de signe + m + n = m + n + 1 bits. Le bit de signe pèse <b>−2<sup>m</sup></b>. Plage : −2<sup>m</sup> à 2<sup>m</sup> − 2<sup>−n</sup>.</p></div>'
    '</div></div></div>'
    + caps(['Un registre contient seulement des bits. C\'est nous qui décidons où est la virgule.',
            'En UQ5.3, on place une virgule imaginaire avant les 3 derniers bits. Chaque bit a un poids : 16, 8, 4, 2, 1, puis 0,5, 0,25, 0,125.',
            'On additionne les poids des bits à 1 : 21,625. Plus rapide : l\'entier (173) divisé par 2³.',
            'En Q4.3 (signé), seul le bit de gauche change de rôle : il pèse maintenant −16.',
            'Même motif, autre format : −10,375. Le format ne se voit pas dans les bits, il faut le connaître.',
            'À toi : combien de bits pour un Q3.12 ?'])))

# ---------------------------------------------------------------- 4. Encoder un négatif
pos = '00101000'
neg = '11011000'
g = T(150, 22, 'Q3.4 : 1 bit de signe, 3 bits entiers, 4 bits de fraction (8 bits)', 14, cls='q')
for i in range(8):
    x = 150 + i * 110 + (30 if i >= 4 else 0)
    hl = ' data-hl="4-"' if pos[i] != neg[i] else ''
    g += '<g%s><rect class="bx%s" x="%d" y="40" width="90" height="70" rx="8"/></g>' % (hl, ' v' if i == 0 else '', x)
    g += '<text x="%d" y="88" font-size="32" text-anchor="middle" class="mono" data-txt="0=|2=%s|4=%s"></text>' % (x + 45, pos[i], neg[i])
    wt = ['−8', '4', '2', '1', '0,5', '0,25', '0,125', '0,0625'][i]
    g += T(x + 45, 136, wt, 14, 'middle', 'mono', '#f6e3a8')
g += '<circle cx="%d" cy="100" r="7" fill="#f2cc60"/>' % (150 + 4 * 110 + 10)
S.append(slide(5, 'Encoder',
    head('Encoder', 'Encoder −2,5 en Q3.4, à la main',
         'passer d\'un nombre réel à ses bits : multiplier par 2ⁿ, puis le complément à 2 pour un négatif.')
    + '<div class="content"><svg viewBox="0 0 1200 150" width="1200" height="150">' + g + '</svg>'
    '<div class="cols2" style="margin-top:8px"><div>'
    '<div class="calc" data-s="1">1. Encoder = l\'inverse de décoder : multiplier par 2⁴ = 16<br>2,5 × 16 = <b>40</b></div>'
    '<div class="calc" data-s="2">2. 40 = 0010 1000 → 0010,1000 = 2 + 0,5 = 2,5</div>'
    '<div class="calc" data-s="3">3. −2,5 → −40. Complément à 2 sur 8 bits : 256 − 40 = <b>216</b></div>'
    '</div><div>'
    '<div class="calc" data-s="4">4. 216 = 1101 1000 = <b>0xD8</b></div>'
    '<div class="calc" data-s="5">5. Vérification : −8 + 4 + 1 + 0,5 = <b>−2,5</b></div>'
    '<div class="card r small" data-s="5"><div class="ct">Piège</div><p>Le « 5 » de 2,5 n\'est pas 101 en binaire : c\'est 0,5 = 0,1₂. On ne code jamais la partie entière et la partie décimale séparément.</p></div>'
    '</div></div></div>'
    + caps(['On veut ranger −2,5 dans un Q3.4. Les poids des bits sont sous les cases ; le bit de signe pèse −8.',
            'Décoder, c\'est diviser par 2ⁿ ; encoder, c\'est donc multiplier par 2ⁿ (puis arrondir à l\'entier).',
            '40 en binaire sur 8 bits. La virgule est entre les deux groupes de 4 bits : on lit bien 2,5.',
            'Pour un négatif, on prend le complément à 2 de l\'entier : 2⁸ − 40.',
            'Les bits qui changent sont en surbrillance. Résultat : 0xD8.',
            'On vérifie avec les poids : le bit de signe donne −8, et le reste remonte à −2,5.'])))

# ---------------------------------------------------------------- 5. Addition de formats différents
CW = 28
X0 = 150


def bar(y, nint, label, key):
    """Registre de 32 bits : signe, nint bits entiers, le reste en fraction."""
    h = ''
    for k in range(32):
        cls = 'sgn' if k == 0 else ('int' if k <= nint else 'frc')
        h += '<rect class="cell %s" x="%d" y="%d" width="%d" height="40"/>' % (cls, X0 + k * CW, y, CW - 2)
    h += T(X0 + 13, y + 26, 'S', 13, 'middle', fill='#e4dafa')
    return h


def frame(y, label):
    return ('<rect x="%d" y="%d" width="%d" height="44" rx="4" fill="none" stroke="#6b7280" stroke-width="1.5"/>' % (X0 - 2, y - 2, 32 * CW + 2)
            + T(X0 - 12, y + 26, label, 15, 'end'))


g = ''
g += frame(40, 'a') + frame(130, 'b')
g += '<g data-pos="0=0,0|2=%d,0">' % (2 * CW) + bar(40, 3, '', 'a')
g += '<g data-hl="2-"><rect class="lost" x="%d" y="40" width="%d" height="40"/></g>' % (X0 + 30 * CW, 2 * CW - 2)
g += '</g>'
g += '<g data-s="2">' + ''.join('<rect class="cell sgn ext" x="%d" y="40" width="%d" height="40"/>' % (X0 + k * CW, CW - 2) for k in range(2)) + '</g>'
g += '<g data-pos="0=0,0|3=%d,0">' % CW + bar(130, 4, '', 'b')
g += '<g data-hl="3-"><rect class="lost" x="%d" y="130" width="%d" height="40"/></g>' % (X0 + 31 * CW, CW - 2)
g += '</g>'
g += '<g data-s="3"><rect class="cell sgn ext" x="%d" y="130" width="%d" height="40"/></g>' % (X0, CW - 2)
# virgules
g += '<line x1="%d" y1="30" x2="%d" y2="92" stroke="#f2cc60" stroke-width="3" data-pos="0=0,0|2=%d,0"/>' % (X0 + 4 * CW - 1, X0 + 4 * CW - 1, 2 * CW)
g += '<line x1="%d" y1="120" x2="%d" y2="182" stroke="#f2cc60" stroke-width="3" data-pos="0=0,0|3=%d,0"/>' % (X0 + 5 * CW - 1, X0 + 5 * CW - 1, CW)
g += T(X0 + 32 * CW + 70, 66, '<tspan data-txt="0=Q3.28|2=Q5.26">Q3.28</tspan>', 15, fill='#f6e3a8')
g += T(X0 + 32 * CW + 70, 156, '<tspan data-txt="0=Q4.27|3=Q5.26">Q4.27</tspan>', 15, fill='#f6e3a8')
g += '<g data-s="4">' + frame(230, 'a + b') + bar(230, 5, '', 'r') + '<line x1="%d" y1="220" x2="%d" y2="282" stroke="#f2cc60" stroke-width="3"/>' % (X0 + 6 * CW - 1, X0 + 6 * CW - 1) + T(X0 + 32 * CW + 70, 256, 'Q5.26', 15, fill='#f6e3a8') + '</g>'
g += '<g data-s="1" data-e="3"><line x1="%d" y1="20" x2="%d" y2="190" stroke="#f2cc60" stroke-dasharray="4 4"/>' % (X0 + 6 * CW - 1, X0 + 6 * CW - 1) + T(X0 + 6 * CW + 4, 16, 'virgule visée : 26 bits de fraction', 13, fill='#f2cc60') + '</g>'
code = [('ASR R0, R0, #2', '2', 'a : Q3.28 → Q5.26 (garde le signe)'), ('ASR R1, R1, #1', '3', 'b : Q4.27 → Q5.26'),
        ('ADD R0, R0, R1', '4', 'même format : addition entière'), ('BX  LR', '4', 'résultat Q5.26 dans R0')]
ch = ''.join('<div class="cline" data-hl="%s"><span class="mono">%s</span><span class="cm">@ %s</span></div>' % (h, c, m) for c, h, m in code)
S.append(slide(4, 'Additionner',
    head('Addition · Q4 d\'un ancien examen', 'Additionner un Q3.28 et un Q4.27 (résultat en Q5.26)',
         'voir pourquoi il faut aligner les virgules et ce que fait ASR sur les bits.')
    + '<div class="content"><svg viewBox="0 0 1200 290" width="1200" height="290">' + g + '</svg>'
    '<div class="cols2"><div class="code2">' + ch + '</div>'
    '<div class="legend2"><span class="lg2 sgn">signe</span><span class="lg2 int">bits entiers</span><span class="lg2 frc">bits de fraction</span><span class="lg2 ext">copie du signe (ASR)</span><span class="lg2 lost">bits perdus</span></div></div></div>'
    + caps(['Deux registres de 32 bits : la virgule (trait jaune) n\'est pas au même endroit. On ne peut pas les additionner tels quels.',
            'On vise le format du résultat, Q5.26 : la virgule doit être après 6 bits (signe + 5 bits entiers) pour les deux.',
            'ASR R0, R0, #2 : tous les bits de a glissent de 2 cases vers la droite. Les 2 bits de poids faible sortent (petite perte de précision) et le signe est recopié à gauche.',
            'ASR R1, R1, #1 : b glisse d\'une case. Les virgules sont maintenant alignées. (LSR serait faux : il mettrait des 0 et casserait les négatifs.)',
            'Même format : une addition entière ordinaire suffit. Q5.26 a assez de bits entiers pour que la somme ne déborde jamais.'])
    + sig('<b>ASR</b> = <i>Arithmetic Shift Right</i>, décalage à droite qui recopie le bit de signe · <b>LSR</b> = <i>Logical Shift Right</i>, décalage à droite qui met des 0')))

# ---------------------------------------------------------------- 6. Multiplication
def ZX(i):
    return 10 + i * 172
g = ('<rect class="bx b" x="10" y="10" width="300" height="44" rx="6"/>' + T(160, 38, 'R0 = a (UQ16.16)', 15, 'middle') +
     T(345, 40, '×', 24, 'middle') +
     '<rect class="bx b" x="380" y="10" width="300" height="44" rx="6"/>' + T(530, 38, 'R1 = b (UQ16.16)', 15, 'middle'))
zones = [('bits 63-48', 'entier haut', 'doit valoir 0', 'r'),
         ('bits 47-32', 'partie entière', 'gardée', 'k'), ('bits 31-16', 'fraction haute', 'gardée', 'k'),
         ('bits 15-0', 'fraction basse', 'perdue', 'r')]
g += '<g data-s="1">' + T(10, 104, 'UMULL R2, R3, R0, R1 : produit sur 64 bits, en UQ32.32', 14, fill='#cfe3f7')
for i, (b, n, f, k) in enumerate(zones):
    x = ZX(i)
    g += '<g data-hl="%s"><rect class="bx" x="%d" y="116" width="168" height="56" rx="4"/></g>' % ('2-' if k == 'k' else '', x)
    g += T(x + 84, 140, n, 14, 'middle') + T(x + 84, 160, b, 12, 'middle', 'mono q')
    g += '<text x="%d" y="192" font-size="12" text-anchor="middle" fill="%s" data-s="2">%s</text>' % (x + 84, '#7ee787' if k == 'k' else '#ff8b80', f)
g += T(ZX(1) - 2, 214, 'R3 (32 bits du haut)', 13, 'middle', 'q') + T(ZX(3) - 2, 214, 'R2 (32 bits du bas)', 13, 'middle', 'q') + '</g>'
g += '<rect x="%d" y="296" width="344" height="56" rx="6" fill="none" stroke="#6b7280" stroke-dasharray="5 4" data-s="2"/>' % (ZX(1) - 2)
g += T(ZX(2) - 2, 380, 'R0 = résultat en UQ16.16 (bits 47 à 16)', 14, 'middle', fill='#d4f5dc', extra=' data-s="5"')
g += ('<g data-s="3" data-pos="0=0,0|3=0,180"><rect class="bx g" x="%d" y="116" width="168" height="56" rx="4"/>' % ZX(1) + T(ZX(1) + 84, 150, 'entier', 14, 'middle', fill='#d4f5dc') + '</g>')
g += ('<g data-s="4" data-pos="0=0,0|4=0,180"><rect class="bx g" x="%d" y="116" width="168" height="56" rx="4"/>' % ZX(2) + T(ZX(2) + 84, 150, 'fraction', 14, 'middle', fill='#d4f5dc') + '</g>')
code = [('UMULL R2, R3, R0, R1', '1', 'R3:R2 = R0 × R1 (64 bits)'), ('LSLS  R3, R3, #16', '3', 'bits 47-32 → haut du résultat'),
        ('LSRS  R2, R2, #16', '4', 'bits 31-16 → bas du résultat'), ('ORR   R0, R2, R3', '5', 'assembler les deux moitiés')]
ch = ''.join('<div class="cline" data-hl="%s"><span class="mono">%s</span><span class="cm">@ %s</span></div>' % (h, c, m) for c, h, m in code)
S.append(slide(5, 'Multiplier',
    head('Multiplication', 'Multiplier deux UQ16.16 : où va la virgule ?',
         'voir que les bits de fraction s\'additionnent et quels bits du produit on garde.')
    + '<div class="content split7"><svg viewBox="0 0 700 400" width="700" height="400">' + g + '</svg>'
    '<div><div class="card y"><div class="ct">La règle</div><p>Les bits de fraction <b>s\'additionnent</b> : 16 + 16 = 32.</p><p>Signé : Qa.b × Qc.d → Q(a+c+1).(b+d)<br>Non signé : UQa.b × UQc.d → UQ(a+c).(b+d)</p></div>'
    '<div class="code2">' + ch + '</div>'
    '<p class="small q">En signé, même code avec SMULL. Q15 × Q15 → Q1.30, puis décalage de 15 vers la droite.</p></div></div>'
    + caps(['On multiplie deux nombres qui ont chacun 16 bits de fraction.',
            'UMULL donne le produit complet sur 64 bits, dans deux registres. Il a 16 + 16 = 32 bits de fraction : c\'est un UQ32.32.',
            'Pour revenir en UQ16.16, on garde les bits 47 à 16. Les 16 bits du bas sont perdus, ceux du haut doivent être nuls.',
            'LSLS R3, R3, #16 : la partie entière (bas de R3) monte dans la moitié haute du résultat.',
            'LSRS R2, R2, #16 : la fraction haute (haut de R2) descend dans la moitié basse.',
            'ORR assemble les deux moitiés : R0 contient le produit en UQ16.16.'])
    + sig('<b>UMULL / SMULL</b> = <i>Unsigned / Signed Multiply Long</i>, multiplication 32 × 32 → 64 bits · <b>LSLS / LSRS</b> : décalages logiques à gauche / à droite (S : met à jour les flags) · <b>ORR</b> : OU bit à bit')))

# ---------------------------------------------------------------- 7. IEEE 754 décoder
hexs = 'C1FF0000'
binv = ''.join(format(int(c, 16), '04b') for c in hexs)
g = ''
for k in range(32):
    x = 120 + k * 30
    fld = 0 if k == 0 else (1 if k <= 8 else 2)
    hl = ['2-', '2-', '2-'][fld]
    cls = ['s', 'e', 'f'][fld]
    g += '<g data-hl="%s" class="fld %s"><rect class="bx" x="%d" y="70" width="27" height="44" rx="3"/></g>' % (hl, cls, x)
    g += '<text x="%d" y="99" font-size="17" text-anchor="middle" class="mono" data-s="1">%s</text>' % (x + 13, binv[k])
for i, c in enumerate(hexs):
    x = 120 + i * 120
    g += T(x + 58, 50, c, 26, 'middle', 'mono', '#f6e3a8')
    g += '<path d="M%d,58 L%d,62 L%d,62 L%d,58" fill="none" stroke="#4a5263"/>' % (x + 2, x + 2, x + 116, x + 116)
g += T(120, 20, '0xC1FF0000', 16, cls='mono q')
g += ('<g data-s="2">' + T(133, 140, 'S', 15, 'middle', fill='#e4dafa') + T(120 + 30 * 4.5, 140, 'exposant (8 bits)', 15, 'middle', fill='#cfe3f7') +
      T(120 + 30 * 20.5, 140, 'fraction (23 bits)', 15, 'middle', fill='#d4f5dc') + '</g>')
S.append(slide(5, 'Décoder un float',
    head('IEEE 754', 'Décoder le float 0xC1FF0000',
         'découper les 32 bits en signe, exposant et fraction, et retrouver −31,875 sans calculatrice.')
    + '<div class="content"><svg viewBox="0 0 1200 160" width="1200" height="160">' + g + '</svg>'
    '<div class="cols2" style="margin-top:6px"><div>'
    '<div class="card"><div class="ct">La formule (float, 32 bits)</div><p class="mono">valeur = (−1)<sup>S</sup> × (1 + fraction) × 2<sup>E − 127</sup></p><p class="small">Le « 1 + » est le bit implicite : il n\'est pas stocké. Double : 11 bits d\'exposant, biais 1023.</p></div>'
    '<div class="calc" data-s="3">S = 1 → négatif<br>E = 1000 0011 = 131 → 131 − 127 = <b>4</b></div>'
    '</div><div>'
    '<div class="calc" data-s="4">fraction = 0,1111111₂ → 1 + fraction = <b>1,1111111₂</b></div>'
    '<div class="calc" data-s="5">1,1111111₂ × 2⁴ : la virgule avance de 4 rangs<br>= 11111,111₂ = 31 + 0,875 → <b>−31,875</b></div>'
    '<div class="card small" data-s="5"><div class="ct">Dans l\'autre sens</div><p>14,5 = 1110,1₂ = 1,1101₂ × 2³ → S = 0, E = 130, fraction 1101… → 0x41680000.</p></div>'
    '</div></div></div>'
    + caps(['Un float est rangé sur 32 bits. On part de l\'hexadécimal donné dans l\'énoncé.',
            'Chaque chiffre hexadécimal donne 4 bits : C = 1100, 1 = 0001, F = 1111…',
            'On découpe : 1 bit de signe, 8 bits d\'exposant, 23 bits de fraction.',
            'Le signe donne le sens ; l\'exposant stocké a un biais de 127, qu\'on enlève.',
            'On remet le bit implicite devant la fraction : 1,1111111 en binaire.',
            '× 2⁴ revient à déplacer la virgule de 4 rangs vers la droite : −31,875.'])))

# ---------------------------------------------------------------- 8. Valeurs spéciales
g = T(60, 22, 'exposant E (8 bits)', 14, cls='q')
segs = [(60, 90, 'E = 0', '1-2', 'v'), (150, 900, 'E = 1 à 254 : nombres normaux', '3', 'b'), (1050, 90, 'E = 255', '4', 'r')]
for x, w, t, h, c in segs:
    g += '<g data-hl="%s"><rect class="bx %s" x="%d" y="34" width="%d" height="50" rx="6"/></g>' % (h, c, x, w)
    g += T(x + w / 2, 65, t, 15, 'middle')
g += '<g data-s="1">' + T(105, 108, 'F = 0 : ±0', 13, 'middle', fill='#e4dafa') + '</g>'
g += '<g data-s="2">' + T(105, 126, 'F ≠ 0 : sous-normal', 13, 'middle', fill='#e4dafa') + '</g>'
g += '<g data-s="3">' + T(600, 108, '(−1)ˢ × 1,F × 2^(E − 127)', 14, 'middle', 'mono', '#cfe3f7') + '</g>'
g += '<g data-s="4">' + T(1095, 108, 'F = 0 : ±∞', 13, 'middle', fill='#ffd2cc') + T(1095, 126, 'F ≠ 0 : NaN', 13, 'middle', fill='#ffd2cc') + '</g>'
# droite des nombres (schématique)
g += '<line x1="60" y1="210" x2="1140" y2="210" stroke="#6b7280" stroke-width="2"/>'
g += T(60, 240, '0', 14, 'middle', 'mono')
g += '<g data-s="2">' + ''.join('<circle cx="%d" cy="210" r="3.5" fill="#d2a8ff"/>' % (60 + k * 14) for k in range(1, 12)) + \
     '<path d="M62,186 L226,186" stroke="#d2a8ff" stroke-width="2"/>' + T(144, 178, 'sous-normaux : 0,F × 2⁻¹²⁶ (écart constant)', 12, 'middle', fill='#e4dafa') + '</g>'
g += '<g data-s="3"><line x1="228" y1="198" x2="228" y2="222" stroke="#6cb6ff" stroke-width="2"/>' + T(228, 240, '2⁻¹²⁶', 13, 'middle', 'mono', '#cfe3f7')
xs = [228]
for k in range(1, 9):
    xs.append(xs[-1] + 14 * 2 ** (k / 2.2))
g += ''.join('<circle cx="%.0f" cy="210" r="3.5" fill="#6cb6ff"/>' % x for x in xs if x < 1040)
g += T(640, 270, 'normaux : l\'écart grandit avec le nombre', 13, 'middle', fill='#cfe3f7')
g += '<line x1="1040" y1="198" x2="1040" y2="222" stroke="#6cb6ff" stroke-width="2"/>' + T(1040, 240, '≈ 3,4·10³⁸', 13, 'middle', 'mono', '#cfe3f7') + '</g>'
g += '<g data-s="4">' + T(1120, 240, '∞', 20, 'middle', fill='#ff8b80') + '</g>'
S.append(slide(5, 'Valeurs spéciales',
    head('Valeurs spéciales', 'Zéro, sous-normaux, infini et NaN',
         'reconnaître dans un motif de bits un zéro, un sous-normal, un infini ou un NaN.')
    + '<div class="content"><svg viewBox="0 0 1200 290" width="1200" height="290">' + g + '</svg>'
    '<div class="cols2" style="align-items:start">'
    '<div class="card r" data-s="4"><div class="ct">Exemples</div><p>1,0 / 0,0 = +∞ · 0/0, √−1, ∞ − ∞ = NaN</p></div>'
    '<table class="ex" data-s="5"><tr><th>Mode d\'arrondi (FPSCR[23:22])</th><th>+0,123456 à 5 déc.</th></tr>'
    '<tr><td>00 au plus proche (égalité → pair)</td><td class="mono">+0,12346</td></tr><tr><td>01 vers +∞</td><td class="mono">+0,12346</td></tr>'
    '<tr><td>10 vers −∞</td><td class="mono">+0,12345</td></tr><tr><td>11 vers 0 (troncature)</td><td class="mono">+0,12345</td></tr></table>'
    '</div></div>'
    + caps(['Avec « 1 + fraction », on ne peut jamais obtenir 0. La norme réserve donc les deux exposants extrêmes.',
            'E = 0 et F = 0 : zéro. Il y en a deux, +0 et −0 (le bit de signe).',
            'E = 0 et F ≠ 0 : sous-normal. Le bit implicite vaut 0 et l\'exposant vaut −126 : il remplit le trou entre 0 et le plus petit normal.',
            'E de 1 à 254 : la formule normale. Plus petit normal 2⁻¹²⁶, plus grand ≈ 3,4·10³⁸.',
            'E = 255 : infini si F = 0, NaN (Not a Number) sinon.',
            'Quand un résultat tombe entre deux valeurs, le mode d\'arrondi choisit laquelle garder.'])
    + sig('<b>NaN</b> = <i>Not a Number</i>, résultat invalide · <b>FPSCR</b> = <i>Floating-Point Status and Control Register</i>, registre d\'état de la FPU (flags, mode d\'arrondi)')))

# ---------------------------------------------------------------- 9. FPU
cells = ''
for i in range(32):
    col, row = i % 8, i // 8
    x, y = 470 + col * 88, 40 + row * 64
    txt = {0: '0=|1=2,0|2=6,0|3=7,0', 1: '0=|1=3,0', 2: '0=|1=1,0'}.get(i)
    hl = ''
    if i == 0:
        hl = ' data-hl="1-3"'
    elif i in (1, 2):
        hl = ' data-hl="1"'
    grp = ' gs' if i >= 16 else ''
    cells += '<g%s class="freg%s"><rect class="bx" x="%d" y="%d" width="82" height="56" rx="5"/></g>' % (hl, grp, x, y)
    cells += T(x + 8, y + 18, 's%d' % i, 12, cls='q mono')
    if txt:
        cells += '<text x="%d" y="%d" font-size="17" text-anchor="middle" class="mono" fill="#f6e3a8" data-txt="%s"></text>' % (x + 41, y + 44, txt)
cells += '<path d="M470,32 L470,26 L640,26 L640,32" fill="none" stroke="#d2a8ff"/>' + T(555, 20, 'd0 = s1:s0 (64 bits)', 12, 'middle', fill='#e4dafa')
cells += '<g data-s="4"><rect x="466" y="36" width="704" height="128" rx="6" fill="none" stroke="#7ee787" stroke-dasharray="5 4"/>' + T(1170, 20, 's0-s15 : une fonction peut les écraser', 12, 'end', fill='#9ccfa8') + \
         '<rect x="466" y="164" width="704" height="128" rx="6" fill="none" stroke="#6cb6ff" stroke-dasharray="5 4"/>' + T(1170, 310, 's16-s31 : à préserver (VPUSH / VPOP)', 12, 'end', fill='#cfe3f7') + '</g>'
code = [('float f(float a, float x, float b)', '0'), ('{ return a * x + b; }', '0'), ('', ''),
        ('f:', '1'), ('  VMUL.F32 s0, s0, s1', '2'), ('  VADD.F32 s0, s0, s2', '3'), ('  BX LR', '3')]
ch = ''.join('<div class="cline" data-hl="%s"><span class="mono">%s</span></div>' % (h, c) if c else '<div class="cline">&nbsp;</div>' for c, h in code)
S.append(slide(4, 'La FPU',
    head('La FPU du Cortex-M4', 'La FPU en action : y = a·x + b',
         'voir où sont les arguments float et comment les instructions V… calculent.')
    + '<div class="content split8"><div><div class="code2">' + ch + '</div>'
    '<div class="card small" data-s="4"><div class="ct">À savoir</div><p>Simple précision seulement (les double sont lents). Activer : <span class="mono">SCB-&gt;CPACR |= 0xF &lt;&lt; 20;</span><br>Sans FPU : les float passent dans R0, R1 et <span class="mono">a*x</span> devient <span class="mono">BL __aeabi_fmul</span>.</p></div></div>'
    '<svg viewBox="0 0 720 320" width="720" height="320" style="margin-left:-460px">' + cells.replace('x="4', 'x="4') + '</svg></div>'
    + caps(['La FPU a ses propres registres : s0 à s31 (32 bits chacun). Deux s voisins forment un d de 64 bits.',
            'Appel f(2,0 ; 3,0 ; 1,0) : les arguments float vont dans s0, s1, s2 (comme R0, R1, R2 pour les entiers).',
            'VMUL.F32 s0, s0, s1 : s0 = 2,0 × 3,0 = 6,0.',
            'VADD.F32 s0, s0, s2 : s0 = 7,0. Le résultat float est retourné dans s0.',
            'Comme R0-R3 et R4-R11 : s0-s15 peuvent être écrasés, s16-s31 doivent être préservés.'])
    + sig('<b>SCB</b> = <i>System Control Block</i> · <b>CPACR</b> = <i>CoProcessor Access Control Register</i>, active la FPU · <b>VMUL / VADD</b> : multiplication / addition de la FPU (<b>.F32</b> = float 32 bits)')))

# ---------------------------------------------------------------- 10. Révision : format jouet
steps = ['SEEEEMMM', '01111111', '00000000', '01000011', '01001001', '01001001', '10110010']
g = T(160, 22, 'format jouet : X = (−1)ˢ × (1 + 0,MANTISSE) × 2^(EXP − 7), aucun cas spécial', 14, cls='q')
for i in range(8):
    x = 160 + i * 64 + (14 if i >= 1 else 0) + (14 if i >= 5 else 0)
    c = ' v' if i == 0 else (' b' if i <= 4 else ' g')
    txt = '|'.join('%d=%s' % (k, s[i]) for k, s in enumerate(steps))
    g += '<rect class="bx%s" x="%d" y="40" width="56" height="60" rx="6"/>' % (c, x)
    g += '<text x="%d" y="82" font-size="26" text-anchor="middle" class="mono" data-txt="%s">%s</text>' % (x + 28, txt, steps[0][i])
g += T(188, 124, 'S', 13, 'middle', fill='#e4dafa') + T(338, 124, 'EXP (4 bits)', 13, 'middle', fill='#cfe3f7') + T(551, 124, 'MANTISSE (3 bits)', 13, 'middle', fill='#d4f5dc')
ans = [('a', 'Plus grand : 0 1111 111 → 1,875 × 2⁸ = <b>480</b>'),
       ('b', 'Plus petit positif : 0 0000 000 → 1 × 2⁻⁷ = <b>0,0078125</b> (0x00 n\'est pas zéro ici)'),
       ('c', '2,75 = 1,011₂ × 2¹ → EXP = 8 → 0 1000 011 = <b>0x43</b>'),
       ('d', '1,011×2¹ + 0,1111×2¹ = 10,0101×2¹ = 1,00101×2² → tronqué 1,001×2² = <b>4,5</b> (0x49)'),
       ('e', 'Représentations de 0 : <b>aucune</b> (toujours ≥ 2⁻⁷ en valeur absolue)'),
       ('f', '0xB2 = 1 0110 010 → −1,25 × 2⁻¹ = −0,625 ; écart 2⁻⁴ → erreur max <b>0,03125</b>')]
ah = ''.join('<div class="ans" data-s="%d"><span class="an">%s</span><div>%s</div></div>' % (k + 1, a, t) for k, (a, t) in enumerate(ans))
S.append(slide(6, 'Révision : format jouet',
    head('Révision · Q3 d\'un ancien examen', 'Le format flottant « jouet » de 8 bits',
         'voir les bits de chaque réponse de la Q3 (3 points, maximum 15 minutes).')
    + '<div class="content"><svg viewBox="0 0 1200 135" width="1200" height="135">' + g + '</svg>'
    '<div class="answers tight">' + ah + '</div></div>'
    + caps(['1 bit de signe, 4 bits d\'exposant (biais 7), 3 bits de mantisse. Contrairement à IEEE 754, aucun motif n\'est réservé. Essaie chaque partie avant d\'avancer.',
            'a) Tout au maximum, signe positif : 480. EXP = 15 n\'est pas l\'infini ici.',
            'b) Tout au minimum : 2⁻⁷. Sans cas spécial, 0x00 n\'est pas zéro.',
            'c) Normaliser 2,75, ajouter le biais 7 à l\'exposant, garder 3 bits de mantisse.',
            'd) Aligner sur le plus grand exposant, additionner, renormaliser, garder 3 bits : 4,5 au lieu de 4,625.',
            'e) Avec « 1 + … », on n\'atteint jamais 0.',
            'f) Décoder, trouver l\'écart entre deux voisins à cet exposant ; l\'erreur maximale est la moitié de l\'écart.'])))

# ---------------------------------------------------------------- 11. Feuille de notes
S.append(slide(0, 'Feuille de notes',
    head('Révision · synthèse', 'Pour ta feuille de notes', 'tout le thème sur une page, à recopier à la main.')
    + '<div class="content"><div class="sumgrid">'
    '<div class="card b"><div class="ct">Virgule fixe</div><p>valeur = entier / 2ⁿ ; encoder = round(f × 2ⁿ).<br>UQm.n : m+n bits. Qm.n : m+n+1 bits, signe = −2ᵐ.</p></div>'
    '<div class="card b"><div class="ct">Addition</div><p>Même nombre de bits de fraction. Aligner avec ASR (signé) ; somme de a et b bits entiers → max(a,b)+1.</p></div>'
    '<div class="card b"><div class="ct">Multiplication</div><p>Qa.b × Qc.d → Q(a+c+1).(b+d). UQ16.16 : UMULL puis bits [47:16]. Division : décaler le dividende de n à gauche.</p></div>'
    '<div class="card v"><div class="ct">IEEE 754 simple</div><p>1 | 8 | 23, biais 127.<br>(−1)ˢ × 1,F × 2^(E−127). 14,5 = 0x41680000 ; 0xC1FF0000 = −31,875.</p></div>'
    '<div class="card v"><div class="ct">Cas spéciaux</div><p>E=0,F=0 : ±0 ; E=0,F≠0 : 0,F×2⁻¹²⁶ ; E=255 : ∞ ou NaN.<br>Min normal 2⁻¹²⁶, min sous-normal 2⁻¹⁴⁹.</p></div>'
    '<div class="card g"><div class="ct">FPU</div><p>s0-s31 (d = paire). Arguments et retour float dans s0, s1… ; s16-s31 à préserver. CPACR |= 0xF&lt;&lt;20.</p></div>'
    '</div></div>'))

S.append(lexique([
    ('ASR', 'Arithmetic Shift Right : décalage à droite qui recopie le signe'),
    ('CPACR', 'CoProcessor Access Control Register : active la FPU'),
    ('FPSCR', 'Floating-Point Status and Control Register : flags et mode d\'arrondi'),
    ('FPU', 'Floating-Point Unit : unité de calcul des float'),
    ('IEEE', 'Institute of Electrical and Electronics Engineers : norme 754 des float'),
    ('LSR', 'Logical Shift Right : décalage à droite qui met des 0'),
    ('NaN', 'Not a Number : résultat invalide'),
    ('Qm.n', 'virgule fixe signée : signe + m bits entiers + n bits de fraction'),
    ('SCB', 'System Control Block : registres de configuration du processeur'),
    ('UMULL / SMULL', 'multiplication 32 × 32 → 64 bits, non signée / signée'),
    ('UQm.n', 'virgule fixe non signée (Unsigned) : m bits entiers + n bits de fraction'),
    ('VMUL / VADD', 'multiplication / addition de la FPU')]))

EXTRA = '''
.cell{stroke:#0f1115;stroke-width:1}.cell.sgn{fill:#3a2d55}.cell.int{fill:#1d3654}.cell.frc{fill:#1b3a26}.cell.ext{fill:#4b3a70;stroke:#d2a8ff;stroke-dasharray:3 2}
svg .lost{fill:transparent;stroke:none;transition:all .4s}svg .hl .lost,svg .lost.hl{fill:#3a1c1c;stroke:#ff8b80;stroke-dasharray:3 2}
.legend2{display:flex;flex-wrap:wrap;gap:8px 16px;font-size:13.5px;align-content:flex-start}
.lg2::before{content:"";display:inline-block;width:14px;height:14px;border-radius:3px;margin-right:6px;vertical-align:-2px}
.lg2.sgn::before{background:#3a2d55}.lg2.int::before{background:#1d3654}.lg2.frc::before{background:#1b3a26}.lg2.ext::before{background:#4b3a70;border:1px dashed #d2a8ff}.lg2.lost::before{background:#3a1c1c;border:1px dashed #ff8b80}
.split7{display:grid;grid-template-columns:700px 1fr;gap:24px}
.split8{display:grid;grid-template-columns:440px 1fr;gap:20px}
svg .fld.s.hl .bx{fill:#2b2240;stroke:#d2a8ff}svg .fld.e.hl .bx{fill:#16263a;stroke:#6cb6ff}svg .fld.f.hl .bx{fill:#13261a;stroke:#7ee787}
'''

ecrire(OUT, 'ELE3312 – Diaporama 2 : les nombres décimaux', '<a href="revision_2_decimaux.html">Thème 2/7 · Nombres décimaux</a>', S, CSS2 + EXTRA)
