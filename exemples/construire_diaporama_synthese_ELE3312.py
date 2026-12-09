#!/usr/bin/env python3
"""Construit 1_mes_documents/diaporama_8_synthese_stm32.html : grande synthèse finale, ce qui se passe dans le STM32."""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outils'))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(__file__), '..', '1_mes_documents', 'diaporama_8_synthese_stm32.html')
S = []
TH = THEMES + ['Synthèse STM32']


def box(x, y, w, h, cls='', hl='', s='', rx=6, e=''):
    a = (' data-hl="%s"' % hl if hl else '') + (' data-s="%s"' % s if s else '') + (' data-e="%s"' % e if e else '')
    return '<g%s><rect class="bx %s" x="%s" y="%s" width="%s" height="%s" rx="%s"/></g>' % (a, cls, x, y, w, h, rx)


def wire(d, hl='', s='', cls='wire', end='ah'):
    a = (' data-hl="%s"' % hl if hl else '') + (' data-s="%s"' % s if s else '')
    m = ' marker-end="url(#%s)"' % end if end else ''
    return '<path class="%s"%s d="%s"%s/>' % (cls, a, d, m)


def dyn(x, y, txt, size=15, anchor='middle', fill='#f6e3a8', cls='mono'):
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s" class="%s" fill="%s" data-txt="%s"></text>' % (x, y, size, anchor, cls, fill, txt)


def grp(s_, inner, e=''):
    return '<g data-s="%s"%s>%s</g>' % (s_, ' data-e="%s"' % e if e else '', inner)


def mcq(q, opts, ok, why, s_):
    o = ''.join('<button class="opt"%s>%s</button>' % (' data-ok' if i == ok else '', t) for i, t in enumerate(opts))
    return ('<div class="mcq" data-s="%d"><div class="qq">%s</div><div class="opts" style="flex-direction:column">%s</div>'
            '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div><div class="why">%s</div></div>') % (s_, q, o, why)


# ---------------------------------------------------------------- 1. Accueil
plan = [(2, 'La puce en un schéma'), (3, 'L\'horloge : une source, toutes les cadences'), (4, 'Le CPU lit, décode, exécute'),
        (5, 'Du reset à la boucle : ce qui se met à tourner'), (6, 'Une interruption de bout en bout'),
        (7, 'Plusieurs interruptions : priorités et file d\'attente'), (8, '20 ms dans la vie de Pac-Man'),
        (9, 'Les entrées : du monde physique à une variable'), (10, 'Les sorties : d\'une variable au monde physique'),
        (11, 'Les nombres dans la puce'), (12, 'Où vit le programme C++ en mémoire'), (13, 'Révision : trois QCM'),
        (14, 'Révision : feuille de notes globale'), (15, 'Lexique des sigles')]
planh = ''.join('<li><a href="#" data-go="%d"><span class="pn">%d</span>%s</a></li>' % (n, n, t) for n, t in plan)
S.append(slide(0, 'Accueil du diaporama',
    head('Synthèse finale · Diaporama', 'Ce qui se passe dans le STM32, en un seul film',
         'relier les 7 thèmes : voir où chaque notion vit dans la puce, et ce qui tourne en même temps pendant que Pac-Man joue.')
    + '<div class="content">' + chips(8, TH) + '<div class="cols2">'
    '<div><div class="card b"><div class="ct">Comment avancer</div>'
    '<p><span class="key">→</span> ou <span class="key">Espace</span> : étape suivante. <span class="key">←</span> : revenir. <span class="key">R</span> : recommencer la diapo.</p></div>'
    '<div class="card y"><div class="ct">L\'idée</div><p>Chaque thème du cours est une pièce de la même machine. Ici on regarde la machine entière, sur un exemple concret : la carte qui fait tourner Pac-Man.</p></div>'
    '<div class="card"><div class="ct">Quand le regarder</div><p>Après les diaporamas 1 à 7, ou juste avant l\'examen. Les détails de chaque pièce sont dans les documents de révision.</p></div></div>'
    '<div class="card"><div class="ct">Plan (clique pour y aller)</div><ol class="plan">' + planh + '</ol></div>'
    '</div></div>'
    + sig('<b>STM32</b> : famille de microcontrôleurs de ST ; celui de la carte est le STM32F446 (cœur Cortex-M4)')))

# ---------------------------------------------------------------- 2. La puce
g = box(20, 20, 330, 290, 'v', '1') + T(36, 44, 'Cœur Cortex-M4', 15)
for k, (t1, t2, y, h) in enumerate([('CPU : R0-R15, ALU, flags', 'exécute le programme', 56, 56), ('FPU : s0-s31', 'calculs sur des float', 120, 50),
                                    ('NVIC : 4 états par IRQ', 'enable · pending · active · priorité', 178, 56), ('SysTick : décompteur 24 bits', 'interruption toutes les 1 ms', 242, 56)]):
    g += box(36, y, 298, h - 6) + T(48, y + 20, t1, 13, cls='mono') + T(48, y + 38, t2, 11, cls='q')
g += box(20, 330, 330, 60, 'y', '1') + T(36, 354, 'Horloge : HSI 16 MHz → PLL → 84 MHz', 13) + T(36, 376, 'cadence toute la puce (diapo suivante)', 11, cls='q')
g += box(380, 20, 44, 370, '', '2') + T(402, 205, 'matrice de bus', 13, 'middle', extra=' transform="rotate(-90 402 205)"')
g += wire('M350,84 L378,84', '1-2', end='')
mems = [('Flash 512 Ko', 'programme, constantes,', 'table des vecteurs (0x0800 0000)', 20, 'v', '2'), ('SRAM 128 Ko', 'variables, objets, pile,', 'buffers (son, UART)', 110, 'b', '2'),
        ('DMA1 / DMA2', 'second maître du bus : copie', 'sans le CPU (SRAM → DAC)', 200, 'r', '5')]
for t, a, b, y, c, h in mems:
    g += box(454, y, 210, 80, c, h) + T(466, y + 24, t, 14) + T(466, y + 46, a, 11, cls='q') + T(466, y + 62, b, 11, cls='q') + wire('M424,%d L452,%d' % (y + 40, y + 40), h, end='')
g += box(690, 20, 16, 370, 'gap', '3') + wire('M424,370 L688,370', '3', end='')
g += T(560, 362, 'ponts AHB1 / APB1 / APB2', 11, 'middle', 'q')
per = [('GPIOC', 'AHB1', 'y', 'clavier 4×4'), ('SPI1', 'APB2', 'b', 'écran (42 Mbit/s)'), ('I2C3', 'APB1', 'g', 'MPU-6050 (accéléro)'),
       ('TIM2', 'APB1', 'g', 'HC-SR04 (ultrason)'), ('TIM1', 'APB2', 'b', 'LED RGB (PWM)'), ('TIM4', 'APB1', 'g', ''), ('DAC', 'APB1', 'g', 'haut-parleur'),
       ('ADC1', 'APB2', 'b', 'potentiomètre'), ('UART5', 'APB1', 'g', 'autre carte (115 200 bauds)'), ('USART2', 'APB1', 'g', 'PC (printf)')]
for k, (p, bus, c, dev) in enumerate(per):
    y = 20 + k * 37
    g += box(716, y, 180, 31, c, '3,5' if p == 'DAC' else '3') + T(728, y + 21, p, 13, cls='mono') + T(886, y + 21, bus, 10, 'end', 'q')
    if dev:
        g += wire('M896,%d L958,%d' % (y + 15, y + 15), '4', end='') + box(960, y, 220, 31, '', '4') + T(972, y + 21, dev, 12)
    else:
        g += T(972, y + 21, 'interne : déclenche le DAC (40 kHz)', 11, cls='q')
        g += wire('M900,%d C930,%d 930,%d 900,%d' % (y + 12, y + 12, y + 52, y + 52), '4', end='ah')
