#!/usr/bin/env python3
"""Construit 1_mes_documents/diaporama_9_feuille_de_notes.html :
comment faire la feuille de notes manuscrite (lettre, recto-verso) du final.
Version 2 (simplifiée, à la demande de l'étudiant) : moitié moins de texte, chaque bloc est une
CARTE MENTALE (thème au centre, branches de mots clés et de formules), les recettes sont des
chaînes de flèches, le dessin de la puce n'a plus qu'une formule et 2-3 mots clés par bloc.
Le contenu de chaque carte est écrit une seule fois (BLOCS) et sert aux diapos de bloc et aux
pages recto / verso complètes."""
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(__file__), '..', '1_mes_documents', 'diaporama_9_feuille_de_notes.html')
S = []

# couleurs par thème : (trait, fond, texte)
THC = {'t-int': ('#d2a8ff', '#1d1729', '#e4dafa'), 't-num': ('#ff8b80', '#2a1517', '#ffd2cc'), 't-cpp': ('#6cb6ff', '#13202f', '#cfe3f7'),
       't-tim': ('#7ee787', '#13261a', '#d4f5dc'), 't-conv': ('#f2cc60', '#211d10', '#f6e3a8'), 't-com': ('#56d4dd', '#10272a', '#c9f3f5'),
       't-lab': ('#ffa657', '#2a1d10', '#ffd8b0'), 't-qcm': ('#9aa4b2', '#1e222b', '#e3e6eb')}


def tsp(t):
    """`formule` -> jaune monospace ; *mot* -> gras blanc (dans un <text> SVG)."""
    t = re.sub(r'`([^`]+)`', r'<tspan class="mono" fill="#f6e3a8">\1</tspan>', t)
    t = re.sub(r'\*([^*]+)\*', r'<tspan font-weight="700" fill="#ffffff">\1</tspan>', t)
    return t


def est_largeur(t, fs):
    """Largeur approximative d'une ligne (pour repérer les débordements)."""
    w = 0
    for k, part in enumerate(re.split(r'`', t)):
        part = part.replace('*', '')
        w += len(part) * fs * (0.60 if k % 2 else 0.50)
    return w


