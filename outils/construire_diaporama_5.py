#!/usr/bin/env python3
"""Construit 1_mes_documents/diaporama_5_convertisseurs.html (diaporama animé du thème 5)."""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(__file__), '..', '1_mes_documents', 'diaporama_5_convertisseurs.html')
S = []


def box(x, y, w, h, cls='', hl='', s='', rx=8):
    a = ''
    if hl:
        a += ' data-hl="%s"' % hl
    if s:
        a += ' data-s="%s"' % s
    return '<g%s><rect class="bx %s" x="%s" y="%s" width="%s" height="%s" rx="%s"/></g>' % (a, cls, x, y, w, h, rx)


def dyn(x, y, txt, size=15, anchor='middle', fill='#f6e3a8', cls='mono'):
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s" class="%s" fill="%s" data-txt="%s"></text>' % (x, y, size, anchor, cls, fill, txt)


# ---------------------------------------------------------------- 1. Accueil
plan = [(2, 'Le DAC : du code à la tension (escalier)'), (3, 'Dans le DAC : résistances pondérées'),
        (4, 'Le DMA copie sans le CPU'), (5, 'La chaîne audio TIM4 → DAC ← DMA'),
        (6, 'Le double buffer : remplir la moitié libre'), (7, 'La LUT et l\'incrément de phase'),
        (8, 'L\'ADC SAR : une recherche binaire'), (9, 'Temps de conversion de l\'ADC'),
        (10, 'Révision : la Q6 d\'un ancien examen'), (11, 'Révision : pour ta feuille de notes'), (12, 'Lexique des sigles')]
planh = ''.join('<li><a href="#" data-go="%d"><span class="pn">%d</span>%s</a></li>' % (n, n, t) for n, t in plan)
S.append(slide(0, 'Accueil du diaporama',
    head('Thème 5 sur 7 · Diaporama', 'DAC, ADC et DMA, en images',
         'voir les nombres devenir des tensions (et l\'inverse), et le DMA déplacer les données tout seul.')
    + '<div class="content">' + chips(5, THEMES) + '<div class="cols2">'
    '<div><div class="card b"><div class="ct">Comment avancer</div>'
    '<p><span class="key">→</span> ou <span class="key">Espace</span> : étape suivante. <span class="key">←</span> : revenir. <span class="key">R</span> : recommencer la diapo.</p></div>'
    '<div class="card y"><div class="ct">Ce que l\'examen demande</div><p>Calculer une tension de DAC, dérouler une conversion SAR bit par bit (Q6, 5 points), calculer la fréquence maximale d\'un ADC, et expliquer la chaîne audio de Pac-Man (DMA circulaire, double buffer).</p></div>'
    '<div class="card"><div class="ct">À quoi sert ce diaporama</div><p>À <b>visualiser</b> la matière. Les explications et les exercices sont dans <a href="revision_5_convertisseurs.html">revision_5_convertisseurs.html</a>.</p></div></div>'
    '<div class="card"><div class="ct">Plan (clique pour y aller)</div><ol class="plan">' + planh + '</ol></div>'
    '</div></div>'
    + sig('<b>DAC</b> = <i>Digital-to-Analog Converter</i>, nombre → tension · <b>ADC</b> = <i>Analog-to-Digital Converter</i>, tension → nombre · '
          '<b>DMA</b> = <i>Direct Memory Access</i>, copies de données sans le CPU · <b>CPU</b> = <i>Central Processing Unit</i>, le processeur')))

# ---------------------------------------------------------------- 2. DAC escalier
codes = [0, 2, 5, 7, 6, 3, 1, 4]
X0, Y0, H = 120, 300, 36
g = '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#3a4150"/>' % (X0, Y0, X0 + 8 * 90, Y0)
g += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#3a4150"/>' % (X0, Y0, X0, Y0 - 7 * H - 20)
for v in range(8):
    g += T(X0 - 10, Y0 - v * H + 4, '%d V' % v, 12, 'end', 'mono q')
    g += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#1f242d"/>' % (X0, Y0 - v * H, X0 + 720, Y0 - v * H)
for k, c in enumerate(codes):
    x = X0 + k * 90
    st = k + 1 if k < 3 else 4
    g += '<g data-s="%d"><rect x="%d" y="%d" width="88" height="%d" fill="#16263a" stroke="#6cb6ff" stroke-width="2"/>' % (st, x + 1, Y0 - c * H, c * H)
    g += T(x + 45, Y0 + 22, format(c, '03b'), 14, 'middle', 'mono', '#f6e3a8') + '</g>'
