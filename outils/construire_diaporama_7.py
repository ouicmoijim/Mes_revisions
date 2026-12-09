#!/usr/bin/env python3
"""Construit 1_mes_documents/diaporama_7_labos.html (diaporama animé du thème 7 : Pac-Man et labos)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(__file__), '..', '1_mes_documents', 'diaporama_7_labos.html')
S = []


def box(x, y, w, h, cls='', hl='', s='', rx=8):
    a = (' data-hl="%s"' % hl if hl else '') + (' data-s="%s"' % s if s else '')
    return '<g%s><rect class="bx %s" x="%s" y="%s" width="%s" height="%s" rx="%s"/></g>' % (a, cls, x, y, w, h, rx)


def wire(d, hl='', s='', cls='wire', end='ah'):
    a = (' data-hl="%s"' % hl if hl else '') + (' data-s="%s"' % s if s else '')
    m = ' marker-end="url(#%s)"' % end if end else ''
    return '<path class="%s"%s d="%s"%s/>' % (cls, a, d, m)


def dyn(x, y, txt, size=15, anchor='middle', fill='#f6e3a8', cls='mono'):
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s" class="%s" fill="%s" data-txt="%s"></text>' % (x, y, size, anchor, cls, fill, txt)


# ---------------------------------------------------------------- 1. Accueil
plan = [(2, 'Du reset jusqu\'à Game::run'), (3, 'L\'architecture en couches'),
        (4, 'La boucle du jeu cadencée par le SysTick'), (5, 'Le patron « callback HAL → objet C++ »'),
        (6, 'Le clavier : balayage ligne par ligne'), (7, 'Snake : le buffer circulaire'),
        (8, 'Memory-mapped I/O : écrire dans un GPIO'), (9, 'Révision : QCM sur Pac-Man'),
        (10, 'Révision : pour ta feuille de notes'), (11, 'Lexique des sigles')]
planh = ''.join('<li><a href="#" data-go="%d"><span class="pn">%d</span>%s</a></li>' % (n, n, t) for n, t in plan)
S.append(slide(0, 'Accueil du diaporama',
    head('Thème 7 sur 7 · Diaporama', 'Pac-Man et les labos, en images',
         'suivre le code de Pac-Man depuis le reset, et voir les techniques des labos (clavier, Snake, GPIO) fonctionner.')
    + '<div class="content">' + chips(7, THEMES) + '<div class="cols2">'
    '<div><div class="card b"><div class="ct">Comment avancer</div>'
    '<p><span class="key">→</span> ou <span class="key">Espace</span> : étape suivante. <span class="key">←</span> : revenir. <span class="key">R</span> : recommencer la diapo.</p></div>'
    '<div class="card y"><div class="ct">Ce que l\'examen demande</div><p>Comprendre le code de Pac-Man (disponible pendant l\'examen) : chemin d\'exécution, flags du SysTick, callbacks, pilotes. Et les techniques de Snake : buffer circulaire, directions, GPIO.</p></div>'
    '<div class="card"><div class="ct">À quoi sert ce diaporama</div><p>À <b>visualiser</b> le code. Les explications détaillées et les exercices sont dans <a href="revision_7_labos.html">revision_7_labos.html</a>.</p></div></div>'
    '<div class="card"><div class="ct">Plan (clique pour y aller)</div><ol class="plan">' + planh + '</ol></div>'
    '</div></div>'
    + sig('<b>GPIO</b> = <i>General-Purpose Input/Output</i>, broches d\'entrée-sortie · <b>HAL</b> = <i>Hardware Abstraction Layer</i>, bibliothèque de ST · <b>I/O</b> = <i>Input/Output</i>, entrées-sorties')))

# ---------------------------------------------------------------- 2. Reset → Game::run
g = T(20, 20, 'flash', 13, cls='q')
g += box(20, 30, 230, 44, 'v', '1') + T(30, 57, '0x0 : SP initial', 13, cls='mono')
g += box(20, 78, 230, 44, 'v', '1') + T(30, 105, '0x4 : &amp;Reset_Handler', 13, cls='mono')
g += box(20, 126, 230, 44, 'b', '2') + T(30, 153, '.data (valeurs initiales)', 13, cls='mono')
g += T(20, 214, 'RAM', 13, cls='q')
g += box(20, 224, 230, 44, 'b', '2') + T(30, 251, '.data (copie)', 13, cls='mono')
g += box(20, 272, 230, 44, 'g', '2') + T(30, 299, '.bss = 0', 13, cls='mono')
g += box(20, 320, 230, 44, 'y', '2') + T(30, 347, 'Game game; (construit)', 13, cls='mono')
g += wire('M250,148 C300,148 300,246 252,246', '2', '2', end='ahy')
steps = [('Reset (matériel)', 'charge SP depuis 0x0, PC depuis 0x4', '1', 'v'),
         ('Reset_Handler (startup .s)', 'SystemInit · copie .data · .bss à 0 · __libc_init_array (constructeurs C++)', '2', 'b'),
         ('main() (main.c)', 'HAL_Init (SysTick 1 ms) · SystemClock_Config (84 MHz) · MX_xxx_Init()', '3', 'g'),
         ('cpp_main() (extern "C")', 'game.setup() : initialise les pilotes, périphériques déjà prêts', '4', 'y'),
         ('Game::run()', 'boucle infinie du jeu : ne revient jamais', '5', 'r')]
for k, (t, d, s_, c) in enumerate(steps):
    y = 30 + k * 72
    g += box(340, y, 760, 58, c, s_) + T(356, y + 24, t, 15, cls='mono') + T(356, y + 46, d, 12, fill='#cfe3f7')
    if k:
        g += wire('M720,%d L720,%d' % (y - 14, y - 2), s_)
S.append(slide(5, 'Démarrage',
    head('Du reset à cpp_main', 'Du reset jusqu\'à Game::run : le chemin d\'exécution',
         'décrire ce qui est fait à chaque étape, du reset jusqu\'à la boucle du jeu.')
    + '<div class="content"><svg viewBox="0 0 1110 370" width="1110" height="370">' + g + '</svg></div>'
    + caps(['Le chemin d\'exécution relie trois thèmes : interruptions (table des vecteurs), C++ (constructeurs, extern "C") et périphériques.',
            'Au reset, le matériel lit la table des vecteurs : le SP initial à 0x0, puis l\'adresse de Reset_Handler à 0x4.',
            'Reset_Handler (assembleur) prépare la mémoire : copie .data de la flash vers la RAM, met .bss à 0, puis __libc_init_array exécute les constructeurs des objets C++ globaux, avant main.',
            'main règle l\'horloge et initialise chaque périphérique (code généré par CubeMX).',
            'main appelle cpp_main, déclarée extern "C" pour être appelable depuis le C. setup() fait le vrai travail, car les périphériques sont maintenant prêts.',
            'Game::run tourne pour toujours.'])
    + sig('<b>SP / PC</b> = <i>Stack Pointer / Program Counter</i> · <b>.data / .bss</b> : sections des variables globales initialisées / à zéro · <b>MX_xxx_Init</b> : fonctions générées par STM32CubeMX')))

# ---------------------------------------------------------------- 3. Couches
layers = [('Sections du jeu', 'Menu · LabyrinthGame · Combat · VictoryScreen', 'y'),
          ('Pilotes (une classe par périphérique)', 'Keypad · Display · Motion · Sound · Distance…', 'b'),
          ('HAL de ST et registres', 'HAL_TIM_… · HAL_UART_… · HAL_I2C_… · gpio-&gt;IDR', 'v'),
          ('Matériel', 'STM32F446, écran, clavier, MPU-6050, HC-SR04, LED…', 'g')]
g = ''
for k, (t, d, c) in enumerate(layers):
    y = 20 + k * 82
    g += box(20, y, 470, 64, c) + T(36, y + 26, t, 15) + T(36, y + 48, d, 12, cls='q')
path1 = [('Combat', 20, 'y'), ('Distance', 102, 'b'), ('HAL_TIM_IC_…', 184, 'v'), ('TIM2 + HC-SR04', 266, 'g')]
for k, (t, y, c) in enumerate(path1):
    g += '<g data-s="1" data-e="1"><rect x="510" y="%d" width="160" height="40" rx="6" fill="#2a2412" stroke="#f2cc60" stroke-width="2"/>' % (y + 12) + T(590, y + 37, t, 13, 'middle', 'mono', '#f6e3a8') + '</g>'
path2 = [('Menu', 20), ('Keypad', 102), ('gpio-&gt;IDR', 184), ('GPIOC (clavier)', 266)]
for k, (t, y) in enumerate(path2):
    g += '<g data-s="2" data-e="2"><rect x="510" y="%d" width="160" height="40" rx="6" fill="#2a2412" stroke="#f2cc60" stroke-width="2"/>' % (y + 12) + T(590, y + 37, t, 13, 'middle', 'mono', '#f6e3a8') + '</g>'
tab = ('<table class="ex small"><tr><th>Pilote</th><th>Périphérique</th><th>Thème</th></tr>'
       '<tr><td>Keypad</td><td>GPIOC, balayage</td><td>labo 3</td></tr><tr><td>Display</td><td>SPI1</td><td>6</td></tr>'
       '<tr><td>Motion</td><td>I2C3, MPU-6050</td><td>6</td></tr><tr><td>Sound</td><td>DAC + TIM4 + DMA</td><td>5</td></tr>'
       '<tr><td>Distance</td><td>TIM2 PWM + capture</td><td>4</td></tr><tr><td>Adc</td><td>ADC1 IN8 (volume)</td><td>5</td></tr>'
       '<tr><td>RgbLed</td><td>TIM1 PWM CH2-4</td><td>4</td></tr><tr><td>Uart</td><td>UART5 + RingBuffer</td><td>6</td></tr></table>')
S.append(slide(3, 'Couches',
    head('L\'architecture en couches', 'Qui parle à qui : jeu → pilotes → HAL → matériel',
         'retrouver, pour chaque pilote, le périphérique qu\'il utilise et le thème du cours qui l\'explique.')
    + '<div class="content split21"><svg viewBox="0 0 680 350" width="680" height="350">' + g + '</svg>' + tab + '</div>'
    + caps(['Le code est organisé en couches : chaque couche n\'appelle que celle du dessous.',
            'Exemple : Combat demande la distance à l\'objet Distance, qui utilise la HAL des timers, qui touche TIM2 relié au capteur ultrason.',
            'Autre exemple : le Menu lit le Keypad, qui lit directement le registre IDR du port GPIOC.',
            'Avantage : le jeu ne connaît pas le matériel. Changer de capteur ne touche qu\'un pilote.'])
    + sig('<b>ADC1 IN8</b> : canal 8 du convertisseur analogique-numérique 1 · <b>RGB</b> = <i>Red Green Blue</i>')))

# ---------------------------------------------------------------- 4. Game::run et SysTick
g = T(20, 20, 'SysTick : une interruption par milliseconde', 13, cls='q')
for k in range(45):
    x = 40 + k * 24
    big = k % 20 == 0
    g += '<line x1="%d" y1="34" x2="%d" y2="%d" stroke="%s"/>' % (x, x, 54 if not big else 62, '#6cb6ff' if not big else '#f2cc60')
g += T(40, 80, '0 ms', 11, 'middle', 'mono q') + T(520, 80, '20 ms', 11, 'middle', 'mono q') + T(1000, 80, '40 ms', 11, 'middle', 'mono q')
g += box(40, 100, 300, 70, 'b', '1-3') + T(190, 126, 'HAL_SYSTICK_Callback()', 13, 'middle', 'mono') + T(60, 154, 'game_delay =', 13, cls='mono') + dyn(300, 154, '0=20|1=19|2=0 → 20|3=0 → 20', 15)
g += box(420, 100, 260, 70, 'y', '2-3') + T(550, 126, 'game_delay_flag', 13, 'middle', 'mono') + dyn(550, 156, '0=0|2=1|3=0', 20)
g += wire('M340,135 L418,135', '2')
g += box(760, 100, 340, 70, 'g', '3') + T(930, 126, 'Game::run() (main)', 13, 'middle', 'mono') + T(930, 154, '<tspan data-txt="0=lit les messages UART|3=flag = 0, puis une image du jeu">lit</tspan>', 12, 'middle', fill='#d4f5dc')
g += wire('M680,135 L758,135', '3')
states = [('Menu', 60), ('Labyrinth', 330), ('Combat', 600), ('VictoryScreen', 870)]
for k, (n, x) in enumerate(states):
    g += box(x, 230, 200, 50, 'v', '', '4') + '<g data-s="4">' + T(x + 100, 261, n, 15, 'middle', 'mono') + '</g>'
    if k < 3:
        g += wire('M%d,255 L%d,255' % (x + 200, x + 268), '', '4')
g += '<g data-s="4">' + T(296, 247, 'choix fait', 11, 'middle', 'q') + T(566, 247, 'rencontre', 11, 'middle', 'q') + T(836, 247, 'barre', 11, 'middle', 'q') + \
     '<path class="wire" d="M970,280 L970,310 L430,310 L430,282" marker-end="url(#ah)"/>' + T(700, 328, '5 s écoulées : il reste des vies → Labyrinth ; un joueur à 0 vie → Menu (et labyrinth.restart())', 12, 'middle', 'q') + '</g>'
S.append(slide(4, 'Game::run',
    head('La boucle principale', 'Game::run : un flag du SysTick toutes les 20 ms, 50 images par seconde',
         'voir le patron « flag levé dans l\'ISR, traitement dans le main » qui cadence tout le jeu.')
    + '<div class="content"><svg viewBox="0 0 1120 340" width="1120" height="340">' + g + '</svg>'
    '<div class="card small" data-s="3" style="margin-top:4px"><div class="ct">Pourquoi volatile ?</div><p>game_delay_flag est écrit par l\'ISR et lu par le main. Sans volatile, le compilateur pourrait garder sa valeur dans un registre : la boucle ne verrait jamais le 1. Le clavier a son propre compteur (2 ms).</p></div></div>'
    + caps(['Le SysTick interrompt toutes les millisecondes (réglé par HAL_Init).',
            'Le callback décrémente un compteur logiciel, game_delay, qui part de GAME_DELAY_COUNT = 20.',
            'Arrivé à 0 (20 ms plus tard), il est rechargé à 20 et lève game_delay_flag. L\'ISR s\'arrête là : courte.',
            'Le main voit le flag, le remet à 0 et calcule une image : 1000 / 20 = 50 images par seconde. Entre deux images, il lit les messages UART (pas de HAL_Delay, qui bloquerait tout).',
            'L\'état du jeu est une machine à états : Menu, Labyrinth, Combat, VictoryScreen.'])
    + sig('<b>ISR</b> = <i>Interrupt Service Routine</i> · <b>UART</b> = <i>Universal Asynchronous Receiver-Transmitter</i>, liaison série entre les deux cartes')))

# ---------------------------------------------------------------- 5. Callback → objet
lanes = [('UART5 (matériel)', 90, 'g'), ('HAL (C)', 340, 'v'), ('callback extern "C"', 600, 'y'), ('objet Uart (C++)', 870, 'b')]
g = ''
for n, x, c in lanes:
    g += box(x - 110, 10, 220, 40, c) + T(x, 36, n, 14, 'middle')
    g += '<line x1="%d" y1="50" x2="%d" y2="330" stroke="#3a4150" stroke-dasharray="4 4"/>' % (x, x)
arrows = [(90, 340, 90, 'octet reçu → IRQ → UART5_IRQHandler → HAL_UART_IRQHandler', '1'),
          (340, 600, 150, 'HAL_UART_RxCpltCallback(huart)', '2'),
          (600, 870, 210, 'activeUart-&gt;onRxComplete(huart)', '3'),
          (870, 870, 270, '', '4')]
for x1, x2, y, t, s_ in arrows:
    if x1 != x2:
        g += wire('M%d,%d L%d,%d' % (x1, y, x2 - 4, y), '', s_, 'wire hl', 'ahy') + T((x1 + x2) / 2, y - 8, t, 12, 'middle', 'mono', '#f6e3a8', ' data-s="%s"' % s_)
g += '<g data-s="4">' + box(760, 250, 220, 60, 'b') + T(870, 274, 'rx.writeByte(rxByte)', 12, 'middle', 'mono') + T(870, 294, 'Receive_IT(…, 1) : ré-armer', 12, 'middle', 'mono', '#f6e3a8') + '</g>'
code = [('static Uart *activeUart = nullptr;', '1-', 'pointeur statique'), ('void Uart::setup(...) { activeUart = this; ... }', '1-', 'retient l\'objet'),
        ('extern "C" void HAL_UART_RxCpltCallback(UART_HandleTypeDef *h)', '2-', 'nom C, pas de mangling'), ('{ if (activeUart) activeUart-&gt;onRxComplete(h); }', '3-', 'rebond vers l\'objet')]
S.append(slide(4, 'Callback → objet',
    head('Le patron « callback HAL → objet C++ »', 'Une fonction C n\'a pas de this : comment atteindre l\'objet ?',
         'suivre une interruption de la HAL (en C) jusqu\'à la méthode d\'un objet C++.')
    + '<div class="content"><svg viewBox="0 0 1000 330" width="1000" height="330" style="display:block;margin:0 auto">' + g + '</svg>' + codebox(code) + '</div>'
    + caps(['Quatre acteurs : le matériel, la HAL écrite en C, un callback, et l\'objet C++ qui contient les données (le buffer).',
            'Un octet arrive : le matériel lève l\'IRQ, la HAL traite l\'interruption.',
            'La HAL appelle HAL_UART_RxCpltCallback. Pour que le linker trouve notre version (et remplace celle par défaut, déclarée weak), elle doit garder son nom C : extern "C".',
            'Le callback n\'a pas de this : il passe par le pointeur statique activeUart, rempli dans setup() avec this.',
            'La méthode range l\'octet et ré-arme la réception. Même patron pour Sound et Distance (activeSound, activeDistance).'])
    + sig('<b>IRQ</b> = <i>Interrupt ReQuest</i>, demande d\'interruption · <b>weak</b> : définition par défaut qu\'une autre définition du même nom remplace')))

# ---------------------------------------------------------------- 6. Clavier
keys = [['1', '2', '3', 'A'], ['4', '5', '6', 'B'], ['7', '8', '9', 'C'], ['*', '0', '#', 'D']]
active_row = {1: 4, 2: 3, 3: 2, 4: 1}
g = ''
for c in range(4):
    g += T(160 + c * 80, 28, 'COL%d' % (c + 1), 12, 'middle', 'mono q')
    readv = '|'.join('%d=%s' % (st, '0' if (st == 3 and c == 2) else '1') for st in range(1, 5))
    g += '<g data-s="1">' + dyn(160 + c * 80, 50, '0=|' + readv, 14) + '</g>'
for r in range(4):
    st_on = ','.join(str(st) for st, row in active_row.items() if row == r + 1)
    g += '<g data-hl="%s"><rect class="bx" x="20" y="%d" width="80" height="60" rx="6"/></g>' % (st_on, 66 + r * 76) + T(60, 92 + r * 76, 'ROW%d' % (r + 1), 12, 'middle', 'mono')
    g += '<text x="60" y="%d" font-size="12" text-anchor="middle" class="mono" fill="#f6e3a8" data-txt="0=|%s"></text>' % (110 + r * 76, '|'.join('%d=%s' % (st, '0' if row == r + 1 else 'flottant') for st, row in active_row.items()))
    for c in range(4):
        hl = '3' if (r == 1 and c == 2) else ''
        cls = 'y' if (r == 1 and c == 2) else ''
        g += box(124 + c * 80, 66 + r * 76, 72, 60, cls, hl, rx=8) + T(160 + c * 80, 103 + r * 76, keys[r][c], 20, 'middle', 'mono')
g += T(284, 384, 'touche 6 maintenue (ligne 2, colonne 3)', 13, 'middle', fill='#f6e3a8')
reg = ('<table class="ex"><tr><th>Appel</th><th>Ligne lue</th><th>(~IDR) &amp; 0xF</th><th>keysPressed</th></tr>'
       '<tr data-s="1"><td>1</td><td>ROW4</td><td class="mono">0000</td><td class="mono">0x0000</td></tr>'
       '<tr data-s="2"><td>2</td><td>ROW3</td><td class="mono">0000</td><td class="mono">0x0000</td></tr>'
       '<tr data-s="3"><td>3</td><td>ROW2</td><td class="mono">0100</td><td class="mono">0x0004</td></tr>'
       '<tr data-s="4"><td>4</td><td>ROW1</td><td class="mono">0000</td><td class="mono">0x0040 (décalé de 4)</td></tr></table>')
S.append(slide(5, 'Clavier',
    head('Le clavier matriciel (labo 3)', 'Keypad::update : une ligne à 0 à la fois, on lit les colonnes',
         'dérouler 4 appels de update() avec la touche 6 maintenue et trouver keysPressed.')
    + '<div class="content split22"><svg viewBox="0 0 470 395" width="440" height="370">' + g + '</svg>'
    '<div>' + reg +
    '<div class="calc small" data-s="5">getFirstKeyPressed() : premier bit à 1 = bit 6 → 0x0040 = <b>touche 6</b> (bit 4(r−1) + (c−1) = 4 + 2)</div>'
    '<div class="card small" data-s="5"><div class="ct">Pourquoi open-drain et pull-up ?</div><p>Lignes en open-drain : jamais forcées à 1, donc pas de court-circuit si deux touches relient deux lignes. Colonnes en pull-up : 1 au repos, 0 si une touche les relie à la ligne active.</p></div></div></div>'
    + caps(['16 touches, 8 broches : 4 lignes en sortie open-drain, 4 colonnes en entrée avec pull-up. update() est appelée toutes les 2 ms.',
            'Appel 1 : la ligne 4 est à 0 (sélectionnée à l\'appel précédent). Aucune colonne à 0. On décale keysPressed de 4, on ajoute 0000.',
            'Appel 2 : ligne 3, rien.',
            'Appel 3 : ligne 2. La touche 6 relie la colonne 3 à la ligne à 0 : COL3 lit 0. Inversé et masqué : 0100.',
            'Appel 4 : décalage de 4 (0x0040), ligne 1 vide. Balayage complet : keyPressDetected = true.',
            'Résultat : le bit 6 identifie la touche. La ligne choisie à la fin d\'un appel est lue au début du suivant, pour laisser les tensions se stabiliser.'])
    + sig('<b>IDR</b> = <i>Input Data Register</i>, registre où on lit les broches · <b>ROW / COL</b> : ligne / colonne du clavier')))

# ---------------------------------------------------------------- 7. Snake buffer circulaire
g = T(20, 20, 'body[8] (maxLength = 8)', 13, cls='q')
states = [  # contenu des cases, head, tail
    (['', '', 'A', 'B', 'C', '', '', ''], 4, 2),
    (['', '', '', 'B', 'C', 'D', '', ''], 5, 3),
    (['', '', '', 'B', 'C', 'D', 'E', ''], 6, 3),
    (['F', '', '', '', 'C', 'D', 'E', 'X'], 0, 4),
]
seq = [states[0], states[1], states[2], (['', '', '', '', 'C', 'D', 'E', 'F'], 7, 4), states[3]]
seq[4] = (['G', '', '', '', '', 'D', 'E', 'F'], 0, 5)
seq.append(seq[4])
for i in range(8):
    x = 40 + i * 120
    txt = '|'.join('%d=%s' % (st, s[0][i]) for st, s in enumerate(seq))
    hl = ','.join(str(st) for st, s in enumerate(seq) if s[0][i])
    g += '<g data-hl="%s"><rect class="bx" x="%d" y="40" width="110" height="70" rx="6"/></g>' % (hl, x)
    g += dyn(x + 55, 84, txt, 22) + T(x + 55, 132, '[%d]' % i, 12, 'middle', 'mono q')
g += '<g data-pos="%s"><path d="M95,200 L95,146" stroke="#7ee787" stroke-width="3" marker-end="url(#ahg)"/>' % '|'.join('%d=%d,0' % (st, s[1] * 120) for st, s in enumerate(seq)) + T(95, 220, 'head', 14, 'middle', 'mono', '#d4f5dc') + '</g>'
g += '<g data-pos="%s"><path d="M95,260 L95,146" stroke="#ff8b80" stroke-width="2" marker-end="url(#ah)"/>' % '|'.join('%d=%d,0' % (st, s[2] * 120) for st, s in enumerate(seq)) + T(95, 278, 'tail', 14, 'middle', 'mono', '#ff8b80') + '</g>'
code = [('if (!fruit_eaten) { erase(body[tail]); tail = (tail + 1) % maxLength; }', '1,3-4', ''),
        ('head = (head + 1) % maxLength;  body[head] = nouvelle_position;', '1-4', '')]
S.append(slide(5, 'Snake',
    head('Le projet Snake', 'Le corps du serpent dans un buffer circulaire',
         'mettre à jour head et tail sans jamais décaler le tableau, et calculer la direction opposée.')
    + '<div class="content"><svg viewBox="0 0 1010 290" width="1010" height="290" style="display:block;margin:0 auto">' + g + '</svg>' + codebox(code) +
    '<div class="cols2" style="align-items:start"><div class="card small" data-s="4"><div class="ct">Directions</div><p>enum Direction { Right = 0, Down = 1, Left = 2, Up = 3 } ; direction opposée = (dir + 2) % 4. Touches 2, 4, 6, 8.</p></div>'
    '<div class="fill" data-s="5"><div class="qq">Direction actuelle Up (3) : valeur de la direction opposée ?</div>'
    '<input data-ans="1" placeholder="0 à 3"><button class="chk">Vérifier</button><button class="rst">Recommencer</button><span class="sol">1 (Down)</span>'
    '<div class="why">Explication : (3 + 2) % 4 = 5 % 4 = 1 = Down. On refuse ce demi-tour, sinon le serpent se mordrait.</div></div></div></div>'
    + caps(['Le serpent A-B-C occupe les cases 2 à 4. tail pointe sur la queue, head sur la tête.',
            'Il avance : la queue est effacée (tail avance), une nouvelle tête D est écrite après head. Deux indices changent, rien n\'est copié.',
            'Il mange un fruit : tail ne bouge pas, le serpent grandit d\'une case.',
            'La tête arrive au bout du tableau : head = (6 + 1) % 8 = 7, puis la queue avance.',
            'Encore un pas : head = (7 + 1) % 8 = 0, le buffer repart au début. Seulement 3 tuiles à redessiner sur l\'écran SPI.',
            'À toi.'])
    + sig('<b>SPI</b> = <i>Serial Peripheral Interface</i>, le bus de l\'écran')))

# ---------------------------------------------------------------- 8. Memory-mapped I/O
mapz = [('0x0800 0000', 'Flash (programme)', 'v'), ('0x2000 0000', 'SRAM 128 Ko (variables, pile)', 'b'), ('0x4000 0000', 'APB1 : TIM2-7, USART2, UART5, I2C3, DAC', 'g'),
        ('0x4001 0000', 'APB2 : TIM1, ADC1, SPI1', 'g'), ('0x4002 0000', 'AHB1 : GPIOA … GPIOC (0x4002 0800), DMA', 'y')]
g = ''
for k, (a, n, c) in enumerate(mapz):
    y = 20 + k * 60
    g += box(20, y, 420, 50, c, '3' if k == 4 else '') + T(32, y + 31, a, 14, cls='mono') + T(160, y + 31, n, 12)
g += box(560, 20, 200, 70, 'b', '1') + T(660, 50, 'CPU', 16, 'middle') + T(660, 72, 'STR R1, [R0]', 12, 'middle', 'mono', '#f6e3a8')
g += box(560, 150, 200, 60, 'v', '2') + T(660, 176, 'décodeur', 14, 'middle') + T(660, 196, 'd\'adresses', 12, 'middle', 'q')
g += wire('M660,90 L660,148', '1-')
g += T(670, 124, 'adresse 0x4002 0814', 12, cls='mono', fill='#f6e3a8', extra=' data-s="1"')
g += wire('M560,180 C500,180 480,245 442,245', '3', '', end='ahy')
g += box(820, 230, 260, 90, 'y', '3-4') + T(950, 256, 'GPIOC (base 0x4002 0800)', 13, 'middle', 'mono') + T(950, 280, 'ODR à +0x14', 12, 'middle', 'mono') + dyn(950, 306, '0=ODR = 0x0000|3=ODR = 0x0010', 14)
g += wire('M760,190 C820,190 950,190 950,228', '3', '', end='ahy')
g += '<g data-s="4"><circle cx="1110" cy="275" r="16" fill="#f2cc60"/>' + T(1110, 312, 'PC4 = 1', 12, 'middle', 'mono', '#f6e3a8') + '</g>'
tab = ('<table class="ex small" data-s="5"><tr><th>Registre</th><th>Rôle</th></tr><tr><td class="mono">MODER</td><td>entrée / sortie / alternative / analogique (2 bits par broche)</td></tr>'
       '<tr><td class="mono">OTYPER</td><td>push-pull ou open-drain</td></tr><tr><td class="mono">PUPDR</td><td>pull-up / pull-down</td></tr>'
       '<tr><td class="mono">IDR / ODR / BSRR</td><td>lire les entrées / écrire les sorties / mettre des bits à 1 ou à 0 sans lecture-modification-écriture</td></tr></table>')
S.append(slide(5, 'Memory-mapped I/O',
    head('Théorie du labo 3', 'Memory-mapped I/O : GPIOC-&gt;ODR = 0x10 n\'est qu\'une écriture en mémoire',
         'voir comment une simple écriture à une adresse allume une broche.')
    + '<div class="content"><svg viewBox="0 0 1140 330" width="1060" height="307" style="display:block;margin:0 auto">' + g + '</svg>' + tab + '</div>'
    + caps(['Pour le processeur, tout est une adresse : la flash, la RAM et les registres des périphériques.',
            'En C, GPIOC-&gt;ODR = 0x10 devient un STR à l\'adresse 0x4002 0800 + 0x14 = 0x4002 0814.',
            'Un décodeur d\'adresses regarde l\'adresse et choisit qui répond.',
            'Cette adresse tombe dans la zone des périphériques : l\'écriture va au registre ODR de GPIOC, pas en RAM.',
            'Le bit 4 de ODR passe à 1 : la broche PC4 monte. Les structs C (GPIO_TypeDef…) sont simplement superposées à ces adresses.',
            'Les registres de configuration d\'une broche.'])
    + sig('<b>ODR</b> = <i>Output Data Register</i> · <b>MODER / OTYPER / PUPDR</b> = <i>MODE / Output TYPE / Pull-Up Pull-Down Register</i> · <b>BSRR</b> = <i>Bit Set/Reset Register</i> · '
          '<b>APB / AHB</b> = <i>Advanced Peripheral / High-performance Bus</i>, bus internes · <b>SRAM</b> = <i>Static RAM</i>, mémoire vive')))

# ---------------------------------------------------------------- 9. Révision : QCM


def mcq(q, opts, ok, why, s_):
    o = ''.join('<button class="opt"%s>%s</button>' % (' data-ok' if i == ok else '', t) for i, t in enumerate(opts))
    return ('<div class="mcq" data-s="%d"><div class="qq">%s</div><div class="opts" style="flex-direction:column">%s</div>'
            '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div><div class="why">%s</div></div>') % (s_, q, o, why)


S.append(slide(3, 'Révision : QCM',
    head('Révision · format de l\'examen', 'Trois QCM sur le code de Pac-Man',
         'répondre comme à l\'examen, puis lire l\'explication.')
    + '<div class="content"><div class="three">'
    + mcq('Où les constructeurs des objets globaux C++ (Game game;) sont-ils exécutés ?',
          ['Dans main(), à l\'appel de cpp_main', 'Dans Reset_Handler, par __libc_init_array, avant main()', 'Dans Game::setup', 'Dans HAL_Init'], 1,
          'Explication : Reset_Handler appelle __libc_init_array avant main. Les périphériques ne sont pas encore prêts : d\'où la séparation constructeur / setup().', 1)
    + mcq('Laquelle de ces fonctions s\'exécute en contexte d\'interruption ?',
          ['Uart::poll', 'Menu::run', 'Sound::fillHalf', 'Keypad::update'], 2,
          'Explication : fillHalf est appelée par les callbacks Half / Complete du DMA du DAC. Keypad::update est cadencée par un flag du SysTick mais exécutée dans le main.', 2)
    + mcq('À quelle fréquence menu.run() est-elle appelée dans Game::run ?',
          ['1 kHz', '500 Hz', '50 Hz', 'Aussi vite que possible'], 2,
          'Explication : à chaque game_delay_flag, soit toutes les 20 ms (50 Hz). 500 Hz est la cadence du balayage du clavier (2 ms).', 3)
    + '</div></div>'
    + caps(['Trois questions de la partie A des exercices, au format Moodle. Prends ton temps.',
            'Question 1 : le démarrage.', 'Question 2 : ISR ou main ?', 'Question 3 : la cadence.'])))

# ---------------------------------------------------------------- 10. Feuille de notes
S.append(slide(0, 'Feuille de notes',
    head('Révision · synthèse', 'Pour ta feuille de notes', 'tout le thème sur une page, à recopier à la main.')
    + '<div class="content"><div class="sumgrid">'
    '<div class="card b"><div class="ct">Démarrage</div><p>0x0 SP, 0x4 Reset_Handler → .data, .bss, constructeurs (__libc_init_array) → main (HAL_Init, 84 MHz, MX_Init) → cpp_main (extern "C") → setup → run.</p></div>'
    '<div class="card b"><div class="ct">Cadence</div><p>SysTick 1 ms ; game_delay 20 → flag (50 images/s) ; clavier 2 ms. Flags volatile, levés dans l\'ISR, traités dans le main. Pas de HAL_Delay.</p></div>'
    '<div class="card y"><div class="ct">Callback → objet</div><p>static X *activeX = this (dans setup) ; extern "C" HAL_…Callback(h) { activeX-&gt;onY(h); }. Ré-armer Receive_IT.</p></div>'
    '<div class="card y"><div class="ct">Clavier</div><p>Lignes PC4/5/6/8 open-drain, colonnes PC0-3 pull-up. keysPressed &lt;&lt;= 4 ; |= (~IDR) &amp; 0xF. Bit 4(r−1) + (c−1).</p></div>'
    '<div class="card g"><div class="ct">Snake</div><p>tail = (tail+1) % max (sauf fruit) ; head = (head+1) % max. Right 0, Down 1, Left 2, Up 3 ; opposé (dir+2) % 4.</p></div>'
    '<div class="card v"><div class="ct">GPIO</div><p>Flash 0x0800 0000, SRAM 0x2000 0000, périph. 0x4000 0000. GPIOC 0x4002 0800, ODR +0x14. MODER, OTYPER, PUPDR, IDR, ODR, BSRR.</p></div>'
    '</div></div>'))

S.append(lexique([
    ('AHB / APB', 'Advanced High-performance / Peripheral Bus : bus internes'),
    ('BSRR', 'Bit Set/Reset Register'),
    ('GPIO', 'General-Purpose Input/Output'),
    ('HAL', 'Hardware Abstraction Layer : bibliothèque de ST'),
    ('IDR / ODR', 'Input / Output Data Register'),
    ('I/O', 'Input/Output : entrées-sorties'),
    ('IRQ', 'Interrupt ReQuest'),
    ('ISR', 'Interrupt Service Routine'),
    ('MODER / OTYPER / PUPDR', 'registres de mode, type de sortie, pull-up/pull-down'),
    ('RGB', 'Red Green Blue'),
    ('SP / PC', 'Stack Pointer / Program Counter'),
    ('SPI', 'Serial Peripheral Interface'),
    ('SRAM', 'Static RAM : mémoire vive'),
    ('UART', 'Universal Asynchronous Receiver-Transmitter')]))

EXTRA = '''
.split21{display:grid;grid-template-columns:680px 1fr;gap:16px;align-items:start}
.split22{display:grid;grid-template-columns:440px 1fr;gap:20px;align-items:start}
.three .mcq .opt{text-align:left}
'''

ecrire(OUT, 'ELE3312 – Diaporama 7 : Pac-Man et labos', '<a href="revision_7_labos.html">Thème 7/7 · Pac-Man et labos</a>', S, CSS2 + EXTRA)
