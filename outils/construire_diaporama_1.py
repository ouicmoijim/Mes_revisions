#!/usr/bin/env python3
"""Construit 1_mes_documents/diaporama_1_interruptions.html (diaporama HTML autonome)."""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', '1_mes_documents', 'diaporama_1_interruptions.html')


def caps(items):
    """items : liste de textes, l'index = numéro d'étape."""
    h = '<div class="caps">'
    for i, t in enumerate(items):
        lab = 'Départ' if i == 0 else 'Étape %d' % i
        h += '<div class="cap" data-s="%d" data-e="%d"><span class="n">%s</span><span>%s</span></div>' % (i, i, lab, t)
    return h + '</div>'


def sig(t):
    return '<div class="sig"><b>Sigles introduits ici :</b> %s</div>' % t if t else ''


def head(kicker, title, but):
    return ('<header><div class="kicker">%s</div><h2>%s</h2><div class="but"><b>But :</b> %s</div></header>'
            % (kicker, title, but))


def slide(steps, title, inner):
    return '<section class="slide" data-steps="%d" data-title="%s">%s</section>\n' % (steps, title, inner)


S = []

# ---------------------------------------------------------------- 1. Accueil
themes = ['1. Interruptions', '2. Nombres décimaux', '3. C++ ⇄ assembleur', '4. Timers',
          '5. DAC / ADC / DMA', '6. Communication', '7. Pac-Man et labos']
chips = ''.join('<span class="chip%s">%s</span>' % (' now' if i == 0 else '', t) for i, t in enumerate(themes))
plan = [(2, 'Le NVIC : qui décide quelle interruption passe'), (3, 'Les 4 états d\'une IRQ'),
        (4, 'Le film : les 6 étapes d\'une interruption'), (5, 'La table des vecteurs'),
        (6, 'Les deux numérotations : IRQn et IPSR'), (7, 'L\'empilement automatique, mot par mot'),
        (8, 'Pourquoi ces 8 registres ? (et la FPU)'), (9, 'Modes Thread / Handler, piles MSP / PSP'),
        (10, 'EXC_RETURN : comment le CPU sait qu\'il revient d\'une interruption'),
        (11, 'Révision : l\'exercice Q5 de l\'ancien examen, en images'),
        (12, 'Révision : pour ta feuille de notes'), (13, 'Lexique des sigles')]
planh = ''.join('<li><a href="#" data-go="%d"><span class="pn">%d</span>%s</a></li>' % (n, n, t) for n, t in plan)
S.append(slide(0, 'Accueil du diaporama',
    head('Thème 1 sur 7 · Diaporama de synthèse', 'Les interruptions, en images',
         'revoir le cœur du thème 1 en un coup d\'œil : ce qui se passe dans le processeur et dans la mémoire quand une interruption arrive.')
    + '<div class="content"><div class="chips">' + chips + '</div>'
    '<div class="cols2">'
    '<div><div class="card b"><div class="ct">Comment avancer</div>'
    '<p><span class="key">→</span> ou <span class="key">Espace</span> : étape suivante. Les schémas se construisent un morceau à la fois, puis on passe à la diapo suivante.</p>'
    '<p><span class="key">←</span> : revenir d\'une étape. <span class="key">R</span> : recommencer la diapo.</p>'
    '<p>En bas : « Étape 2/5 » te dit où tu en es dans la diapo. Les points permettent de sauter à une diapo.</p></div>'
    '<div class="card y"><div class="ct">Ce que l\'examen demande</div>'
    '<p>La question Q5 d\'un ancien examen (diapo 11) mélange tout : vecteur, empilement, MSP / PSP et LR. Chaque diapo prépare un morceau de cette question.</p></div>'
    '<div class="card"><div class="ct">D\'où vient ce diaporama</div><p>Ce diaporama sert à <b>visualiser</b> la matière. Il complète <a href="revision_1_interruptions.html">revision_1_interruptions.html</a>, où sont les explications détaillées et les exercices.</p></div></div>'
    '<div class="card"><div class="ct">Plan (clique pour y aller)</div><ol class="plan">' + planh + '</ol></div>'
    '</div></div>'
    + sig('<b>NVIC</b> = <i>Nested Vectored Interrupt Controller</i>, le contrôleur d\'interruptions · '
          '<b>IRQ</b> = <i>Interrupt ReQuest</i>, demande d\'interruption · <b>IRQn</b> = numéro d\'IRQ · '
          '<b>IPSR</b> = <i>Interrupt Program Status Register</i> (numéro de l\'interruption en cours) · '
          '<b>FPU</b> = <i>Floating-Point Unit</i>, unité de calcul des <code>float</code> · '
          '<b>MSP / PSP</b> = <i>Main / Process Stack Pointer</i>, les deux pointeurs de pile · '
          '<b>EXC_RETURN</b> = <i>EXCeption RETURN</i>, valeur spéciale de retour · <b>CPU</b> = le processeur · '
          '<b>Q5</b> = question 5 d\'un ancien examen')))

# ---------------------------------------------------------------- 2. NVIC architecture
periphs = [('EXTI', 34), ('UART', 114), ('TIM2', 194), ('ADC', 274), ('DMA', 354)]
ph = ''
wires = ''
ends = [150, 190, 230, 270, 310]
for (n, y), ye in zip(periphs, ends):
    if n == 'TIM2':
        ph += ('<g data-hl="1-2"><rect class="bx" x="20" y="%d" width="170" height="50" rx="8"/>'
               '<text x="70" y="%d" text-anchor="middle" font-weight="600">TIM2</text>'
               '<text x="128" y="%d" class="q" font-size="13">UIF</text>'
               '<circle class="lamp" cx="168" cy="%d" r="10"/><circle class="lampon" data-s="1" cx="168" cy="%d" r="10"/></g>'
               % (y, y + 31, y + 30, y + 25, y + 25))
    else:
        ph += '<g><rect class="bx" x="20" y="%d" width="170" height="50" rx="8"/><text x="105" y="%d" text-anchor="middle">%s</text></g>' % (y, y + 31, n)
    d = 'M190,%d C300,%d 330,%d 430,%d' % (y + 25, y + 25, ye, ye)
    wires += '<path class="wire" d="%s"/>' % d
    if n == 'TIM2':
        wires += '<path class="flow" data-s="2" d="%s"/>' % d
S.append(slide(4, 'Le NVIC',
    head('Le NVIC · 1/2', 'Le NVIC : l\'arbitre entre les périphériques et le CPU',
         'voir le chemin d\'une demande d\'interruption, du périphérique jusqu\'au processeur.')
    + '<div class="content"><svg viewBox="0 0 1200 460" width="1200" height="460">'
    '<text x="20" y="22" class="q" font-size="14">Périphériques (ajoutés par ST)</text>'
    '<rect x="400" y="60" width="785" height="330" rx="14" fill="none" stroke="#4a5263" stroke-dasharray="6 6"/>'
    '<text x="1170" y="84" class="q" font-size="14" text-anchor="end">cœur ARM Cortex-M4 (le NVIC et le CPU sont dans le cœur)</text>'
    + wires + ph +
    '<text x="20" y="263" fill="#f2cc60" font-size="13" data-s="1">le compteur déborde → UIF = 1</text>'
    '<text x="300" y="440" class="q" font-size="14" text-anchor="middle">une ligne IRQ par périphérique</text>'
    '<g data-hl="3"><rect class="bx b" x="430" y="110" width="290" height="240" rx="12"/></g>'
    '<text x="575" y="152" text-anchor="middle" font-size="30" font-weight="700">NVIC</text>'
    '<text x="575" y="186" text-anchor="middle" font-size="15">reçoit toutes les lignes IRQ</text>'
    '<text x="575" y="210" text-anchor="middle" font-size="15">vérifie : activée ? assez urgente ?</text>'
    '<text x="575" y="234" text-anchor="middle" font-size="15">choisit la plus urgente</text>'
    '<g data-s="3"><rect class="bx g" x="450" y="258" width="250" height="74" rx="8"/>'
    '<text x="575" y="288" text-anchor="middle" fill="#d4f5dc">TIM2 : Enable = 1</text>'
    '<text x="575" y="314" text-anchor="middle" fill="#d4f5dc">plus urgente que main → oui</text></g>'
    '<path class="wire" d="M720,230 L852,230" marker-end="url(#ah)"/>'
    '<path class="flow" data-s="4" d="M720,230 L852,230" marker-end="url(#ahy)"/>'
    '<text x="790" y="216" text-anchor="middle" class="q" font-size="14" data-s="4">interrompt</text>'
    '<g data-hl="4"><rect class="bx" x="860" y="110" width="300" height="240" rx="12"/></g>'
    '<text x="1010" y="152" text-anchor="middle" font-size="30" font-weight="700">CPU</text>'
    '<text x="1010" y="210" text-anchor="middle" data-s="0" data-e="3">exécute main()</text>'
    '<text x="1010" y="200" text-anchor="middle" data-s="4">arrête main() et exécute l\'ISR :</text>'
    '<text x="1010" y="230" text-anchor="middle" class="mono" fill="#f2cc60" data-s="4">TIM2_IRQHandler</text>'
    '<text x="1010" y="320" text-anchor="middle" class="q" font-size="14">le cœur d\'exécution</text>'
    '</svg></div>'
    + caps(['Plusieurs périphériques peuvent demander une interruption. Chacun a sa propre ligne IRQ vers le NVIC, qui décide qui passe et quand.',
            'Le TIM2 déborde. Le matériel met son flag UIF à 1. Ce flag est dans le périphérique, pas dans le NVIC.',
            'Si l\'interruption est autorisée dans le périphérique (bit UIE à 1), la ligne IRQ du TIM2 s\'active vers le NVIC.',
            'Le NVIC vérifie : cette IRQ est-elle activée chez lui ? Est-elle plus urgente que ce que le CPU fait ?',
            'Si oui, il interrompt le CPU, qui exécute l\'ISR du TIM2. Il faut donc 2 autorisations : dans le périphérique ET dans le NVIC.'])
    + sig('<b>ISR</b> = <i>Interrupt Service Routine</i>, la fonction exécutée pour l\'interruption · '
          '<b>TIM2</b> = timer 2 · <b>UIF / UIE</b> = <i>Update Interrupt Flag / Enable</i> (flag de débordement / son autorisation) · '
          '<b>EXTI</b> = interruptions des broches · <b>UART</b> = liaison série · <b>ADC</b> = convertisseur analogique → numérique · '
          '<b>DMA</b> = copie de mémoire sans le CPU · <b>ST</b> = STMicroelectronics, le fabricant de la puce · <b>ARM</b> = l\'entreprise qui conçoit le cœur')))