g += T(X0 + 360, Y0 + 46, 'code D envoyé au DAC (3 bits) à chaque période', 13, 'middle', 'q')
S.append(slide(5, 'Le DAC',
    head('Le DAC', 'Du nombre à la tension : un escalier',
         'voir que chaque code donne un palier de tension, et calculer la tension d\'un code.')
    + '<div class="content split15"><svg viewBox="0 0 860 360" width="760" height="318">' + g + '</svg>'
    '<div><div class="formula" style="font-size:18px">V = V<sub>ref</sub> × D / (2<sup>N</sup> − 1)</div>'
    '<div class="calc" data-s="1">N = 3, V<sub>ref</sub> = 7 V → 1 LSB = 1 V</div>'
    '<div class="card small" data-s="4"><div class="ct">Sur la carte</div><p>DAC de 12 bits, V<sub>ref</sub> = 3,3 V : 4096 niveaux, 1 LSB ≈ 0,806 mV. Erreur max : ½ LSB si on arrondit, 1 LSB si on tronque.</p></div>'
    '<div class="fill" data-s="5" style="margin-top:8px"><div class="qq">N = 3, V<sub>ref</sub> = 7 V, D = 101₂ : V (en volts) ?</div>'
    '<input data-ans="5" placeholder="V"><button class="chk">Vérifier</button><button class="rst">Recommencer</button><span class="sol">5 V</span>'
    '<div class="why">Explication : 101₂ = 5 ; V = 7 × 5 / 7 = 5 V.</div></div></div></div>'
    + caps(['Un DAC reçoit un nombre et sort une tension proportionnelle. Ici, un DAC jouet de 3 bits (8 niveaux) et V<sub>ref</sub> = 7 V.',
            'Code 000 → 0 V. Chaque palier vaut 1 LSB = V<sub>ref</sub> / (2<sup>N</sup> − 1).',
            'Code 010 → 2 V. La sortie garde la tension jusqu\'au code suivant.',
            'Code 101 → 5 V.',
            'En envoyant une suite de codes à intervalle régulier, on dessine un signal : un escalier qui approche la forme voulue. Plus de bits = marches plus fines.',
            'À toi.'])
    + sig('<b>LSB</b> = <i>Least Significant Bit</i>, bit de poids faible ; ici, la plus petite marche de tension · <b>V<sub>ref</sub></b> : tension de référence (pleine échelle)')))

# ---------------------------------------------------------------- 3. Résistances pondérées
g = ''
g += '<rect class="bx r" x="20" y="20" width="110" height="40" rx="6"/>' + T(75, 46, '−Vref', 15, 'middle', 'mono')
g += '<line x1="130" y1="40" x2="170" y2="40" stroke="#6b7280" stroke-width="2"/><line x1="170" y1="40" x2="170" y2="340" stroke="#6b7280" stroke-width="2"/>'
code_steps = ['0000', '1000', '1010', '1111']
res = ['R/8', 'R/4', 'R/2', 'R']
for i in range(4):
    y = 70 + i * 72
    bit = 3 - i
    on = '|'.join('%d=%s' % (k, c[i]) for k, c in enumerate(code_steps))
    hl = ','.join(str(k) for k, c in enumerate(code_steps) if c[i] == '1')
    g += '<line x1="170" y1="%d" x2="210" y2="%d" stroke="#6b7280" stroke-width="2"/>' % (y, y)
    g += box(210, y - 18, 80, 36, 'b') + T(250, y + 5, res[i], 14, 'middle', 'mono')
    g += '<line x1="290" y1="%d" x2="330" y2="%d" stroke="#6b7280" stroke-width="2"/>' % (y, y)
    # interrupteur
    g += '<g data-hl="%s"><rect class="bx" x="330" y="%d" width="70" height="36" rx="18"/></g>' % (hl, y - 18)
    g += T(365, y + 5, 'D%d=<tspan data-txt="%s">0</tspan>' % (bit, on), 13, 'middle', 'mono')
    g += '<path class="wire" data-hl="%s" d="M400,%d L470,%d L470,190" />' % (hl, y, y)
    g += T(500, y + 5, '× %d' % (8 >> i), 13, fill='#cfe3f7', extra=' data-s="1"')
g += '<path d="M470,190 L560,190" class="wire" data-hl="1-"/>'
g += '<polygon points="560,130 560,250 680,190" class="bx v"/>' + T(600, 196, 'Σ', 22, 'middle')
g += box(570, 70, 100, 34, 'g') + T(620, 92, 'Rref', 14, 'middle', 'mono')
g += '<path d="M540,190 L540,87 L570,87 M670,87 L700,87 L700,190" fill="none" stroke="#6b7280" stroke-width="2"/>'
g += '<line x1="680" y1="190" x2="740" y2="190" stroke="#6b7280" stroke-width="2"/>' + T(750, 196, 'Vout', 16, cls='mono')
g += T(760, 230, '<tspan data-txt="0=0|1=8|2=8 + 2 = 10|3=15">0</tspan> × Vref × Rref / R', 15, fill='#f6e3a8')
S.append(slide(4, 'Construire un DAC',
    head('Comment un DAC est construit', 'Le DAC à résistances pondérées',
         'voir chaque bit injecter un courant d\'autant plus grand qu\'il est de poids fort.')
    + '<div class="content split16"><svg viewBox="0 0 980 360" width="880" height="323">' + g + '</svg>'
    '<div><div class="formula" style="font-size:14px">Vout = Vref · (Rref/R) · Σ D<sub>i</sub>·2<sup>i</sup></div>'
    '<div class="card small" data-s="4"><div class="ct">Deux limites</div><p>En 12 bits, il faudrait des résistances précises de R à R/2048 : on utilise plutôt un réseau R-2R. Et une charge branchée en sortie fait un diviseur de tension : on ajoute un <b>buffer</b> (ampli suiveur).</p></div></div></div>'
    + caps(['Chaque bit commande un interrupteur. Les résistances sont pondérées : R/8 pour le bit de poids fort, R pour le poids faible.',
            'D3 = 1 : le courant passe par R/8, 8 fois plus grand que par R. L\'ampli-op additionne les courants : 8 unités.',
            'Code 1010 : 8 + 2 = 10 unités. Le courant total est proportionnel au code.',
            'Code 1111 : 15 unités, la pleine échelle.',
            'C\'est le principe ; à l\'examen, c\'est surtout la formule et l\'effet de charge qui comptent.'])))