# ---------------------------------------------------------------- LE CONTENU : une carte mentale par bloc
# groupes : (branche, [feuilles], légende courte de la diapo)
BLOCS = [
    dict(id='int', cls='t-int', n=1, centre='Inter-|ruptions', titre='Interruptions', face='recto',
         but='savoir ce qui déclenche une IRQ, où est son vecteur, qui passe en premier.',
         intro='Le thème le plus payant (30 min dans la révision). Six branches, presque tout par cœur.',
         sig_='<b>IRQ / ISR</b> = <i>Interrupt ReQuest / Interrupt Service Routine</i> · <b>NVIC</b> = <i>Nested Vectored Interrupt Controller</i> · <b>ISER / ICER</b> = <i>Interrupt Set / Clear-Enable Register</i> · <b>NMI / HF</b> = <i>Non-Maskable Interrupt / HardFault</i> · <b>SR / DIER</b> : registres d\'état / d\'autorisation',
         groupes=[
             ('Chemin', ['flag (SR) + IE (DIER)', '→ NVIC : Pending → Active', 'ISR : *effacer le flag*'],
              'Si une ISR ne part pas : remonter la chaîne flag, IE, NVIC.'),
             ('Activer : 2 étapes', ['1. périph : `DIER |= UIE`', '2. `ISER[n>>5] = 1<<(n&31)`', 'ICER = couper'],
              'Toujours deux étapes : le périphérique, puis le NVIC.'),
             ('Vecteurs', ['`adr = 4·(16 + IRQn)`', '`0x00` SP · `0x04` Reset', '`0x3C` SysTick · `0x40` IRQ0'],
              'Une formule et les adresses fixes du début de la table.'),
             ('Priorités', ['*petit = urgent*', 'Reset −3 · NMI −2 · HF −1', 'égalité → attend (tail-chaining)'],
              'Piège de QCM : l\'égalité ne préempte jamais (Pac-Man : tout à 0).'),
             ('Masques', ['PRIMASK : tout sauf NMI, HF', 'FAULTMASK : + HF', 'BASEPRI = x : bloque ≥ x'],
              'Trois registres pour couper les interruptions.'),
             ('SysTick et ISR', ['`LOAD = f·T − 1` · VAL = 0', 'CTRL b0 EN · b1 INT · b2 CLK', 'flag *volatile* → main'],
              'Le défi du cours 7 et la bonne pratique : ISR courte, flag volatile.')]),

    dict(id='pile', cls='t-int', n=2, centre='Exception|et pile', titre='Exception et pile', face='recto',
         but='répondre à la question longue « une IRQ arrive : SP, LR, adresses des registres sauvés ? ».',
         intro='La Q5 de l\'ancien examen (4 points). La recette tient en une chaîne de flèches.',
         sig_='<b>MSP / PSP</b> = <i>Main / Process Stack Pointer</i> · <b>SPSEL</b> = <i>Stack Pointer SELect</i> · <b>FPCA</b> = <i>Floating-Point Context Active</i> · <b>EXC_RETURN</b> : code de retour mis dans LR · <b>xPSR</b> = <i>Program Status Register</i>',
         groupes=[
             ('Recette', ['mode → pile → `SP − 0x20`', '→ offsets → LR = EXC_RETURN', '→ PC = vecteur'],
              'La démarche entière, dans l\'ordre de la question.'),
             ('Quelle pile ?', ['Handler → MSP', 'Thread → SPSEL : 0 MSP, 1 PSP', 'l\'autre SP *ne bouge pas*'],
              'C\'est la pile en cours qui reçoit le cadre.'),
             ('Taille', ['8 mots = `0x20`', 'FPCA = 1 : 26 mots = `0x68`'],
              'Sans FPU : 32 octets.'),
             ('Offsets', ['R0 `+0` R1 `+4` R2 `+8` R3 `+C`', 'R12 `+10` · LR `+14`', '*PC* `+18` · xPSR `+1C`'],
              'Adresse d\'un registre = nouveau SP + son offset.'),
             ('EXC_RETURN', ['`…F1` Handler / MSP', '`…F9` Thread / MSP', '`…FD` Thread / PSP (FPU : E…)'],
              'LR ne contient pas une adresse : c\'est un code « d\'où je viens ».'),
             ('Pièges asm', ['BL écrase LR → `PUSH {LR}`', 'R4-R11 : à sauver', 'retour `BX LR` → dépile'],
              'Question courte classique : un BL dans l\'ISR perd EXC_RETURN.')]),

    dict(id='fixe', cls='t-num', n=3, centre='Virgule|fixe', titre='Virgule fixe (Qm.n)', face='recto',
         but='lire, écrire, additionner, multiplier des nombres en virgule fixe.',
         intro='30 min dans la révision. Format, plage, puis encoder et décoder en 3 étapes.',
         sig_='<b>UQ / Q</b> : virgule fixe non signée / signée · <b>C2</b> : complément à 2 · <b>LSB / MSB</b> = <i>Least / Most Significant Bit</i> · <b>ASR / LSR</b> = <i>Arithmetic / Logical Shift Right</i>',
         groupes=[
             ('Format, résolution', ['UQm.n : m+n b · Qm.n : *1*+m+n b', 'm : plus petit avec `2^m > |max|`', 'n = bits − m (− 1 si signé)'],
              'Trouver le format : m couvre la partie entière, le reste des bits va à la fraction. Le bit de signe ne compte pas dans m.'),
             ('Plage, précision', ['`résol. = 2^−n` · erreur ½ résol.', 'UQ : `0 … 2^m − 2^−n`', 'Q : `−2^m … 2^m − 2^−n`'],
              'Résolution = valeur du dernier bit. Le plus grand nombre est toujours la borne moins une résolution.'),
             ('Encoder x → hex', ['1. `N = round(|x|·2^n)` → binaire', '2. x < 0 : inverser les bits, +1', '3. hex : par 4 *depuis la droite*', 'ex. −2,5 Q3.4 : 40 → `0xD8`'],
              'Exemple −2,5 en Q3.4 (8 bits) : 2,5 × 16 = 40 = 0010 1000 → inversé 1101 0111 → +1 = 1101 1000 = 0xD8. La virgule ne compte pas pour l\'hex : on code l\'entier N. S\'il manque des bits à gauche, copier le bit de signe (0 si UQ).'),
             ('Décoder hex → x', ['1. hex → binaire → entier N', '2. MSB = 1 (signé) : `N − 2^bits`', '3. `x = N / 2^n`', 'ex. `0xD8` : 216 − 256 = −40 → −2,5'],
              'Recette inverse : 0xD8 = 216 ; le MSB vaut 1, donc 216 − 256 = −40 ; −40 / 2^4 = −2,5.'),
             ('Addition', ['`r = max(a,c) + 1` ; `s = 31 − r`', '→ ASR (signé) / LSR → ADD', 'perdre des LSB, *pas des MSB*'],
              'La Q4 de l\'ancien examen : un bit entier de plus, moins de fraction.'),
             ('Mult., divers', ['`Q(a+c+1).(b+d)` · SMULL → 64 b', 'garder `>> (b+d−n)`', '÷ : dividende `<< n` · SSAT, flag Q'],
              'Les fractions s\'additionnent ; on reprend la bonne fenêtre de 32 bits. Division, saturation.')]),

    dict(id='flot', cls='t-num', n=4, centre='Virgule|flottante', titre='Virgule flottante', face='recto',
         but='décoder, encoder, trouver les extrêmes d\'un format flottant, même inventé.',
         intro='La Q3 de l\'ancien examen : un format de 8 bits (1/4/3, biais 7).',
         sig_='<b>IEEE 754</b> : norme des flottants · <b>NaN</b> = <i>Not a Number</i> · <b>ulp</b> = <i>unit in the last place</i> : écart entre deux voisins',
         groupes=[
             ('Champs', ['`S | E (k bits) | F (f bits)`', '`biais = 2^(k−1) − 1`', 'k=8 → 127 · k=11 → 1023 · k=4 → 7'],
              'Le biais se calcule, rien d\'autre à retenir.'),
             ('Valeur', ['`(−1)^S · 1,F · 2^(E − biais)`', 'sous-normal : `0,F · 2^(1−biais)`'],
              'La formule générale.'),
             ('Spéciaux', ['IEEE : E = 0 → ±0 · E max → ∞, NaN', '« aucun encodage » → tout normal', '→ *0 non représentable*'],
              'Le piège de la Q3 : lire l\'énoncé.'),
             ('Décoder', ['hex → bin → S | E | F', '→ `e = E − biais`', '→ déplacer la virgule de e'],
              'Hex vers réel.'),
             ('Encoder', ['bin → `1,xxx · 2^e`', '→ `E = e + biais`', '→ F (tronquer) → hex'],
              'Réel vers hex : le 1 avant la virgule ne s\'écrit pas.'),
             ('Extrêmes', ['max `(2 − 2^−f)·2^(Emax−biais)`', 'min `2^(Emin − biais)`', '`ulp = 2^(e−f)` · erreur ½ ulp'],
              'Plus grand, plus petit, erreur maximale.')]),

    dict(id='cpp', cls='t-cpp', n=5, centre='C++|⇄ asm', titre='C++ ⇄ assembleur', face='verso',
         but='traduire une méthode C++ en assembleur : registres, objet, symbole, DSP.',
         intro='30 min dans la révision plus le bonus DSP. Le rappel d\'intra utile est inclus.',
         sig_='<b>AAPCS</b> = <i>ARM Architecture Procedure Call Standard</i> · <b>DSP</b> = <i>Digital Signal Processing</i>',
         groupes=[
             ('Appel (AAPCS)', ['args R0-R3 · retour R0', '*R0 = this* · float : s0', 'R4-R11, LR → PUSH/POP'],
              'this est toujours le premier argument caché.'),
             ('Objet', ['ordre de déclaration', 'offset = multiple de sa taille', 'sizeof → multiple align. max'],
              'Offsets et taille avec le bourrage.'),
             ('Types', ['u8 LDRB · s8 LDRSB', 'u16 LDRH · *s16 LDRSH*', 'signé BGT · non signé BHI'],
              'Le type choisit l\'instruction et la condition.'),
             ('Mangling', ['`_ZN` lg Classe lg méthode `E` …', '_ZN5Point4moveEii', 'extern "C" : pas de mangling'],
              '_ZN7Counter6updateEji : Counter, update, (uint, int).'),
             ('Codes types', ['v void · *P…* pointeur', 'i int · j uint', 's short · t ushort', 'c char · h uchar', 'l long · m ulong', 'f float · d double'],
              'Une lettre par paramètre ; this n\'apparaît pas.'),
             ('Traduire', ['PUSH → boucle (B test … Bcc)', '→ POP {…, PC}', 'optim : SUBS/BNE · [p],#4'],
              'La recette du cours 6 en une chaîne.'),
             ('DSP', ['SMLAD (32 b) · SMLALD (64 b)', 'SMULBB/BT/TB/TT · QADD16', '2 int16 / LDR → i += 2'],
              'Le bonus du guide : deux produits par instruction.')]),

    dict(id='tim', cls='t-tim', n=6, centre='Timers', titre='Timers', face='verso',
         but='calculer PSC et ARR, choisir le mode de sortie, mesurer une durée.',
         intro='Les formules reviennent partout (DAC, ultrason). Attention aux +1.',
         sig_='<b>PSC / ARR / CCR</b> = <i>PreSCaler / Auto-Reload / Capture-Compare Register</i> · <b>PWM</b> = <i>Pulse-Width Modulation</i> · <b>OC</b> = <i>Output Compare</i>',
         groupes=[
             ('Fréquence', ['`f_cnt = f_tim / (PSC+1)`', '`T = (PSC+1)(ARR+1) / f_tim`', 'f_tim = *84 MHz* (APB1 × 2)'],
              'Deux diviseurs en série, chacun avec son +1.'),
             ('Recette', ['tick rond → PSC', '→ `ARR = T·f_cnt − 1`'],
              'Choisir d\'abord un tick rond (1 µs avec PSC = 83).'),
             ('Registres', ['SR : UIF, CCxIF (flags)', 'DIER : UIE, CCxIE', 'CCMR : OCxM · CCER : CCxP'],
              'Flags dans SR, autorisations dans DIER.'),
             ('Output compare', ['011 toggle → *50 %* tout CCR', '110 PWM1 · 111 PWM2', 'TIM6/7 : pas de broche'],
              'QCM du guide : en toggle, tout CCR donne 50 %.'),
             ('PWM', ['PWM1 : `CCR / (ARR+1)`', 'PWM2 : `1 − CCR / (ARR+1)`', 'centré : période 2·ARR'],
              'Vérifier le mode avant de calculer.'),
             ('Capture', ['`Δt = (CCR2 − CCR1) / f_cnt`', 'débordement : + (ARR+1)', 'ultrason : `d = v·t / 2`'],
              'Différence de deux captures, corrigée si débordement.')]),

    dict(id='conv', cls='t-conv', n=7, centre='DAC|ADC DMA', titre='DAC, ADC, DMA', face='verso',
         but='convertir tension ⇄ code, dérouler un SAR, expliquer le double buffer.',
         intro='La Q6 de l\'ancien examen demande les étapes de la recherche binaire.',
         sig_='<b>DAC / ADC</b> = <i>Digital-to-Analog / Analog-to-Digital Converter</i> · <b>SAR</b> = <i>Successive Approximation Register</i> · <b>DMA</b> = <i>Direct Memory Access</i> · <b>HT / TC</b> = <i>Half Transfer / Transfer Complete</i> · <b>TRGO</b> = <i>TRiGger Output</i>',
         groupes=[
             ('DAC', ['`V = Vref·D / (2^N − 1)`', 'erreur ½ LSB · 1 si tronqué'],
              'Le code maximal 2^N − 1 donne Vref.'),
             ('ADC', ['`D = round((2^N−1)·Vin/Vref)`', '(2^N plages ? lire l\'énoncé)'],
              'La formule inverse.'),
             ('SAR', ['MSB → essai 1 → Vin ≥ V_DAC ?', '→ garder / remettre 0 → suivant', 'N bits = N cycles'],
              'Écrire un tableau : étape, code essayé, tension, bit.'),
             ('Temps', ['`T = (éch + N) / f_ADC`', '`f_ADC = f_PCLK / presc`'],
              'QCM du guide : 16 MHz / 4 / (9 + 10).'),
             ('DMA', ['CPAR · CMAR · CNDTR', 'circulaire + HT / TC', '= double buffer'],
              'Le DMA lit une moitié pendant que le CPU remplit l\'autre.'),
             ('Son', ['TIM4 TRGO → DAC ← DMA', '`phase += N·f/fe` (jamais 0)', '`fe ≥ 2f`'],
              'Continuité de phase : pas de clic au changement de note.')]),

    dict(id='com', cls='t-com', n=8, centre='Commu-|nication', titre='Communication', face='verso',
         but='construire une trame, calculer un débit, comparer UART, I2C et SPI.',
         intro='La recette « baud différents » résout le QCM 9600 / 19200 du guide.',
         sig_='<b>UART</b> = <i>Universal Asynchronous Receiver-Transmitter</i> · <b>I2C</b> = <i>Inter-Integrated Circuit</i> · <b>SPI</b> = <i>Serial Peripheral Interface</i> · <b>OD</b> = <i>open-drain</i> · <b>ACK / NACK</b> = <i>(Not) ACKnowledge</i> · <b>CPOL / CPHA</b> = <i>Clock POLarity / PHAse</i>',
         groupes=[
             ('UART', ['start 0 · D0…D7 · P · stop 1', '*LSB d\'abord* · repos 1', '`octets/s = baud / (1+N+P+S)`'],
              'Le débit utile compte tous les bits de la trame.'),
             ('Baud ≠', ['trame TX dans le temps', '→ RX lit à `(k + 0,5) / baud_RX`', '→ stop = 0 : framing error'],
              'Dessiner, puis lire la ligne aux instants du récepteur.'),
             ('Modes HAL', ['bloquant / IT / DMA', 'même débit · CPU libéré'],
              'Le DMA ne va pas plus vite sur le fil.'),
             ('I2C', ['SDA SCL · OD + pull-up', 'S · adr|W · A · reg · A · Sr', 'adr|R · A · data … NACK · P'],
              'La séquence de lecture d\'un registre.'),
             ('SPI', ['SCLK MOSI MISO SS̄', 'full-duplex · pas d\'ACK', 'CPOL / CPHA → 4 modes'],
              'Synchrone, rapide, un SS par esclave.'),
             ('Comparer', ['synchrone : I2C, SPI', 'ACK : I2C seul', 'LSB d\'abord : UART seul'],
              'Trois différences qui répondent à beaucoup de QCM.')]),

    dict(id='lab', cls='t-lab', n=9, centre='Pac-Man|labos', titre='Pac-Man et labos', face='verso',
         but='répondre aux questions sur le code Pac-Man et Snake sans chercher dans l\'archive.',
         intro='Le chemin d\'exécution et les réglages qui reviennent dans les calculs.',
         sig_='<b>HAL</b> = <i>Hardware Abstraction Layer</i> · <b>CS</b> : checksum, somme de contrôle',
         groupes=[
             ('Chemin', ['Reset → main → cpp_main', '→ Game::run() (boucle)'],
              'Du reset à la boucle du jeu.'),
             ('SysTick', ['1 ms → flags volatile', 'jeu 20 ms · clavier 2 ms', 'prio toutes 0 → pas de préemption'],
              'Le SysTick cadence tout.'),
             ('Callbacks', ['extern "C"', '→ `activeX = this`'],
              'Comment une ISR en C atteint un objet C++.'),
             ('Timers', ['TIM1 PWM → LED', 'TIM2 capture + TRIG → ultrason', 'TIM4 : 83 / 24 → 40 kHz'],
              'Les trois timers du projet.'),
             ('Périphs', ['DAC ← DMA circ (512)', 'ADC1 IN8 polling → volume', 'I2C3 `0xD0` · 14 o dès `0x3B`'],
              'Son, potentiomètre, accéléromètre.'),
             ('UART, Snake', ['UART5 115200 8N1 · Rx IT 1 o', '`0xAA | type | 8 o | CS`', 'Snake `(i+1)%max` · `(d+2)%4`'],
              'Le protocole et les deux modulos de Snake.')]),

    dict(id='qcm', cls='t-qcm', n=10, centre='Réflexes', titre='Réflexes d\'examen', face='verso',
         but='ne pas perdre de points bêtement.',
         intro='À relire juste avant de commencer.',
         sig_='',
         groupes=[
             ('QCM Moodle', ['« toutes » : tester chaque choix', '« aucune » : calculer avant'],
              'Ne pas lire les choix trop tôt.'),
             ('Pièges', ['±1 : PSC, ARR, LOAD, 2^N−1', 'signé ? LDRSH · ASR · BGT'],
              'Les erreurs les plus fréquentes.'),
             ('Développée', ['formule → valeurs → unité', 'commenter l\'asm'],
              'La démarche rapporte des points.'),
             ('Sur Moodle', ['calc.exe (hex) · acétates', 'Pac-Man · datasheets ARM'],
              'Ce qu\'on n\'a pas besoin d\'écrire.')]),
    dict(id='base', cls='t-qcm', n=11, centre='Besoins|généraux', titre='Besoins généraux', face='recto',
         but='avoir sous la main les tailles, plages et conversions qui servent partout.',
         intro='Les faits de base qu\'on oublie sous le stress.',
         sig_='',
         groupes=[
             ('Tailles (octets)', ['char 1 · short 2 · int 4', 'long 4 · long long 8', 'float 4 · double 8 · pointeur 4'],
              'Cortex-M4 : int, long et pointeur = 4 octets.'),
             ('Plages', ['int8 −128..127 · uint8 0..255', 'int16 −32 768..32 767', 'uint16 0..65 535 · int32 ±2,1·10⁹'],
              'Signé N bits : −2^(N−1) à 2^(N−1)−1.'),
             ('Puissances de 2', ['2^10 = 1024 · 2^12 = 4096', '2^16 = 65 536 · 2^24 ≈ 16,8 M', '2^31 ≈ 2,1·10⁹ · 2^32 ≈ 4,3·10⁹'],
              'Pour les plages, l\'ADC, le SysTick.'),
             ('Hex ⇄ binaire', ['1 hex = 4 bits · 2 hex = 1 octet', 'A10 B11 C12 D13 E14 F15', '0x80 = 128 · 0xFF = 255'],
              'Grouper par 4 bits depuis la droite.'),
             ('Mémoire', ['little-endian : octet faible 1er', 'mot 32 b · demi-mot 16 b', 'adresse = multiple de taille'],
              'Ordre des octets et alignement.'),
             ('Complément à 2', ['−x = ~x + 1', 'bit fort = signe, vaut −2^(N−1)', '0xFF…FF = −1 · int8 0x80 = −128'],
              'Lire un nombre signé.')]),
]
B = {b['id']: b for b in BLOCS}