g += '<path class="flow" data-s="5" d="M560,190 L560,200"/><path class="flow" data-s="5" d="M664,240 L700,240 L700,257 L714,257" marker-end="url(#ahy)"/>'
S.append(slide(5, 'La puce',
    head('Vue d\'ensemble', 'La puce en un schéma : un cœur, des mémoires, des périphériques',
         'situer chaque notion du cours dans la puce : le cœur (thèmes 1 à 3), les périphériques (thèmes 4 à 6), le DMA.')
    + '<div class="content"><svg viewBox="0 0 1190 400" width="1190" height="400">' + g + '</svg></div>'
    + caps(['Tout ce que tu as étudié est sur cette puce. On la parcourt de gauche à droite.',
            'Le cœur Cortex-M4 : le CPU (assembleur, thème 3), la FPU (float, thème 2), le NVIC et le SysTick (interruptions, thème 1). Une seule horloge cadence tout.',
            'La matrice de bus relie le cœur aux mémoires : la flash garde le programme, la SRAM les variables et la pile.',
            'Les périphériques sont branchés sur des bus plus lents (AHB1, APB1, APB2). Pour le CPU, chacun n\'est qu\'une zone d\'adresses.',
            'Chaque périphérique parle à un composant de la carte. TIM4 ne sort sur aucune broche : il cadence le DAC.',
            'Le DMA est un second maître du bus : il copie la SRAM vers le DAC pendant que le CPU fait autre chose.'])
    + sig('<b>CPU</b> = <i>Central Processing Unit</i> · <b>ALU</b> = <i>Arithmetic Logic Unit</i> · <b>FPU</b> = <i>Floating-Point Unit</i> · <b>NVIC</b> = <i>Nested Vectored Interrupt Controller</i> · '
          '<b>HSI / PLL</b> = <i>High-Speed Internal</i> oscillator / <i>Phase-Locked Loop</i>, multiplicateur de fréquence · <b>DMA</b> = <i>Direct Memory Access</i> · <b>AHB / APB</b> : bus internes rapide / périphériques')))

# ---------------------------------------------------------------- 3. Horloge
g = ''
chain = [('HSI', '16 MHz', 'oscillateur interne'), ('÷ M = 16', '1 MHz', ''), ('× N = 336', '336 MHz', ''), ('÷ P = 4', '84 MHz', 'SYSCLK')]
for k, (a, b, c) in enumerate(chain):
    x = 20 + k * 290
    g += box(x, 14, 220, 60, 'y', '1') + T(x + 14, 38, a, 14, cls='mono') + T(x + 206, 38, b, 16, 'end', 'mono', '#f6e3a8') + T(x + 14, 62, c, 11, cls='q')
    if k:
        g += wire('M%d,44 L%d,44' % (x - 70, x - 2), '1')
buses = [('AHB ÷ 1 = 84 MHz', 'CPU, SysTick, DMA, GPIO, mémoires', 20, 'v'), ('APB1 ÷ 2 = 42 MHz', 'UART5, USART2, I2C3, DAC ; timers × 2 = 84 MHz', 410, 'g'),
         ('APB2 ÷ 1 = 84 MHz', 'TIM1, ADC1, SPI1', 800, 'b')]
for t, d, x, c in buses:
    g += box(x, 120, 370, 60, c, '2') + T(x + 14, 144, t, 14, cls='mono') + T(x + 14, 166, d, 11, cls='q')
    g += wire('M980,74 C980,98 %d,96 %d,118' % (x + 185, x + 185), '2', '2')
der = [('SysTick', 'AHB', '84 MHz / (83 999 + 1)', '= 1 kHz → 1 ms', '3'), ('TIM4 → DAC', 'APB1 ×2', '84 MHz / (83+1) / (24+1)', '= 40 kHz', '3'),
       ('TIM2 ultrason', 'APB1 ×2', '84 MHz / (83+1) = 1 MHz', 'ARR 199 999 → 200 ms', '3'), ('UART5', 'APB1', '42 MHz / (16 × 22,79)', '≈ 115 200 bauds', '4'),
       ('ADC1', 'APB2', '84 MHz / 4 = 21 MHz', '3 + 12 cycles → 1,4 MHz', '4'), ('SPI1 et TIM1', 'APB2', 'SPI : 84 / 2 = 42 Mbit/s', 'PWM : 84 M / 65 536', '4')]
for k, (t, src, a, b, s_) in enumerate(der):
    x = 20 + k * 196
    g += grp(s_, box(x, 230, 184, 112, 'b' if s_ == '3' else 'g') + T(x + 12, 254, t, 14) + T(x + 172, 254, src, 10, 'end', 'q')
             + T(x + 12, 284, a, 12, cls='mono') + T(x + 12, 308, b, 12, cls='mono', fill='#f6e3a8'))
S.append(slide(5, 'Horloge',
    head('L\'horloge', 'Une seule source, toutes les cadences : de 16 MHz à 1 ms, 40 kHz et 115 200 bauds',
         'retrouver chaque fréquence de Pac-Man à partir de l\'horloge et des diviseurs (PSC, ARR, USARTDIV…).')
    + '<div class="content"><svg viewBox="0 0 1190 350" width="1190" height="350">' + g + '</svg>'
    + '<div class="fill" data-s="5" style="margin-top:4px"><div class="qq">Avec PSC = 83 et ARR = 999 sur un timer de l\'APB1, quelle est la période de débordement (en µs) ?</div>'
    '<input data-ans="1000" placeholder="en µs"><button class="chk">Vérifier</button><button class="rst">Recommencer</button><span class="sol">1000 µs (1 ms)</span>'
    '<div class="why">Explication : horloge des timers de l\'APB1 = 2 × 42 = 84 MHz. 84 MHz / 84 = 1 MHz, soit 1 µs par tick ; (999 + 1) ticks = 1000 µs.</div></div></div>'
    + caps(['Toute la puce bat au rythme d\'une seule horloge. Chaque fréquence du projet en découle.',
            'L\'oscillateur interne de 16 MHz est divisé, multiplié par la PLL, puis divisé : 84 MHz pour le système (SYSCLK).',
            'Trois bus, trois vitesses. Piège : l\'APB1 est à 42 MHz, mais ses timers reçoivent le double, 84 MHz.',
            'Les timers et le SysTick divisent encore : f = f_horloge / (PSC + 1) / (ARR + 1).',
            'Les autres périphériques ont leurs propres diviseurs : USARTDIV pour l\'UART, /4 pour l\'ADC, /2 pour le SPI.',
            'À toi.'])
    + sig('<b>SYSCLK</b> = <i>SYStem CLocK</i> · <b>PSC / ARR</b> = <i>PreSCaler / Auto-Reload Register</i> du timer · <b>USARTDIV</b> : diviseur du débit de l\'UART · <b>ADC / DAC</b> = <i>Analog-to-Digital / Digital-to-Analog Converter</i> · <b>SPI</b> = <i>Serial Peripheral Interface</i>')))