# ---------------------------------------------------------------- 4. DMA
vals = [2048, 2831, 3495, 3939, 4095, 3939]
g = T(20, 20, 'buffer en RAM (CMAR)', 13, cls='q')
for i, v in enumerate(vals):
    x = 20 + i * 100
    hl = {0: '1', 1: '2', 5: '3'}.get(i, '')
    g += box(x, 30, 94, 50, 'b', hl) + T(x + 47, 61, str(v), 15, 'middle', 'mono') + T(x + 47, 98, '[%d]' % i, 12, 'middle', 'mono q')
g += '<g data-pos="0=0,0|1=100,0|2=200,0|3=500,0|4=0,0"><path d="M67,104 L67,124" stroke="#f2cc60" stroke-width="3" marker-start="url(#ahy)"/>' + T(67, 140, 'pointeur', 12, 'middle', fill='#f6e3a8') + '</g>'
g += box(250, 190, 200, 110, 'v', '1-4') + T(350, 216, 'DMA', 17, 'middle')
g += T(268, 246, 'CNDTR =', 14, cls='mono') + dyn(410, 246, '0=6|1=5|2=4|3=0|4=6')
g += T(268, 272, 'mode :', 14, cls='mono') + T(410, 272, 'circulaire', 13, 'middle', fill='#cfe3f7')
g += box(680, 190, 220, 110, 'g', '1-3') + T(790, 216, 'DAC (CPAR)', 16, 'middle') + T(790, 240, 'registre DHR12R1', 12, 'middle', 'mono q') + dyn(790, 278, '0=—|1=2048|2=2831|3=3939|4=3939', 18)
g += '<path class="wire" data-hl="1-3" d="M450,245 L678,245" marker-end="url(#ah)"/>'
g += '<path class="wire" data-hl="1-3" d="M350,82 L350,188" marker-end="url(#ah)"/>'
g += box(680, 30, 220, 60, 'y', '1-3') + T(790, 56, 'TIM4 : requête', 14, 'middle') + T(790, 76, 'toutes les 25 µs', 12, 'middle', 'q')
g += '<path class="wire" data-hl="1-3" d="M680,60 C560,60 520,150 452,200" marker-end="url(#ah)"/>'
g += '<g data-s="4"><path class="wire hl" d="M250,250 C120,250 60,180 60,110" marker-end="url(#ahy)"/>' + T(60, 280, 'retour au début', 13, fill='#f6e3a8') + '</g>'
g += box(40, 330, 160, 40, '', '0') + T(120, 356, 'CPU', 15, 'middle')
g += T(220, 356, '<tspan data-txt="0=configure le DMA une seule fois|1=libre : il fait autre chose|4=toujours libre">configure</tspan>', 14, fill='#cfe3f7')
S.append(slide(4, 'Le DMA',
    head('Le DMA', 'Le DMA copie la RAM vers le DAC, sans le CPU',
         'voir ce qu\'on dit au DMA (source, destination, nombre, mode) et ce que fait le mode circulaire.')
    + '<div class="content split17"><svg viewBox="0 0 920 380" width="820" height="339">' + g + '</svg>'
    '<table class="ex small"><tr><th>Registre</th><th>Contenu</th></tr><tr><td class="mono">CPAR</td><td>adresse du périphérique (DAC)</td></tr>'
    '<tr><td class="mono">CMAR</td><td>adresse en mémoire (buffer)</td></tr><tr><td class="mono">CNDTR</td><td>nombre de données restant</td></tr>'
    '<tr><td class="mono">CCR</td><td>sens, incrément, taille (Word), circulaire, interruptions HT / TC</td></tr></table></div>'
    + caps(['Le CPU configure le DMA une seule fois : source, destination, nombre de données, mode.',
            'À chaque requête de TIM4, le DMA copie un mot du buffer vers le DAC, avance le pointeur et décrémente CNDTR.',
            'Requête suivante, 25 µs plus tard : copie de [1]. Le CPU n\'a rien fait.',
            'Dernière donnée : CNDTR arrive à 0.',
            'Mode circulaire : CNDTR et le pointeur sont rechargés automatiquement. Le buffer est rejoué sans fin.'])
    + sig('<b>CPAR / CMAR</b> = <i>Channel Peripheral / Memory Address Register</i> · <b>CNDTR</b> = <i>Channel Number of Data To Transfer Register</i> · <b>CCR</b> (du DMA) = <i>Channel Configuration Register</i> · <b>DHR12R1</b> = <i>Data Holding Register</i> 12 bits aligné à droite, canal 1 · <b>HT / TC</b> = <i>Half Transfer / Transfer Complete</i>')))