# ---------------------------------------------------------------- dessin d'une carte mentale
MW, CW = 400, 74          # largeur de la carte, largeur du nœud central
FS, LH, TH = 8.0, 10.6, 12.5
BW = (MW - CW) / 2 - 14   # largeur d'une branche


def mindmap(b, anim=False, width=None, height=None):
    st, fi, tx = THC[b['cls']]
    gs = b['groupes']
    half = (len(gs) + 1) // 2
    sides = [gs[:half], gs[half:]]
    hs = [[TH + len(g[1]) * LH + 6 for g in side] for side in sides]
    gap = 7
    H = max(sum(h) + gap * (len(h) - 1) for h in hs) + 12
    cx, cy = MW / 2, H / 2
    out = ''
    k_global = 0
    for si, side in enumerate(sides):
        tot = sum(hs[si]) + gap * (len(hs[si]) - 1)
        y = (H - tot) / 2
        x = 6 if si == 0 else MW - 6 - BW
        for j, (bt, leaves, _) in enumerate(side):
            k_global = j + 1 + (0 if si == 0 else half)
            h = hs[si][j]
            ym = y + h / 2
            # connecteur courbe depuis le centre
            if si == 0:
                x0, x1 = cx - CW / 2, x + BW
            else:
                x0, x1 = cx + CW / 2, x
            mx = (x0 + x1) / 2
            g = '<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="1.4" opacity=".75"/>' % (x0, cy, mx, cy, mx, ym, x1, ym, st)
            g += '<rect class="mmb" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="5" fill="%s" stroke="%s" stroke-width="1"/>' % (x, y, BW, h, fi, st)
            g += '<text x="%.1f" y="%.1f" font-size="%.1f" font-weight="700" fill="%s">%s</text>' % (x + 6, y + 10.5, FS + 0.6, tx, tsp(bt))
            for li, lf in enumerate(leaves):
                if est_largeur(lf, FS) > BW - 10:
                    print('  [trop long] %s / %s : %s' % (b['id'], bt, lf))
                g += '<text x="%.1f" y="%.1f" font-size="%.1f" fill="#d0d6df">%s</text>' % (x + 6, y + TH + 7.5 + li * LH, FS, tsp(lf))
            a = ' data-s="%d" data-hl="%d"' % (k_global, k_global) if anim else ''
            out += '<g class="mmg"%s>%s</g>' % (a, g)
            y += h + gap
    # nœud central (au-dessus des connecteurs)
    lines = b['centre'].split('|')
    ch = 14 + 12 * len(lines)
    c = '<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="%d" fill="%s" stroke="%s" stroke-width="2"/>' % (cx - CW / 2, cy - ch / 2, CW, ch, 10, fi, st)
    for i, l in enumerate(lines):
        c += '<text x="%.1f" y="%.1f" font-size="11" font-weight="700" text-anchor="middle" fill="%s">%s</text>' % (cx, cy - ch / 2 + 19 + i * 12, tx, l)
    c += '<text x="%.1f" y="%.1f" font-size="7.5" text-anchor="middle" fill="%s" opacity=".8">bloc %d</text>' % (cx, cy - ch / 2 - 4, st, b['n'])
    out += c
    sz = (' width="%s"' % width if width else '') + (' height="%s"' % height if height else '')
    return '<svg class="mm" viewBox="0 0 %d %.0f"%s>%s</svg>' % (MW, H, sz, out), H