# ---------------------------------------------------------------- 3. NVIC 4 états
S.append(slide(5, 'Les 4 états d\'une IRQ',
    head('Le NVIC · 2/2', 'Les 4 informations que le NVIC garde pour chaque IRQ',
         'suivre les 4 états de l\'IRQ du TIM2 (IRQn = 28) pendant une interruption complète.')
    + '<div class="content">'
    '<div class="row34">'
    '<div class="tiles">'
    '<div class="tile" data-hl="1-"><div class="lamp"></div><div class="tn">Enable</div><div class="tv" data-txt="0=0|1=1">0</div>'
    '<div class="tq">Autorisée ? <span class="mono">ISER</span> la met à 1, <span class="mono">ICER</span> la met à 0</div></div>'
    '<div class="tile" data-hl="2"><div class="lamp"></div><div class="tn">Pending</div><div class="tv" data-txt="0=0|2=1|3=0">0</div>'
    '<div class="tq">En attente ? <span class="mono">ISPR</span> / <span class="mono">ICPR</span> (mettre / enlever à la main)</div></div>'
    '<div class="tile" data-hl="3"><div class="lamp"></div><div class="tn">Active</div><div class="tv" data-txt="0=0|3=1|4=0">0</div>'
    '<div class="tq">En cours de traitement ? <span class="mono">IABR</span> (lecture seule)</div></div>'
    '<div class="tile pri"><div class="lamp"></div><div class="tn">Priority</div><div class="tv">5</div>'
    '<div class="tq">Quelle urgence ? <span class="mono">IP[n]</span>, un octet par IRQ. Plus petit = plus urgent</div></div>'
    '</div>'
    '<div class="card v"><div class="ct">Truc pour les noms</div><p><b>S</b>et = mettre à 1, <b>C</b>lear = mettre à 0.</p>'
    '<p><span class="mono">ISER</span> = <i>Interrupt Set-Enable Register</i><br><span class="mono">ICER</span> = <i>Interrupt Clear-Enable Register</i><br>'
    '<span class="mono">ISPR / ICPR</span> = même chose pour Pending<br><span class="mono">IABR</span> = <i>Interrupt Active Bit Register</i><br>'
    '<span class="mono">IP</span> = <i>Interrupt Priority</i></p></div>'
    '</div>'
    '<div class="bottom">'
    '<svg data-s="0" data-e="4" viewBox="0 0 1200 150" width="1200" height="150">'
    '<rect x="0" y="62" width="1200" height="30" rx="6" fill="#1e222b" stroke="#2c323d"/>'
    '<text x="16" y="83" font-size="15">main()</text>'
    '<g data-s="2"><line x1="500" y1="40" x2="500" y2="110" stroke="#f2cc60" stroke-width="2" stroke-dasharray="4 4"/>'
    '<text x="500" y="130" text-anchor="middle" fill="#f2cc60" font-size="14">débordement du TIM2</text></g>'
    '<g data-s="3"><rect x="520" y="62" width="300" height="30" fill="#0f1115"/>'
    '<rect x="520" y="14" width="300" height="34" rx="6" fill="#2a2412" stroke="#f2cc60"/>'
    '<text x="670" y="37" text-anchor="middle" fill="#f6e3a8" font-size="15">ISR du TIM2 (Active = 1)</text>'
    '<path d="M520,62 L520,48 M820,48 L820,62" stroke="#f2cc60" stroke-width="2"/></g>'
    '<text x="840" y="130" class="q" font-size="14" data-s="4">retour : main() reprend</text>'
    '</svg>'
    '<div class="mcq" data-s="5"><div class="qq">Enable = 1, Pending = 1, Active = 0. Que va-t-il se passer ?</div>'
    '<div class="opts"><button class="opt" data-ok>L\'ISR démarre dès que cette IRQ est la plus urgente en attente</button>'
    '<button class="opt">Rien : il faut aussi mettre Active à 1 dans le code</button>'
    '<button class="opt">La demande est perdue, il faudra attendre le prochain débordement</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : Pending = 1 veut dire « demande en attente », Enable = 1 veut dire « autorisée ». Le NVIC lance l\'ISR dès qu\'aucune interruption plus urgente n\'est en cours ; c\'est le matériel qui met Active à 1, jamais ton code (IABR est en lecture seule).</div></div>'
    '</div></div>'
    + caps(['Pour chaque IRQ, le NVIC garde 4 informations. Ici, l\'IRQ du TIM2 est au repos : tout est à 0.',
            'Le programme active l\'IRQ dans le NVIC : écrire 1 dans ISER. (En HAL : HAL_NVIC_EnableIRQ.)',
            'Le TIM2 déborde : l\'IRQ passe en attente, Pending = 1. Elle attend que le CPU puisse la servir.',
            'Le CPU accepte : Pending retombe à 0 et Active passe à 1 pendant toute l\'exécution de l\'ISR.',
            'Fin de l\'ISR : Active revient à 0 et main() reprend. Enable reste à 1 pour la prochaine fois.',
            'À toi : réponds à la question.'])
    + sig('<b>ISER, ICER, ISPR, ICPR, IABR, IP</b> : les registres du NVIC (voir l\'encadré « Truc pour les noms ») · '
          '<b>HAL</b> = <i>Hardware Abstraction Layer</i>, la bibliothèque de fonctions de ST')))

# ---------------------------------------------------------------- 4. Les 6 étapes
stations = ['Requête', 'Fin de l\'instruction', 'Empilement', 'Lecture du vecteur', 'Exécution de l\'ISR', 'Dépilement']
tl = '<line x1="100" y1="30" x2="1100" y2="30" stroke="#2c323d" stroke-width="3"/>'
for i, n in enumerate(stations, 1):
    cx = 100 + 200 * (i - 1)
    tl += ('<circle cx="%d" cy="30" r="20" fill="#171a21" stroke="#3a4250" stroke-width="2"/>'
           '<circle data-s="%d" cx="%d" cy="30" r="20" fill="#13261a" stroke="#2f6b3f" stroke-width="2"/>'
           '<circle data-s="%d" data-e="%d" cx="%d" cy="30" r="25" fill="none" stroke="#f2cc60" stroke-width="3"/>'
           '<text x="%d" y="36" text-anchor="middle" font-weight="700">%d</text>'
           '<text x="%d" y="78" text-anchor="middle" font-size="15">%s</text>' % (cx, i, cx, i, i, cx, cx, i, cx, n))
code = [('', 'main:'), ('0x08000040', 'ADDS R0, R0, #1'), ('0x08000042', 'LSLS R1, R0, #2'),
        ('0x08000044', 'STR  R1, [R2]'), ('0x08000046', 'B    main'), ('', ''),
        ('0x08000200', 'TIM2_IRQHandler:'), ('', '  efface le flag UIF'), ('', '  lève tick_flag = 1'), ('', '  BX   LR')]
codeh = ''.join('<div class="cl%s"><span class="ad">%s</span>%s</div>' % (' isr' if k >= 6 else '', a, c) for k, (a, c) in enumerate(code))
stack = ['xPSR', 'PC = 0x08000046', 'LR = 0x08000123', 'R12', 'R3', 'R2', 'R1', 'R0']
stackh = ''.join('<div class="sc">%s</div>' % x for x in stack)
rows = [('Mode', '0=Thread|4=Handler|6=Thread', '4,6'), ('SP', '0=0x20000400 (MSP)|3=0x200003E0|6=0x20000400', '3,6'),
        ('PC', '0=0x08000044|4=0x08000200|5=0x08000206|6=0x08000046', '4-6'),
        ('LR', '0=0x08000123|4=0xFFFFFFF9 (EXC_RETURN)|6=0x08000123', '4,6'),
        ('IPSR', '0=0|4=44 (TIM2)|6=0', '4,6'), ('Pending (TIM2)', '0=0|1=1|4=0', '1,4'), ('Active (TIM2)', '0=0|4=1|6=0', '4,6')]
rowsh = ''.join('<tr data-hl="%s"><td>%s</td><td class="mono" data-txt="%s"></td></tr>' % (h, n, t) for n, t, h in rows)
S.append(slide(6, 'Les 6 étapes',
    head('Les 6 étapes', 'Le film d\'une interruption, en 6 étapes',
         'voir ce qui change dans le CPU, la pile et le code à chaque étape d\'une interruption du TIM2.')
    + '<div class="content"><svg viewBox="0 0 1200 92" width="1200" height="92">' + tl + '</svg>'
    '<div class="three">'
    '<div class="panel"><div class="pt">Code en Flash</div><div class="code">' + codeh +
    '<div class="pc" data-pos="0=0,0|4=0,78|5=0,156|6=0,26">PC →</div></div></div>'
    '<div class="panel"><div class="pt">Pile en RAM (ici le MSP)</div>'
    '<div class="stk"><div class="sc old">déjà occupé (données de main)</div>'
    '<div data-s="3" data-e="5">' + stackh + '</div>'
    '<div class="note" data-s="0" data-e="2">SP = 0x20000400 : rien d\'empilé pour l\'instant.</div>'
    '<div class="note" data-s="6">Les 8 registres ont été remis dans le CPU : SP revient à 0x20000400.</div></div></div>'
    '<div class="panel"><div class="pt">État du CPU et du NVIC</div><table class="st">' + rowsh + '</table></div>'
    '</div></div>'
    + caps(['main() s\'exécute en mode Thread. Regarde les 3 panneaux : le code, la pile et les registres du CPU.',
            'Requête : le TIM2 déborde, le NVIC met l\'IRQ en attente (Pending = 1).',
            'Le CPU termine l\'instruction en cours (le STR à 0x08000044). Il ne coupe pas une instruction au milieu.',
            'Empilement : le matériel copie 8 registres sur la pile (32 octets). SP descend de 0x20 : 0x20000400 → 0x200003E0. Le PC empilé est l\'adresse de retour (instruction suivante).',
            'Lecture du vecteur : le CPU lit l\'adresse de l\'ISR dans la table des vecteurs et la met dans PC. Il passe en mode Handler, met EXC_RETURN dans LR et le numéro 44 dans IPSR. (En vrai, les étapes 3 et 4 se font en même temps.)',
            'L\'ISR s\'exécute comme une fonction C normale : elle efface le flag UIF, lève un flag pour main, puis finit par BX LR.',
            'Dépilement : BX LR avec EXC_RETURN fait remettre les 8 registres. PC = 0x08000046 : main() reprend juste après le STR, comme si rien ne s\'était passé.'])
    + sig('<b>SP</b> = <i>Stack Pointer</i>, pointeur de pile (R13) · <b>LR</b> = <i>Link Register</i>, adresse de retour (R14) · '
          '<b>PC</b> = <i>Program Counter</i>, adresse de l\'instruction en cours (R15) · <b>xPSR</b> = <i>Program Status Register</i>, registre d\'état (flags et numéro d\'exception) · '
          '<b>RAM</b> = mémoire vive')))

# ---------------------------------------------------------------- 5. Table des vecteurs
vrows = [('0', '—', '0x00', 'SP initial (_estack)', '1'), ('1', '−15', '0x04', 'Reset_Handler', '1'),
         ('2', '−14', '0x08', 'NMI_Handler', ''), ('3', '−13', '0x0C', 'HardFault_Handler', ''),
         ('…', '…', '0x10 à 0x38', 'autres exceptions du cœur', 'gap'), ('15', '−1', '0x3C', 'SysTick_Handler', '2'),
         ('16', '0', '0x40', 'WWDG_IRQHandler', ''), ('17', '1', '0x44', 'PVD_IRQHandler', ''),
         ('…', '…', '…', '…', 'gap'), ('22', '6', '0x58', 'EXTI0_IRQHandler', ''),
         ('…', '…', '…', '…', 'gap'), ('44', '28', '0xB0', 'TIM2_IRQHandler', '3-4')]