# ---------------------------------------------------------------- 5. Chaîne audio
g = ''
g += box(20, 40, 200, 90, 'y', '1-') + T(120, 74, 'TIM4', 18, 'middle', 'mono') + T(120, 98, 'PSC 83, ARR 24', 12, 'middle', 'mono q') + T(120, 116, '40 kHz', 13, 'middle', fill='#f6e3a8')
g += box(380, 40, 200, 90, 'g', '2-') + T(480, 80, 'DAC', 18, 'middle', 'mono') + T(480, 104, '12 bits', 12, 'middle', 'q')
g += box(740, 40, 200, 90, '', '4-') + T(840, 80, 'haut-parleur', 15, 'middle') + T(840, 104, '(ampli)', 12, 'middle', 'q')
g += box(380, 230, 200, 80, 'v', '3-') + T(480, 266, 'DMA1 Stream 5', 15, 'middle', 'mono') + T(480, 288, 'circulaire, Word', 12, 'middle', 'q')
g += box(20, 230, 200, 80, 'b', '3-') + T(120, 266, 'buffer[512]', 15, 'middle', 'mono') + T(120, 288, 'en RAM', 12, 'middle', 'q')
g += '<path class="wire" data-hl="1-" d="M220,85 L378,85" marker-end="url(#ah)"/>' + T(300, 76, 'TRGO', 13, 'middle', 'mono', extra=' data-s="1"')
g += '<path class="wire" data-hl="3-" d="M220,270 L378,270" marker-end="url(#ah)"/><path class="wire" data-hl="3-" d="M530,230 L530,132" marker-end="url(#ah)"/>'
g += T(300, 262, 'lit', 13, 'middle', extra=' data-s="3"') + T(540, 186, 'écrit', 13, extra=' data-s="3"')
g += '<path class="wire" data-hl="2-" d="M430,132 L430,228" marker-end="url(#ah)" />' + T(420, 186, 'requête DMA', 12, 'end', extra=' data-s="2"', fill='#cfe3f7')
g += '<path class="wire" data-hl="4-" d="M580,85 L738,85" marker-end="url(#ah)"/>'
wave = ' '.join('%.0f,%.0f' % (600 + k * 2.2, 175 - 20 * math.sin(k / 6)) for k in range(150))
g += '<g data-s="4"><polyline points="%s" fill="none" stroke="#7ee787" stroke-width="2"/></g>' % wave
code = [('HAL_DAC_Start_DMA(&amp;hdac, DAC_CHANNEL_1,', '3'), ('    (uint32_t*)buffer, 512, DAC_ALIGN_12B_R);', '3'), ('HAL_TIM_Base_Start(&amp;htim4);', '1')]
S.append(slide(4, 'Chaîne audio',
    head('La chaîne audio', 'TIM4 → DAC ← DMA ← buffer : qui fait quoi ?',
         'suivre un échantillon de son du buffer jusqu\'au haut-parleur, sans intervention du CPU.')
    + '<div class="content"><svg viewBox="0 0 960 320" width="960" height="320" style="display:block;margin:0 auto">' + g + '</svg>'
    + codebox([(c, h, '') for c, h in code]) + '</div>'
    + caps(['Trois périphériques coopèrent pour jouer du son sans le CPU.',
            'TIM4 déborde 40 000 fois par seconde. À chaque débordement, sa sortie TRGO déclenche une conversion du DAC.',
            'Le DAC convertit, puis demande au DMA la valeur suivante.',
            'Le DMA lit le buffer en RAM et l\'écrit dans le DAC, en boucle (mode circulaire).',
            'Le DAC sort une tension qui suit les échantillons : le son. Le CPU ne fait que remplir le buffer (diapo suivante).'])
    + sig('<b>TRGO</b> = <i>TRiGger Output</i>, signal de déclenchement d\'un autre périphérique · <b>Word</b> : mot de 32 bits')))