# ---------------------------------------------------------------- LE DESSIN CENTRAL (allégé)
TCOL = {'v': '#e4dafa', 'b': '#cfe3f7', 'g': '#d4f5dc', 'y': '#f6e3a8', 'r': '#ffd2cc', 'c': '#c9f3f5', 'o': '#ffd8b0', '': '#e3e6eb'}


def dbox(x, y, w, h, cls, title, lines, fs=7.8, ts=8.6, lh=10.4):
    g = '<rect class="bx %s" x="%s" y="%s" width="%s" height="%s" rx="4"/>' % (cls, x, y, w, h)
    g += '<text x="%s" y="%s" font-size="%s" font-weight="700" fill="%s">%s</text>' % (x + 6, y + 12, ts, TCOL.get(cls, '#e3e6eb'), tsp(title))
    for k, l in enumerate(lines):
        g += '<text x="%s" y="%s" font-size="%s" fill="#c9d1db">%s</text>' % (x + 6, y + 24 + k * lh, fs, tsp(l))
    return g


VB_FULL = '0 0 800 344'


def drawing(anim):
    def G(s_, inner):
        return '<g data-s="%d">%s</g>' % (s_, inner) if anim else inner
    out = G(0, '<rect x="4" y="14" width="674" height="318" rx="10" fill="none" stroke="#4a5263" stroke-width="1.5" stroke-dasharray="6 4"/>'
               '<text x="8" y="10" font-size="9.5" font-weight="700" fill="#f6e3a8">STM32F446 · Cortex-M4 · 84 MHz</text>'
               '<text x="676" y="10" font-size="7.8" text-anchor="end" fill="#9aa4b2">périphériques = adresses (memory-mapped)</text>'
               '<text x="744" y="10" font-size="7.8" text-anchor="middle" fill="#9aa4b2">Pac-Man</text>')
    s1 = dbox(12, 22, 276, 28, 'y', 'Horloge 84 MHz · APB1 42 (timers ×2 = *84*)', [])
    s1 += '<rect class="bx" x="12" y="56" width="276" height="270" rx="6" style="fill:#151821"/>'
    s1 += '<text x="20" y="68" font-size="8.4" font-weight="700" fill="#9aa4b2">Cœur Cortex-M4</text>'
    s1 += dbox(28, 74, 254, 58, 'v', 'CPU · Thread (main) / Handler (ISR)', [
        '*R0-R3* args · *R4-R11* à sauver · SP LR PC', 'CONTROL : b1 *SPSEL* (PSP) · b2 *FPCA*', 'signé LDRSH, BGT · non signé LDRH, BHI'])
    out += G(1, s1)
    s2 = dbox(28, 138, 254, 34, 'r', 'FPU · s0-s31 · float seulement', ['`VCVT` · `VMRS APSR_nzcv, FPSCR`'])
    s2 += dbox(28, 178, 254, 34, 'b', 'SysTick · 24 b · vecteur 0x3C', ['`T = (LOAD+1) / f`'])
    out += G(2, s2)
    s3 = dbox(28, 254, 254, 66, 'v', 'NVIC · Enable · Pending · Active · Prio', [
        '`ISER[n>>5] = 1<<(n&31)`', '*petit = urgent* · égalité → attend', 'vecteur `4·(16 + IRQn)`'])
    s3 += '<path class="flow" style="stroke-width:2" d="M20,288 L20,104 L25,104" marker-end="url(#ahy)"/>'
    s3 += '<text x="34" y="228" font-size="8" fill="#f6e3a8" font-weight="700">exception : empile 8 mots · SP − 0x20</text>'
    s3 += '<text x="34" y="241" font-size="8" fill="#f6e3a8">LR = EXC_RETURN · PC = vecteur</text>'
    out += G(3, s3)
    s4 = '<rect class="bx" x="294" y="22" width="16" height="304" rx="3" style="fill:#1e222b"/>'
    s4 += '<text x="302" y="175" font-size="7.8" text-anchor="middle" fill="#9aa4b2" transform="rotate(-90 302 175)">bus · maîtres : CPU et DMA</text>'
    s4 += dbox(316, 22, 154, 62, 'v', 'FLASH · vecteurs', ['`0x00` SP · `0x04` Reset', '`0x3C` SysTick · `0x40` IRQ0', '`4·(16 + IRQn)`'])
    out += G(4, s4)
    s5 = dbox(316, 90, 154, 150, 'b', 'SRAM · pile ↓ (full desc.)', [])
    regs = ['xPSR', 'PC', 'LR', 'R12', 'R3', 'R2', 'R1', 'R0']
    for k, r in enumerate(regs):
        y = 112 + k * 14
        s5 += '<rect class="bx %s" x="352" y="%d" width="54" height="14"/>' % ('y' if r in ('PC', 'LR') else 'v', y)
        s5 += T(379, y + 10.5, r, 8, 'middle', 'mono') + T(348, y + 10.5, '+%X' % (28 - 4 * k), 7.8, 'end', 'mono', '#f6e3a8')
    s5 += T(410, 122, '← SP avant', 7.6, fill='#9aa4b2') + T(410, 220, '← SP après', 7.6, fill='#d4f5dc') + T(412, 172, '− 0x20', 8, fill='#f6e3a8', cls='mono')
    out += G(5, s5)
    s6 = dbox(316, 246, 154, 80, 'r', 'DMA · sans le CPU', ['CPAR · CMAR · CNDTR', 'circulaire + HT / TC', '= double buffer'])
    out += G(6, s6)
    PX, PW = 486, 186
    per = [
        ('y', 'GPIO · MODER IDR ODR BSRR', 'clavier : lignes OD, col. pull-up', 'clavier 4×4', 7),
        ('g', 'TIMx · `f = f_tim/(PSC+1)(ARR+1)`', '`PWM1 = CCR/(ARR+1)` · capture', 'LED · ultrason', 7),
        ('o', 'DAC · `V = Vref·D/(2^N−1)`', 'TIM4 TRGO + DMA circulaire', 'haut-parleur', 8),
        ('o', 'ADC SAR · N bits = N cycles', '`T = (éch + N) / f_ADC`', 'potentiomètre', 8),
        ('c', 'UART · start 0 · LSB 1er · stop 1', '`octets/s = baud / bits`', 'autre carte', 9),
        ('c', 'I2C · SDA SCL · OD + pull-up', '`adr<<1 | R/W` · ACK = 0', 'MPU-6050', 9),
        ('c', 'SPI · SCLK MOSI MISO SS̄', 'full-duplex · pas d\'ACK', 'écran', 9)]
    for k, (c, t, l1, dev, st) in enumerate(per):
        y = 22 + k * 44
        g = dbox(PX, y, PW, 39, c, t, [l1], fs=7.8, ts=8.2)
        g += '<path class="wire" d="M672,%d L688,%d" style="stroke-width:1.5"/>' % (y + 20, y + 20)
        g += '<rect class="bx" x="690" y="%d" width="106" height="24" rx="4"/>' % (y + 8)
        g += T(698, y + 24, dev, 8.4, fill='#e3e6eb', extra=' font-weight="600"')
        out += G(st, g)
    s8 = '<path class="flowg" style="stroke-width:1.6" d="M660,105 L660,109" marker-end="url(#ahg)"/>'
    s8 += '<path class="flowg" style="stroke-width:1.6" d="M470,286 L475,286 L475,110 L484,110" marker-end="url(#ahg)"/>'
    out += G(8, s8)
    s10 = '<path class="flow" style="stroke-width:2" d="M481,30 L481,332 L156,332 L156,324" marker-end="url(#ahy)"/>'
    for k in range(7):
        s10 += '<path d="M486,%d L481,%d" stroke="#f2cc60" stroke-width="2"/>' % (22 + k * 44 + 30, 22 + k * 44 + 30)
    s10 += '<path d="M392,326 L392,332" stroke="#f2cc60" stroke-width="2"/>'
    s10 += T(318, 342, 'IRQ : flag + IE → NVIC', 8, 'middle', fill='#f6e3a8', extra=' font-weight="700"')
    out += G(10, s10)
    return out