# ---------------------------------------------------------------- 4. CPU
code = [('0x0800 1A40', 'LDR R1, =0x4001204C', '1'), ('0x0800 1A42', 'LDR R2, [R1]', '2'), ('0x0800 1A44', 'LDR R3, =volume', '3'), ('0x0800 1A46', 'STR R2, [R3]', '3')]
g = box(20, 20, 340, 330, 'v') + T(36, 44, 'Flash : le programme', 14) + T(36, 66, 'volume = ADC1-&gt;DR;', 13, cls='mono', fill='#e4dafa')
for k, (a, i, h) in enumerate(code):
    y = 90 + k * 50
    g += box(36, y, 308, 40, '', h) + T(48, y + 25, a, 12, cls='mono q') + T(150, y + 25, i, 13, cls='mono')
g += box(430, 20, 340, 330, 'b') + T(446, 44, 'CPU', 14)
for k, (n, v, h) in enumerate([('PC', '0=…|1=0x08001A40|2=0x08001A42|3=0x08001A46', '1'), ('R1', '0=…|1=0x4001204C', '1'), ('R2', '0=…|2=0x00000800', '2'), ('R3', '0=…|3=0x20000144', '3')]):
    y = 66 + k * 56
    g += box(446, y, 308, 44, 'y' if n == 'PC' else '', h) + T(460, y + 28, n, 14, cls='mono q') + dyn(740, y + 29, v, 16, 'end')
g += T(446, 316, 'décode puis exécute, une instruction à la fois', 12, cls='q')
g += box(840, 20, 340, 150, 'g', '2') + T(856, 44, 'ADC1 (périphérique, 0x4001 2000)', 13) + T(856, 76, 'SR   +0x00', 13, cls='mono q') + T(856, 104, 'DR   +0x4C', 13, cls='mono') + T(1164, 104, '0x0800 = 2048', 13, 'end', 'mono', '#f6e3a8') + T(856, 140, 'registre matériel, mis à jour par l\'ADC', 11, cls='q')
g += box(840, 200, 340, 150, 'b', '3') + T(856, 224, 'SRAM (0x2000 0000)', 13) + T(856, 262, 'volume @ 0x2000 0144', 13, cls='mono') + dyn(1164, 296, '0=?|3=2048', 18, 'end') + T(856, 330, 'variable du programme', 11, cls='q')
g += wire('M360,110 L428,110', '1', end='ahy') + T(394, 100, 'instruction', 11, 'middle', 'q')
g += wire('M838,100 L772,100', '2', end='ahy') + T(805, 90, 'lecture', 11, 'middle', 'q')
g += wire('M772,280 L838,280', '3', end='ahy') + T(805, 270, 'écriture', 11, 'middle', 'q')
S.append(slide(4, 'Le CPU',
    head('Le CPU au travail', 'Lire, décoder, exécuter : une ligne de C traverse trois zones d\'adresses',
         'voir qu\'un registre de périphérique se lit avec le même LDR qu\'une variable en RAM.')
    + '<div class="content"><svg viewBox="0 0 1190 360" width="1190" height="360">' + g + '</svg>'
    '<div class="card small" data-s="4" style="margin-top:6px"><div class="ct">Trois sortes de « registres » à ne pas confondre</div><p>Registres du CPU (R0-R15 : sans adresse) · registres des périphériques (ADC1-&gt;DR : une adresse en 0x4000 0000 et plus) · registres internes d\'un capteur (0x3B dans le MPU-6050 : seulement atteints par I2C).</p></div></div>'
    + caps(['Une ligne de C : copier le résultat de l\'ADC dans une variable. Voyons ce qu\'en fait la puce.',
            'Le CPU va chercher l\'instruction en flash à l\'adresse du PC. Elle met l\'adresse du registre DR de l\'ADC dans R1.',
            'LDR R2, [R1] : l\'adresse 0x4001 204C tombe dans la zone des périphériques. Le bus va lire le registre DR de l\'ADC, pas la RAM.',
            'STR R2, [R3] : l\'adresse 0x2000 0144 est en SRAM. La valeur est rangée dans la variable volume.',
            'Memory-mapped I/O : pour le CPU, tout est une adresse. Seul le décodeur d\'adresses sait qui répond.'])
    + sig('<b>PC</b> = <i>Program Counter</i> · <b>DR / SR</b> = <i>Data / Status Register</i> · <b>SRAM</b> = <i>Static RAM</i> · <b>I/O</b> = <i>Input/Output</i>')))

# ---------------------------------------------------------------- 5. Démarrage
tl = [('Reset', 'SP ← [0x0], PC ← [0x4]', '1'), ('Reset_Handler', '.data, .bss, constructeurs C++', '1'), ('HAL_Init', 'SysTick à 1 ms', '2'),
      ('SystemClock_Config', 'PLL → 84 MHz', '3'), ('MX_xxx_Init', 'règle chaque périphérique', '4'), ('cpp_main → setup', 'démarre les pilotes', '5'), ('Game::run', 'boucle sans fin', '6')]
g = ''
for k, (t, d, s_) in enumerate(tl):
    x = 10 + k * 168
    g += box(x, 20, 156, 70, 'y', s_) + T(x + 78, 46, t, 12.5, 'middle', 'mono') + T(x + 78, 72, d, 10.5, 'middle', 'q')
    if k:
        g += wire('M%d,55 L%d,55' % (x - 12, x - 2), s_)
g += T(10, 130, 'Ce qui tourne ensuite tout seul, en arrière-plan :', 14, fill='#cfe3f7')
lamps = [('SysTick', 'interruption toutes les 1 ms', '2'), ('Horloge 84 MHz', 'cadence tout', '3'), ('TIM2 capture', 'attend les fronts de l\'écho (IT)', '4'),
         ('TIM4 + DAC + DMA', 'son : 40 000 échantillons/s', '5'), ('UART5 réception', 'un octet → une IRQ', '5'), ('TIM1 PWM', 'couleur de la LED', '5'),
         ('TIM2 PWM (TRIG)', 'activé seulement au Combat', '6'), ('ADC1, I2C3, SPI1', 'seulement quand le code les appelle', '6')]