vt = ('<text x="35" y="30" text-anchor="middle" class="q" font-size="13">case</text>'
      '<text x="100" y="30" text-anchor="middle" class="q" font-size="13">IRQn</text>'
      '<text x="185" y="30" text-anchor="middle" class="q" font-size="13">adresse</text>'
      '<text x="390" y="30" text-anchor="middle" class="q" font-size="13">contenu = adresse de…</text>')
for k, (c, q, a, n, h) in enumerate(vrows):
    y = 40 + k * 32
    gap = h == 'gap'
    hl = '' if gap or not h else ' data-hl="%s"' % h
    vt += ('<g%s><rect class="bx%s" x="240" y="%d" width="300" height="29" rx="4"/>'
           '<text x="35" y="%d" text-anchor="middle" class="q">%s</text><text x="100" y="%d" text-anchor="middle" class="q">%s</text>'
           '<text x="185" y="%d" text-anchor="middle" class="mono" font-size="14">%s</text>'
           '<text x="252" y="%d" class="%s" font-size="14">%s</text></g>'
           % (hl, ' gap' if gap else '', y, y + 20, c, y + 20, q, y + 20, a, y + 20, 'q' if gap else 'mono', n))
vt += ('<path d="M552,42 q10,0 10,10 v76 q0,10 10,10 q-10,0 -10,10 v76 q0,10 -10,10" fill="none" stroke="#6b4f99" stroke-width="2"/>'
       '<text x="580" y="134" fill="#d6cbf3" font-size="14">16 cases du</text><text x="580" y="152" fill="#d6cbf3" font-size="14">cœur ARM</text>'
       '<text x="580" y="170" class="q" font-size="13">(IRQn &lt; 0)</text>'
       '<path d="M552,234 q10,0 10,10 v84 q0,10 10,10 q-10,0 -10,10 v84 q0,10 -10,10" fill="none" stroke="#3d6a9c" stroke-width="2"/>'
       '<text x="580" y="334" fill="#cfe3f7" font-size="14">périphériques</text><text x="580" y="352" fill="#cfe3f7" font-size="14">de ST</text>'
       '<text x="580" y="370" class="q" font-size="13">(IRQn ≥ 0)</text>'
       '<path data-s="4" d="M540,406 C600,406 620,380 698,380" fill="none" stroke="#f2cc60" stroke-width="2.5" marker-end="url(#ahy)"/>')
S.append(slide(4, 'La table des vecteurs',
    head('La table des vecteurs · 1/2', 'Comment le CPU trouve la bonne ISR tout seul',
         'lire la table des vecteurs et calculer l\'adresse du vecteur de n\'importe quelle IRQ.')
    + '<div class="content split"><svg viewBox="0 0 700 440" width="700" height="440">' + vt + '</svg>'
    '<div class="right">'
    '<div class="formula">adresse du vecteur = 4 × (16 + IRQn)</div>'
    '<div class="card" data-s="0" data-e="0"><div class="ct">L\'idée</div><p>Comme une liste de numéros d\'urgence sur le frigo : en cas de feu, tu lis la ligne « pompiers » sans chercher.</p>'
    '<p>En C, c\'est un <b>tableau de pointeurs de fonctions</b> rangé à l\'adresse 0 (début de la Flash). Chaque case fait 4 octets.</p></div>'
    '<div class="card b" data-s="1" data-e="1"><div class="ct">Au reset</div><p>Le CPU lit la case 0 → SP initial, puis la case 1 → adresse de <span class="mono">Reset_Handler</span>, qu\'il met dans PC. La case 0 n\'est pas une fonction.</p></div>'
    '<div class="calc" data-s="2"><b>SysTick</b> : IRQn = −1<br>4 × (16 + (−1)) = 4 × 15 = 60 = <b>0x3C</b></div>'
    '<div class="calc" data-s="3"><b>TIM2</b> : IRQn = 28<br>4 × (16 + 28) = 4 × 44 = 176 = <b>0xB0</b></div>'
    '<div class="flash" data-s="4"><div class="pt">Flash, à 0x08000200</div><div class="mono">TIM2_IRQHandler:<br>&nbsp;&nbsp;…code de l\'ISR…<br>&nbsp;&nbsp;BX LR</div>'
    '<p>La case 0xB0 contient <span class="mono">0x08000201</span> : l\'adresse de l\'ISR (le bit 0 à 1 indique du code Thumb). Le CPU la charge dans PC.</p></div>'
    '</div></div>'
    + caps(['Les 16 premières cases sont réservées au cœur ARM (reset, fautes, SysTick). Les interruptions des périphériques de ST viennent après.',
            'Au démarrage, le CPU lit lui-même les cases 0 et 1 : la valeur initiale de SP, puis l\'adresse du code de démarrage.',
            'SysTick : IRQn = −1, donc case 15, donc adresse 4 × 15 = 0x3C. C\'est la réponse de la Q5 de l\'examen.',
            'TIM2 : IRQn = 28. On saute les 16 cases du cœur, puis 4 octets par case : 4 × 44 = 0xB0.',
            'La case contient l\'adresse de l\'ISR, pas son code. Le CPU met cette adresse dans PC et l\'ISR démarre.'])
    + sig('<b>NMI</b> = <i>Non-Maskable Interrupt</i>, interruption qu\'on ne peut pas bloquer · <b>WWDG</b> = <i>Window WatchDoG</i>, chien de garde · '
          '<b>PVD</b> = <i>Programmable Voltage Detector</i>, détecteur de tension · <b>Thumb</b> : le jeu d\'instructions 16/32 bits du Cortex-M')))

# ---------------------------------------------------------------- 6. Deux numérotations
def X(n):
    return 40 + n * 25
rul = ('<rect x="%d" y="50" width="%d" height="112" rx="6" fill="#1a1626"/>' % (X(0) - 12, X(15) - X(0) + 24) +
       '<rect x="%d" y="50" width="%d" height="112" rx="6" fill="#121a26"/>' % (X(16) - 12, X(44) - X(16) + 24) +
       '<line x1="%d" y1="76" x2="%d" y2="76" stroke="#6b7280" stroke-width="2"/>' % (X(0), X(44)) +
       '<line x1="%d" y1="148" x2="%d" y2="148" stroke="#6b7280" stroke-width="2"/>' % (X(0), X(44)))
lab = {0, 8, 15, 16, 22, 28, 36, 44}
for n in range(45):
    rul += '<line x1="%d" y1="70" x2="%d" y2="82" stroke="#6b7280"/><line x1="%d" y1="142" x2="%d" y2="154" stroke="#6b7280"/>' % (X(n), X(n), X(n), X(n))
    if n in lab:
        rul += '<text x="%d" y="102" text-anchor="middle" font-size="14" class="mono">%d</text>' % (X(n), n)
        rul += '<text x="%d" y="132" text-anchor="middle" font-size="14" class="mono" fill="#d6cbf3">%s</text>' % (X(n), str(n - 16).replace('-', '−'))
marks = [(1, 'Reset', '', 'middle'), (15, 'SysTick', '1', 'end'), (16, 'WWDG', '', 'start'), (22, 'EXTI0', '4', 'middle'), (44, 'TIM2', '2', 'middle')]
for n, name, h, anc in marks:
    dx = -6 if anc == 'end' else (6 if anc == 'start' else 0)
    rul += ('<g%s class="mk"><line x1="%d" y1="44" x2="%d" y2="160" stroke-width="2"/>'
            '<text x="%d" y="38" text-anchor="%s" font-size="14">%s</text></g>'
            % (' data-hl="%s"' % h if h else '', X(n), X(n), X(n) + dx, anc, name))