# ---------------------------------------------------------------- 6. Double buffer
g = ''
g += '<g data-hl="1"><rect class="bx b" x="40" y="60" width="440" height="70" rx="6"/></g>' + T(260, 92, '1re moitié [0 … 255]', 16, 'middle') + T(260, 116, '<tspan data-txt="0=lue par le DMA|1=le CPU la remplit|2=lue par le DMA|3=le CPU la remplit">lue</tspan>', 13, 'middle', fill='#cfe3f7')
g += '<g data-hl="2"><rect class="bx g" x="480" y="60" width="440" height="70" rx="6"/></g>' + T(700, 92, '2e moitié [256 … 511]', 16, 'middle') + T(700, 116, '<tspan data-txt="0=en attente|1=lue par le DMA|2=le CPU la remplit|3=lue par le DMA">attente</tspan>', 13, 'middle', fill='#cfe3f7')
g += '<g data-pos="0=0,0|1=440,0|2=0,0|3=440,0"><path d="M60,170 L60,138" stroke="#f2cc60" stroke-width="3" marker-end="url(#ahy)"/>' + T(60, 190, 'lecture du DMA', 13, 'middle', fill='#f6e3a8') + '</g>'
g += '<g data-s="1"><line x1="480" y1="40" x2="480" y2="150" stroke="#ff8b80" stroke-width="2" stroke-dasharray="4 3"/>' + T(480, 30, 'Half Transfer', 13, 'middle', 'mono', '#ff8b80') + '</g>'
g += '<g data-s="2"><line x1="920" y1="40" x2="920" y2="150" stroke="#ff8b80" stroke-width="2" stroke-dasharray="4 3"/>' + T(920, 30, 'Transfer Complete', 13, 'end', 'mono', '#ff8b80') + '</g>'
g += T(480, 236, '<tspan data-txt="0=|1=HAL_DAC_ConvHalfCpltCallbackCh1 → fillHalf(0)|2=HAL_DAC_ConvCpltCallbackCh1 → fillHalf(256)|3=et ainsi de suite, sans fin">.</tspan>', 15, 'middle', 'mono', '#f6e3a8')
S.append(slide(4, 'Double buffer',
    head('Le double buffer (ping-pong)', 'Changer de note sans couper le son : remplir la moitié libre',
         'voir quelle moitié chaque callback remplit pendant que le DMA lit l\'autre.')
    + '<div class="content"><svg viewBox="0 0 960 260" width="960" height="260" style="display:block;margin:0 auto">' + g + '</svg>'
    '<div class="cols2" style="margin-top:8px;align-items:start">'
    '<div class="card small" data-s="3"><div class="ct">Le temps disponible</div><p>Une moitié = 256 échantillons à 40 kHz = <b>6,4 ms</b> pour la remplir avant que le DMA y revienne. Les callbacks s\'exécutent en contexte d\'interruption.</p></div>'
    '<div class="mcq" data-s="4"><div class="qq">Le callback Half Transfer arrive. Quelle moitié remplir ?</div>'
    '<div class="opts"><button class="opt" data-ok>La 1re</button><button class="opt">La 2e</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : à la moitié du transfert, le DMA vient de finir la 1re moitié et lit maintenant la 2e. La 1re est libre.</div></div></div></div>'
    + caps(['Le buffer de 512 mots est vu comme deux moitiés. Le DMA le lit en boucle.',
            'Le DMA finit la 1re moitié : interruption Half Transfer. Il lit maintenant la 2e, donc le CPU remplit la 1re avec la note suivante.',
            'Le DMA finit la 2e moitié : Transfer Complete. En mode circulaire, il repart au début ; le CPU remplit la 2e.',
            'Le CPU écrit toujours là où le DMA ne lit pas : aucun « clic » dans le son.',
            'À toi.'])))