def drawing_svg(anim, width=None, height=None, vb=None):
    a = ' data-vb="%s"' % vb if vb else ''
    sz = (' width="%s"' % width if width else '') + (' height="%s"' % height if height else '')
    return '<svg class="draw" viewBox="%s"%s%s>%s</svg>' % (VB_FULL, sz, a, drawing(anim))


# ---------------------------------------------------------------- CARTE 12 : les instructions assembleur (tableau)
# (demandé le 10 déc. 2026 à partir du résumé du jeu d'instructions ; instructions rares ignorées)
# x = Operand2 : #imm8, Rm, ou Rm décalé (Rm, LSL #n) ; mot = 32 bits
ASM = [
    ('Calcul', [
        ('MOV Rd, x', 'Rd = x'),
        ('MVN Rd, x', 'Rd = ~x (NON bit à bit)'),
        ('MOVT Rd, #k16', '16 bits du haut = k, le bas reste'),
        ('LDR Rd, =k', 'constante / adresse 32 b (pseudo)'),
        ('ADD · SUB', 'Rd = Rn + x · Rn − x'),
        ('RSB Rd, Rn, x', 'Rd = x − Rn (#0 → −Rn)'),
        ('ADC · SBC', '+ / − avec la retenue C (64 b)'),
        ('MUL Rd, Rn, Rm', '32 bits bas de Rn·Rm'),
        ('MLA · MLS', 'Ra + Rn·Rm · Ra − Rn·Rm'),
        ('UMULL · SMULL', 'Lo, Hi = Rn·Rm sur 64 b (u / s)'),
        ('UDIV · SDIV', 'Rn / Rm entier (÷0 → 0)'),
        ('suffixe S', 'ADDS… : met à jour NZCV'),
    ]),
    ('Bits et tests', [
        ('AND', 'garder des bits (masque)'),
        ('ORR', 'mettre des bits à 1'),
        ('EOR', 'inverser des bits'),
        ('BIC Rd, Rn, x', 'mettre à 0 les bits de x'),
        ('LSL #n', '× 2^n'),
        ('LSR #n', '÷ 2^n non signé (entre des 0)'),
        ('ASR #n', '÷ 2^n signé (garde le signe)'),
        ('ROR #n', 'rotation à droite'),
        ('CMP Rn, x', 'Rn − x → flags seulement'),
        ('CMN Rn, x', 'Rn + x → flags seulement'),
        ('TST Rn, x', 'Rn AND x → flags (bit à 1 ? NE)'),
        ('TEQ Rn, x', 'Rn EOR x → flags (égaux ? EQ)'),
    ]),
    ('Mémoire et sauts', [
        ('LDR · STR', 'lire · écrire un mot (32 b)'),
        ('LDRH · LDRSH · STRH', '16 b (non signé · signé)'),
        ('LDRB · LDRSB · STRB', '8 b (non signé · signé)'),
        ('[Rn, #k]', 'adresse Rn + k, Rn inchangé'),
        ('[Rn, #k]!', 'Rn += k, puis accès'),
        ('[Rn], #k', 'accès, puis Rn += k (boucle)'),
        ('[Rn, Rm, LSL #2]', 'Rn + 4·Rm (tableau d\'int)'),
        ('PUSH {…}', 'SP −= 4·n ; petit reg → petite adr.'),
        ('POP {…, PC}', 'restaure + retour'),
        ('B · Bcc', 'saut · saut si condition'),
        ('BL f', 'LR = retour, saut à f (appel)'),
        ('BX LR · BLX Rm', 'retour · appel par pointeur'),
    ]),
]
ASM_COND = ('<b>EQ</b> Z=1 · <b>NE</b> Z=0 &nbsp;|&nbsp; <i>non signé :</i> <b>HS</b> ≥ · <b>LO</b> &lt; · <b>HI</b> &gt; · <b>LS</b> ≤'
            ' &nbsp;|&nbsp; <i>signé :</i> <b>GE</b> ≥ · <b>LT</b> &lt; · <b>GT</b> &gt; · <b>LE</b> ≤'
            ' &nbsp;|&nbsp; <b>MI</b> &lt;0 · <b>PL</b> ≥0 · <b>VS</b> débord.')


def asm_cell(hl_attr=''):
    cols = ''
    for titre, rows in ASM:
        cols += ('<table class="asm"><tr><th colspan="2">%s</th></tr>' % titre
                 + ''.join('<tr><td>%s</td><td>%s</td></tr>' % (a, b) for a, b in rows) + '</table>')
    return ('<div class="mcell t-cpp asmcell"%s><div class="asmh"><b>12 · Instructions assembleur</b>'
            '<span>x = #imm8 · Rm · Rm, LSL #n</span></div><div class="asmg">%s</div>'
            '<div class="asmc"><b>Bcc</b> &nbsp;%s</div></div>' % (hl_attr, cols, ASM_COND))


# ---------------------------------------------------------------- MES ERREURS (examens pratiques)
# remplies à partir des exports d'examen (10 déc. 2026, examen pratique 2 : A1 A3 A4 A5 A8 A9 A10)
ERREURS = {
    'recto': [
        '<b>SysTick</b> : coups = f·T = 84 000 → <b>LOAD = 83 999</b> (toujours −1)',
        '<b>PRIMASK = 1</b> → passent encore : <b>NMI, HardFault</b> (priorité fixe)',
        '<b>IEEE signe</b> : x &gt; 0 → S = 0 → hex commence par 0-7 (0x41…) ; 0xC1… = négatif',
        '<b>Qm.n plage</b> : −2^m … <b>2^m − 2^−n</b> · Q7.8 : −128 … 127,996 (jamais 128)',
    ],
    'verso': [
        '<b>Timer</b> : f/(PSC+1) → f_cnt, puis (ARR+1)/f_cnt → T · 84 M/8400 = 10 kHz ; 10 000/10 k = <b>1 s</b>',
        '<b>Input capture</b> : front sur la broche → <b>CNT copié dans CCR</b> + flag CCxIF (CNT continue) · compare = sortie',
        '<b>ADC</b> : prendre le <b>Vref de l\'énoncé</b> (pas 3,3 V) → LSB = Vref/(2^N−1) → D = Vin/LSB',
    ]}


# ---------------------------------------------------------------- PAGES DE LA FEUILLE
def sheet(face, pid, hl=False):
    if face == 'recto':
        body = ('<div class="shead"><span><b>ELE3312 · Feuille de notes</b> · RECTO</span><span>la puce · interruptions · nombres</span><span>mots clés et formules</span></div>'
                '<div class="drawzone"%s>' % (' data-hl="1"' if hl else '') + drawing_svg(False, 790, 340) + '</div><div class="mgrid r">')
        ids, first = ['int', 'pile', 'fixe', 'flot', 'base'], 2
    else:
        body = ('<div class="shead"><span><b>ELE3312 · Feuille de notes</b> · VERSO</span><span>C++/asm · périphériques · Pac-Man</span><span>final : 10 déc. 2026</span></div>'
                '<div class="mgrid v">')
        ids, first = ['cpp', 'tim', 'conv', 'com', 'lab', 'qcm'], 1
    for k, i in enumerate(ids):
        svg, _ = mindmap(B[i])
        body += '<div class="mcell %s"%s>%s</div>' % (B[i]['cls'], ' data-hl="%d"' % (first + k) if hl else '', svg)
    if face == 'verso':
        body += asm_cell(' data-hl="%d"' % (first + len(ids)) if hl else '')
        first += 1
    body += ('<div class="mcell mine%s"%s><b>Mes erreurs à moi</b> <i>(à remplir pendant les examens pratiques)</i>'
             % (' half' if face == 'recto' else '', ' data-hl="%d"' % (first + len(ids)) if hl else '')
             + ''.join('<div class="lnv err">%s</div>' % e for e in ERREURS[face])
             + '<div class="lnv"></div>' * ((12 if face == 'recto' else 6) - len(ERREURS[face])) + '</div>')
    body += '</div>'
    return '<div class="sheet" id="%s">%s</div>' % (pid, body)


def mcq(q, opts, ok, why, s_=0):
    o = ''.join('<button class="opt"%s>%s</button>' % (' data-ok' if i == ok else '', t) for i, t in enumerate(opts))
    return ('<div class="mcq" data-s="%d"><div class="qq">%s</div><div class="opts" style="flex-direction:column">%s</div>'
            '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div><div class="why">%s</div></div>') % (s_, q, o, why)


