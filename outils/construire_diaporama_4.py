#!/usr/bin/env python3
"""Construit 1_mes_documents/diaporama_4_timers.html (diaporama animé du thème 4)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(__file__), '..', '1_mes_documents', 'diaporama_4_timers.html')
S = []

X0, X1 = 130, 1150


def saw(ylo, yhi, n, x0=X0, x1=X1, cls='sig2 b'):
    """Dents de scie du compteur : n périodes entre x0 et x1."""
    w = (x1 - x0) / n
    d = ''
    for k in range(n):
        a = x0 + k * w
        d += 'M%.1f,%d L%.1f,%d ' % (a, ylo, a + w, yhi)
        d += 'M%.1f,%d L%.1f,%d ' % (a + w, yhi, a + w, ylo)
    return '<path class="%s" d="%s"/>' % (cls, d)


def square(edges, ylo, yhi, start_hi=False, x0=X0, x1=X1, cls='sig2 y'):
    """Signal carré : edges = liste des x où le signal change."""
    y = yhi if start_hi else ylo
    d = 'M%d,%d' % (x0, y)
    for e in edges:
        d += ' L%.1f,%d' % (e, y)
        y = ylo if y == yhi else yhi
        d += ' L%.1f,%d' % (e, y)
    d += ' L%d,%d' % (x1, y)
    return '<path class="%s" d="%s"/>' % (cls, d)


def axis(y, label, x0=X0, x1=X1):
    return '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#3a4150"/>' % (x0, y, x1, y) + T(x0 - 12, y - 4, label, 14, 'end', 'mono')


# ---------------------------------------------------------------- 1. Accueil
plan = [(2, 'Un timer, c\'est un compteur (PSC, ARR)'), (3, 'Calculer une fréquence, étage par étage'),
        (4, 'Le chemin de l\'interruption de mise à jour'), (5, 'Output compare en mode toggle'),
        (6, 'PWM : le rapport cyclique vient de CCR'), (7, 'Input capture : mesurer l\'écho de l\'ultrason'),
        (8, 'Les timers dans Pac-Man'), (9, 'Révision : PWM1 ou PWM2 (QCM d\'examen)'),
        (10, 'Révision : pour ta feuille de notes'), (11, 'Lexique des sigles')]
planh = ''.join('<li><a href="#" data-go="%d"><span class="pn">%d</span>%s</a></li>' % (n, n, t) for n, t in plan)
S.append(slide(0, 'Accueil du diaporama',
    head('Thème 4 sur 7 · Diaporama', 'Les timers, en images',
         'voir un timer compter, déborder, comparer et capturer, et lire ce que ça donne sur les broches.')
    + '<div class="content">' + chips(4, THEMES) + '<div class="cols2">'
    '<div><div class="card b"><div class="ct">Comment avancer</div>'
    '<p><span class="key">→</span> ou <span class="key">Espace</span> : étape suivante. <span class="key">←</span> : revenir. <span class="key">R</span> : recommencer la diapo.</p></div>'
    '<div class="card y"><div class="ct">Ce que l\'examen demande</div><p>Calculer PSC et ARR pour une période, le rapport cyclique d\'un PWM (mode 1 ou 2), une durée mesurée par capture (avec débordement), et les QCM sur le mode toggle et la puissance d\'un PWM.</p></div>'
    '<div class="card"><div class="ct">À quoi sert ce diaporama</div><p>À <b>visualiser</b> la matière. Les explications et les exercices sont dans <a href="revision_4_timers.html">revision_4_timers.html</a>.</p></div></div>'
    '<div class="card"><div class="ct">Plan (clique pour y aller)</div><ol class="plan">' + planh + '</ol></div>'
    '</div></div>'
    + sig('<b>PSC</b> = <i>PreSCaler</i>, diviseur d\'horloge · <b>ARR</b> = <i>Auto-Reload Register</i>, valeur maximale du compteur · '
          '<b>CCR</b> = <i>Capture/Compare Register</i>, registre de comparaison ou de capture · <b>PWM</b> = <i>Pulse Width Modulation</i>, modulation de largeur d\'impulsion')))

# ---------------------------------------------------------------- 2. Le compteur
g = axis(40, 'horloge') + axis(120, 'après PSC') + axis(290, 'CNT')
n_clk = 24
w = (X1 - X0) / n_clk
clk = ''.join('<path class="sig2 q2" d="M%.1f,40 L%.1f,14 L%.1f,14 L%.1f,40"/>' % (X0 + k * w + 4, X0 + k * w + 4, X0 + k * w + w / 2, X0 + k * w + w / 2) for k in range(n_clk))
g += clk
psc = ''.join('<path class="sig2 b" d="M%.1f,120 L%.1f,94 L%.1f,94 L%.1f,120"/>' % (X0 + k * 2 * w + 4, X0 + k * 2 * w + 4, X0 + k * 2 * w + w / 2, X0 + k * 2 * w + w / 2) for k in range(n_clk // 2))
g += '<g data-s="1">' + psc + T(X1, 88, 'PSC = 1 : 1 tick sur 2', 13, 'end', fill='#cfe3f7') + '</g>'
# escalier CNT : ARR = 3
stair = 'M%d,290' % X0
cnt = 0
for k in range(n_clk // 2):
    x = X0 + k * 2 * w + 4
    y = 290 - cnt * 40
    stair += ' L%.1f,%d' % (x, y)
    cnt = (cnt + 1) % 4 if k else 1
    stair = stair
pts = []
vals = []
c = 0
for k in range(n_clk // 2):
    vals.append(c)
    c = (c + 1) % 4
d = 'M%d,%d' % (X0, 290)
for k, v in enumerate(vals):
    x = X0 + k * 2 * w + 4
    d += ' L%.1f,%d L%.1f,%d' % (x, 290 - (vals[k - 1] if k else 0) * 40, x, 290 - v * 40)
d += ' L%d,%d' % (X1, 290 - vals[-1] * 40)
g += '<g data-s="2"><path class="sig2 g" d="%s"/>' % d
g += ''.join(T(X0 + k * 2 * w + 4 + w, 284 - v * 40, str(v), 12, 'middle', 'mono', '#d4f5dc') for k, v in enumerate(vals))
g += '<line x1="%d" y1="170" x2="%d" y2="170" stroke="#f2cc60" stroke-dasharray="5 4"/>' % (X0, X1) + T(X0 - 12, 174, 'ARR = 3', 13, 'end', 'mono', '#f2cc60') + '</g>'
uev = ''
for k, v in enumerate(vals):
    if v == 0 and k:
        x = X0 + k * 2 * w + 4
        uev += '<line x1="%.1f" y1="140" x2="%.1f" y2="300" stroke="#ff8b80" stroke-width="2"/>' % (x, x) + T(x, 318, 'UEV', 12, 'middle', 'mono', '#ff8b80')
g += '<g data-s="3">' + uev + '</g>'
S.append(slide(4, 'Le compteur',
    head('Un timer, c\'est un compteur', 'L\'horloge, le diviseur PSC et le compteur CNT',
         'voir comment PSC ralentit le compteur et comment ARR fixe la période.')
    + '<div class="content"><svg viewBox="0 0 1170 330" width="1170" height="330">' + g + '</svg>'
    '<div class="formula" data-s="4">f<sub>CNT</sub> = f<sub>horloge</sub> / (PSC + 1)&nbsp;&nbsp;&nbsp;&nbsp;·&nbsp;&nbsp;&nbsp;&nbsp;T<sub>update</sub> = (PSC + 1)(ARR + 1) / f<sub>horloge</sub></div></div>'
    + caps(['Au départ : l\'horloge du timer (84 MHz sur la carte). Chaque front est un « tick ».',
            'PSC divise l\'horloge par PSC + 1. Avec PSC = 1, le compteur n\'avance qu\'un tick sur deux.',
            'CNT compte 0, 1, 2, 3 ; arrivé à ARR, il repart à 0. Il y a donc ARR + 1 valeurs par période.',
            'Chaque retour à 0 est un événement de mise à jour (UEV) : il lève le flag UIF. Ici, 1 UEV tous les (1+1)(3+1) = 8 ticks.',
            'Les deux formules à mettre sur ta feuille de notes.'])
    + sig('<b>CNT</b> = <i>CouNTer</i>, valeur courante du compteur · <b>UEV</b> = <i>Update EVent</i>, événement de débordement · <b>UIF</b> = <i>Update Interrupt Flag</i>, flag levé à chaque UEV')))

# ---------------------------------------------------------------- 3. Calcul de fréquence
stages = [('horloge', '84 MHz', 'b', '0'), ('÷ (PSC + 1)', 'PSC = 83', 'y', '1'), ('CNT', '1 MHz (1 µs/tick)', 'g', '1'),
          ('÷ (ARR + 1)', 'ARR = 199 999', 'y', '2'), ('UEV', '5 Hz (200 ms)', 'r', '2')]
g = ''
for i, (t, v, c, s_) in enumerate(stages):
    x = 20 + i * 228
    g += '<g data-s="%s"><rect class="bx %s" x="%d" y="30" width="190" height="80" rx="8"/>' % (s_, c if c != 'r' else 'gap', x)
    g += T(x + 95, 62, t, 16, 'middle') + '<text x="%d" y="92" font-size="15" text-anchor="middle" class="mono" fill="#f6e3a8" data-txt="%s">%s</text>' % (
        x + 95, {0: '0=84 MHz', 1: '0=PSC = 83', 2: '0=1 MHz (1 µs/tick)', 3: '0=ARR = 199 999|3=ARR = 24', 4: '0=5 Hz (200 ms)|3=40 kHz (25 µs)'}[i], v) + '</g>'
    if i:
        g += '<path class="wire" data-s="%s" d="M%d,70 L%d,70" marker-end="url(#ah)"/>' % (s_, x - 36, x - 4)
g += '<g data-s="3">' + T(588, 150, 'TIM4 de Pac-Man : même PSC, ARR = 24 → 1 MHz / 25 = 40 kHz, la fréquence d\'échantillonnage du son', 14, 'middle', fill='#cfe3f7') + '</g>'
S.append(slide(4, 'Calculer une fréquence',
    head('Calculer une période', 'Calculer une fréquence, étage par étage',
         'enchaîner les deux divisions (PSC puis ARR) avec les valeurs de Pac-Man.')
    + '<div class="content"><svg viewBox="0 0 1160 170" width="1160" height="170">' + g + '</svg>'
    '<div class="cols2" style="margin-top:8px"><div>'
    '<div class="calc" data-s="1">84 MHz / (83 + 1) = <b>1 MHz</b> : un tick par microseconde</div>'
    '<div class="calc" data-s="2">1 MHz / (199 999 + 1) = <b>5 Hz</b>, soit une mise à jour toutes les 200 ms (TIM2, ultrason)</div></div>'
    '<div class="fill" data-s="4"><div class="qq">Horloge 84 MHz, PSC = 839 : quel ARR pour une mise à jour toutes les 10 ms ?</div>'
    '<input data-ans="999" placeholder="ARR"><button class="chk">Vérifier</button><button class="rst">Recommencer</button><span class="sol">ARR = 999</span>'
    '<div class="why">Explication : 84 MHz / 840 = 100 kHz, soit 10 µs par tick. 10 ms / 10 µs = 1000 ticks = ARR + 1, donc ARR = 999.</div></div>'
    '</div></div>'
    + caps(['L\'horloge des timers sur la carte : 84 MHz.',
            'PSC = 83 divise par 84 : le compteur avance à 1 MHz, un tick par µs. Choisir PSC pour avoir un tick « rond » simplifie tout.',
            'ARR = 199 999 : 200 000 ticks de 1 µs par période, donc 200 ms.',
            'Même PSC, autre ARR : 25 ticks, 25 µs, 40 kHz. C\'est le TIM4 qui cadence le DAC du son.',
            'À toi.'])
    + sig('<b>TIM2, TIM4</b> : timers 2 et 4 du STM32 · <b>DAC</b> = <i>Digital-to-Analog Converter</i>, convertisseur numérique → analogique (le son)')))

# ---------------------------------------------------------------- 4. Chemin de l'interruption
g = ''
blocks = [(20, 'CNT = ARR', 'débordement', '0-', 'b'), (250, 'UIF = 1', 'dans TIMx-&gt;SR', '1-4', 'y'),
          (250, 'UIE = 1 ?', 'dans TIMx-&gt;DIER', '2-', 'g'), (500, 'ET', '', '2-3', ''), (650, 'NVIC', 'IRQ activée ?', '3', 'v'),
          (880, 'TIMx_IRQHandler', 'ISR', '3-4', 'b')]
g += '<g data-hl="0-"><rect class="bx b" x="20" y="60" width="180" height="70" rx="8"/></g>' + T(110, 92, 'CNT = ARR', 16, 'middle') + T(110, 114, 'débordement (UEV)', 12, 'middle', 'q')
g += '<g data-hl="1-4"><rect class="bx y" x="250" y="30" width="190" height="60" rx="8"/></g>' + T(345, 58, '<tspan data-txt="0=UIF = 0|1=UIF = 1|5=UIF = 0">UIF = 0</tspan>', 16, 'middle', 'mono') + T(345, 78, 'flag dans TIMx-&gt;SR', 12, 'middle', 'q')
g += '<g data-hl="2-"><rect class="bx g" x="250" y="110" width="190" height="60" rx="8"/></g>' + T(345, 138, 'UIE = 1', 16, 'middle', 'mono') + T(345, 158, 'autorisé dans TIMx-&gt;DIER', 12, 'middle', 'q')
g += '<g data-hl="2-4"><circle class="bx" cx="530" cy="100" r="32"/></g>' + T(530, 106, 'ET', 16, 'middle')
g += '<g data-hl="3-4"><rect class="bx v" x="610" y="60" width="180" height="80" rx="8"/></g>' + T(700, 92, 'NVIC', 17, 'middle') + T(700, 116, 'IRQ activée (ISER)', 12, 'middle', 'q')
g += '<g data-hl="3-4"><rect class="bx b" x="840" y="50" width="300" height="100" rx="8"/></g>' + T(990, 78, 'TIMx_IRQHandler()', 15, 'middle', 'mono')
g += T(990, 104, 'if (SR &amp; UIF) {', 13, 'middle', 'mono', '#cfe3f7', ' data-s="4"') + T(990, 124, 'SR &amp;= ~UIF; flag = 1; }', 13, 'middle', 'mono', '#f6e3a8', ' data-s="4"')
g += '<path class="wire" data-hl="1-" d="M200,95 L248,60" marker-end="url(#ah)"/>'
g += '<path class="wire" data-hl="2-" d="M440,60 L500,90" marker-end="url(#ah)"/><path class="wire" data-hl="2-" d="M440,140 L500,112" marker-end="url(#ah)"/>'
g += '<path class="wire" data-hl="3-" d="M562,100 L608,100" marker-end="url(#ah)"/><path class="wire" data-hl="3-" d="M790,100 L838,100" marker-end="url(#ah)"/>'
g += '<g data-s="5"><path class="wire hl" d="M990,50 L990,12 L345,12 L345,27" marker-end="url(#ahy)"/>' + T(668, 34, 'le logiciel efface le flag (le matériel ne le fait jamais)', 13, 'middle', fill='#f6e3a8') + '</g>'
S.append(slide(5, 'Interruption de mise à jour',
    head('L\'interruption de mise à jour', 'Du débordement jusqu\'à l\'ISR : le chemin du signal',
         'voir les deux autorisations nécessaires et pourquoi l\'ISR doit effacer UIF.')
    + '<div class="content"><svg viewBox="0 0 1160 240" width="1160" height="240">' + g + '</svg>'
    '<div class="cols2" style="margin-top:6px;align-items:start">'
    '<div class="card y" data-s="2"><div class="ct">Deux autorisations</div><p class="mono small">TIM4-&gt;DIER |= TIM_DIER_UIE;   // 1. le périphérique<br>NVIC_EnableIRQ(TIM4_IRQn);      // 2. le NVIC</p></div>'
    '<div class="mcq" data-s="5"><div class="qq">On oublie SR &amp;= ~UIF dans l\'ISR. Que se passe-t-il ?</div>'
    '<div class="opts"><button class="opt" data-ok>On rentre dans l\'ISR en boucle</button><button class="opt">Rien</button><button class="opt">Le timer s\'arrête</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : UIF reste à 1, donc la demande reste active. Dès la sortie de l\'ISR, le NVIC la relance : le main ne s\'exécute plus.</div></div>'
    '</div></div>'
    + caps(['Le compteur atteint ARR et repart à 0 : c\'est un débordement.',
            'Le matériel met UIF à 1 dans le registre d\'état SR. Ça arrive même si aucune interruption n\'est autorisée.',
            'UIF ne passe que si UIE vaut 1 dans DIER : première autorisation, dans le périphérique.',
            'Deuxième autorisation : l\'IRQ du timer doit être activée dans le NVIC. Alors le CPU saute à TIMx_IRQHandler.',
            'Un timer n\'a qu\'un vecteur pour plusieurs causes : l\'ISR teste SR pour savoir laquelle, puis fait le minimum (lever un flag volatile).',
            'Et surtout, elle efface UIF. À toi : que se passe-t-il si on l\'oublie ?'])
    + sig('<b>SR</b> = <i>Status Register</i>, registre des flags · <b>DIER</b> = <i>DMA/Interrupt Enable Register</i>, autorise les interruptions du timer · <b>UIE</b> = <i>Update Interrupt Enable</i> · '
          '<b>NVIC</b> = <i>Nested Vectored Interrupt Controller</i>, contrôleur d\'interruptions · <b>IRQ</b> = <i>Interrupt ReQuest</i> · <b>ISR</b> = <i>Interrupt Service Routine</i>, fonction d\'interruption')))

# ---------------------------------------------------------------- 5. Output compare toggle
YL, YH = 230, 70
n = 4
pw = (X1 - X0) / n


def ccr_y(c, arr=10):
    return YL - (YL - YH) * c / arr


g = axis(YL, 'CNT') + saw(YL, YH, n)
g += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#6b7280" stroke-dasharray="3 4"/>' % (X0, YH, X1, YH) + T(X1 + 6, YH + 4, 'ARR', 12, cls='mono q')
for nm, c, s_, e_ in (('a', 3, '1', '2'), ('b', 8, '3', '')):
    yc = ccr_y(c)
    xs = [X0 + k * pw + pw * c / 10 for k in range(n)]
    ee = ' data-e="%s"' % e_ if e_ else ''
    g += '<g data-s="%s"%s><line x1="%d" y1="%.0f" x2="%d" y2="%.0f" stroke="#f2cc60" stroke-dasharray="6 4"/>' % (s_, ee, X0, yc, X1, yc)
    g += T(X0 - 12, yc + 4, 'CCR = %d' % c, 13, 'end', 'mono', '#f2cc60')
    g += ''.join('<circle cx="%.1f" cy="%.0f" r="5" fill="#f2cc60"/><line x1="%.1f" y1="%.0f" x2="%.1f" y2="330" stroke="#f2cc60" stroke-opacity=".35"/>' % (x, yc, x, yc, x) for x in xs)
    g += '<g data-s="%s">' % (2 if nm == 'a' else 3) + square(xs, 380, 320) + '</g></g>'
g += axis(380, 'sortie')
g += '<g data-s="4"><path d="M%.1f,404 L%.1f,404" stroke="#7ee787" stroke-width="2" marker-end="url(#ahg)" marker-start="url(#ahg)"/>' % (X0 + pw * 0.8, X0 + pw * 2.8) + \
     T(X0 + pw * 1.8, 424, 'période de sortie = 2 × période du timer, rapport cyclique 50 %', 13, 'middle', fill='#d4f5dc') + '</g>'
S.append(slide(5, 'Output compare',
    head('Output compare', 'Le mode toggle : la sortie s\'inverse à chaque égalité CNT = CCR',
         'voir pourquoi le rapport cyclique vaut toujours 50 %, quelle que soit la valeur de CCR.')
    + '<div class="content split14"><svg viewBox="0 0 1170 430" width="900" height="331">' + g + '</svg>'
    '<div><table class="ex small"><tr><th>OCM</th><th>Sortie à l\'égalité</th></tr><tr><td class="mono">000</td><td>gelée</td></tr>'
    '<tr><td class="mono">001</td><td>mise à 1</td></tr><tr><td class="mono">010</td><td>mise à 0</td></tr><tr><td class="mono">011</td><td><b>inversée (toggle)</b></td></tr>'
    '<tr><td class="mono">100 / 101</td><td>forcée à 0 / 1</td></tr></table>'
    '<div class="mcq" data-s="5" style="margin-top:8px"><div class="qq">Toggle, ARR = 999, CCR = 100. Rapport cyclique ?</div>'
    '<div class="opts"><button class="opt">10 %</button><button class="opt" data-ok>50 %</button><button class="opt">90 %</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : l\'égalité arrive une fois par période ; la sortie reste haute une période complète, puis basse une période complète. CCR ne fait que décaler le signal.</div></div></div></div>'
    + caps(['Le compteur monte de 0 à ARR, puis recommence : une dent de scie.',
            'On choisit CCR = 3. Le comparateur détecte CNT = CCR une fois par période (points jaunes).',
            'En mode toggle (OCM = 011), la sortie s\'inverse à chaque égalité : haute pendant une période, basse pendant la suivante.',
            'Avec CCR = 8, les égalités arrivent plus tard dans chaque période : le signal est seulement décalé.',
            'Dans les deux cas : période de sortie = 2 × période du timer, et 50 % de rapport cyclique. (QCM du guide : « toutes ces réponses ».)',
            'À toi.'])
    + sig('<b>OCM</b> = <i>Output Compare Mode</i>, 3 bits qui choisissent l\'action à l\'égalité')))

# ---------------------------------------------------------------- 6. PWM
g = axis(YL, 'CNT') + saw(YL, YH, n)
g += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#6b7280" stroke-dasharray="3 4"/>' % (X0, YH, X1, YH) + T(X1 + 6, YH + 4, 'ARR', 12, cls='mono q')
cases = [(3, '1', '1'), (7, '2', '2'), (7, '3', '')]
for i, (c, s_, e_) in enumerate(cases):
    yc = ccr_y(c)
    ee = ' data-e="%s"' % e_ if e_ else ''
    edges = []
    for k in range(n):
        edges += [X0 + k * pw + pw * c / 10, X0 + (k + 1) * pw]
    edges = edges[:-1]
    mode2 = i == 2
    g += '<g data-s="%s"%s><line x1="%d" y1="%.0f" x2="%d" y2="%.0f" stroke="#f2cc60" stroke-dasharray="6 4"/>' % (s_, ee, X0, yc, X1, yc)
    g += T(X0 - 12, yc + 4, 'CCR = %d' % c, 13, 'end', 'mono', '#f2cc60')
    g += '<path d="M%d,%.0f' % (X0, YL) + ''.join(' M%.1f,%.0f L%.1f,%.0f' % (X0 + k * pw, YL, X0 + k * pw + pw * c / 10, yc) for k in range(n)) + '" stroke="#7ee787" stroke-width="4" fill="none" opacity="%s"/>' % ('0' if mode2 else '.7')
    g += square(edges, 380, 320, start_hi=not mode2, cls='sig2 %s' % ('v' if mode2 else 'y'))
    g += T(X1, 300, ['PWM1 : actif si CNT &lt; CCR → 3/10 = 30 %', 'PWM1 : CCR = 7 → 70 %', 'PWM2 : actif si CNT ≥ CCR → 1 − 7/10 = 30 %'][i], 14, 'end', fill='#f6e3a8' if not mode2 else '#e4dafa') + '</g>'
g += axis(380, 'sortie')
S.append(slide(5, 'PWM',
    head('PWM', 'Le rapport cyclique vient de CCR',
         'voir la sortie PWM se construire à partir de la comparaison CNT &lt; CCR, en mode 1 puis en mode 2.')
    + '<div class="content split14"><svg viewBox="0 0 1170 400" width="900" height="308">' + g + '</svg>'
    '<div><div class="formula" style="font-size:13px;white-space:nowrap;padding:8px 10px">PWM1 : duty = CCR / (ARR + 1)<br>PWM2 : duty = 1 − CCR / (ARR + 1)</div>'
    '<div class="card small" data-s="4"><div class="ct">Ce que règle chaque registre</div><p>PSC et ARR : la <b>fréquence</b> du PWM. CCR : la <b>largeur</b> de l\'impulsion. Ici ARR + 1 = 10 (pour le dessin ; ARR = 9).</p></div>'
    '<div class="fill" data-s="5" style="margin-top:8px"><div class="qq">PWM1, ARR = 999, CCR = 250 : rapport cyclique en % ?</div>'
    '<input data-ans="25" placeholder="%"><button class="chk">Vérifier</button><button class="rst">Recommencer</button><span class="sol">25 %</span>'
    '<div class="why">Explication : 250 / (999 + 1) = 0,25. En mode 1, la sortie est active tant que CNT &lt; 250, soit 250 ticks sur 1000.</div></div></div></div>'
    + caps(['Même compteur en dents de scie. Le PWM compare CNT à CCR à chaque tick (pas seulement à l\'égalité).',
            'Mode 1, CCR = 3 : sortie active tant que CNT &lt; CCR (portion verte). Active 3 ticks sur 10 : 30 %.',
            'On augmente CCR à 7 : même fréquence, impulsion plus large, 70 %. C\'est comme ça qu\'on règle la luminosité d\'une LED.',
            'Mode 2 : actif si CNT ≥ CCR, l\'inverse du mode 1. Avec CCR = 7 : 30 %.',
            'Résumé : la fréquence vient de PSC et ARR, le rapport cyclique de CCR.',
            'À toi.'])
    + sig('<b>duty</b> (<i>duty cycle</i>) : rapport cyclique, fraction du temps où la sortie est active · <b>LED</b> = <i>Light-Emitting Diode</i>, diode électroluminescente')))

# ---------------------------------------------------------------- 7. Input capture
g = axis(120, 'ECHO')
xa, xb = 380, 900
g += square([xa, xb], 120, 60, cls='sig2 y')
g += axis(300, 'CNT') + saw(300, 160, 2, cls='sig2 b')
g += '<line x1="%d" y1="160" x2="%d" y2="160" stroke="#6b7280" stroke-dasharray="3 4"/>' % (X0, X1) + T(X1 + 6, 164, 'ARR', 12, cls='mono q')
for x, lab, s_, val in ((xa, 'front montant', '1', 'CCR1 = 199 000'), (xb, 'front descendant', '2', 'CCR1 = 1 350')):
    g += '<g data-s="%s"><line x1="%d" y1="40" x2="%d" y2="320" stroke="#f2cc60" stroke-dasharray="4 3"/>' % (s_, x, x)
    yy = 300 - 140 * ((x - X0) % 510) / 510
    g += '<circle cx="%d" cy="%.0f" r="6" fill="#f2cc60"/>' % (x, yy)
    g += T(x, 34, lab, 13, 'middle', fill='#f6e3a8') + '<rect x="%d" y="330" width="170" height="30" rx="5" fill="#2a2412" stroke="#f2cc60"/>' % (x - 85) + T(x, 350, val, 14, 'middle', 'mono', '#f6e3a8') + '</g>'
g += '<g data-s="3"><line x1="640" y1="150" x2="640" y2="310" stroke="#ff8b80" stroke-width="2"/>' + T(640, 330, 'débordement', 12, 'middle', fill='#ff8b80') + '</g>'
S.append(slide(5, 'Input capture',
    head('Input capture et ultrason', 'Mesurer la durée de l\'écho avec la capture',
         'voir le compteur copié dans CCR à chaque front, puis calculer Δt même si le compteur a débordé.')
    + '<div class="content"><svg viewBox="0 0 1170 370" width="1000" height="316" style="display:block;margin:0 auto">' + g + '</svg>'
    '<div class="grid4"><div class="calc" data-s="2">Sans débordement :<br>Δt = (CCR<sub>fin</sub> − CCR<sub>début</sub>) / f<sub>CNT</sub></div>'
    '<div class="calc" data-s="3">Avec débordement (ARR = 199 999) :<br>(200 000 − 199 000) + 1 350 = <b>2 350 ticks</b> = 2 350 µs</div>'
    '<div class="calc" data-s="4">distance = v<sub>son</sub> × Δt / 2<br>= 343 m/s × 2,35 ms / 2 ≈ <b>40 cm</b></div>'
    '<div class="card small" data-s="5"><div class="ct">Le capteur HC-SR04</div><p>TRIG : impulsion ≥ 10 µs (générée en PWM, CCR = 10 à 1 µs/tick). ECHO : impulsion dont la durée = aller-retour du son.</p></div></div></div>'
    + caps(['Le capteur renvoie une impulsion ECHO dont la largeur est le temps d\'aller-retour du son. Le compteur tourne à 1 MHz (1 µs par tick).',
            'Au front montant, le matériel copie CNT dans CCR1 (et lève CC1IF). Le logiciel n\'a qu\'à lire la valeur ensuite : aucune imprécision due au temps de réaction.',
            'Au front descendant (polarité « both edges »), nouvelle capture : CCR1 = 1 350.',
            'Le compteur a débordé entre les deux : on ajoute ce qui restait avant ARR + 1 au début, plus la valeur de fin.',
            'Le son fait l\'aller et le retour : on divise par 2.',
            'Dans Pac-Man : TIM2, CH2 génère TRIG, CH1 capture ECHO (HAL_TIM_IC_CaptureCallback).'])
    + sig('<b>CC1IF</b> = <i>Capture/Compare 1 Interrupt Flag</i>, flag de capture du canal 1 · <b>TRIG / ECHO</b> : broches de déclenchement / de réponse du capteur ultrason · <b>CH1, CH2</b> : canaux 1 et 2 du timer')))

# ---------------------------------------------------------------- 8. Pac-Man
rows = [('SysTick', '1 ms', 'compteurs logiciels : jeu toutes les 20 ms (50 images/s), clavier toutes les 2 ms', 'interruption', '1', 'v'),
        ('TIM1', 'PSC 0, ARR 65 535 → ≈ 1 282 Hz', 'PWM1 sur CH2, CH3, CH4 → LED RGB', 'PWM', '2', 'y'),
        ('TIM2', 'PSC 83, ARR 199 999 → 5 Hz', 'CH2 : TRIG en PWM (CCR = 10 µs) · CH1 : capture ECHO', 'PWM + capture', '3', 'g'),
        ('TIM4', 'PSC 83, ARR 24 → 40 kHz', 'TRGO à chaque UEV → déclenche le DAC (son, avec DMA)', 'déclencheur', '4', 'b')]
g = '<rect class="bx" x="440" y="10" width="200" height="330" rx="10"/>' + T(540, 40, 'STM32F446', 16, 'middle') + T(540, 60, 'horloge 84 MHz', 12, 'middle', 'q')
for i, (t, cfg, use, kind, s_, c) in enumerate(rows):
    y = 80 + i * 66
    g += '<g data-hl="%s"><rect class="bx %s" x="470" y="%d" width="140" height="50" rx="6"/></g>' % (s_, c, y) + T(540, y + 31, t, 16, 'middle', 'mono')
    g += '<g data-s="%s">' % s_ + T(450, y + 22, cfg, 13, 'end', 'mono', '#f6e3a8') + T(450, y + 42, kind, 12, 'end', 'q')
    g += '<path class="wire hl" d="M610,%d L668,%d" marker-end="url(#ahy)"/>' % (y + 25, y + 25) + T(680, y + 30, use, 14) + '</g>'
S.append(slide(4, 'Pac-Man',
    head('Les timers dans Pac-Man', 'Quel timer fait quoi dans le projet ?',
         'retrouver chaque timer de Pac-Man, sa configuration et ce qu\'il pilote.')
    + '<div class="content"><svg viewBox="0 0 1180 350" width="1180" height="350">' + g + '</svg>'
    '<div class="mcq" data-s="4" style="margin-top:4px"><div class="qq">Pourquoi Pac-Man ne met-il pas le SysTick à 20 ms pour cadencer le jeu ?</div>'
    '<div class="opts"><button class="opt" data-ok>La HAL a besoin du SysTick à 1 ms</button><button class="opt">Le SysTick ne descend pas sous 1 ms</button><button class="opt">20 ms dépasse 24 bits</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : HAL_Delay et les délais d\'attente de la HAL comptent en millisecondes avec le SysTick. Un seul battement à 1 ms sert donc plusieurs rythmes grâce à des compteurs logiciels.</div></div></div>'
    + caps(['Les timers du projet Pac-Man, tous alimentés à 84 MHz.',
            'SysTick : le battement de 1 ms. Deux compteurs logiciels lèvent des flags volatile pour le jeu (20 ms) et le clavier (2 ms).',
            'TIM1 en PWM sur trois canaux : rouge, vert, bleu de la LED. Trois CCR = trois intensités.',
            'TIM2 : un canal génère le TRIG de l\'ultrason, l\'autre capture l\'ECHO.',
            'TIM4 ne touche aucune broche : il déclenche le DAC 40 000 fois par seconde. À toi.'])
    + sig('<b>RGB</b> = <i>Red Green Blue</i>, LED à trois couleurs · <b>TRGO</b> = <i>TRiGger Output</i>, signal de déclenchement envoyé à un autre périphérique · <b>DMA</b> = <i>Direct Memory Access</i>, transferts sans le CPU · <b>HAL</b> = <i>Hardware Abstraction Layer</i>, bibliothèque de ST')))

# ---------------------------------------------------------------- 9. Révision : QCM PWM
g = ''
specs = [('sortie 1', 100, 40), ('sortie 2', 200, 150)]
for k, (lab, c, y0) in enumerate(specs):
    yb = y0 + 60
    g += axis(yb, lab)
    for mode, s_, e_ in (('1', '1', '2'), ('2', '3', '')):
        ee = ' data-e="%s"' % e_ if e_ else ''
        edges = []
        P = (X1 - X0) / 4
        frac = c / 1000 if mode == '1' else 1 - c / 1000
        for j in range(4):
            if mode == '1':
                edges += [X0 + j * P + P * c / 1000, X0 + (j + 1) * P]
            else:
                edges += [X0 + j * P + P * c / 1000, X0 + (j + 1) * P]
        edges = edges[:-1]
        g += '<g data-s="%s"%s>' % (s_, ee) + square(edges, yb, y0 + 10, start_hi=(mode == '1'), cls='sig2 %s' % ('y' if mode == '1' else 'v'))
        g += T(X1, y0 + 4, 'CCR = %d → %d %%' % (c, round(frac * 100)), 14, 'end', fill='#f6e3a8' if mode == '1' else '#e4dafa') + '</g>'
S.append(slide(4, 'Révision : QCM PWM',
    head('Révision · QCM d\'ancien examen', 'Deux sorties PWM, ARR = 999, CCR = 100 et 200',
         'refaire le QCM du guide en voyant les deux formes d\'onde, en mode 1 puis en mode 2.')
    + '<div class="content"><svg viewBox="0 0 1170 230" width="1170" height="230">' + g + '</svg>'
    '<div class="cols2" style="margin-top:6px;align-items:start">'
    '<div class="mcq" data-s="2"><div class="qq">Mode PWM1 : quelle affirmation est vraie ?</div>'
    '<div class="opts" style="flex-direction:column"><button class="opt" data-ok>La puissance de la sortie 1 est la moitié de celle de la sortie 2</button><button class="opt">La sortie 1 a une fréquence deux fois plus grande</button><button class="opt">Aucune de ces réponses</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : même ARR, donc même fréquence. Rapports 10 % et 20 % : la puissance moyenne est proportionnelle au rapport cyclique, donc moitié.</div></div>'
    '<div class="mcq" data-s="4"><div class="qq">Mode PWM2, même affirmation ?</div>'
    '<div class="opts" style="flex-direction:column"><button class="opt">Toujours vraie</button><button class="opt" data-ok>Aucune de ces réponses : 90 % et 80 %</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : en mode 2, le rapport vaut 1 − CCR/(ARR+1) : 900/1000 et 800/1000. Le rapport des puissances est 9/8, pas 1/2.</div></div>'
    '</div></div>'
    + caps(['Deux canaux du même timer, ARR = 999. Seul CCR diffère : 100 et 200. Prévois les deux formes d\'onde.',
            'Mode 1 : actif si CNT &lt; CCR. Impulsions de 10 % et 20 % à la même fréquence.',
            'Choisis la bonne affirmation.',
            'Mode 2 : actif si CNT ≥ CCR. Les signaux s\'inversent : 90 % et 80 %.',
            'Même question en mode 2.'])))

# ---------------------------------------------------------------- 10. Feuille de notes
S.append(slide(0, 'Feuille de notes',
    head('Révision · synthèse', 'Pour ta feuille de notes', 'tout le thème sur une page, à recopier à la main.')
    + '<div class="content"><div class="sumgrid">'
    '<div class="card b"><div class="ct">Période</div><p>f<sub>CNT</sub> = f<sub>clk</sub>/(PSC+1)<br>T = (PSC+1)(ARR+1)/f<sub>clk</sub><br>84 MHz, PSC 83 → 1 µs/tick.</p></div>'
    '<div class="card b"><div class="ct">Interruption</div><p>UIF (SR) ET UIE (DIER) → NVIC → TIMx_IRQHandler. L\'ISR teste SR, efface le flag (SR &amp;= ~UIF), lève un flag volatile.</p></div>'
    '<div class="card y"><div class="ct">Output compare</div><p>OCM 011 = toggle : 50 % quel que soit CCR, période × 2. 001 / 010 : mise à 1 / à 0.</p></div>'
    '<div class="card y"><div class="ct">PWM</div><p>Mode 1 : actif si CNT &lt; CCR, duty = CCR/(ARR+1). Mode 2 : 1 − CCR/(ARR+1). Fréquence : PSC, ARR ; largeur : CCR.</p></div>'
    '<div class="card g"><div class="ct">Capture</div><p>Δt = (CCR2 − CCR1)/f<sub>CNT</sub> ; débordement : (ARR+1 − début) + fin. Distance = v·Δt/2 ; TRIG ≥ 10 µs.</p></div>'
    '<div class="card v"><div class="ct">Pac-Man</div><p>SysTick 1 ms (jeu 20 ms, clavier 2 ms) ; TIM1 PWM LED RGB ; TIM2 ultrason 200 ms ; TIM4 40 kHz → DAC.</p></div>'
    '</div></div>'))

S.append(lexique([
    ('ARR', 'Auto-Reload Register : valeur maximale du compteur'),
    ('CCR', 'Capture/Compare Register : comparaison (PWM, toggle) ou capture'),
    ('CNT', 'CouNTer : valeur courante du compteur'),
    ('DAC', 'Digital-to-Analog Converter : convertisseur numérique → analogique'),
    ('DIER', 'DMA/Interrupt Enable Register : autorisations d\'interruption du timer'),
    ('DMA', 'Direct Memory Access : transferts sans le CPU'),
    ('HAL', 'Hardware Abstraction Layer : bibliothèque de ST'),
    ('ISR', 'Interrupt Service Routine : fonction d\'interruption'),
    ('NVIC', 'Nested Vectored Interrupt Controller : contrôleur d\'interruptions'),
    ('OCM', 'Output Compare Mode : action de la sortie à l\'égalité'),
    ('PSC', 'PreSCaler : diviseur d\'horloge'),
    ('PWM', 'Pulse Width Modulation : modulation de largeur d\'impulsion'),
    ('SR', 'Status Register : registre des flags'),
    ('TRGO', 'TRiGger Output : déclenchement d\'un autre périphérique'),
    ('UEV / UIF / UIE', 'Update EVent / Update Interrupt Flag / Update Interrupt Enable')]))

EXTRA = '''
svg .sig2{fill:none;stroke-width:2.5;stroke-linejoin:round}
svg .sig2.b{stroke:#6cb6ff}svg .sig2.y{stroke:#f2cc60}svg .sig2.g{stroke:#7ee787}svg .sig2.v{stroke:#d2a8ff}svg .sig2.q2{stroke:#6b7280;stroke-width:1.5}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;font-size:14px}.grid4 .calc{font-size:14px;margin:0}.grid4 .card{margin:0}
.split14{display:grid;grid-template-columns:900px 1fr;gap:16px;align-items:start}
'''

ecrire(OUT, 'ELE3312 – Diaporama 4 : les timers', '<a href="revision_4_timers.html">Thème 4/7 · Timers</a>', S, CSS2 + EXTRA)