# ---------------------------------------------------------------- 7. LUT et phase
N = 64
pts = ' '.join('%.1f,%.1f' % (60 + k * 13, 150 - 100 * math.sin(2 * math.pi * k / N)) for k in range(N + 1))
g = '<line x1="60" y1="150" x2="900" y2="150" stroke="#3a4150"/>' + '<polyline points="%s" fill="none" stroke="#6cb6ff" stroke-width="2"/>' % pts
g += T(60, 30, 'LUT : une période de sinus en N cases (ici dessinée avec 64 points)', 13, cls='q')
for inc, s_, e_, col in ((4, '2', '2', '#f2cc60'), (8, '3', '', '#7ee787')):
    ee = ' data-e="%s"' % e_ if e_ else ''
    dots = ''.join('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (60 + k * 13, 150 - 100 * math.sin(2 * math.pi * k / N), col) for k in range(0, N, inc))
    g += '<g data-s="%s"%s>%s' % (s_, ee, dots) + T(900, 290, 'incrément = %d : <tspan>%d échantillons par période</tspan>' % (inc, N // inc), 14, 'end', fill=col) + '</g>'
g += '<g data-s="1">' + ''.join('<line x1="%.1f" y1="146" x2="%.1f" y2="154" stroke="#6b7280"/>' % (60 + k * 13, 60 + k * 13) for k in range(N + 1)) + T(60, 270, 'index 0', 12, cls='mono q') + T(892, 270, 'index N−1', 12, 'end', 'mono q') + '</g>'
S.append(slide(5, 'LUT et phase',
    head('La LUT et la phase', 'Une table de sinus et un pas : la fréquence vient de l\'incrément',
         'voir comment le même tableau donne des notes différentes selon le pas de lecture.')
    + '<div class="content split18"><svg viewBox="0 0 920 300" width="760" height="248">' + g + '</svg>'
    '<div><div class="formula" style="font-size:15px">p[n+1] = p[n] + N·f / f<sub>e</sub><br>x = LUT[⌊p⌋ mod N]</div>'
    '<div class="calc small" data-s="4">Pac-Man : N = 256, f<sub>e</sub> = 40 kHz, la 440 Hz → incrément = 256 × 440 / 40 000 = <b>2,816</b></div>'
    '<div class="fill" data-s="5"><div class="qq">N = 256, f<sub>e</sub> = 40 kHz, f = 625 Hz : incrément ?</div>'
    '<input data-ans="4" placeholder="incrément"><button class="chk">Vérifier</button><button class="rst">Recommencer</button><span class="sol">4</span>'
    '<div class="why">Explication : 256 × 625 / 40 000 = 160 000 / 40 000 = 4 : on avance de 4 cases à chaque échantillon.</div></div></div></div>'
    + caps(['On ne calcule jamais sin() en temps réel : une LUT contient une période de sinus précalculée.',
            'À chaque échantillon (40 000 fois par seconde), on avance la phase p et on lit la case ⌊p⌋.',
            'Petit incrément : beaucoup d\'échantillons par période, la période dure longtemps → note grave.',
            'Incrément deux fois plus grand : on parcourt la table deux fois plus vite → fréquence double (une octave plus haut).',
            'On ne remet jamais p à zéro en changeant de note : la phase est continue, donc pas de saut dans le signal (pas de « clic »). Nyquist : f<sub>e</sub> ≥ 2f.',
            'À toi.'])
    + sig('<b>LUT</b> = <i>Look-Up Table</i>, table de valeurs précalculées · <b>f<sub>e</sub></b> : fréquence d\'échantillonnage')))

# ---------------------------------------------------------------- 8. SAR
VY0, VK = 330, 75  # 0 V en y=330, 75 px par volt


def vy(v):
    return VY0 - v * VK


trials = [('10000', 2.0, True), ('11000', 3.0, False), ('10100', 2.5, True), ('10110', 2.75, False), ('10101', 2.625, True)]
g = '<line x1="80" y1="%d" x2="80" y2="%d" stroke="#3a4150" stroke-width="2"/>' % (vy(0), vy(4))
for v in range(5):
    g += T(70, vy(v) + 4, '%d V' % v, 12, 'end', 'mono q') + '<line x1="80" y1="%.0f" x2="620" y2="%.0f" stroke="#1f242d"/>' % (vy(v), vy(v))
g += '<line x1="80" y1="%.0f" x2="620" y2="%.0f" stroke="#f2cc60" stroke-width="2"/>' % (vy(2.7), vy(2.7)) + T(625, vy(2.7) + 5, 'Vin = 2,7 V', 14, fill='#f6e3a8')
for k, (c, v, keep) in enumerate(trials):
    x = 120 + k * 100
    col = '#7ee787' if keep else '#ff8b80'
    g += '<g data-s="%d"><line x1="%d" y1="%.0f" x2="%d" y2="%.0f" stroke="%s" stroke-width="4"/>' % (k + 1, x - 30, vy(v), x + 30, vy(v), col)
    g += T(x, vy(v) - 8, '%s V' % ('%g' % v).replace('.', ','), 12, 'middle', 'mono', col)
    g += T(x, 360, c, 15, 'middle', 'mono', col) + T(x, 380, 'garde' if keep else 'rejette', 12, 'middle', fill=col) + '</g>'
blocks = ('<div class="chain"><span class="ch">Vin</span>→<span class="ch">échantillonneur-bloqueur (RC)</span>→<span class="ch">comparateur</span>⇄<span class="ch">logique SAR + DAC interne</span></div>')
S.append(slide(6, 'ADC SAR',
    head('L\'ADC à approximations successives', 'Le SAR : une recherche binaire, un bit par cycle',
         'dérouler une conversion de 5 bits (Vref = 4 V, 1 LSB = 4/32 = 0,125 V) pour Vin = 2,7 V.')
    + '<div class="content">' + blocks + '<div class="split19"><svg viewBox="0 0 760 390" width="660" height="339">' + g + '</svg>'
    '<div><div class="card small"><div class="ct">La règle à chaque cycle</div><p>Mettre le bit courant à 1. Le DAC interne produit la tension du code. Si elle est ≤ Vin, on <b>garde</b> le bit ; sinon on le remet à 0.</p></div>'
    '<div class="calc" data-s="6">Résultat : 10101₂ = 21 → 21 × 0,125 = <b>2,625 V</b><br>erreur 0,075 V &lt; 1 LSB</div>'
    '<div class="card small" data-s="6"><div class="ct">Avant la conversion</div><p>Le condensateur se charge : V<sub>C</sub> = Vin(1 − e<sup>−t/RC</sup>). Le temps d\'échantillonnage doit l\'amener à ½ LSB près.</p></div></div></div></div>'
    + caps(['Le SAR pose une question par bit : « la tension est-elle au moins … ? », du poids fort au poids faible. Poids : 2 V, 1 V, 0,5 V, 0,25 V, 0,125 V.',
            'Bit 4 : on essaie 10000 = 2 V. 2 ≤ 2,7 : on garde.',
            'Bit 3 : 11000 = 3 V. 3 &gt; 2,7 : on rejette, le bit retombe à 0.',
            'Bit 2 : 10100 = 2,5 V ≤ 2,7 : garde.',
            'Bit 1 : 10110 = 2,75 V &gt; 2,7 : rejette.',
            'Bit 0 : 10101 = 2,625 V ≤ 2,7 : garde. Code final 10101.',
            '5 bits = 5 cycles, toujours, quelle que soit la tension.'])
    + sig('<b>SAR</b> = <i>Successive Approximation Register</i>, registre d\'approximations successives · <b>RC</b> : circuit résistance + condensateur de l\'échantillonneur')))

# ---------------------------------------------------------------- 9. Temps de conversion
g = T(20, 20, 'f_ADC = 16 MHz / 4 = 4 MHz → 1 cycle = 0,25 µs', 14, cls='mono', fill='#cfe3f7')
for k in range(19):
    x = 20 + k * 48
    samp = k < 9
    s_ = '1' if samp else '2'
    g += '<g data-s="%s"><rect class="bx %s" x="%d" y="40" width="44" height="54" rx="4"/>' % (s_, 'b' if samp else 'g', x) + T(x + 22, 73, str(k + 1), 13, 'middle', 'mono') + '</g>'
g += '<g data-s="1"><path d="M20,106 L20,112 L448,112 L448,106" fill="none" stroke="#6cb6ff"/>' + T(234, 132, '9 cycles d\'échantillonnage', 13, 'middle', fill='#cfe3f7') + '</g>'
g += '<g data-s="2"><path d="M452,106 L452,112 L928,112 L928,106" fill="none" stroke="#7ee787"/>' + T(690, 132, '10 cycles de conversion (1 par bit)', 13, 'middle', fill='#d4f5dc') + '</g>'
g += '<g data-s="3">' + T(474, 168, '19 cycles × 0,25 µs = 4,75 µs → f_max = 4 MHz / 19 ≈ 0,21 MHz', 16, 'middle', 'mono', '#f6e3a8') + '</g>'
S.append(slide(4, 'Temps de conversion',
    head('Temps de conversion', 'Échantillonner, puis convertir : les cycles s\'additionnent',
         'calculer la fréquence d\'échantillonnage maximale d\'un ADC (QCM du guide).')
    + '<div class="content"><svg viewBox="0 0 950 180" width="950" height="180" style="display:block;margin:0 auto">' + g + '</svg>'
    '<div class="cols2" style="margin-top:8px;align-items:start">'
    '<table class="ex small" data-s="3"><tr><th>Mode</th><th>Ce qu\'il fait</th></tr><tr><td>simple / continu</td><td>une conversion, ou en boucle</td></tr>'
    '<tr><td>scan</td><td>plusieurs canaux à la suite</td></tr><tr><td>regular / injected</td><td>groupe normal / groupe prioritaire</td></tr>'
    '<tr><td>déclenchement</td><td>logiciel ou par un timer, résultats par DMA</td></tr></table>'
    '<div class="mcq" data-s="4"><div class="qq">HSI 16 MHz, /4, sample time 9 cycles, 10 bits : f<sub>max</sub> ?</div>'
    '<div class="opts"><button class="opt">16 MHz/4/9</button><button class="opt">16 MHz/4/10</button><button class="opt">16 MHz/4/9/10</button><button class="opt" data-ok>16 MHz/4/19</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : les deux étapes se suivent, donc leurs durées s\'additionnent : 9 + 10 = 19 cycles à 4 MHz.</div></div></div></div>'
    + caps(['L\'horloge de l\'ADC : 16 MHz divisée par 4.',
            'D\'abord l\'échantillonnage : le condensateur se charge pendant le nombre de cycles programmé (9).',
            'Puis la conversion SAR : 1 cycle par bit, 10 cycles pour 10 bits.',
            'Total : 9 + 10 = 19 cycles (on additionne, on ne multiplie pas). Plus de bits = plus lent.',
            'À toi : la question du guide.'])
    + sig('<b>HSI</b> = <i>High-Speed Internal</i>, oscillateur interne de 16 MHz')))

# ---------------------------------------------------------------- 10. Révision Q6
trials6 = [('10000', 2.0, True), ('11000', 3.0, True), ('11100', 3.5, False), ('11010', 3.25, True), ('11011', 3.375, False)]
g = '<line x1="80" y1="%d" x2="80" y2="%d" stroke="#3a4150" stroke-width="2"/>' % (vy(0) - 20, vy(4) - 20)
for v in range(5):
    g += T(70, vy(v) - 16, '%d V' % v, 12, 'end', 'mono q') + '<line x1="80" y1="%.0f" x2="600" y2="%.0f" stroke="#1f242d"/>' % (vy(v) - 20, vy(v) - 20)
g += '<line x1="80" y1="%.0f" x2="600" y2="%.0f" stroke="#f2cc60" stroke-width="2"/>' % (vy(3.267) - 20, vy(3.267) - 20) + T(600, vy(3.267) - 2, 'Vin = 3,267 V', 13, 'end', fill='#f6e3a8')
for k, (c, v, keep) in enumerate(trials6):
    x = 130 + k * 100
    col = '#7ee787' if keep else '#ff8b80'
    g += '<g data-s="2"><line x1="%d" y1="%.0f" x2="%d" y2="%.0f" stroke="%s" stroke-width="4"/>' % (x - 30, vy(v) - 20, x + 30, vy(v) - 20, col)
    g += T(x, vy(v) - 28, ('%g V' % v).replace('.', ','), 12, 'middle', 'mono', col) + T(x, 345, c, 14, 'middle', 'mono', col) + '</g>'
ans = [('a', '11111 = 31 × 4/32 = <b>3,875 V</b> (1 LSB = 4/32 = 0,125 V)'),
       ('b', '10000 garde, 11000 garde, 11100 rejette, 11010 garde, 11011 rejette'),
       ('c', 'Valeur finale <b>11010</b> = 26 → 3,25 V'),
       ('d', 'La recherche garde le code juste en dessous (troncature) : erreur max ≈ <b>1 LSB = 0,125 V</b> (½ LSB si arrondi : dire sa convention)'),
       ('e', 'Oui : 1,5 µs + 5 cycles × 0,1 µs = 2 µs → <b>500 kHz</b>')]
ah = ''.join('<div class="ans" data-s="%d"><span class="an">%s</span><div>%s</div></div>' % (min(k + 1, 5) if k != 1 else 2, a, t) for k, (a, t) in enumerate(ans))
S.append(slide(5, 'Révision : Q6',
    head('Révision · Q6 d\'un ancien examen', 'ADC SAR 5 bits, Vref = 4 V (4 V ↔ 32), Vin = 3,267 V',
         'voir les réponses de la Q6 (5 points, maximum 15 minutes). Essaie chaque partie avant d\'avancer.')
    + '<div class="content split20"><svg viewBox="0 0 620 360" width="560" height="325">' + g + '</svg>'
    '<div class="answers tight">' + ah + '</div></div>'
    + caps(['L\'énoncé impose 4 V ↔ 32 (non représentable) : 1 LSB = 4/32. Lis toujours la convention dans l\'énoncé.',
            'a) Le code maximal 11111 vaut 31 LSB, pas 4 V.',
            'b) Les 5 essais, du poids fort au poids faible.',
            'c) Les bits gardés donnent le résultat.',
            'd) L\'erreur vient de la troncature.',
            'e) Échantillonnage + conversion, encore une addition.'])))

# ---------------------------------------------------------------- 11. Feuille de notes
S.append(slide(0, 'Feuille de notes',
    head('Révision · synthèse', 'Pour ta feuille de notes', 'tout le thème sur une page, à recopier à la main.')
    + '<div class="content"><div class="sumgrid">'
    '<div class="card b"><div class="ct">DAC</div><p>V = Vref·D/(2<sup>N</sup>−1) ; 1 LSB = Vref/(2<sup>N</sup>−1). Erreur ½ LSB (arrondi), 1 LSB (troncature). Charge → buffer.</p></div>'
    '<div class="card v"><div class="ct">DMA</div><p>CPAR, CMAR, CNDTR, CCR. Incrément, taille, circulaire. Interruptions HT / TC / erreur.</p></div>'
    '<div class="card v"><div class="ct">Son de Pac-Man</div><p>TIM4 (40 kHz, TRGO) → DAC ← DMA circulaire ← buffer 512. HT : remplir [0..255] ; TC : [256..511]. 6,4 ms par moitié.</p></div>'
    '<div class="card y"><div class="ct">LUT</div><p>p += N·f/f<sub>e</sub> ; x = LUT[⌊p⌋ mod N] ; phase jamais remise à 0. f<sub>e</sub> ≥ 2f. MIDI : 440·2<sup>(p−69)/12</sup>.</p></div>'
    '<div class="card g"><div class="ct">ADC SAR</div><p>D = round((2<sup>N</sup>−1)·Vin/Vref) (ou Vref ↔ 2<sup>N</sup> si l\'énoncé le dit). N bits = N cycles. Essai, garde si ≤ Vin.</p></div>'
    '<div class="card g"><div class="ct">Vitesse</div><p>T = (cycles d\'échantillonnage + N) / f<sub>ADC</sub>. Ex. 16 MHz/4/(9+10) ≈ 0,21 MHz. Vc = Vin(1−e<sup>−t/RC</sup>).</p></div>'
    '</div></div>'))

S.append(lexique([
    ('ADC', 'Analog-to-Digital Converter : tension → nombre'),
    ('CMAR / CPAR', 'Channel Memory / Peripheral Address Register (DMA)'),
    ('CNDTR', 'Channel Number of Data To Transfer Register (DMA)'),
    ('CPU', 'Central Processing Unit : le processeur'),
    ('DAC', 'Digital-to-Analog Converter : nombre → tension'),
    ('DHR12R1', 'Data Holding Register, 12 bits à droite, canal 1 (DAC)'),
    ('DMA', 'Direct Memory Access : copies sans le CPU'),
    ('HSI', 'High-Speed Internal : oscillateur interne 16 MHz'),
    ('HT / TC', 'Half Transfer / Transfer Complete : interruptions du DMA'),
    ('LSB', 'Least Significant Bit : plus petite marche'),
    ('LUT', 'Look-Up Table : table précalculée'),
    ('RC', 'résistance + condensateur'),
    ('SAR', 'Successive Approximation Register'),
    ('TRGO', 'TRiGger Output : déclenchement d\'un autre périphérique')]))

EXTRA = '''
.split15{display:grid;grid-template-columns:760px 1fr;gap:20px;align-items:start}
.split16{display:grid;grid-template-columns:880px 1fr;gap:16px;align-items:start}
.split17{display:grid;grid-template-columns:820px 1fr;gap:16px;align-items:start}
.split18{display:grid;grid-template-columns:760px 1fr;gap:16px;align-items:start}
.split19{display:grid;grid-template-columns:660px 1fr;gap:16px;align-items:start}
.split20{display:grid;grid-template-columns:560px 1fr;gap:16px;align-items:start}
.chain{display:flex;gap:8px;align-items:center;font-size:14px;color:var(--quiet);margin-bottom:4px}
.chain .ch{border:1px solid var(--line);background:var(--surface);border-radius:6px;padding:3px 10px;color:var(--ink)}
'''

ecrire(OUT, 'ELE3312 – Diaporama 5 : DAC, ADC et DMA', '<a href="revision_5_convertisseurs.html">Thème 5/7 · DAC / ADC / DMA</a>', S, CSS2 + EXTRA)