# ================================================================ 1. Accueil
plan = [(2, 'Ce qui va sur la feuille'), (3, 'Le plan de la feuille'), (4, 'Le dessin : la puce annotée'),
        (5, 'Carte 1 · Interruptions'), (6, 'Carte 2 · Exception et pile'), (7, 'Carte 3 · Virgule fixe'), (8, 'Carte 4 · Virgule flottante'),
        (9, 'Carte 5 · C++ ⇄ assembleur'), (10, 'Carte 6 · Timers'), (11, 'Carte 7 · DAC, ADC, DMA'), (12, 'Carte 8 · Communication'),
        (13, 'Carte 9 · Pac-Man et labos'), (14, 'Carte 10 · Réflexes'), (15, 'Teste ta feuille'), (16, 'Lexique'),
        (17, 'Feuille complète : RECTO'), (18, 'Feuille complète : VERSO')]
planh = ''.join('<li><a href="#" data-go="%d"><span class="pn">%d</span>%s</a></li>' % (n, n, t) for n, t in plan)
S.append(slide(0, 'Accueil',
    head('Feuille de notes · Diaporama', 'Ta feuille de notes du final',
         'savoir quoi écrire sur ta feuille manuscrite (lettre, recto-verso) : mots clés et formules.')
    + '<div class="content"><div class="cols2">'
    '<div><div class="card b"><div class="ct">Navigation</div>'
    '<p><span class="key">→</span> <span class="key">Espace</span> suivant · <span class="key">←</span> retour · <span class="key">R</span> recommencer · '
    '<span class="key">Z</span> agrandir (diapos 4, 17, 18)</p></div>'
    '<div class="card y"><div class="ct">Le principe</div><p>1 dessin + 10 cartes mentales.<br>Thème au centre, branches de mots clés.<br>Recettes = chaînes de flèches.</p></div>'
    '<div class="card g"><div class="ct">Conseil</div><p>Recopie chaque carte à la main juste après sa diapo.</p></div></div>'
    '<div class="card"><div class="ct">Plan</div><ol class="plan">' + planh + '</ol></div>'
    '</div></div>'))

# ================================================================ 2. Ce qui va sur la feuille
bars = [('Interruptions', 30, 'v'), ('Nombres', 30, 'r'), ('C++ ⇄ asm', 30, 'b'), ('Communication', 20, 'c'), ('DAC / ADC', 20, 'y'), ('Timers', 15, 'g')]
COLB = {'v': ('#211a2e', '#6b4f99'), 'r': ('#2a1517', '#8a3a36'), 'b': ('#13202f', '#3d6a9c'), 'c': ('#10272a', '#2f7c84'), 'y': ('#2a2412', '#8a7430'), 'g': ('#13261a', '#2f6b3f'),
        'o': ('#2a1d10', '#9a6a30'), 'q': ('#12151b', '#6b7280')}
g = T(0, 14, 'Minutes par thème dans la séance de révision', 13, fill='#9aa4b2')
for k, (t, m, c) in enumerate(bars):
    y = 28 + k * 32
    f, s_ = COLB[c]
    g += T(130, y + 18, t, 14, 'end') + '<rect x="140" y="%d" width="%d" height="24" rx="4" fill="%s" stroke="%s" stroke-width="1.5"/>' % (y, m * 10, f, s_)
    g += T(146 + m * 10, y + 18, '%d min' % m, 13, fill='#f6e3a8', cls='mono')
S.append(slide(3, 'Ce qui va sur la feuille',
    head('Avant d\'écrire', 'Ce qui va sur la feuille', 'n\'écrire que ce qui rapporte et qu\'on ne trouve pas sur Moodle.')
    + '<div class="content"><div class="cols2">'
    '<div><div class="card r" data-s="1"><div class="ct">Déjà sur Moodle : ne pas recopier</div><p>calc.exe (hex) · acétates · Pac-Man · doc des labos · datasheets ARM</p></div>'
    '<div class="card g" data-s="2"><div class="ct">Sur la feuille</div><p><b>Par cœur</b> : adresses, codes, ordres<br><b>Formules</b><br><b>Recettes</b> en flèches<br><b>Pièges</b> : +1, signé ?</p></div></div>'
    '<div data-s="3"><svg viewBox="0 0 560 230" width="560" height="230">' + g + '</svg></div>'
    '</div></div>'
    + caps(['Une feuille, c\'est peu : on trie d\'abord.',
            'Ce qui est disponible à l\'examen n\'a pas besoin d\'être écrit.',
            'Il reste quatre choses : par cœur, formules, recettes, pièges.',
            'Le temps de la révision guide la place de chaque carte.'])))

# ================================================================ 3. Plan de la feuille
def page_map(x, title, zones, s_):
    g = '<g data-s="%d">' % s_
    g += '<rect x="%d" y="24" width="250" height="324" rx="6" fill="#12151b" stroke="#4a5263" stroke-width="1.5"/>' % x
    g += T(x + 125, 16, title, 14, 'middle', extra=' font-weight="700"', fill='#f6e3a8')
    for (zx, zy, zw, zh, c, t) in zones:
        f, st = COLB[c]
        g += '<rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="%s" stroke="%s"/>' % (x + zx, zy, zw, zh, f, st)
        ts = t.split('|')
        for j, tt in enumerate(ts):
            g += T(x + zx + zw / 2, zy + zh / 2 + 4 + (j - (len(ts) - 1) / 2) * 13, tt, 11, 'middle')
    return g + '</g>'


rz = [(6, 30, 238, 108, 'v', 'Dessin : la puce'), (6, 142, 117, 78, 'v', '1 Interruptions'), (127, 142, 117, 78, 'v', '2 Pile'),
      (6, 224, 117, 78, 'r', '3 Virgule fixe'), (127, 224, 117, 78, 'r', '4 Flottant'), (6, 306, 117, 36, 'q', '11 Généraux'), (127, 306, 117, 36, 'q', 'Mes erreurs')]
vz = [(6, 30, 117, 92, 'b', '5 C++ ⇄ asm'), (127, 30, 117, 92, 'g', '6 Timers'), (6, 126, 117, 92, 'y', '7 DAC ADC'), (127, 126, 117, 92, 'c', '8 Comm.'),
      (6, 222, 117, 84, 'o', '9 Pac-Man'), (127, 222, 117, 84, 'q', '10 Réflexes'), (6, 310, 238, 22, 'b', '12 Instructions asm'), (6, 335, 238, 9, 'q', '')]
g = page_map(0, 'RECTO : le cœur', rz, 1) + page_map(280, 'VERSO : autour', vz, 2)
S.append(slide(3, 'Plan de la feuille',
    head('Organisation', 'Le plan : un dessin et dix cartes', 'savoir où chercher en 5 secondes.')
    + '<div class="content"><div style="display:grid;grid-template-columns:540px 1fr;gap:24px">'
    '<div><svg viewBox="0 0 540 352" width="540" height="352">' + g + '</svg></div>'
    '<div data-s="3"><div class="card g"><div class="ct">Écrire</div><p>Une couleur de stylo par thème<br>Formules encadrées<br>Pas de phrases : mots + flèches</p></div>'
    '<div class="card b"><div class="ct">Abréviations</div><p><b>→</b> donne · <b>⇒</b> donc · <b>≠</b> différent · <b>b3</b> bit 3 · <b>o</b> octet</p></div>'
    '<div class="card y"><div class="ct">Ordre</div><p>1. dessin · 2. cartes 1-4 · 3. verso</p></div></div>'
    '</div></div>'
    + caps(['Deux faces, une logique simple.',
            'Recto : le dessin de la puce, puis quatre cartes sur le cœur du processeur.',
            'Verso : six cartes sur ce qui entoure le cœur. En bas de chaque face : une case pour tes erreurs.',
            'Commence par le dessin : c\'est lui qui fixe la place.'])))

# ================================================================ 4. Le dessin central
VBS = ['0 0 800 344', '-6 14 312 124', '-6 132 312 86', '-6 214 312 116', '220 12 300 80', '250 84 280 162', '240 236 300 98',
       '440 14 360 90', '440 100 360 92', '440 190 360 150', '0 0 800 344']