rul += ('<text x="40" y="14" fill="#cfe3f7" font-size="14">en haut : numéro d\'exception = numéro de la case = valeur écrite dans IPSR</text>'
        '<text x="40" y="200" fill="#d6cbf3" font-size="14">en bas : IRQn, le numéro du code C (CMSIS) = numéro d\'exception − 16</text>'
        '<text x="%d" y="180" text-anchor="middle" class="q" font-size="13">exceptions du cœur</text>' % ((X(0) + X(15)) // 2) +
        '<text x="%d" y="180" text-anchor="middle" class="q" font-size="13">interruptions des périphériques</text>' % ((X(16) + X(44)) // 2))
S.append(slide(4, 'IRQn et IPSR',
    head('La table des vecteurs · 2/2', 'Deux numérotations décalées de 16',
         'passer sans erreur de l\'IRQn au numéro de case, à l\'adresse du vecteur et à la valeur d\'IPSR.')
    + '<div class="content"><svg viewBox="0 0 1200 210" width="1200" height="210">' + rul + '</svg>'
    '<div class="cols2 low">'
    '<div data-s="3"><div class="pt">Le registre xPSR pendant l\'ISR du TIM2</div>'
    '<svg viewBox="0 0 580 110" width="580" height="110">'
    '<rect x="0" y="20" width="170" height="44" class="bx"/><text x="85" y="48" text-anchor="middle" font-size="14">N Z C V Q (flags)</text>'
    '<rect x="170" y="20" width="220" height="44" class="bx"/><text x="280" y="48" text-anchor="middle" class="q" font-size="14">autres champs</text>'
    '<rect x="390" y="20" width="180" height="44" class="bx y"/><text x="480" y="48" text-anchor="middle" fill="#f6e3a8" font-size="15">IPSR = 44</text>'
    '<text x="0" y="14" class="q" font-size="12">bit 31</text><text x="570" y="14" text-anchor="end" class="q" font-size="12">bits 8 à 0</text>'
    '<text x="0" y="92" font-size="14">En mode Thread (main), IPSR = 0. Dans l\'ISR du TIM2, IPSR = 16 + 28 = 44.</text>'
    '</svg></div>'
    '<div data-s="4"><div class="fill"><div class="qq">IRQn = 6 (EXTI0). Adresse du vecteur ?</div>'
    '<input data-ans="0x58" placeholder="hexadécimal ou décimal"><button class="chk">Vérifier</button><button class="rst">Recommencer</button>'
    '<span class="sol">Réponse : 0x58</span>'
    '<div class="why">Explication : case = 16 + 6 = 22, et chaque case fait 4 octets : 4 × 22 = 88 = 0x58. Pendant l\'ISR, IPSR vaudra 22.</div></div></div>'
    '</div></div>'
    + caps(['Deux règles alignées : en haut le numéro de case (0 à 44), en bas l\'IRQn. Les 16 cases du cœur ont un IRQn négatif.',
            'SysTick : case 15 en haut, IRQn = −1 en bas. 15 = 16 + (−1).',
            'TIM2 : IRQn = 28 dans le code C, case 44 dans la table. L\'adresse est 4 × 44 = 0xB0.',
            'Pendant une ISR, le CPU écrit le numéro de case dans le champ IPSR de xPSR. C\'est comme ça qu\'une ISR partagée sait qui l\'a appelée.',
            'À toi : calcule l\'adresse du vecteur de l\'EXTI0. (Le nom TIM2_IRQHandler est déjà écrit dans la table du fichier de démarrage ; une fonction C du même nom y prend sa place.)'])
    + sig('<b>CMSIS</b> = <i>Cortex Microcontroller Software Interface Standard</i>, la bibliothèque standard d\'ARM qui définit les IRQn (<span class="mono">TIM2_IRQn = 28</span>) · '
          '<b>N Z C V Q</b> = flags Négatif, Zéro, Carry (retenue), oVerflow (débordement), saturation')))

# ---------------------------------------------------------------- 7. Empilement
regs = [('xPSR', '0x21000000'), ('PC', '0x08000046'), ('LR', '0x08000123'), ('R12', '0x0000002A'),
        ('R3', '0x00000000'), ('R2', '0x40000000'), ('R1', '0x00000014'), ('R0', '0x00000005')]
addrs = ['0x200003FC', '0x200003F8', '0x200003F4', '0x200003F0', '0x200003EC', '0x200003E8', '0x200003E4', '0x200003E0']
offs = ['SP + 28', 'SP + 24', 'SP + 20', 'SP + 16', 'SP + 12', 'SP + 8', 'SP + 4', 'SP + 0']
e = ('<text x="20" y="18" class="q" font-size="14">Registres du CPU (au moment de l\'interruption)</text>'
     '<text x="420" y="18" class="q" font-size="14">Pile en RAM (adresses hautes en haut)</text>'
     '<text x="712" y="18" class="q" font-size="14">adresse</text>'
     '<text x="1060" y="18" class="q" font-size="14" data-s="4">décalage</text>'
     '<rect x="420" y="30" width="280" height="34" rx="4" fill="#1e222b" stroke="#2c323d"/>'
     '<text x="432" y="52" class="q" font-size="14">déjà occupé (données de main)</text>'
     '<text x="712" y="52" class="mono" font-size="14">0x20000400</text>'
     '<rect x="420" y="408" width="280" height="34" rx="4" fill="none" stroke="#2c323d" stroke-dasharray="4 4"/>'
     '<text x="432" y="430" class="q" font-size="14">libre</text><text x="712" y="430" class="mono q" font-size="14">0x200003DC</text>')
for k, ((n, v), a, o) in enumerate(zip(regs, addrs, offs)):
    y = 72 + k * 42
    st = 2 if k < 3 else 3
    hlo = ' data-hl="4"' if n in ('PC', 'LR') else ''
    e += ('<g data-hl="%d"><rect class="bx" x="20" y="%d" width="260" height="34" rx="4"/>'
          '<text x="32" y="%d" font-weight="600">%s</text><text x="268" y="%d" text-anchor="end" class="mono" font-size="14">%s</text></g>'
          % (st, y, y + 23, n, y + 23, v))
    e += '<rect data-s="1" x="420" y="%d" width="280" height="34" rx="4" fill="none" stroke="#4a5263" stroke-dasharray="5 4"/>' % y
    e += ('<g data-s="%d"%s><rect class="bx g" x="420" y="%d" width="280" height="34" rx="4"/>'
          '<text x="432" y="%d" font-weight="600" fill="#d4f5dc">%s</text><text x="688" y="%d" text-anchor="end" class="mono" font-size="14" fill="#d4f5dc">%s</text></g>'
          % (st, hlo, y, y + 23, n, y + 23, v))
    e += '<path data-s="%d" data-e="%d" d="M284,%d L414,%d" class="flowg" marker-end="url(#ahg)"/>' % (st, st, y + 17, y + 17)
    e += '<text x="712" y="%d" class="mono" font-size="14">%s</text>' % (y + 23, a)
    e += '<text x="1060" y="%d" class="mono" font-size="15" data-s="4" fill="%s">%s</text>' % (y + 23, '#f6e3a8' if n in ('PC', 'LR') else '#e3e6eb', o)
e += ('<g data-pos="0=0,0|1=0,336"><path d="M900,47 L832,47" stroke="#6cb6ff" stroke-width="3" marker-end="url(#ahb)"/>'
      '<text x="910" y="53" fill="#6cb6ff" font-weight="700">SP</text>'
      '<text x="944" y="53" class="mono" fill="#cfe3f7" font-size="15" data-txt="0=0x20000400|1=0x200003E0">0x20000400</text></g>')
S.append(slide(4, 'L\'empilement',
    head('L\'empilement · 1/2', 'L\'empilement automatique, mot par mot',
         'dessiner la pile après l\'empilement : nouvelle valeur de SP et adresse de chacun des 8 registres.')
    + '<div class="content"><svg viewBox="0 0 1200 450" width="1200" height="450">' + e + '</svg></div>'
    + caps(['Avant : SP = 0x20000400 pointe sur le dernier mot occupé. La pile est « full descending » : elle grandit vers les adresses basses.',
            'Le matériel descend SP de 32 octets d\'un coup (8 mots de 4 octets) : 0x20000400 − 0x20 = 0x200003E0.',
            'Il range en haut les registres spéciaux : xPSR, puis PC (l\'adresse de retour), puis LR.',
            'Puis R12, R3, R2, R1, R0. Même ordre qu\'un PUSH : le plus petit numéro va à l\'adresse la plus basse, donc R0 est à SP + 0.',
            'À retenir pour l\'examen : R0 à SP+0, R12 à SP+16, LR à SP+20, PC à SP+24, xPSR à SP+28.'])))

# ---------------------------------------------------------------- 8. Pourquoi ces 8
grid = [('R0', 'a'), ('R1', 'a'), ('R2', 'a'), ('R3', 'a'), ('R4', 'b'), ('R5', 'b'), ('R6', 'b'), ('R7', 'b'),
        ('R8', 'b'), ('R9', 'b'), ('R10', 'b'), ('R11', 'b'), ('R12', 'a'), ('SP (R13)', 'c'), ('LR (R14)', 'a'), ('PC (R15)', 'a')]
gh = ''.join('<div class="rg %s" data-hl="%s">%s</div>' % ('ga' if g == 'a' else ('gb' if g == 'b' else 'gc'),
                                                           '1' if g == 'a' else ('2' if g == 'b' else '9'), n) for n, g in grid)
gh += '<div class="rg ga wide" data-hl="1">xPSR (registre d\'état)</div>'
S.append(slide(4, 'Pourquoi ces 8 registres',
    head('L\'empilement · 2/2', 'Pourquoi ces 8 registres, et pas les autres ?',
         'savoir qui sauvegarde quoi (matériel ou ISR) et ce que change la FPU.')
    + '<div class="content split2"><div><div class="pt">Les registres du CPU</div><div class="rgrid">' + gh + '</div>'
    '<div class="legend"><span class="lg ga">sauvés par le matériel</span><span class="lg gb">sauvés par l\'ISR si elle les utilise</span><span class="lg gc">SP change de valeur, il n\'est pas empilé</span></div></div>'
    '<div class="right">'
    '<div class="card g" data-s="1" data-e="3"><div class="ct">R0-R3, R12, LR, PC, xPSR : le matériel</div><p>Selon l\'AAPCS, une fonction C a le droit d\'écraser R0-R3 et R12 (<i>caller-saved</i>). Comme une ISR est une fonction C, le matériel les sauve avant, avec PC, LR et xPSR.</p></div>'
    '<div class="card b" data-s="2" data-e="3"><div class="ct">R4-R11 : l\'ISR elle-même</div><p>Une fonction doit rendre R4-R11 intacts (<i>callee-saved</i>). En C, le compilateur ajoute le PUSH / POP. En assembleur, c\'est à toi de le faire.</p></div>'
    '<div data-s="3" data-e="3"><div class="pt">Avec la FPU (bit FPCA = 1) : trame étendue</div>'
    '<svg viewBox="0 0 560 110" width="560" height="110">'
    '<rect x="0" y="10" width="120" height="32" class="bx g"/><text x="60" y="31" text-anchor="middle" font-size="13" fill="#d4f5dc">8 mots</text>'
    '<text x="130" y="31" font-size="14">sans FPU : 32 octets</text>'
    '<rect x="0" y="60" width="120" height="32" class="bx g"/><text x="60" y="81" text-anchor="middle" font-size="13" fill="#d4f5dc">8 mots</text>'
    '<rect x="120" y="60" width="240" height="32" class="bx v"/><text x="240" y="81" text-anchor="middle" font-size="13" fill="#e4dafa">S0-S15 + FPSCR + 1 réservé</text>'
    '<text x="370" y="81" font-size="14">26 mots : 104 octets</text></svg>'
    '<p class="small">Les 8 registres de base gardent les mêmes décalages (PC toujours à SP+24). Avec le <i>lazy stacking</i>, S0-S15 ne sont vraiment écrits que si l\'ISR utilise la FPU.</p></div>'
    '<div class="mcq" data-s="4"><div class="qq">Une ISR écrite en assembleur utilise R4 et R5. Que doit-elle faire ?</div>'
    '<div class="opts"><button class="opt" data-ok>PUSH {R4, R5} au début et POP {R4, R5} à la fin</button>'
    '<button class="opt">Rien : le matériel les a déjà empilés</button>'
    '<button class="opt">Les remettre à 0 avant BX LR</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : le matériel n\'empile que R0-R3, R12, LR, PC et xPSR. R4-R11 appartiennent au programme interrompu : l\'ISR doit les rendre intacts, donc les sauvegarder elle-même si elle les modifie.</div></div>'
    '</div></div>'
    + caps(['Le CPU a 16 registres plus xPSR. Seulement 8 sont empilés par le matériel. Pourquoi ceux-là ?',
            'Les registres qu\'une fonction C a le droit d\'écraser sont sauvés par le matériel : l\'ISR peut donc être une simple fonction C.',
            'Les autres (R4-R11) doivent être préservés par celui qui les modifie : l\'ISR.',
            'Si le programme interrompu utilisait la FPU, la trame grossit : 26 mots au lieu de 8.',
            'À toi : réponds à la question.'])
    + sig('<b>AAPCS</b> = <i>ARM Architecture Procedure Call Standard</i>, la convention d\'appel des fonctions · '
          '<b>FPCA</b> = <i>Floating-Point Context Active</i>, bit qui dit que la FPU a servi · '
          '<b>FPSCR</b> = <i>Floating-Point Status and Control Register</i>, registre d\'état de la FPU · <b>S0-S15</b> : registres de la FPU')))

# ---------------------------------------------------------------- 9. Modes et piles
m = ('<g data-hl="0-3,5"><rect class="bx" x="30" y="40" width="320" height="110" rx="12"/></g>'
     '<text x="190" y="80" text-anchor="middle" font-size="20" font-weight="700">Mode Thread</text>'
     '<text x="190" y="108" text-anchor="middle" class="q">main() et ses fonctions</text>'
     '<text x="190" y="132" text-anchor="middle" class="q" font-size="13">privilégié ou non (bit nPRIV)</text>'
     '<g data-hl="4"><rect class="bx" x="30" y="300" width="320" height="110" rx="12"/></g>'
     '<text x="190" y="340" text-anchor="middle" font-size="20" font-weight="700">Mode Handler</text>'
     '<text x="190" y="368" text-anchor="middle" class="q">les ISR, toujours</text>'
     '<text x="190" y="392" text-anchor="middle" class="q" font-size="13">toujours privilégié</text>'
     '<g data-s="3" data-e="4"><path d="M150,152 L150,292" stroke="#f2cc60" stroke-width="3" marker-end="url(#ahy)"/>'
     '<text x="140" y="228" text-anchor="end" fill="#f2cc60" font-size="14">interruption</text></g>'
     '<g data-s="5"><path d="M230,298 L230,158" stroke="#7ee787" stroke-width="3" marker-end="url(#ahg)"/>'
     '<text x="240" y="228" fill="#7ee787" font-size="14">BX LR : retour</text></g>'
     '<text x="420" y="176" class="q" font-size="14">registre CONTROL</text>')
for i, (b, n, v) in enumerate([('bit 2', 'FPCA', '0'), ('bit 1', 'SPSEL', None), ('bit 0', 'nPRIV', '0')]):
    x = 420 + i * 92
    hl = ' data-hl="1-2"' if n == 'SPSEL' else ''
    m += ('<g%s><rect class="bx" x="%d" y="186" width="88" height="64" rx="6"/></g>'
          '<text x="%d" y="203" text-anchor="middle" class="q" font-size="12">%s</text>'
          '<text x="%d" y="222" text-anchor="middle" font-size="14" font-weight="600">%s</text>' % (hl, x, x + 44, b, x + 44, n))
    if v is None:
        m += '<text x="%d" y="243" text-anchor="middle" class="mono" fill="#f2cc60" data-txt="0=0|2=1">0</text>' % (x + 44)
    else:
        m += '<text x="%d" y="243" text-anchor="middle" class="mono">%s</text>' % (x + 44, v)
m += ('<text x="420" y="278" font-size="14">SPSEL : 0 → MSP, 1 → PSP (en Thread seulement)</text>'
      '<text x="420" y="300" font-size="14">FPCA : 1 si la FPU est utilisée</text>'
      '<text x="420" y="322" font-size="14">nPRIV : 1 = Thread non privilégié</text>'
      '<text x="420" y="346" class="mono q" font-size="13">MRS R0, CONTROL (lire) · MSR CONTROL, R0 (écrire)</text>'
      '<text x="895" y="32" text-anchor="middle" font-weight="700">pile MSP</text>'
      '<text x="1085" y="32" text-anchor="middle" font-weight="700">pile PSP</text>'
      '<rect x="820" y="40" width="150" height="380" rx="8" fill="#141821" stroke="#2c323d"/>'
      '<rect x="1010" y="40" width="150" height="380" rx="8" fill="#141821" stroke="#2c323d"/>'
      '<rect x="820" y="40" width="150" height="60" rx="8" fill="#1e222b"/><text x="895" y="75" text-anchor="middle" class="q" font-size="13">déjà là</text>'
      '<rect x="1010" y="40" width="150" height="60" rx="8" fill="#1e222b"/><text x="1085" y="75" text-anchor="middle" class="q" font-size="13">déjà là</text>'
      '<g data-s="3" data-e="4"><rect class="bx g" x="1016" y="104" width="138" height="88" rx="6"/>'
      '<text x="1085" y="140" text-anchor="middle" fill="#d4f5dc" font-size="14">8 mots empilés</text>'
      '<text x="1085" y="162" text-anchor="middle" fill="#d4f5dc" font-size="13">(32 octets)</text></g>'
      '<g data-s="4" data-e="4"><rect class="bx v" x="826" y="104" width="138" height="56" rx="6"/>'
      '<text x="895" y="137" text-anchor="middle" fill="#e4dafa" font-size="13">PUSH de l\'ISR</text></g>'
      '<path class="wire" data-hl="1" d="M350,75 L812,75" marker-end="url(#ah)"/>'
      '<text x="560" y="96" class="q" font-size="13">Thread, SPSEL = 0</text>'
      '<path class="wire" data-hl="2-3,5" d="M350,105 C470,105 500,14 640,14 L1085,14 L1085,32"/>'
      '<text x="660" y="32" class="q" font-size="13">Thread, SPSEL = 1</text>'
      '<path class="wire" data-hl="4" d="M350,390 L812,390" marker-end="url(#ah)"/>'
      '<text x="600" y="380" class="q" font-size="13" text-anchor="middle">Handler : toujours le MSP</text>')
S.append(slide(5, 'Modes et piles',
    head('Modes et piles', 'Modes Thread / Handler, piles MSP / PSP, registre CONTROL',
         'dire, pour un état donné, sur quelle pile se fait l\'empilement et quelle pile utilise l\'ISR.')
    + '<div class="content"><svg viewBox="0 0 1200 440" width="1200" height="440">' + m + '</svg></div>'
    + caps(['Deux modes (Thread pour main, Handler pour les ISR) et deux pointeurs de pile (MSP, PSP). En assembleur, « SP » désigne celui qui est actif.',
            'Après le reset : mode Thread et SPSEL = 0, donc le programme utilise le MSP.',
            'Si on met SPSEL = 1 (souvent un système d\'exploitation, avec une pile par tâche), le mode Thread utilise le PSP.',
            'Une interruption arrive : l\'empilement automatique se fait sur la pile du programme interrompu, ici le PSP.',
            'Dans l\'ISR (mode Handler), c\'est toujours le MSP : un PUSH dans l\'ISR va sur le MSP, même si l\'empilement s\'est fait sur le PSP.',
            'Au retour, le CPU dépile depuis la pile où il avait empilé (le PSP) et revient en Thread.'])
    + sig('<b>CONTROL</b> : registre spécial qui choisit la pile et le niveau de privilège · <b>SPSEL</b> = <i>Stack Pointer SELect</i> · '
          '<b>nPRIV</b> = <i>not PRIVileged</i> · <b>MRS / MSR</b> : instructions pour lire / écrire un registre spécial')))

# ---------------------------------------------------------------- 10. EXC_RETURN
bits = '1111 1101'.replace(' ', '')
bh = '<text x="20" y="18" class="q" font-size="14">dernier octet de 0xFFFFFFFD = 0xFD</text>'
for i, b in enumerate(bits):
    x = 20 + i * 62
    bitn = 7 - i
    hl = ' data-hl="3-"' if bitn in (2, 3, 4) else ''
    bh += ('<g%s><rect class="bx" x="%d" y="30" width="56" height="48" rx="6"/></g>'
           '<text x="%d" y="62" text-anchor="middle" class="mono" font-size="20">%s</text>'
           '<text x="%d" y="96" text-anchor="middle" class="q" font-size="12">bit %d</text>' % (hl, x, x + 28, b, x + 28, bitn))
bh += ('<path d="M234,100 L234,118 L90,118" stroke="#8a7430" fill="none"/><text x="20" y="138" font-size="14" fill="#f6e3a8">bit 4 = 1 : pas de FPU (0 → E au lieu de F)</text>'
       '<path d="M296,100 L296,150 L90,150" stroke="#8a7430" fill="none"/><text x="20" y="166" font-size="14" fill="#f6e3a8">bit 3 = 1 : retour en mode Thread</text>'
       '<path d="M358,100 L358,180 L90,180" stroke="#8a7430" fill="none" opacity="0"/><text x="20" y="194" font-size="14" fill="#f6e3a8">bit 2 = 1 : pile PSP (0 = MSP)</text>')
S.append(slide(5, 'EXC_RETURN',
    head('EXC_RETURN', 'Comment le CPU sait qu\'il revient d\'une interruption',
         'donner la valeur de LR au début d\'une ISR et expliquer ce que fait BX LR avec cette valeur.')
    + '<div class="content split3">'
    '<div>'
    '<div class="card"><div class="ct">Retour de fonction (intra)</div>'
    '<p data-s="1"><span class="mono">BL foo</span> → LR = adresse de retour (ex. 0x08000047)</p>'
    '<p data-s="1"><span class="mono">BX LR</span> à la fin de foo → saut à cette adresse</p></div>'
    '<div class="card y"><div class="ct">Retour d\'interruption</div>'
    '<p data-s="2">À l\'entrée, le CPU met <b class="mono">LR = 0xFFFFFFFD</b> (EXC_RETURN). L\'ancien PC et l\'ancien LR sont déjà sur la pile : LR est libre.</p>'
    '<p data-s="5"><span class="mono">BX LR</span> → 0xFFFFFFxx n\'est pas une adresse de code : le CPU comprend « fin d\'interruption », dépile les 8 registres (PC compris) et reprend le programme.</p></div>'
    '<div class="card r" data-s="5"><div class="ct">Piège classique</div><p>Un <span class="mono">BL</span> dans une ISR en assembleur écrase LR : EXC_RETURN est perdu. Solution : <span class="mono">PUSH {LR}</span> au début, <span class="mono">POP {PC}</span> à la fin.</p></div>'
    '</div>'
    '<div>'
    '<svg data-s="3" viewBox="0 0 520 200" width="520" height="200">' + bh + '</svg>'
    '<table class="ex" data-s="4"><tr><th>Retour en</th><th>Pile</th><th>sans FPU</th><th>avec FPU</th></tr>'
    '<tr><td>Handler</td><td>MSP</td><td class="mono">0xFFFFFFF1</td><td class="mono">0xFFFFFFE1</td></tr>'
    '<tr><td>Thread</td><td>MSP</td><td class="mono">0xFFFFFFF9</td><td class="mono">0xFFFFFFE9</td></tr>'
    '<tr data-hl="4-"><td>Thread</td><td>PSP</td><td class="mono">0xFFFFFFFD</td><td class="mono">0xFFFFFFED</td></tr></table>'
    '<div class="fill" data-s="5"><div class="qq">Thread + MSP, sans FPU : LR = ?</div>'
    '<input data-ans="0xFFFFFFF9" placeholder="0x…"><button class="chk">Vérifier</button><button class="rst">Recommencer</button>'
    '<span class="sol">Réponse : 0xFFFFFFF9</span>'
    '<div class="why">Explication : pas de FPU → bit 4 = 1 (F) ; retour en Thread → bit 3 = 1 ; pile MSP → bit 2 = 0. Dernier chiffre : 1001 = 9, donc 0xFFFFFFF9.</div></div>'
    '</div></div>'
    + caps(['Un retour de fonction et un retour d\'interruption se terminent tous les deux par BX LR. Comment le CPU fait-il la différence ?',
            'Rappel de l\'intra : BL met l\'adresse de retour dans LR, BX LR y saute.',
            'À l\'entrée d\'une interruption, le CPU met une valeur spéciale dans LR : EXC_RETURN. Ici, 0xFFFFFFFD.',
            'Les bits du dernier chiffre se lisent : bit 2 = quelle pile, bit 3 = quel mode, bit 4 = FPU ou non. Pas besoin d\'apprendre les valeurs.',
            'Les 3 valeurs possibles (6 avec la FPU). Il n\'existe pas de « Handler + PSP » : en Handler, c\'est toujours le MSP.',
            'BX LR avec EXC_RETURN déclenche le dépilement. À toi : trouve LR pour Thread + MSP.'])))

# ---------------------------------------------------------------- 11. Q5 (une seule diapo, visuelle)
q = ['0x20000674', '0x20000670', '0x2000066C', '0x20000668', '0x20000664', '0x20000660', '0x2000065C', '0x20000658']
qn = ['xPSR', 'PC (adresse de retour)', 'LR (ancien LR de main)', 'R12', 'R3', 'R2', 'R1', 'R0']
qo = ['+28', '+24', '+20', '+16', '+12', '+8', '+4', '+0']
p = ('<g data-hl="2-"><rect class="bx" x="130" y="4" width="250" height="26" rx="4"/></g>'
     '<text x="255" y="22" text-anchor="middle" font-weight="700" font-size="15">pile PSP (utilisée par main)</text>'
     '<rect x="130" y="40" width="250" height="34" rx="4" fill="#1e222b" stroke="#2c323d"/>'
     '<text x="142" y="62" class="q" font-size="14">déjà là (ancien sommet)</text>'
     '<text x="120" y="62" text-anchor="end" class="mono" font-size="14">0x20000678</text>')
for k, (a, n, o) in enumerate(zip(q, qn, qo)):
    y = 80 + k * 40
    h = ' data-hl="6-"' if k in (1, 2) else ''
    p += ('<rect x="130" y="%d" width="250" height="34" rx="4" fill="none" stroke="#4a5263" stroke-dasharray="5 4"/>'
          '<g data-s="3"%s><rect class="bx g" x="130" y="%d" width="250" height="34" rx="4"/>'
          '<text x="142" y="%d" fill="#d4f5dc" font-size="14">%s</text>'
          '<text x="370" y="%d" text-anchor="end" class="mono" fill="#9ccfa8" font-size="13">PSP%s</text></g>'
          '<text x="120" y="%d" text-anchor="end" class="mono" font-size="14">%s</text>' % (y, h, y, y + 22, n, y + 22, o, y + 22, a))
p += ('<g data-pos="0=0,0|3=0,320"><path d="M450,57 L392,57" stroke="#6cb6ff" stroke-width="3" marker-end="url(#ahb)"/>'
      '<text x="456" y="62" fill="#6cb6ff" font-weight="700" font-size="14">PSP</text>'
      '<text x="456" y="80" class="mono" fill="#cfe3f7" font-size="13" data-txt="0=0x20000678|3=0x20000658">0x20000678</text></g>'
      '<g data-hl="4-"><rect class="bx" x="550" y="4" width="90" height="26" rx="4"/></g>'
      '<text x="595" y="22" text-anchor="middle" font-weight="700" font-size="15">pile MSP</text>'
      '<rect x="550" y="40" width="90" height="360" rx="6" fill="#141821" stroke="#2c323d"/>'
      '<rect x="550" y="40" width="90" height="60" rx="6" fill="#1e222b"/>'
      '<text x="595" y="75" text-anchor="middle" class="q" font-size="13">déjà là</text>'
      '<text x="595" y="124" text-anchor="middle" class="mono" font-size="13">MSP =</text>'
      '<text x="595" y="142" text-anchor="middle" class="mono" font-size="11.5">0x20000434</text>'
      '<text x="595" y="166" text-anchor="middle" fill="#f6e3a8" font-size="13" data-s="4">inchangé</text>'
      '<text x="595" y="186" text-anchor="middle" class="q" font-size="11" data-s="4">(pour l\'ISR)</text>')
S.append(slide(7, 'Exercice Q5',
    head('Révision · l\'exercice Q5', 'La question 5 de l\'ancien examen, en images',
         'voir où va chaque valeur pendant la Q5 : vecteur, piles, LR, ancien PC et ancien LR.')
    + '<div class="content split6"><svg viewBox="0 0 640 410" width="640" height="410">' + p + '</svg>'
    '<div>'
    '<div class="card y enonce"><div class="ct">Question no 5 (4 points, maximum 10 minutes)</div>'
    '<p>Thread, <b>SPSEL = 1</b>, <b>FPCA = 0</b>, <span class="mono">MSP = 0x20000434</span>, <span class="mono">PSP = 0x20000678</span>. '
    'Interruption du <b>SysTick</b> pendant l\'instruction à 0x08000044. Vecteur ? MSP, PSP, LR dans l\'ISR ? Adresses de l\'ancien PC et de l\'ancien LR ? Retour normal ou d\'interruption ?</p></div>'
    '<div class="answers tight">'
    '<div class="ans" data-s="1"><span class="an">1</span><div>SysTick : IRQn = −1 → vecteur à 4 × 15 = <b class="mono">0x3C</b></div></div>'
    '<div class="ans" data-s="2"><span class="an">2</span><div>Thread + SPSEL = 1 → empilement sur le <b>PSP</b></div></div>'
    '<div class="ans" data-s="3"><span class="an">3</span><div>PSP = 0x20000678 − 0x20 = <b class="mono">0x20000658</b></div></div>'
    '<div class="ans" data-s="4"><span class="an">4</span><div>MSP = <b class="mono">0x20000434</b>, inchangé</div></div>'
    '<div class="ans" data-s="5"><span class="an">5</span><div>LR = <b class="mono">0xFFFFFFFD</b> (Thread, PSP, sans FPU)</div></div>'
    '<div class="ans" data-s="6"><span class="an">6</span><div>ancien PC à PSP+24 = <b class="mono">0x20000670</b>, ancien LR à PSP+20 = <b class="mono">0x2000066C</b></div></div>'
    '<div class="ans" data-s="7"><span class="an">7</span><div>LR = EXC_RETURN → BX LR dépile (retour d\'interruption) ; LR = vraie adresse → simple saut</div></div>'
    '</div></div></div>'
    + caps(['Lis l\'énoncé et essaie de répondre sur papier. Chaque étape révèle un morceau de la solution dans le schéma.',
            'Le vecteur : formule de la diapo 5.',
            'Avant tout calcul : sur quelle pile se fait l\'empilement ? Thread + SPSEL = 1 → le PSP (diapo 9).',
            'Les 8 registres descendent sous l\'ancien sommet : PSP diminue de 32 octets (0x20).',
            'Piège : le MSP ne bouge pas pendant l\'empilement. L\'ISR l\'utilisera ensuite (mode Handler).',
            'LR reçoit EXC_RETURN : bits Thread + PSP + sans FPU → 0xFFFFFFFD (diapo 10).',
            'Ancien PC à PSP + 24 (0x18), ancien LR à PSP + 20 (0x14). Erratum : le guide écrit « 0x200000678 » et « 0x2000006CC » par erreur.',
            'Dernière question : c\'est la valeur de LR qui fait la différence entre les deux retours.'])))

# ---------------------------------------------------------------- 13. Feuille de notes
S.append(slide(0, 'Feuille de notes',
    head('Révision · synthèse', 'Pour ta feuille de notes', 'tout le thème sur une page, à recopier à la main.')
    + '<div class="content"><div class="sumgrid">'
    '<div class="card b"><div class="ct">NVIC : 4 états par IRQ</div><p>Enable (ISER / ICER), Pending (ISPR / ICPR), Active (IABR), Priority (IP[n], petit = urgent). Activer = périphérique (ex. DIER) + NVIC.</p></div>'
    '<div class="card b"><div class="ct">Les 6 étapes</div><p>Requête → fin de l\'instruction → empilement → lecture du vecteur (Handler, LR = EXC_RETURN) → ISR → dépilement (BX LR).</p></div>'
    '<div class="card v"><div class="ct">Table des vecteurs</div><p>0x0 = SP initial, 0x4 = Reset.<br>adresse = 4 × (16 + IRQn) ; IPSR = 16 + IRQn.<br>SysTick : IRQn −1 → 0x3C. TIM2 : 28 → 0xB0.</p></div>'
    '<div class="card g"><div class="ct">Empilement : 8 mots = 32 octets</div><p class="mono small">R0 +0 · R1 +4 · R2 +8 · R3 +12<br>R12 +16 · LR +20 · PC +24 · xPSR +28</p><p>Sur la pile du programme interrompu. Avec FPU : 26 mots.</p></div>'
    '<div class="card y"><div class="ct">Modes et piles</div><p>Handler → toujours MSP. Thread → MSP si SPSEL = 0, PSP si SPSEL = 1.<br>CONTROL : bit 0 nPRIV, bit 1 SPSEL, bit 2 FPCA.</p></div>'
    '<div class="card y"><div class="ct">EXC_RETURN (dans LR)</div><p class="mono small">F1 Handler/MSP · F9 Thread/MSP · FD Thread/PSP<br>avec FPU : E1 · E9 · ED</p><p>bit 2 = PSP, bit 3 = Thread, bit 4 = 0 si FPU.</p></div>'
    '</div><div class="card r" style="margin-top:12px"><div class="ct">Q5 en une ligne</div><p>Vecteur 0x3C ; PSP 0x20000678 → 0x20000658 ; MSP inchangé 0x20000434 ; LR = 0xFFFFFFFD ; ancien PC à 0x20000670, ancien LR à 0x2000066C.</p></div></div>'
    + sig('<b>DIER</b> = <i>DMA/Interrupt Enable Register</i>, registre d\'un timer qui autorise ses interruptions')))

# ---------------------------------------------------------------- 14. Lexique
lex = [('AAPCS', 'ARM Architecture Procedure Call Standard : convention d\'appel des fonctions'),
       ('ADC', 'Analog-to-Digital Converter : convertisseur analogique → numérique'),
       ('ARM', 'l\'entreprise qui conçoit le cœur du processeur (Cortex-M4)'),
       ('CMSIS', 'Cortex Microcontroller Software Interface Standard : bibliothèque standard d\'ARM'),
       ('CONTROL', 'registre spécial : choix de la pile, privilège, FPU'),
       ('CPU', 'Central Processing Unit : le processeur'),
       ('DIER', 'DMA/Interrupt Enable Register : autorisations d\'interruption d\'un timer'),
       ('DMA', 'Direct Memory Access : copie de mémoire sans le CPU'),
       ('EXC_RETURN', 'EXCeption RETURN : valeur spéciale dans LR pendant une ISR'),
       ('EXTI', 'EXTernal Interrupt : interruptions sur les broches'),
       ('FPCA', 'Floating-Point Context Active : bit de CONTROL, la FPU a servi'),
       ('FPSCR', 'Floating-Point Status and Control Register : état de la FPU'),
       ('FPU', 'Floating-Point Unit : unité de calcul des float'),
       ('HAL', 'Hardware Abstraction Layer : bibliothèque de fonctions de ST'),
       ('IABR', 'Interrupt Active Bit Register : IRQ en cours (lecture seule)'),
       ('ICER / ISER', 'Interrupt Clear / Set-Enable Register : désactiver / activer une IRQ'),
       ('ICPR / ISPR', 'Interrupt Clear / Set-Pending Register : enlever / mettre en attente'),
       ('IP', 'Interrupt Priority : un octet de priorité par IRQ'),
       ('IPSR', 'Interrupt Program Status Register : numéro de l\'exception en cours'),
       ('IRQ / IRQn', 'Interrupt ReQuest : demande d\'interruption / son numéro CMSIS'),
       ('ISR', 'Interrupt Service Routine : la fonction exécutée pour l\'interruption'),
       ('LR', 'Link Register (R14) : adresse de retour'),
       ('MSP / PSP', 'Main / Process Stack Pointer : les deux pointeurs de pile'),
       ('NMI', 'Non-Maskable Interrupt : interruption impossible à bloquer'),
       ('nPRIV', 'not PRIVileged : bit 0 de CONTROL'),
       ('NVIC', 'Nested Vectored Interrupt Controller : contrôleur d\'interruptions'),
       ('PC', 'Program Counter (R15) : adresse de l\'instruction en cours'),
       ('PVD', 'Programmable Voltage Detector : détecteur de tension'),
       ('RAM', 'Random Access Memory : mémoire vive'),
       ('SP', 'Stack Pointer (R13) : pointeur de pile'),
       ('SPSEL', 'Stack Pointer SELect : bit 1 de CONTROL'),
       ('ST', 'STMicroelectronics : fabricant du microcontrôleur'),
       ('TIM2', 'TIMer 2 : un timer du microcontrôleur'),
       ('UART', 'Universal Asynchronous Receiver-Transmitter : liaison série'),
       ('UIF / UIE', 'Update Interrupt Flag / Enable : flag de débordement d\'un timer et son autorisation'),
       ('WWDG', 'Window WatchDoG : chien de garde'),
       ('xPSR', 'Program Status Register : flags et numéro d\'exception')]
lh = ''.join('<div class="lx"><span class="mono">%s</span><span>%s</span></div>' % (a, b) for a, b in lex)
S.append(slide(0, 'Lexique',
    head('Lexique', 'Lexique des sigles du diaporama', 'retrouver vite le sens d\'un sigle.')
    + '<div class="content"><div class="lexgrid">' + lh + '</div></div>'))


CSS = r'''
:root{--bg:#0f1115;--surface:#171a21;--surface2:#1e222b;--ink:#e3e6eb;--quiet:#9aa4b2;--line:#2c323d;--accent:#6cb6ff;--good:#7ee787;--warn:#f2cc60;--bad:#ff8b80;--violet:#d2a8ff}
*{box-sizing:border-box}
html{color-scheme:dark}
html,body{margin:0;height:100%;background:#090b0e;color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow:hidden}
a{color:var(--accent)}
code,.mono{font-family:ui-monospace,"SFMono-Regular",Consolas,monospace}
#stage{position:absolute;left:50%;top:50%;width:1280px;height:780px;transform-origin:center center;background:var(--bg);border:1px solid var(--line);border-radius:12px;overflow:hidden}
#crumb{position:absolute;top:0;left:0;right:0;height:34px;padding:7px 40px;font-size:14px;color:var(--quiet);border-bottom:1px solid var(--line);background:#12151b}
#crumb a{text-decoration:none}#crumb b{color:var(--ink);font-weight:600}
.slide{position:absolute;inset:34px 0 50px 0;display:none}
.slide.cur{display:block}
.slide header{position:absolute;top:10px;left:40px;right:40px}
.kicker{color:var(--accent);font-size:13px;letter-spacing:.07em;text-transform:uppercase;font-weight:600}
.slide h2{margin:2px 0 3px;font-size:28px;line-height:1.2}
.but{font-size:15px;color:var(--quiet)}.but b{color:var(--accent)}
.content{position:absolute;top:96px;left:40px;right:40px;height:466px}
.caps{position:absolute;top:568px;left:40px;right:40px;height:66px}
.cap{position:absolute;inset:0;display:flex;align-items:center;gap:12px;background:#13202f;border:1px solid #3d6a9c;border-left:5px solid var(--accent);border-radius:8px;padding:6px 16px;font-size:17px;line-height:1.35;color:#d8e6f5}
.cap .n{font-weight:700;color:var(--warn);white-space:nowrap;min-width:64px}
.sig{position:absolute;top:640px;left:40px;right:40px;font-size:12.5px;line-height:1.35;color:var(--quiet)}
.sig b{color:#d6cbf3;font-weight:600}.sig code{font-size:12px}
#nav{position:absolute;left:0;right:0;bottom:0;height:50px;border-top:1px solid var(--line);background:#12151b;display:flex;align-items:center;gap:12px;padding:0 40px}
#nav button{background:var(--surface2);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:6px 14px;font-size:14px;cursor:pointer}
#nav button:hover{border-color:var(--accent)}
#nav #next{background:#13202f;border-color:#3d6a9c}
#where{font-size:14px;color:var(--quiet);min-width:190px}
#dots{display:flex;gap:6px;margin-left:auto}
#dots button{width:26px;height:26px;padding:0;font-size:12px;border-radius:50%}
#dots button.on{background:#2a2412;border-color:var(--warn);color:#f6e3a8}
#prog{position:absolute;left:0;bottom:50px;height:3px;background:var(--accent);transition:width .3s}
[data-s]{transition:opacity .45s ease}
[data-pos]{transition:transform .7s ease}
.off{opacity:0!important;pointer-events:none!important}
svg{display:block;overflow:visible}
svg text{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
svg text:not([fill]){fill:var(--ink)}
svg text:not([font-size]){font-size:16px}
svg text.mono{font-family:ui-monospace,Consolas,monospace}
svg .q{fill:var(--quiet)}
svg .bx{fill:#171a21;stroke:#3a4250;stroke-width:1.5;transition:fill .35s,stroke .35s}
svg .bx.b{fill:#13202f;stroke:#3d6a9c}
svg .bx.g{fill:#13261a;stroke:#2f6b3f}
svg .bx.v{fill:#211a2e;stroke:#6b4f99}
svg .bx.y{fill:#2a2412;stroke:#8a7430}
svg .bx.gap{fill:none;stroke:#2c323d;stroke-dasharray:4 4}
svg .hl .bx,svg .bx.hl{fill:#2a2412;stroke:#f2cc60;stroke-width:2.5}
svg .lamp{fill:#222833;stroke:#3a4250;stroke-width:2}
svg .lampon{fill:#f2cc60;filter:drop-shadow(0 0 6px #f2cc60)}
svg .wire{stroke:#3a4250;stroke-width:3;fill:none;transition:stroke .3s}
svg .wire.hl{stroke:#f2cc60;stroke-dasharray:10 8;animation:flow .7s linear infinite}
svg .flow{stroke:#f2cc60;stroke-width:3.5;fill:none;stroke-dasharray:10 8;animation:flow .7s linear infinite}
svg .flowg{stroke:#7ee787;stroke-width:2.5;fill:none;stroke-dasharray:8 6;animation:flow .7s linear infinite}
svg .mk line{stroke:#4a5263}svg .mk text{fill:var(--quiet)}
svg .mk.hl line{stroke:#f2cc60}svg .mk.hl text{fill:#f6e3a8;font-weight:700}
@keyframes flow{to{stroke-dashoffset:-18}}
.card{background:var(--surface);border:1px solid var(--line);border-left:4px solid #4a5263;border-radius:8px;padding:9px 14px;margin-bottom:10px;font-size:15.5px;line-height:1.4}
.card p{margin:4px 0}.card .ct{font-weight:700;margin-bottom:3px}
.card.b{background:#13202f;border-color:#3d6a9c;border-left-color:var(--accent)}.card.b .ct{color:#cfe3f7}
.card.g{background:#13261a;border-color:#2f6b3f;border-left-color:var(--good)}.card.g .ct{color:#d4f5dc}
.card.y{background:#211d10;border-color:#8a7430;border-left-color:var(--warn)}.card.y .ct{color:#f6e3a8}
.card.v{background:#1d1729;border-color:#6b4f99;border-left-color:var(--violet)}.card.v .ct{color:#e4dafa}
.card.r{background:#2a1517;border-color:#8a3a36;border-left-color:var(--bad)}.card.r .ct{color:#ffd2cc}
.small{font-size:13.5px}
.pt{font-size:13px;color:var(--quiet);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px}
.key{display:inline-block;border:1px solid #4a5263;border-bottom-width:3px;border-radius:5px;padding:0 7px;font-size:14px;background:var(--surface2)}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px}
.chip{border:1px solid var(--line);border-radius:999px;padding:3px 12px;font-size:13.5px;color:var(--quiet);background:var(--surface)}
.chip.now{background:#2a2412;border-color:var(--warn);color:#f6e3a8;font-weight:700}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.cols2.low{margin-top:22px}
.plan{margin:0;padding:0;list-style:none;columns:1}
.plan li{margin:1px 0}.plan a{text-decoration:none;color:var(--ink);font-size:15px;display:block;padding:2px 4px;border-radius:4px}
.plan a:hover{background:var(--surface2)}
.pn{display:inline-block;width:26px;color:var(--accent);font-weight:700}
.row34{display:grid;grid-template-columns:760px 1fr;gap:20px}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.tile{position:relative;border:1px solid var(--line);background:var(--surface);border-radius:10px;padding:8px 14px 8px 66px;height:106px;transition:all .35s}
.tile .lamp{position:absolute;left:16px;top:16px;width:34px;height:34px;border-radius:50%;background:#222833;border:2px solid #3a4250;transition:all .35s}
.tile.hl{border-color:#8a7430;background:#211d10}
.tile.hl .lamp{background:#f2cc60;border-color:#f2cc60;box-shadow:0 0 18px #f2cc60aa}
.tile.pri .lamp{background:#1d1729;border-color:#6b4f99}
.tn{font-size:20px;font-weight:700}
.tv{position:absolute;right:16px;top:6px;font:700 36px ui-monospace,Consolas,monospace;color:#f6e3a8}
.tq{font-size:14.5px;color:#c7ced8;margin-top:6px;line-height:1.35}
.bottom{position:relative;margin-top:10px;height:200px}
.bottom>*{position:absolute;left:0;right:0;top:0}
.mcq,.fill{background:#1d1729;border:1px solid #6b4f99;border-radius:8px;padding:8px 14px;font-size:15px}
.qq{font-weight:700;margin-bottom:6px;color:#e4dafa}
.opts{display:flex;flex-direction:column;gap:5px}
.opt{text-align:left;background:var(--surface);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:4px 10px;font-size:14px;cursor:pointer}
.opt.sel{border-color:#3d6a9c;background:#16263a}
.opt.ok{border-color:#2f6b3f;background:#13261a;color:#d4f5dc}
.opt.miss{border:1px dashed #6b7280;color:var(--quiet)}
.act{margin-top:6px;display:flex;gap:8px}
.mcq button.chk,.mcq button.rst,.fill button{background:var(--surface2);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:4px 12px;font-size:14px;cursor:pointer}
.mcq button.chk,.fill button.chk{background:#13202f;border-color:#3d6a9c}
.why{display:none;margin-top:6px;padding:6px 10px;background:#211a2e;border:1px solid #6b4f99;border-radius:6px;font-size:14px;color:#e4dafa}
.done .why{display:block}
.fill input{background:#0b0d11;color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:5px 9px;font:15px ui-monospace,Consolas,monospace;width:210px;margin-right:6px}
.fill input.ok{border-color:#2f6b3f;background:#13261a;color:#d4f5dc}
.fill .sol{display:none;margin-left:10px;color:var(--quiet);border:1px dashed #6b7280;border-radius:6px;padding:3px 8px;font-family:ui-monospace,Consolas,monospace}
.fill.wrong .sol{display:inline-block}
.three{display:grid;grid-template-columns:420px 290px 1fr;gap:16px;margin-top:4px}
.panel{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:10px 12px;height:368px}
.code{position:relative;font:14px/26px ui-monospace,Consolas,monospace;padding-left:48px}
.cl{height:26px;white-space:pre}.cl .ad{color:#6b7684;display:inline-block;width:110px}
.cl.isr{color:#e4dafa}
.pc{position:absolute;left:0;top:78px;color:#f2cc60;font-weight:700}
.stk{display:flex;flex-direction:column;gap:3px;font:13.5px ui-monospace,Consolas,monospace}
.sc{background:#13261a;border:1px solid #2f6b3f;border-radius:4px;padding:3px 8px;color:#d4f5dc;margin-bottom:3px}
.sc.old{background:#1e222b;border-color:#2c323d;color:var(--quiet);font-family:system-ui,sans-serif}
.note{font-family:system-ui,sans-serif;font-size:14px;color:#c7ced8;margin-top:8px}
table.st{border-collapse:collapse;width:100%;font-size:15px}
table.st td{border-bottom:1px solid var(--line);padding:7px 6px;transition:background .3s}
table.st tr.hl td{background:#2a2412;color:#f6e3a8}
table.st td:first-child{color:var(--quiet);width:120px}
.split{display:grid;grid-template-columns:700px 1fr;gap:10px}
.split .right{position:relative}
.formula{background:#2a2412;border:1px solid #8a7430;border-radius:8px;padding:10px 14px;font:700 19px ui-monospace,Consolas,monospace;color:#f6e3a8;text-align:center;margin-bottom:10px}
.calc{background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--warn);border-radius:8px;padding:8px 14px;margin-bottom:10px;font:15.5px/1.5 ui-monospace,Consolas,monospace}
.calc b{color:#f6e3a8}
.split .right>.card[data-s="0"],.split .right>.card[data-s="1"]{position:absolute;left:0;right:0;top:62px}
.flash{position:absolute;left:0;right:0;top:228px;background:#1d1729;border:1px solid #6b4f99;border-radius:8px;padding:10px 14px;font-size:14.5px}
.flash .mono{color:#e4dafa;line-height:1.5}.flash p{margin:6px 0 0}
.split2{display:grid;grid-template-columns:430px 1fr;gap:24px}
.split2 .right{position:relative}
.rgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.rg{border:1px solid var(--line);background:var(--surface);border-radius:6px;height:54px;display:flex;align-items:center;justify-content:center;font:600 15px ui-monospace,Consolas,monospace;transition:all .35s}
.rg.wide{grid-column:span 4}
.rg.ga.hl{background:#13261a;border-color:var(--good);color:#d4f5dc}
.rg.gb.hl{background:#13202f;border-color:var(--accent);color:#cfe3f7}
.rg.gc{color:var(--quiet);border-style:dashed}
.legend{display:flex;flex-direction:column;gap:4px;margin-top:12px;font-size:13.5px}
.lg::before{content:"";display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:8px;vertical-align:-1px}
.lg.ga::before{background:#13261a;border:1px solid var(--good)}.lg.gb::before{background:#13202f;border:1px solid var(--accent)}.lg.gc::before{border:1px dashed var(--quiet)}
.split2 .right .mcq{position:absolute;left:0;right:0;top:0}
.split3{display:grid;grid-template-columns:560px 1fr;gap:28px}
table.ex{border-collapse:collapse;width:100%;font-size:14.5px;margin:6px 0 10px}
table.ex th,table.ex td{border:1px solid var(--line);padding:4px 8px;text-align:left;transition:background .3s}
table.ex th{background:var(--surface2);font-weight:600}
table.ex tr.hl td{background:#2a2412;color:#f6e3a8}
.split4{display:grid;grid-template-columns:470px 1fr;gap:22px}
.enonce{font-size:15px}.enonce ol{margin:4px 0;padding-left:22px}.enonce li{margin:2px 0}
.answers{display:flex;flex-direction:column;gap:8px}
.ans{display:flex;gap:12px;align-items:flex-start;background:#13261a;border:1px solid #2f6b3f;border-radius:8px;padding:8px 12px;font-size:15.5px;line-height:1.4;color:#e3f5e7}
.an{flex:none;width:26px;height:26px;border-radius:50%;background:#1f3a27;border:1px solid var(--good);display:flex;align-items:center;justify-content:center;font-weight:700;color:#d4f5dc}
.split5{display:grid;grid-template-columns:600px 1fr;gap:20px}
.split6{display:grid;grid-template-columns:640px 1fr;gap:16px}
.answers.tight{gap:5px}.answers.tight .ans{padding:3px 10px;font-size:14px;line-height:1.3}.answers.tight .an{width:22px;height:22px;font-size:13px}
.split6 .enonce{font-size:13.5px;margin-bottom:6px;padding:6px 12px}
.sumgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.sumgrid .card{margin:0;min-height:128px}
.lexgrid{display:grid;grid-template-columns:1fr 1fr;gap:4px 28px;font-size:14px}
.lx{display:flex;gap:10px;border-bottom:1px solid var(--line);padding:3px 0}
.lx .mono{flex:none;width:120px;color:#d6cbf3}
'''

JS = r'''
const slides=[...document.querySelectorAll('.slide')];
let si=0, st=0;
const N=s=>+s.dataset.steps||0;
function inRange(spec,c){return spec.split(',').some(p=>{const [a,b]=p.split('-');if(b===undefined)return c==+a;if(b==='')return c>=+a;return c>=+a&&c<=+b;});}
function latest(spec,c){let v=null;spec.split('|').forEach(p=>{const k=p.indexOf('=');if(+p.slice(0,k)<=c)v=p.slice(k+1);});return v;}
const dots=document.getElementById('dots');
slides.forEach((s,i)=>{const b=document.createElement('button');b.textContent=i+1;b.title=s.dataset.title;b.onclick=()=>go(i,0);dots.appendChild(b);});
function apply(){
  slides.forEach((x,i)=>x.classList.toggle('cur',i===si));
  const s=slides[si];
  s.querySelectorAll('[data-s]').forEach(el=>{const a=+el.dataset.s,e=el.dataset.e;el.classList.toggle('off',!(st>=a&&(e===undefined||st<=+e)));});
  s.querySelectorAll('[data-hl]').forEach(el=>el.classList.toggle('hl',inRange(el.dataset.hl,st)));
  s.querySelectorAll('[data-txt]').forEach(el=>{const v=latest(el.dataset.txt,st);if(v!==null)el.textContent=v;});
  s.querySelectorAll('[data-pos]').forEach(el=>{const v=latest(el.dataset.pos,st)||'0,0';const [x,y]=v.split(',');el.style.transform='translate('+x+'px,'+y+'px)';});
  const n=N(s);
  document.getElementById('where').textContent='Diapo '+(si+1)+'/'+slides.length+(n?' · Étape '+st+'/'+n:'');
  document.getElementById('cur').textContent=s.dataset.title;
  document.getElementById('num').textContent=(si+1)+'/'+slides.length;
  [...dots.children].forEach((b,i)=>b.classList.toggle('on',i===si));
  document.getElementById('prog').style.width=(100*(si+(n?st/n:1))/slides.length)+'%';
  document.getElementById('next').textContent=(st<n)?'Étape suivante':(si<slides.length-1?'Diapo suivante':'Fin');
  history.replaceState(null,'','#'+(si+1));
}
function go(i,s){si=Math.max(0,Math.min(slides.length-1,i));st=s==='end'?N(slides[si]):s;apply();}
function next(){if(st<N(slides[si])){st++;apply();}else if(si<slides.length-1)go(si+1,0);}
function prev(){if(st>0){st--;apply();}else if(si>0)go(si-1,'end');}
document.getElementById('next').onclick=next;
document.getElementById('prev').onclick=prev;
document.getElementById('restart').onclick=()=>{st=0;apply();};
document.querySelectorAll('[data-go]').forEach(a=>a.onclick=e=>{e.preventDefault();go(+a.dataset.go-1,0);});
document.addEventListener('keydown',e=>{
  const t=e.target.tagName;
  if(t==='INPUT'||t==='TEXTAREA')return;
  if(t==='BUTTON'&&(e.key===' '||e.key==='Enter'))return;
  if(['ArrowRight',' ','PageDown','Enter'].includes(e.key)){e.preventDefault();next();}
  else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();prev();}
  else if(e.key==='Home')go(0,0);else if(e.key==='End')go(slides.length-1,0);
  else if(e.key==='r'||e.key==='R'){st=0;apply();}
});
document.querySelectorAll('.mcq').forEach(q=>{
  const opts=[...q.querySelectorAll('.opt')];
  opts.forEach(o=>o.onclick=()=>{if(q.classList.contains('done'))return;opts.forEach(x=>x.classList.remove('sel'));o.classList.add('sel');});
  q.querySelector('.chk').onclick=()=>{const sel=q.querySelector('.opt.sel');if(!sel)return;q.classList.add('done');
    opts.forEach(o=>{if(o.hasAttribute('data-ok'))o.classList.add('ok');else if(o===sel)o.classList.add('miss');o.classList.remove('sel');});};
  q.querySelector('.rst').onclick=()=>{q.classList.remove('done');opts.forEach(o=>o.classList.remove('sel','ok','miss'));};
});
function num(v){v=v.trim().toLowerCase().replace(/\s|_/g,'');if(!v)return NaN;return v.startsWith('0x')?parseInt(v.slice(2),16):(/^[0-9]+$/.test(v)?parseInt(v,10):NaN);}
document.querySelectorAll('.fill').forEach(f=>{
  const inp=f.querySelector('input');
  const check=()=>{const ok=num(inp.value)===num(inp.dataset.ans);f.classList.add('done');inp.classList.toggle('ok',ok);f.classList.toggle('wrong',!ok);};
  f.querySelector('.chk').onclick=check;
  inp.addEventListener('keydown',e=>{if(e.key==='Enter')check();});
  f.querySelector('.rst').onclick=()=>{inp.value='';f.classList.remove('done','wrong');inp.classList.remove('ok');};
});
const stage=document.getElementById('stage');
function fit(){const k=Math.min(innerWidth/1290,innerHeight/790);stage.style.transform='translate(-50%,-50%) scale('+k+')';}
addEventListener('resize',fit);fit();
const hp=location.hash.slice(1).split('.');const h=parseInt(hp[0]);go(isNaN(h)?0:h-1,+hp[1]||0);
'''

DEFS = ('<svg width="0" height="0" style="position:absolute"><defs>'
        '<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3a4250"/></marker>'
        '<marker id="ahy" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#f2cc60"/></marker>'
        '<marker id="ahg" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#7ee787"/></marker>'
        '<marker id="ahb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#6cb6ff"/></marker>'
        '</defs></svg>')

html = ('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>ELE3312 – Diaporama 1 : les interruptions</title>\n<style>' + CSS + '</style>\n</head>\n<body>\n' + DEFS +
        '<div id="stage"><div id="crumb"><a href="../00_COMMENCER_ICI.html">Accueil</a> › <a href="revision_1_interruptions.html">Thème 1/7 · Interruptions</a> › Diaporama <span id="num"></span> : <b id="cur"></b></div>\n'
        + ''.join(S) +
        '<div id="prog"></div><div id="nav"><button id="prev">Précédent</button><button id="next">Étape suivante</button>'
        '<button id="restart">Recommencer la diapo</button><span id="where"></span><div id="dots"></div></div></div>\n'
        '<script>' + JS + '</script>\n</body>\n</html>\n')

with open(OUT, 'w', encoding='utf-8') as f:
    f.write(html)
print('écrit :', os.path.abspath(OUT), len(html), 'octets,', len(S), 'diapos')