for k, (t, d, s_) in enumerate(lamps):
    x, y = 10 + (k % 4) * 295, 150 + (k // 4) * 90
    if k < 6:
        g += '<g data-hl="%s-"><rect class="bx" x="%d" y="%d" width="283" height="76" rx="8"/></g>' % (s_, x, y)
        g += '<g data-s="%s"><circle cx="%d" cy="%d" r="11" class="lampon"/></g><circle cx="%d" cy="%d" r="11" class="lamp" data-s="0" data-e="%d"/>' % (s_, x + 26, y + 38, x + 26, y + 38, int(s_) - 1)
    else:
        g += '<g data-s="%s"><rect class="bx gap" x="%d" y="%d" width="283" height="76" rx="8"/><circle cx="%d" cy="%d" r="11" class="lamp"/></g>' % (s_, x, y, x + 26, y + 38)
    g += T(x + 50, y + 32, t, 14) + T(x + 50, y + 56, d, 11.5, cls='q')
S.append(slide(6, 'Démarrage',
    head('Du reset à la boucle', 'Le démarrage, et tout ce qui se met à tourner sans le CPU',
         'savoir, à chaque étape du démarrage, quel matériel est mis en marche.')
    + '<div class="content"><svg viewBox="0 0 1190 340" width="1190" height="340">' + g + '</svg></div>'
    + caps(['Le démarrage suit toujours le même chemin. Les lampes montrent ce qui tourne en arrière-plan.',
            'Le matériel lit la table des vecteurs ; Reset_Handler prépare la RAM et construit les objets C++ globaux.',
            'HAL_Init règle le SysTick : à partir d\'ici, une interruption arrive chaque milliseconde, quoi que fasse le main.',
            'SystemClock_Config fait passer la puce de 16 à 84 MHz (et HAL recalcule le SysTick).',
            'Le code de CubeMX règle chaque périphérique. Dans main, HAL_TIM_IC_Start_IT arme déjà la capture de TIM2.',
            'setup démarre le son (TIM4 + DMA + DAC, en silence au départ), arme la réception UART5 et la PWM de la LED.',
            'Game::run tourne. En pointillé, ce qui ne tourne pas en permanence : la PWM du TRIG ne démarre qu\'au Combat ; l\'ADC, l\'I2C et le SPI ne travaillent que lorsque le code les appelle.'])
    + sig('<b>IT</b> = <i>interrupt</i> (dans les noms HAL : par interruption) · <b>TRIG</b> : impulsion de déclenchement du capteur ultrason · <b>I2C</b> = <i>Inter-Integrated Circuit</i>')))

# ---------------------------------------------------------------- 6. Interruption de bout en bout
stages = [('1. UART5', 'octet reçu : RXNE = 1 (et RXNEIE = 1) → demande IRQ 53', 'g'),
          ('2. NVIC', 'IRQ 53 pending ; rien de plus urgent en cours → active', 'v'),
          ('3. Empilement', '8 mots poussés sur la pile courante (MSP)', 'y'),
          ('4. Vecteur', 'PC ← mot à 4 × (16 + 53) = 0x114 ; LR ← EXC_RETURN', 'y'),
          ('5. ISR', 'UART5_IRQHandler → HAL → RxCpltCallback → onRxComplete', 'b'),
          ('6. Retour', 'BX LR avec 0xFFFFFFF9 → dépilement, le main reprend', 'g')]
g = ''
for k, (t, d, c) in enumerate(stages):
    y = 4 + k * 58
    g += box(0, y, 540, 50, c, str(k + 1)) + T(14, y + 21, t, 14) + T(14, y + 41, d, 12, cls='q')
for k, (n, v, h) in enumerate([('PC', '0=0x08002C10|4=0x080034A0|6=0x08002C10', '4,6'), ('LR', '0=0x08001F3D|4=0xFFFFFFF9|6=0x08001F3D', '4,6'),
                               ('IPSR', '0=0 (Thread)|4=69 (Handler)|6=0 (Thread)', '4,6'), ('MSP', '0=0x2001FF80|3=0x2001FF60|6=0x2001FF80', '3,6')]):
    y = 4 + k * 64
    g += box(570, y, 270, 54, 'b', h) + T(584, y + 33, n, 13, cls='mono q') + dyn(828, y + 34, v, 14, 'end')
g += T(570, 290, 'PC 0x080034A0 : adresse fictive', 11, cls='q') + T(570, 308, 'de UART5_IRQHandler', 11, cls='q')
g += T(880, 0, 'pile principale (MSP)', 12, cls='q')
fr = ['xPSR', 'PC (0x08002C10)', 'LR', 'R12', 'R3', 'R2', 'R1', 'R0']
for k, n in enumerate(fr):
    y = 8 + k * 38
    a = 0x2001FF7C - k * 4
    g += T(880, y + 22, '0x%08X' % a, 11, cls='mono q') + grp('3', box(970, y, 210, 32, 'g') + T(1075, y + 21, n, 12, 'middle', 'mono'), '5')
    g += grp('6', box(970, y, 210, 32, 'gap') + T(1075, y + 21, n, 12, 'middle', 'mono q'))
g += '<g data-pos="0=0,0|3=0,284|6=0,0"><path d="M1240,6 L1188,6" stroke="#f2cc60" stroke-width="3" marker-end="url(#ahy)"/>' + T(1218, 26, 'SP', 13, cls='mono', fill='#f6e3a8') + '</g>'
S.append(slide(6, 'Interruption',
    head('Une interruption de bout en bout', 'Un octet arrive sur UART5 : les 6 étapes, du flag au retour',
         'dérouler une interruption complète et dire ce que deviennent PC, LR, IPSR et la pile à chaque étape.')
    + '<div class="content"><svg viewBox="0 0 1250 360" width="1190" height="343">' + g + '</svg></div>'
    + caps(['Le main tourne en mode Thread, sur le MSP (Pac-Man n\'utilise pas le PSP). Un octet arrive sur UART5.',
            'Le matériel lève le flag RXNE. Comme la HAL a autorisé l\'interruption (RXNEIE), une demande part vers le NVIC.',
            'Le NVIC passe l\'IRQ 53 à pending, puis à active : elle est autorisée (enable) et rien de plus urgent ne tourne.',
            'Le matériel empile seul 8 mots (32 octets) : xPSR, PC, LR, R12, R3, R2, R1, R0. R0 se retrouve au sommet (SP + 0).',
            'Il lit le vecteur à 0x114 et saute à UART5_IRQHandler. LR reçoit EXC_RETURN (0xFFFFFFE9 si la FPU avait servi). IPSR = 16 + 53 = 69.',
            'L\'ISR lit DR (ce qui efface RXNE), range l\'octet dans le RingBuffer et ré-arme la réception. Courte : aucun traitement du message ici.',
            'BX LR avec une valeur EXC_RETURN déclenche le dépilement : les 8 mots reviennent, le main continue sans rien remarquer.'])
    + sig('<b>RXNE / RXNEIE</b> = <i>RX Not Empty</i> (octet reçu) / son <i>Interrupt Enable</i> · <b>IRQ</b> = <i>Interrupt ReQuest</i> · <b>EXC_RETURN</b> : valeur spéciale de LR pour sortir d\'une exception · '
          '<b>IPSR</b> = <i>Interrupt Program Status Register</i>, numéro de l\'exception en cours · <b>MSP / PSP</b> = <i>Main / Process Stack Pointer</i> · <b>ISR</b> = <i>Interrupt Service Routine</i>')))

# ---------------------------------------------------------------- 7. Priorités
X0, U = 170, 80


def seg(lane_y, t0, t1, cls, label='', s_=''):
    x, w = X0 + t0 * U, (t1 - t0) * U
    inner = '<rect class="bx %s" x="%s" y="%s" width="%s" height="30" rx="4"/>' % (cls, x, lane_y, w) + (T(x + w / 2, lane_y + 20, label, 11.5, 'middle') if label else '')
    return grp(s_, inner) if s_ else inner


def lanes(y0, names):
    out = ''
    for k, n in enumerate(names):
        out += T(X0 - 12, y0 + k * 40 + 20, n, 13, 'end', 'mono q') + '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#2c323d"/>' % (X0, y0 + k * 40 + 30, X0 + 12 * U, y0 + k * 40 + 30)
    return out


g = T(0, 14, 'Pac-Man : toutes les IRQ à la priorité 0', 14, fill='#f6e3a8')
g += lanes(26, ['main', 'UART5', 'SysTick'])
g += seg(26, 0, 2, 'g', 'main', '1') + seg(66, 2, 7, 'b', 'ISR UART5', '1')
g += grp('2', '<path d="M%d,96 L%d,112 L%d,112 Z" fill="#f2cc60"/>' % (X0 + 4 * U, X0 + 4 * U - 8, X0 + 4 * U + 8) + T(X0 + 4 * U + 14, 126, 'SysTick demandé : reste pending', 11.5, fill='#f6e3a8')
             + '<rect x="%d" y="106" width="%d" height="30" rx="4" fill="none" stroke="#8a7430" stroke-dasharray="4 4"/>' % (X0 + 4 * U, 3 * U))
g += seg(106, 7, 8.5, 'y', 'ISR SysTick', '3') + seg(26, 8.5, 12, 'g', 'main', '3')
g += grp('3', T(X0 + 7 * U, 160, 'enchaînement direct (tail-chaining)', 11, 'middle', 'q'))
g += T(0, 196, 'Variante : SysTick plus urgent (priorité 0, UART5 à 2)', 14, fill='#f6e3a8', extra=' data-s="4"')
g += grp('4', lanes(208, ['main', 'UART5', 'SysTick']) + seg(208, 0, 2, 'g', 'main') + seg(248, 2, 4, 'b', 'UART5') + seg(288, 4, 5.5, 'y', 'SysTick')
             + seg(248, 5.5, 8.5, 'b', 'UART5 (suite)') + seg(208, 8.5, 12, 'g', 'main') + T(X0 + 4 * U, 336, 'préemption : nouvel empilement', 11, 'middle', 'q'))
S.append(slide(5, 'Priorités',
    head('Plusieurs interruptions', 'Priorités : qui passe en premier, qui attend',
         'prédire l\'ordre d\'exécution de deux interruptions selon leurs priorités.')
    + '<div class="content"><svg viewBox="0 0 1150 345" width="1150" height="345">' + g + '</svg>'
    '<div class="card small" data-s="5" style="margin-top:6px"><div class="ct">Les règles</div><p>Plus petit nombre = plus urgent. Une IRQ n\'en interrompt une autre que si sa priorité est strictement plus urgente ; sinon elle attend (pending). À égalité, le plus petit numéro d\'IRQ passe d\'abord. Une ISR longue retarde donc tout le monde : d\'où la règle « court, flag, traitement dans le main ».</p></div></div>'
    + caps(['Dans Pac-Man, CubeMX a mis toutes les interruptions à la priorité 0. Voyons ce que cela implique.',
            'Le main est interrompu par UART5.',
            'Pendant l\'ISR d\'UART5, le SysTick arrive. Même priorité : il ne peut pas l\'interrompre, il reste pending.',
            'Dès que l\'ISR d\'UART5 finit, le SysTick passe directement, sans dépiler puis rempiler (tail-chaining). Il a été retardé, pas perdu.',
            'Si le SysTick était plus urgent, il couperait l\'ISR d\'UART5 (préemption, avec un second empilement), puis UART5 reprendrait.',
            'À retenir.'])
    + sig('<b>tail-chaining</b> : enchaîner deux ISR sans repasser par le main · <b>préemption</b> : une ISR plus urgente interrompt une ISR en cours')))

# ---------------------------------------------------------------- 8. 20 ms de Pac-Man
X0, PX = 190, 47.5
lane = {'SysTick': 20, 'main': 72, 'DAC + DMA': 124, 'UART5': 176, 'TIM2': 228, 'TIM1 PWM': 280}
g = ''
for n, y in lane.items():
    g += T(X0 - 14, y + 22, n, 13, 'end', 'mono q') + '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#2c323d"/>' % (X0, y + 36, X0 + 20 * PX, y + 36)
for ms in range(0, 21, 2):
    g += T(X0 + ms * PX, 340, '%d' % ms, 11, 'middle', 'mono q')
g += T(X0 + 20 * PX + 12, 340, 'ms', 11, cls='q')
ticks = ''
for ms in range(21):
    big = ms % 20 == 0
    mid = ms % 2 == 0
    h = 34 if big else (24 if mid else 14)
    ticks += '<rect x="%s" y="%d" width="3" height="%d" fill="%s"/>' % (X0 + ms * PX - 1, 20 + 36 - h, h, '#f2cc60' if big else ('#d2a8ff' if mid else '#6cb6ff'))
g += grp('1', ticks)
g += grp('2', '<rect x="%d" y="86" width="%d" height="12" rx="3" fill="#13261a" stroke="#2f6b3f"/>' % (X0, 20 * PX)
         + '<rect x="%d" y="78" width="%d" height="28" rx="4" fill="#2a2412" stroke="#f2cc60"/>' % (X0, 4.5 * PX) + T(X0 + 2.25 * PX, 97, 'image n', 12, 'middle')
         + '<rect x="%d" y="78" width="10" height="28" rx="2" fill="#2a2412" stroke="#f2cc60"/>' % (X0 + 20 * PX - 4) + T(X0 + 11 * PX, 100, 'entre deux images : uart.poll() en boucle', 11.5, 'middle', 'q'))
g += grp('3', '<rect x="%d" y="132" width="%d" height="20" rx="3" fill="url(#hatch)" stroke="#2f6b3f"/>' % (X0, 20 * PX) + T(X0 + 10 * PX, 147, '1 échantillon toutes les 25 µs, sans le CPU', 11.5, 'middle', fill='#d4f5dc')
         + '<rect x="%d" y="288" width="%d" height="20" rx="3" fill="url(#hatch)" stroke="#2f6b3f"/>' % (X0, 20 * PX) + T(X0 + 10 * PX, 303, 'PWM à 1,28 kHz générée par le timer, sans le CPU', 11.5, 'middle', fill='#d4f5dc'))
dm = ''
for k, t in enumerate([6.4, 12.8, 19.2]):
    x = X0 + t * PX
    dm += '<rect x="%s" y="122" width="6" height="36" fill="#d2a8ff"/>' % (x - 3) + T(x, 118, ('HT' if k % 2 == 0 else 'TC') + ' → fillHalf', 10.5, 'middle', fill='#e4dafa')
g += grp('4', dm)
ub = ''.join('<rect x="%s" y="176" width="2" height="36" fill="#6cb6ff"/>' % (X0 + (9 + i * 0.0868) * PX) for i in range(11))
g += grp('5', ub + T(X0 + 9.5 * PX, 172, '11 octets = 11 IRQ en 0,95 ms', 11, 'middle', fill='#cfe3f7'))
tr = '<rect x="%s" y="234" width="3" height="24" fill="#f2cc60"/>' % X0 + T(X0 + 8, 230, 'TRIG 10 µs', 10.5, fill='#f6e3a8')
tr += '<path d="M%s,258 L%s,258 L%s,236 L%s,236 L%s,258 L%s,258" stroke="#7ee787" stroke-width="2" fill="none"/>' % (X0 + 6, X0 + 1.5 * PX, X0 + 1.5 * PX, X0 + 2.666 * PX, X0 + 2.666 * PX, X0 + 6 * PX)
tr += ''.join('<circle cx="%s" cy="%s" r="5" fill="#d2a8ff"/>' % (X0 + t * PX, y) for t, y in ((1.5, 247), (2.666, 247)))
tr += T(X0 + 3.1 * PX, 252, 'écho 1166 µs : 2 captures → 0,034 × 1166 / 2 ≈ 19,8 cm', 11.5, fill='#d4f5dc')
g += grp('6', tr)
S.append(slide(7, '20 ms de Pac-Man',
    head('Tout en même temps', '20 ms dans la vie de Pac-Man : qui travaille, et quand',
         'voir que le CPU est surtout occupé par la boucle du main, et que le matériel fait beaucoup de travail seul.')
    + '<div class="content"><svg viewBox="0 0 1190 350" width="1190" height="350"><defs><pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
    '<rect width="8" height="8" fill="#13261a"/><line x1="0" y1="0" x2="0" y2="8" stroke="#2f6b3f" stroke-width="3"/></pattern></defs>' + g + '</svg>'
    '<div class="card g small" data-s="7" style="margin-top:4px"><div class="ct">Ce qu\'il faut retenir</div><p>Les interruptions sont de courtes pointes : elles lèvent un flag ou rangent une donnée. Le gros du travail (dessiner, lire les messages) se fait dans le main. Le son et la PWM ne coûtent presque rien au CPU : timers et DMA les font seuls.</p></div></div>'
    + caps(['Un chronogramme de 20 ms, la durée d\'une image. Une ligne par acteur. Les durées des pointes sont exagérées pour être visibles.',
            'SysTick : une pointe par milliseconde. Toutes les 2 ms il lève le flag du clavier (mauve), toutes les 20 ms celui de l\'image (jaune).',
            'Le main : quand le flag d\'image arrive, il calcule et dessine une image. Le reste du temps, il lit les messages UART en boucle.',
            'Pendant ce temps, le matériel travaille seul : TIM4 déclenche le DAC 40 000 fois par seconde et le DMA lui donne les échantillons. TIM1 génère la PWM de la LED.',
            'Toutes les 6,4 ms (256 échantillons), le DMA signale une moitié vide (HT, puis TC) : l\'ISR appelle fillHalf pour la remplir.',
            'Un message arrive de l\'autre carte : 11 octets, donc 11 petites interruptions, une par octet.',
            'Au Combat : TIM2 envoie le TRIG, puis capture les deux fronts de l\'écho. Deux interruptions, et la distance en découle.',
            'Bilan.'])
    + sig('<b>HT / TC</b> = <i>Half Transfer / Transfer Complete</i> : interruptions du DMA à la moitié et à la fin du buffer · <b>PWM</b> = <i>Pulse-Width Modulation</i>')))

# ---------------------------------------------------------------- 9 et 10. Entrées / sorties


def chains(rows):
    g = ''
    for k, (cells, s_) in enumerate(rows):
        y = 6 + k * 70
        inner = ''
        for j, (t, d, c) in enumerate(cells):
            x = j * 238
            inner += box(x, y, 214, 58, c) + T(x + 12, y + 23, t, 13) + T(x + 12, y + 44, d, 11, cls='q')
            if j:
                inner += wire('M%d,%d L%d,%d' % (x - 22, y + 29, x - 2, y + 29), '', '')
        g += grp(s_, inner)
    return g


inp = [([('Touche appuyée', 'clavier 4×4', ''), ('Colonne lue à 0', 'PC0-3, pull-up', ''), ('GPIOC-&gt;IDR', 'lu toutes les 2 ms', 'y'), ('Polling', 'flag clavier du SysTick', 'b'), ('keysPressed', 'uint16_t, 1 bit par touche', 'g')], '1'),
       ([('Tension 0 à 3,3 V', 'potentiomètre', ''), ('ADC1, canal IN8', 'SAR 12 bits', 'b'), ('ADC1-&gt;DR', '0 à 4095', 'y'), ('Polling', 'Start, PollForConversion', 'b'), ('volume', 'réglage du son', 'g')], '2'),
       ([('Accélération', 'MPU-6050', ''), ('Registres 0x3B…', 'internes au capteur', ''), ('I2C3, Mem_Read', '14 octets, bloquant', 'y'), ('(int16_t)(hi&lt;&lt;8 | lo)', '/ 16384.0f', 'b'), ('acc_x en g', 'float', 'g')], '3'),
       ([('Écho ultrason', 'HC-SR04', ''), ('TIM2 CH1', 'capture aux 2 fronts', 'y'), ('CNT → CCR1', 'copié par le matériel', 'y'), ('IRQ TIM2', 'CaptureCallback', 'v'), ('distance (cm)', '0,034 × durée / 2', 'g')], '4'),
       ([('Octet de l\'autre carte', 'liaison série', ''), ('UART5 RX', '115 200 bauds, 8N1', 'y'), ('RXNE → IRQ 53', 'un octet à la fois', 'v'), ('RingBuffer', 'rempli par l\'ISR', 'v'), ('uart.poll(msg)', 'dans Game::run', 'g')], '5')]
S.append(slide(6, 'Entrées',
    head('Les entrées', 'Du monde physique à une variable : cinq chemins',
         'pour chaque entrée de Pac-Man, nommer le périphérique, le registre et le mécanisme (polling ou interruption).')
    + '<div class="content"><svg viewBox="0 0 1190 360" width="1190" height="360">' + chains(inp) + '</svg></div>'
    + caps(['Chaque entrée suit la même chaîne : le monde, une broche, un périphérique, un mécanisme, une variable. Mauve = interruption, bleu = polling.',
            'Clavier (labo 3) : le code lit IDR lui-même, cadencé par un flag du SysTick. Polling.',
            'Potentiomètre (thème 5) : conversion SAR de 12 bits, le code attend la fin (polling).',
            'Accéléromètre (thème 6) : lecture I2C bloquante de 14 octets, puis reconstruction des int16 et conversion en float.',
            'Ultrason (thème 4) : le timer copie CNT dans CCR1 à chaque front, sans délai logiciel. L\'interruption ne fait que lire les valeurs.',
            'UART (thème 6) : chaque octet déclenche une IRQ qui le range dans le buffer circulaire. Le main assemble les messages plus tard.',
            'Bilan : trois entrées en polling (clavier, ADC, I2C), deux par interruption (capture, UART).'])
    + sig('<b>IN8</b> : entrée analogique 8 · <b>SAR</b> = <i>Successive Approximation Register</i> · <b>CNT / CCR1</b> : compteur du timer / registre de capture-comparaison 1 · <b>8N1</b> : 8 bits, sans parité, 1 bit de stop')))

out = [([('Sound::fillHalf', 'LUT + phase (float)', 'b'), ('buffer[512] en SRAM', 'deux moitiés de 256', ''), ('DMA1 Stream 5', 'circulaire, sans le CPU', 'v'), ('DAC à 40 kHz', 'déclenché par TIM4', 'y'), ('Tension', 'haut-parleur', 'g')], '1'),
       ([('Display', 'dessins du jeu', 'b'), ('Octets de couleur', '16 bits par pixel', ''), ('SPI1', '42 Mbit/s, en partie par DMA', 'y'), ('Écran', 'ligne de sélection SS', ''), ('Image', '50 par seconde', 'g')], '2'),
       ([('setColorRGB(r, g, b)', 'pilote RgbLed', 'b'), ('CCR2, CCR3, CCR4', '= v × ARR / 255', 'y'), ('TIM1 PWM', 'mode 1, matériel', 'y'), ('Rapport cyclique', 'CCR / (ARR + 1)', ''), ('Couleur de la LED', 'luminosité moyenne', 'g')], '3'),
       ([('uart.send(msg)', 'struct → memcpy', 'b'), ('Trame de 11 octets', '0xAA, type, 8 octets, somme', ''), ('HAL_UART_Transmit', 'bloquant', 'y'), ('UART5 TX', '115 200 bauds', 'y'), ('Autre carte', 'RX croisé, GND commun', 'g')], '4'),
       ([('printf(...)', 'messages de débogage', 'b'), ('_write / __io_putchar', 'un caractère à la fois', ''), ('USART2 TX', 'bloquant', 'y'), ('Câble USB', 'via le débogueur', ''), ('Console du PC', '', 'g')], '5')]
S.append(slide(6, 'Sorties',
    head('Les sorties', 'D\'une variable au monde physique : cinq chemins',
         'pour chaque sortie, dire qui fait le travail : le CPU, un timer, ou le DMA.')
    + '<div class="content"><svg viewBox="0 0 1190 360" width="1190" height="360">' + chains(out) + '</svg></div>'
    + caps(['Le chemin inverse : une variable du programme devient une tension, de la lumière, des bits sur un fil.',
            'Son (thème 5) : le CPU ne calcule que des moitiés de buffer. Le DMA et TIM4 sortent chaque échantillon seuls.',
            'Écran (thème 6) : bus SPI rapide, maître unique, une ligne de sélection. Le pilote utilise le DMA pour les grands blocs.',
            'LED (thème 4) : écrire CCR suffit, le timer génère le signal en continu. Rapport cyclique = CCR / (ARR + 1).',
            'Message vers l\'autre carte (thème 6) : émission bloquante, le CPU attend la fin des 11 octets (environ 0,95 ms).',
            'printf passe par USART2 vers le PC. Trop de printf dans une ISR ralentit tout le jeu.'])
    + sig('<b>LUT</b> = <i>Look-Up Table</i>, table précalculée (ici un sinus) · <b>SS</b> = <i>Slave Select</i> · <b>GND</b> = masse · <b>USB</b> = <i>Universal Serial Bus</i>')))

# ---------------------------------------------------------------- 11. Les nombres
tab = ('<table class="ex"><tr><th>Grandeur</th><th>Dans le matériel</th><th>Calcul</th><th>Qui calcule</th><th>Résultat</th></tr>'
       '<tr data-s="1"><td>Potentiomètre 1,65 V</td><td class="mono">ADC 12 bits</td><td class="mono">round(4095 × 1,65 / 3,3)</td><td>le matériel (SAR)</td><td class="mono">2048 (entier)</td></tr>'
       '<tr data-s="2"><td>Accélération 1 g</td><td class="mono">int16 0x4000</td><td class="mono">16384 / 16384.0f</td><td>FPU (VCVT, VDIV)</td><td class="mono">1.0f (float)</td></tr>'
       '<tr data-s="3"><td>Phase du son, 440 Hz</td><td class="mono">float</td><td class="mono">256 × 440 / 40 000</td><td>FPU</td><td class="mono">pas de 2,816</td></tr>'
       '<tr data-s="3"><td>Échantillon</td><td class="mono">DAC 12 bits</td><td class="mono">2048 + 2047 × amp × lut[⌊p⌋]</td><td>FPU puis conversion</td><td class="mono">0 à 4095 → V = 3,3·D/4095</td></tr>'
       '<tr data-s="4"><td>Distance</td><td class="mono">CCR, µs entiers</td><td class="mono">0,034 × 1166 / 2</td><td>FPU</td><td class="mono">19,8 cm</td></tr></table>')
g = T(0, 16, 'Les mêmes 16 bits, trois lectures :', 13, fill='#cfe3f7')
for i, b in enumerate('0100000000000000'):
    g += '<rect x="%d" y="26" width="26" height="30" rx="3" fill="%s" stroke="#3a4250"/>' % (i * 29, '#2a2412' if b == '1' else '#171a21') + T(i * 29 + 13, 47, b, 14, 'middle', 'mono')
g += T(480, 36, 'int16_t : 16 384', 13, cls='mono') + T(480, 56, 'accéléro (÷ 16 384) : 1,0 g', 13, cls='mono') + T(740, 36, 'Q15 : 0,5', 13, cls='mono') + T(740, 56, 'Q1.14 : 1,0', 13, cls='mono')
S.append(slide(5, 'Les nombres',
    head('Les nombres dans la puce', 'De la tension au calcul : entiers, float et virgule fixe',
         'suivre une grandeur physique jusqu\'au nombre que le programme utilise, et savoir qui fait le calcul.')
    + '<div class="content">' + tab + '<div data-s="5"><svg viewBox="0 0 1000 64" width="1000" height="64">' + g + '</svg>'
    '<div class="card small" style="margin-top:8px"><div class="ct">La FPU ne fait que du float (32 bits)</div><p>Un double serait calculé en logiciel, beaucoup plus lentement. Sans FPU, même un float passe par __aeabi_fmul. En virgule fixe (Q15, Q31), ce sont l\'ALU et les instructions DSP qui calculent.</p></div></div></div>'
    + caps(['Une grandeur physique change plusieurs fois de forme avant d\'être utilisée.',
            'L\'ADC donne un entier : le code ne voit jamais de volts, seulement des pas de 3,3 / 4095 V.',
            'Le MPU-6050 envoie un entier signé de 16 bits ; le pilote le divise par 16 384 (pleine échelle ± 2 g) pour obtenir des g, en float.',
            'Le son : la phase avance de N·f/fe à chaque échantillon, en float, et n\'est jamais remise à zéro (pas de discontinuité). Le résultat est ramené à un entier de 12 bits pour le DAC.',
            'La distance : une durée entière en µs (1 tick = 1 µs) devient des centimètres.',
            'Les bits ne disent pas ce qu\'ils valent : c\'est le format choisi par le programme qui le dit.'])
    + sig('<b>VCVT / VDIV</b> : conversion entier ⇄ float / division, instructions de la FPU · <b>Q15</b> : virgule fixe signée, 15 bits après la virgule · <b>DSP</b> = <i>Digital Signal Processing</i>')))

# ---------------------------------------------------------------- 12. C++ en mémoire
g = T(0, 14, 'Flash (0x0800 0000)', 13, cls='q')
fl = [('table des vecteurs', 'SP initial, Reset_Handler, …, UART5 à 0x114', '1'), ('.text : le code', '_ZN4Game3runEv, _ZN5Sound8fillHalfEm, HAL…', '1'),
      ('.rodata + valeurs de .data', 'constantes, valeurs initiales', '1')]
for k, (t, d, h) in enumerate(fl):
    y = 22 + k * 52
    g += box(0, y, 470, 46, 'v', h) + T(12, y + 20, t, 13) + T(12, y + 38, d, 11, cls='mono q')
g += T(0, 194, 'SRAM (0x2000 0000 à 0x2002 0000)', 13, cls='q')
sr = [('.data / .bss : objets globaux', 'Game::sound (buffer 2 Ko, lut 1 Ko), uart (RingBuffer)…', '2', 'b'), ('tas (heap)', 'peu utilisé ici', '', 'gap'),
      ('pile ↓ (part de 0x2002 0000)', 'variables locales, adresses de retour, cadres d\'ISR', '3', 'y')]
for k, (t, d, h, c) in enumerate(sr):
    y = 202 + k * 52
    g += box(0, y, 470, 46, c, h) + T(12, y + 20, t, 13) + T(12, y + 38, d, 11, cls='mono q')
cd = codebox([('sound.fillHalf(0);', '4', 'dans l\'ISR du DMA'), ('', '', ''), ('LDR  R0, =_ZN4Game5soundE', '4', 'this = &amp;Game::sound'), ('MOVS R1, #0', '4', 'half = 0'),
              ('BL   _ZN5Sound8fillHalfEm', '4', 'm = unsigned long'), ('', '', ''), ('@ dans fillHalf :', '5', ''), ('LDR  R2, [R0, #offset_phase]', '5', 'this-&gt;phase')])
S.append(slide(5, 'C++ en mémoire',
    head('Le programme en mémoire', 'Où vivent le code, les objets et la pile',
         'dire où se trouve chaque élément d\'un programme C++ et comment une méthode retrouve son objet.')
    + '<div class="content" style="display:grid;grid-template-columns:480px 1fr;gap:24px"><svg viewBox="0 0 480 360" width="480" height="360">' + g + '</svg>'
    '<div>' + cd + '<div class="card small" data-s="5"><div class="ct">Le lien avec le thème 3</div><p>Les méthodes sont dans la flash, une seule copie pour tous les objets. Les attributs sont dans l\'objet, en SRAM, dans l\'ordre de déclaration avec padding. this (R0) relie les deux.</p></div></div></div>'
    + caps(['Deux mémoires, des rôles différents : la flash garde ce qui ne change pas, la SRAM ce qui change.',
            'Flash : la table des vecteurs (au début), le code de toutes les fonctions et méthodes (noms décorés par le name mangling), les constantes.',
            'SRAM, en bas : les objets globaux, comme les membres statiques de Game. Ils sont créés avant main par Reset_Handler.',
            'SRAM, en haut : la pile, qui descend. Elle reçoit les variables locales, les registres sauvegardés et les 8 mots de chaque interruption.',
            'Appeler une méthode : R0 reçoit l\'adresse de l\'objet (this), les arguments suivent dans R1 à R3.',
            'Dans la méthode, chaque attribut se lit à this + son offset.'])
    + sig('<b>.text / .rodata / .data / .bss</b> : sections du programme (code, constantes, globales initialisées, globales à zéro) · <b>heap</b> : tas, mémoire allouée dynamiquement')))

# ---------------------------------------------------------------- 13. QCM
S.append(slide(3, 'Révision : QCM',
    head('Révision · format de l\'examen', 'Trois QCM qui mélangent les thèmes',
         'répondre comme à l\'examen, puis lire l\'explication.')
    + '<div class="content"><div class="q3">'
    + mcq('Pendant le Combat, laquelle de ces tâches ne demande aucune instruction du CPU ?',
          ['Remplir une moitié du buffer audio', 'Sortir un échantillon sur le DAC toutes les 25 µs', 'Lire le registre DR de l\'ADC', 'Ranger un octet reçu sur UART5'], 1,
          'Explication : TIM4 déclenche le DAC et le DMA lui fournit la valeur, sans le CPU. Remplir le buffer (fillHalf), lire l\'ADC et ranger l\'octet (ISR) sont du code.', 1)
    + mcq('Deux IRQ de priorité 0 : TIM2 arrive pendant l\'ISR d\'UART5. Que se passe-t-il ?',
          ['TIM2 interrompt l\'ISR d\'UART5', 'TIM2 est perdue', 'TIM2 reste pending et s\'exécute juste après', 'Le processeur passe en HardFault'], 2,
          'Explication : même priorité, donc pas de préemption. TIM2 attend (pending) et passe dès la fin d\'UART5, par tail-chaining. Rien n\'est perdu tant que le flag reste levé.', 2)
    + mcq('Adresse du vecteur d\'interruption d\'UART5 (IRQn = 53) ?', ['0x114', '0xD4', '0x110', '0x35'], 0,
          'Explication : 4 × (16 + 53) = 4 × 69 = 276 = 0x114. 0xD4 = 4 × 53 oublie les 16 exceptions du cœur ; 0x35 est simplement 53 en hexadécimal.', 3)
    + '</div></div>'
    + caps(['Trois questions qui demandent de relier plusieurs thèmes.', 'Question 1 : DMA et timers.', 'Question 2 : priorités.', 'Question 3 : table des vecteurs.'])
    + sig('<b>IRQn</b> : numéro d\'IRQ selon CMSIS (0 = première IRQ d\'un périphérique) · <b>CMSIS</b> = <i>Cortex Microcontroller Software Interface Standard</i> · <b>HardFault</b> : exception d\'erreur grave')))

# ---------------------------------------------------------------- 14. Feuille de notes globale
S.append(slide(0, 'Feuille de notes',
    head('Révision · synthèse', 'Feuille de notes globale : la puce entière sur une page', 'l\'essentiel de chaque thème, à recopier à la main.')
    + '<div class="content"><div class="sum4">'
    '<div class="card y"><div class="ct">Horloge</div><p>HSI 16 → PLL → 84 MHz. APB1 42 MHz (timers 84), APB2 84. f = f_clk / (PSC+1) / (ARR+1). SysTick T = (LOAD+1)/f.</p></div>'
    '<div class="card v"><div class="ct">Interruption</div><p>flag + IE → NVIC pending → active. 8 mots empilés (R0 @SP … xPSR @+28). Vecteur 4·(16+IRQn). LR = F1/F9/FD (E1/E9/ED avec FPU).</p></div>'
    '<div class="card v"><div class="ct">Priorités</div><p>Plus petit = plus urgent. Égalité : pas de préemption, attente. PRIMASK, BASEPRI. ISR courte, flag volatile, effacer le flag.</p></div>'
    '<div class="card b"><div class="ct">Timers</div><p>PWM1 : CCR/(ARR+1) ; PWM2 : 1 − CCR/(ARR+1). Toggle : 50 %. Capture : Δt = ΔCCR / f_cnt ; débordement : + (ARR+1).</p></div>'
    '<div class="card b"><div class="ct">DAC / ADC / DMA</div><p>V = Vref·D/(2^N−1). ADC : N cycles + échantillonnage. DMA circulaire, HT / TC = double buffer. Phase += N·f/fe.</p></div>'
    '<div class="card g"><div class="ct">Communication</div><p>UART : start + données LSB d\'abord + parité + stop ; octets/s = baud / bits. I2C : adr+R/W, ACK, MSB d\'abord, open-drain. SPI : 4 fils, full-duplex.</p></div>'
    '<div class="card r"><div class="ct">Nombres</div><p>Qm.n : entier / 2^n ; Qa.b × Qc.d → Q(a+c+1).(b+d). IEEE : (−1)^S (1+F) 2^(E−127). FPU : float seulement.</p></div>'
    '<div class="card"><div class="ct">C++ et Pac-Man</div><p>this dans R0 ; attributs dans l\'ordre + padding ; _ZN…E. extern "C" + activeX = this. Flags SysTick : 20 ms image, 2 ms clavier.</p></div>'
    '</div></div>'))

S.append(lexique([
    ('ADC / DAC', 'Analog-to-Digital / Digital-to-Analog Converter'),
    ('AHB / APB', 'bus internes : rapide (High-performance) / des périphériques (Peripheral)'),
    ('ALU', 'Arithmetic Logic Unit'),
    ('CMSIS', 'Cortex Microcontroller Software Interface Standard'),
    ('CPU', 'Central Processing Unit'),
    ('DMA', 'Direct Memory Access'),
    ('DSP', 'Digital Signal Processing'),
    ('FPU', 'Floating-Point Unit'),
    ('HSI / PLL', 'oscillateur interne / multiplicateur de fréquence'),
    ('HT / TC', 'Half Transfer / Transfer Complete (DMA)'),
    ('IPSR', 'Interrupt Program Status Register'),
    ('IRQ / ISR', 'Interrupt ReQuest / Interrupt Service Routine'),
    ('LUT', 'Look-Up Table'),
    ('MSP / PSP', 'Main / Process Stack Pointer'),
    ('NVIC', 'Nested Vectored Interrupt Controller'),
    ('PSC / ARR', 'PreSCaler / Auto-Reload Register'),
    ('PWM', 'Pulse-Width Modulation'),
    ('RXNE', 'RX Not Empty : octet reçu'),
    ('SAR', 'Successive Approximation Register'),
    ('SPI / I2C', 'Serial Peripheral Interface / Inter-Integrated Circuit'),
    ('SRAM', 'Static RAM'),
    ('SYSCLK', 'horloge système')]))

EXTRA = '''
.q3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;align-items:start}
.sum4{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.sum4 .card{margin:0;font-size:13.5px;min-height:150px}
'''

ecrire(OUT, 'ELE3312 – Diaporama 8 : synthèse du STM32', '<a href="0_resumes_cours.html">Synthèse finale</a>', S, CSS2 + EXTRA)