vb = '|'.join('%d=%s' % (k, v) for k, v in enumerate(VBS))
S.append(slide(10, 'Le dessin',
    head('Le dessin qui résume presque tout', 'La puce annotée', 'une formule et 2-3 mots clés par bloc, de gauche à droite.')
    + '<div class="content" style="text-align:center">' + drawing_svg(True, 1200, 466, vb) + '</div>'
    + caps(['Le cadre : la puce et, à droite, les composants de Pac-Man.',
            'Horloge (piège : timers à 84 MHz) et CPU : rôle des registres, CONTROL, signé ou non.',
            'FPU (float seulement) et SysTick (24 bits, période).',
            'NVIC et flèche jaune : le chemin d\'une exception vers le CPU.',
            'Flash : la table des vecteurs.',
            'SRAM : le cadre de 8 registres. PC et LR en jaune.',
            'DMA : copie sans le CPU, double buffer.',
            'GPIO et timers.',
            'DAC (déclenché par TIM4, nourri par le DMA) et ADC.',
            'UART, I2C, SPI : ce qui les distingue.',
            'La ligne des IRQ. Touche Z pour agrandir.'])
    + sig('<b>STM32</b> : microcontrôleurs de ST · <b>CPU</b> = <i>Central Processing Unit</i> · <b>FPU</b> = <i>Floating-Point Unit</i> · <b>APB</b> : bus des périphériques · '
          '<b>GPIO</b> = <i>General-Purpose Input/Output</i> · <b>OD</b> = <i>open-drain</i> · <b>SS̄</b> : sélection d\'esclave (active à 0)')))

# ================================================================ 5-14. Les cartes
for b in BLOCS:
    n = len(b['groupes'])
    svg, H = mindmap(b, anim=True, width=1200, height=466)
    S.append(slide(n, 'Carte %d' % b['n'],
        head('Carte %d · %s' % (b['n'], b['face']), b['titre'], b['but'])
        + '<div class="content" style="text-align:center">' + svg + '</div>'
        + caps([b['intro']] + [g_[2] for g_ in b['groupes']])
        + sig(b['sig_'])))

# ================================================================ 15. Teste ta feuille
S.append(slide(0, 'Teste ta feuille',
    head('Révision', 'Teste ta feuille : trois questions faisables avec elle seule',
         'vérifier que les recettes suffisent : réponds en ne regardant que la feuille (ou les diapos des blocs).')
    + '<div class="content"><div class="q3">'
    + mcq('1. TIM2 a l\'IRQn 28. À quelle adresse est son vecteur ?', ['0x70', '0xB0', '0x1C', '0x6C'], 1,
          'Démarche : carte 1, « Vecteurs » : adresse = 4·(16 + IRQn) = 4·44 = 176 = 0xB0. 0x70 oublie le +16 (4·28).')
    + '<div class="fill"><div class="qq">2. Format 8 bits (1 signe, 4 exposant, 3 mantisse, biais 7), sans aucun encodage particulier. Plus grand nombre ?</div>'
    '<input data-ans="480" placeholder="valeur décimale"><button class="chk">Vérifier</button><button class="rst">Recommencer</button><span class="sol">480</span>'
    '<div class="why">Démarche : carte 4, « Extrêmes ». Sans cas spéciaux, Emax = 15 est normal : (2 − 2^−3)·2^(15−7) = 1,875 × 256 = 480.</div></div>'
    + mcq('3. Une méthode lit l\'attribut <code>int16_t step</code> situé à l\'offset 8 de l\'objet. Quelle instruction ?',
          ['LDRH R1, [R0, #8]', 'LDR R1, [R1, #8]', 'LDRSH R1, [R0, #8]', 'LDRSB R1, [R0, #8]'], 2,
          'Démarche : carte 5. this est dans R0 ; un int16 signé se charge avec LDRSH pour garder le signe. LDRH remplirait le haut avec des 0.')
    + '</div></div>'))

# ================================================================ 16. Lexique
S.append(lexique([
    ('AAPCS', 'ARM Architecture Procedure Call Standard'), ('ACK / NACK', '(Not) ACKnowledge'), ('ADC / DAC', 'Analog-to-Digital / Digital-to-Analog Converter'),
    ('AHB / APB', 'bus rapide / bus des périphériques'), ('ARPE', 'Auto-Reload Preload Enable'), ('CMSIS', 'Cortex Microcontroller Software Interface Standard'),
    ('CPAR / CMAR / CNDTR', 'adresse périph / adresse mémoire / nombre (DMA)'), ('CPOL / CPHA', 'Clock POLarity / PHAse (SPI)'), ('DMA', 'Direct Memory Access'),
    ('DSP / SIMD', 'Digital Signal Processing / Single Instruction Multiple Data'), ('FPCA', 'Floating-Point Context Active'), ('FPU / FPSCR', 'Floating-Point Unit / son registre d\'état'),
    ('GPIO', 'General-Purpose Input/Output'), ('HT / TC', 'Half Transfer / Transfer Complete'), ('I2C / SPI', 'Inter-Integrated Circuit / Serial Peripheral Interface'),
    ('IRQ / ISR', 'Interrupt ReQuest / Interrupt Service Routine'), ('LUT', 'Look-Up Table'), ('MSP / PSP', 'Main / Process Stack Pointer'),
    ('NVIC', 'Nested Vectored Interrupt Controller'), ('OC / IC', 'Output Compare / Input Capture'), ('PSC / ARR / CCR', 'PreSCaler / Auto-Reload / Capture-Compare Register'),
    ('PWM', 'Pulse-Width Modulation'), ('SAR', 'Successive Approximation Register'), ('UART', 'Universal Asynchronous Receiver-Transmitter'), ('ulp', 'unit in the last place')]))


# ================================================================ 17-18. Recto, verso
def page_slide(face, pid, caps_, title):
    n = len(caps_) - 1
    capsh = '<div class="capsR">' + ''.join('<div class="cap" data-s="%d" data-e="%d"><span class="n">%s</span><span>%s</span></div>'
                                             % (i, i, 'Départ' if i == 0 else 'Zone %d' % i, t) for i, t in enumerate(caps_)) + '</div>'
    return slide(n, title,
        '<div class="pagewrap">' + sheet(face, pid, hl=True) + '</div>'
        '<div class="pageside"><div class="kicker">La feuille complète</div><h2 style="margin:2px 0 6px;font-size:30px">%s</h2>' % title
        + '<div class="but"><b>But :</b> voir la face entière, zone par zone.</div>'
        '<button class="zoombtn" data-zoom="%s">Agrandir la page (Z)</button>' % pid + capsh
        + '<div class="card small" style="position:absolute;top:470px;left:0;right:0">Format lettre (8,5 × 11 po). Une couleur de stylo par thème.</div></div>')


# ================================================================ VERSION 3 : seulement l'introduction et la feuille finale
# (demande de l'étudiant le 9 déc. 2026 : il ne regarde que le résultat final ; les diapos de construction
#  ci-dessus restent dans le script mais ne sont plus publiées)
S = [slide(0, 'Introduction',
    head('Feuille de notes', 'Ma feuille de notes du final',
         'recopier à la main la feuille permise à l\'examen (lettre, recto-verso).')
    + '<div class="content"><div style="display:grid;grid-template-columns:540px 1fr;gap:28px">'
    '<div><svg viewBox="0 0 540 352" width="540" height="352">' + page_map(0, 'RECTO : le cœur', rz, 0) + page_map(280, 'VERSO : autour', vz, 0) + '</svg></div>'
    '<div><div class="card y"><div class="ct">Contenu</div><p>1 dessin de la puce<br>11 cartes mentales : mots clés, formules, recettes en flèches (la 11 : besoins généraux, tailles des types)<br>12 : tableau des instructions assembleur</p></div>'
    '<div class="card g"><div class="ct">À faire</div><p>Recopier à la main · une couleur par thème<br>Remplir « Mes erreurs à moi » pendant les examens pratiques</p></div>'
    '<div class="card b"><div class="ct">Navigation</div><p><span class="key">→</span> diapo suivante : recto, puis verso<br><span class="key">Z</span> agrandir la page</p></div></div>'
    '</div></div>')]

S.append(page_slide('recto', 'pg-recto', [
    'Le recto entier. Avance pour parcourir les zones.',
    'Le dessin de la puce : à faire en premier.',
    'Carte 1 : interruptions.',
    'Carte 2 : exception et pile.',
    'Carte 3 : virgule fixe.',
    'Carte 4 : virgule flottante.',
    'Carte 11 : besoins généraux (tailles des types, plages, hex).',
    'La place libre : tes propres erreurs (interruptions, nombres).'], 'Recto'))
S.append(page_slide('verso', 'pg-verso', [
    'Le verso entier.',
    'Carte 5 : C++ ⇄ assembleur.',
    'Carte 6 : timers.',
    'Carte 7 : DAC, ADC, DMA.',
    'Carte 8 : communication.',
    'Carte 9 : Pac-Man et labos.',
    'Carte 10 : réflexes d\'examen.',
    'Carte 12 : les instructions assembleur et les conditions Bcc.',
    'La place libre : tes propres erreurs (C++, périphériques).'], 'Verso'))

EXTRA = r'''
.slide svg.draw,.slide svg.mm{overflow:hidden;margin:0 auto;border-radius:8px}
.q3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;align-items:start}
.fill input{width:150px}
svg .bx.c{fill:#10272a;stroke:#2f7c84}
svg .bx.o{fill:#2a1d10;stroke:#9a6a30}
svg .bx.r{fill:#2a1517;stroke:#8a3a36}
svg .mmg{transition:opacity .45s}
svg .mmg.hl .mmb{stroke:#f2cc60;stroke-width:2.2}
/* ---- la feuille ---- */
.sheet{position:relative;width:816px;height:1056px;background-color:#12151b;background-image:linear-gradient(#1a1f28 1px,transparent 1px),linear-gradient(90deg,#1a1f28 1px,transparent 1px);background-size:12px 12px;border:1px solid #3a4250;border-radius:6px;padding:9px 12px;color:#dfe3ea;font-size:9px;overflow:hidden;box-shadow:0 10px 40px #000a;text-align:left}
.shead{display:flex;justify-content:space-between;align-items:baseline;font-size:9px;color:#9aa4b2;border-bottom:1px solid #2c323d;padding-bottom:2px;margin-bottom:4px}
.shead b{color:#f6e3a8;font-size:11.5px}
.drawzone{border-radius:6px;margin-bottom:6px}
.mgrid{display:grid;grid-template-columns:1fr 1fr;gap:7px}
.mgrid.r{height:670px;grid-template-rows:auto auto 1fr}
.mgrid.v{height:1012px;grid-template-rows:auto auto auto auto 1fr}
.asmcell{grid-column:span 2;padding:4px 7px;border-color:#3d6a9c;background:#111a26}
.asmh{display:flex;justify-content:space-between;align-items:baseline;color:#9fc4ea;font-size:9px;margin-bottom:3px}
.asmh b{color:#6cb6ff;font-size:11px}
.asmg{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}
table.asm{border-collapse:collapse;width:100%;font-size:8.6px;line-height:1.25}
table.asm th{text-align:left;color:#6cb6ff;font-size:9.2px;border-bottom:1px solid #3d6a9c;padding:0 2px 1px}
table.asm td{padding:1px 2px;border-bottom:1px solid #1f2b3a;color:#cfe3f7;vertical-align:top}
table.asm td:first-child{font-family:ui-monospace,Consolas,monospace;color:#f6e3a8;white-space:nowrap;padding-right:6px;font-weight:600}
.asmc{margin-top:4px;padding-top:3px;border-top:1px solid #3d6a9c;color:#cfe3f7;font-size:8.6px}
.asmc b{color:#f6e3a8;font-family:ui-monospace,Consolas,monospace}
.asmc i{color:#9fc4ea}
.mcell{border-radius:6px;border:1px solid #2c323d;background:#151821b0;padding:3px}
.mcell svg{display:block;width:100%;height:auto}
.mcell.mine{grid-column:span 2;overflow:hidden;padding:5px 8px;border:1px dashed #6b7280;background:transparent;color:#e3e6eb;font-size:10px}
.mcell.mine i{color:#8b94a3}
.mcell.mine.half{grid-column:span 1}
.lnv{border-bottom:1px dashed #3a4250;height:18px}
.lnv.err{height:auto;min-height:18px;padding:3px 0 2px 10px;font-size:9.4px;color:#ffd2cc;border-left:2px solid #ff8b80;line-height:1.3}
.lnv.err b{color:#ffb4ab}
.t-int{border-color:#6b4f99}.t-num{border-color:#8a3a36}.t-cpp{border-color:#3d6a9c}.t-tim{border-color:#2f6b3f}
.t-conv{border-color:#8a7430}.t-com{border-color:#2f7c84}.t-lab{border-color:#9a6a30}.t-qcm{border-color:#4a5263}
/* ---- diapos recto / verso ---- */
.pagewrap{position:absolute;left:30px;top:6px;width:528px;height:684px}
.pagewrap>.sheet{transform:scale(.6458);transform-origin:top left}
.sheet .mcell.hl,.sheet .drawzone.hl{outline:2px solid #f2cc60;outline-offset:1px;box-shadow:0 0 18px #f2cc6066}
.pageside{position:absolute;left:600px;right:40px;top:14px;bottom:10px}
.capsR{position:relative;height:150px;margin-top:14px}
.capsR .cap{position:absolute;inset:0;font-size:17px}
.zoombtn{margin-top:12px;background:#13202f;color:var(--ink);border:1px solid #3d6a9c;border-radius:6px;padding:7px 16px;font-size:15px;cursor:pointer}
.zoombtn:hover{border-color:var(--accent)}
#zoom{position:fixed;inset:0;background:#06080bf2;z-index:50;display:none;overflow:auto}
#zoom .zbar{position:sticky;top:0;display:flex;justify-content:space-between;align-items:center;padding:8px 20px;background:#12151b;border-bottom:1px solid #2c323d;color:#9aa4b2;font-size:14px;z-index:2}
#zoom .zbar button{background:#1e222b;color:#e3e6eb;border:1px solid #3a4250;border-radius:6px;padding:5px 14px;cursor:pointer;font-size:14px}
#zoom .zin{margin:18px auto 40px;position:relative}
'''

ZOOM = r'''
<div id="zoom"><div class="zbar"><span>Vue agrandie · fais défiler · <b>Échap</b> ou <b>Z</b> pour fermer</span><span><button id="zm">−</button> <button id="zp">+</button> <button id="zc">Fermer</button></span></div><div class="zin"></div></div>
<script>
(function(){
const z=document.getElementById('zoom'),zin=z.querySelector('.zin');let src=null,k=1;
function draw(){zin.innerHTML='';const c=src.cloneNode(true);c.removeAttribute('id');c.removeAttribute('data-vb');
  c.querySelectorAll('.hl').forEach(e=>e.classList.remove('hl'));c.querySelectorAll('[data-s]').forEach(e=>e.classList.remove('off'));
  let w,h;if(c.tagName.toLowerCase()==='svg'){c.setAttribute('viewBox','0 0 800 344');w=800;h=344;c.setAttribute('width',w);c.setAttribute('height',h);c.style.background='#0f1115';c.style.borderRadius='10px';}
  else{w=816;h=1056;}
  c.style.transform='scale('+k+')';c.style.transformOrigin='top left';c.style.position='absolute';c.style.left='0';c.style.top='0';
  zin.style.width=(w*k)+'px';zin.style.height=(h*k)+'px';zin.appendChild(c);}
function open(el){src=el;const w=el.tagName.toLowerCase()==='svg'?800:816;k=Math.min(el.tagName.toLowerCase()==='svg'?2.2:1.7,(innerWidth-50)/w);draw();z.style.display='block';z.scrollTop=0;}
function close(){z.style.display='none';}
function target(){const s=document.querySelector('.slide.cur');if(!s)return null;return s.querySelector('.sheet')||s.querySelector('svg.draw');}
document.querySelectorAll('[data-zoom]').forEach(b=>b.onclick=()=>open(document.getElementById(b.dataset.zoom)));
document.getElementById('zc').onclick=close;
document.getElementById('zp').onclick=()=>{k*=1.15;draw();};
document.getElementById('zm').onclick=()=>{k/=1.15;draw();};
window.addEventListener('keydown',e=>{
  if(z.style.display==='block'){if(e.key==='Escape'||e.key==='z'||e.key==='Z')close();
    else if(e.key==='+'||e.key==='='){k*=1.15;draw();}else if(e.key==='-'){k/=1.15;draw();}
    else if(['ArrowDown','ArrowUp','PageDown','PageUp',' '].includes(e.key))return;
    e.stopImmediatePropagation();if(e.key!=='Tab')e.preventDefault();return;}
  if((e.key==='z'||e.key==='Z')&&e.target.tagName!=='INPUT'){const t=target();if(t){open(t);e.stopImmediatePropagation();e.preventDefault();}}
},true);
document.querySelectorAll('.slide svg.draw').forEach(s=>{s.style.cursor='zoom-in';s.onclick=()=>open(s);});
document.querySelectorAll('.pagewrap .sheet').forEach(s=>{s.style.cursor='zoom-in';s.onclick=()=>open(s);});
})();
</script>
'''

ecrire(OUT, 'ELE3312 – Diaporama 9 : ma feuille de notes', '<a href="0_plan_etude.html">Préparation du final</a>', S, CSS2 + EXTRA)
# le calque de zoom doit être hors de #stage (qui est transformé)
with open(OUT, encoding='utf-8') as f:
    html = f.read()
html = html.replace('</body>', ZOOM + '</body>', 1)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(html)
