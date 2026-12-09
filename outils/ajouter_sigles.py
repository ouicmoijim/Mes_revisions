#!/usr/bin/env python3
"""Insère la signification de chaque sigle à sa première apparition visible
dans chaque document, plus un lexique en fin de document."""
import re, sys, unicodedata
from html.parser import HTMLParser

# (regex, expansion (HTML), mots qui prouvent qu'il est déjà expliqué juste à côté, ctx, nctx)
# Dans l'expansion, \1 \2 ... renvoient aux groupes du regex.
E = []
def S(rx, exp, check=None, ctx=None, nctx=None, key=None):
    mi = re.match(r'<i>([^<]+)</i>', exp)
    if mi and '\\' not in mi.group(1):
        check = ' '.join(mi.group(1).lower().split()[:2])
    E.append(dict(rx=re.compile(r'(?<![\w.\-])(?:' + rx + r')(?![\w])'), exp=exp,
                  check=check, ctx=ctx, nctx=nctx, key=key or rx))

REGCTX = r'LR|SP|xPSR|R\d|registre|pile|instruction|\+\s?\d|adresse|compteur|saut|branch'
ORDI = r'ordinateur|USB|console|[Pp]utty|terminal|câble|carte ou le PC|vers le PC|sur le PC|PC, capteur|un PC|PC ↔|↔ PC'
ITCTX = r'IT\s+(?:LE|LT|EQ|NE|GE|GT|HI|LS|CC|CS)\b|blocs? IT|flags IT|ITE'

# --- Processeur et interruptions
S(r'CPU', '<i>Central Processing Unit</i> : le processeur, la partie qui exécute les instructions', 'central')
S(r'FPU', '<i>Floating-Point Unit</i> : unité de calcul en virgule flottante, le circuit du processeur qui fait les calculs sur les <code>float</code>', 'floating')
S(r'Cortex-M4|Cortex-M3', 'le cœur de processeur conçu par ARM et intégré au microcontrôleur ; M = gamme microcontrôleur, le M4 ajoute des instructions DSP et une FPU', 'cœur', key='Cortex-M4')
S(r'ARM', '<i>Advanced RISC Machines</i> : l\'entreprise qui conçoit le cœur du processeur et son jeu d\'instructions', 'advanced')
S(r'RISC', '<i>Reduced Instruction Set Computer</i> : processeur à instructions simples et rapides', 'reduced')
S(r'STM32(?:F4\w*)?', 'famille de microcontrôleurs de STMicroelectronics ; la carte du cours utilise le STM32F446RE', 'stmicro', key='STM32')
S(r'ST', '<i>STMicroelectronics</i> : le fabricant du microcontrôleur (il ajoute les périphériques autour du cœur ARM)', 'stmicro')
S(r'NVIC', '<i>Nested Vectored Interrupt Controller</i> : le contrôleur d\'interruptions du processeur, qui active, met en attente et classe par priorité les interruptions', 'nested')
S(r'ISR', '<i>Interrupt Service Routine</i> : la fonction exécutée automatiquement quand l\'interruption arrive', 'service')
S(r'IRQn', '<i>Interrupt ReQuest number</i> : le numéro d\'une interruption dans la numérotation CMSIS', 'number')
S(r'IRQ', '<i>Interrupt ReQuest</i> : demande d\'interruption envoyée par un périphérique', 'request')
S(r'NMI', '<i>Non-Maskable Interrupt</i> : interruption qu\'on ne peut pas masquer', 'non-maskable')
S(r'HF', '<i>HardFault</i> : l\'exception déclenchée par une erreur grave', 'hardfault')
S(r'EXTI\d*', '<i>EXTernal Interrupt</i> : contrôleur qui déclenche une interruption sur un front d\'une broche', 'external', key='EXTI')
S(r'EXTICR', '<i>EXTI Configuration Register</i> : choisit quel port est relié à chaque ligne EXTI', 'configuration')
S(r'IMR', '<i>Interrupt Mask Register</i> : autorise chaque ligne EXTI', 'mask')
S(r'RTSR', '<i>Rising Trigger Selection Register</i> : déclenchement sur front montant', 'rising')
S(r'PR', '<i>Pending Register</i> : indique quelle ligne est en attente', 'pending')
S(r'HAL', '<i>Hardware Abstraction Layer</i> : la bibliothèque de ST qui cache les registres derrière des fonctions <code>HAL_...</code>', 'abstraction')
S(r'CMSIS', '<i>Cortex Microcontroller Software Interface Standard</i> : la bibliothèque standard d\'ARM (noms des registres, fonctions <code>NVIC_...</code>, fonctions DSP)', 'standard')
S(r'AAPCS', '<i>ARM Architecture Procedure Call Standard</i> : la convention d\'appel des fonctions (registres des arguments, registres à préserver)', 'procedure')
S(r'ABI', '<i>Application Binary Interface</i> : les règles binaires communes (appels de fonctions, noms) qui permettent de lier du code compilé séparément', 'binary')
S(r'SP', '<i>Stack Pointer</i> : pointeur de pile (registre R13)', 'stack')
S(r'LR', '<i>Link Register</i> : registre de lien (R14), qui garde l\'adresse de retour', 'link')
S(r'PC', '<i>Program Counter</i> : compteur de programme (R15), l\'adresse de l\'instruction en cours', 'program', nctx=ORDI, key='PC-reg')
S(r'PC', '<i>Personal Computer</i> : ici, l\'ordinateur relié à la carte', 'ordinateur', ctx=ORDI, key='PC-ordi')
S(r'MSP', '<i>Main Stack Pointer</i> : le pointeur de la pile principale', 'main stack')
S(r'PSP', '<i>Process Stack Pointer</i> : le pointeur de la pile des tâches (processus)', 'process')
S(r'xPSR', '<i>Program Status Register</i> : registre d\'état (flags N, Z, C, V et numéro de l\'exception)', 'status')
S(r'IPSR', '<i>Interrupt Program Status Register</i> : la partie de xPSR qui contient le numéro de l\'exception en cours', 'interrupt program')
S(r'APSR', '<i>Application Program Status Register</i> : la partie de xPSR qui contient les flags N, Z, C, V', 'application')
S(r'CONTROL', 'registre spécial du processeur qui choisit la pile (bit SPSEL), le niveau de privilège (nPRIV) et indique si la FPU est utilisée (FPCA)', 'spsel')
S(r'SPSEL', '<i>Stack Pointer SELect</i> : bit qui choisit MSP ou PSP en mode Thread', 'select')
S(r'FPCA', '<i>Floating-Point Context Active</i> : bit qui indique que la FPU a été utilisée', 'context')
S(r'nPRIV', '<i>not PRIVileged</i> : bit à 1 si le code tourne sans privilèges', 'privileg')
S(r'EXC_RETURN', '<i>EXCeption RETURN</i> : valeur spéciale mise dans LR à l\'entrée d\'une interruption ; un <code>BX LR</code> avec elle déclenche le retour d\'interruption', 'exception')
S(r'PRIMASK', '<i>PRIority MASK</i> : bit qui bloque toutes les interruptions sauf NMI et HardFault', 'priority')
S(r'FAULTMASK', '<i>FAULT MASK</i> : bloque aussi HardFault', 'fault')
S(r'BASEPRI', '<i>BASE PRIority</i> : masque les interruptions dont la priorité est moins urgente qu\'un seuil', 'base')
S(r'ISER', '<i>Interrupt Set-Enable Register</i> : écrire 1 active une IRQ', 'set-enable')
S(r'ICER', '<i>Interrupt Clear-Enable Register</i> : écrire 1 désactive une IRQ', 'clear-enable')
S(r'ISPR', '<i>Interrupt Set-Pending Register</i> : met une IRQ en attente', 'set-pending')
S(r'ICPR', '<i>Interrupt Clear-Pending Register</i> : retire une IRQ de l\'attente', 'clear-pending')
S(r'IABR', '<i>Interrupt Active Bit Register</i> : indique les IRQ en cours de traitement', 'active')
S(r'IP', '<i>Interrupt Priority</i> : registre des priorités, un octet par IRQ', 'priority')
S(r'CTRL', '<i>ConTRoL</i> : registre de contrôle du SysTick', 'control')
S(r'TICKINT', '<i>TICK INTerrupt</i> : bit qui autorise l\'interruption du SysTick', 'interrupt')
S(r'CLKSOURCE', '<i>CLocK SOURCE</i> : bit qui choisit l\'horloge du SysTick', 'clock')
S(r'FPSCR', '<i>Floating-Point Status and Control Register</i> : registre d\'état et de configuration de la FPU (flags, mode d\'arrondi)', 'status')
S(r'CPACR', '<i>CoProcessor Access Control Register</i> : registre qui donne accès à la FPU (l\'active)', 'coprocessor')
S(r'SCB', '<i>System Control Block</i> : bloc de registres de configuration du processeur', 'system control')
S(r'CFSR', '<i>Configurable Fault Status Register</i> : registre qui explique la cause d\'une faute', 'fault status')
S(r'FPCCR|FPCAR', '<i>Floating-Point Context Control / Address Register</i> : registres qui règlent l\'empilement des registres de la FPU', 'context', key='FPCCR')
S(r'NOCP', '<i>NO CoProcessor</i> : faute levée si on utilise la FPU sans l\'avoir activée', 'coprocessor')
S(r'IT', '<i>If-Then</i> : instruction qui rend conditionnelles les 1 à 4 instructions suivantes', 'if-then', ctx=ITCTX, key='IT-ifthen')
S(r'IT', '<i>InTerrupt</i> : mode par interruption (suffixe <code>_IT</code> des fonctions HAL)', 'interrupt', nctx=ITCTX, key='IT-interrupt')
S(r'FP', '<i>Floating Point</i> : virgule flottante', 'floating')
# --- Mémoire, bus, horloges, GPIO
S(r'RAM', '<i>Random Access Memory</i> : mémoire vive, où sont les variables', 'random')
S(r'SRAM', '<i>Static RAM</i> : la mémoire vive du microcontrôleur', 'static')
S(r'RCC', '<i>Reset and Clock Control</i> : le périphérique qui distribue (et active) les horloges', 'clock')
S(r'SYSCFG', '<i>SYStem ConFiGuration</i> : périphérique de configuration (choix du port pour EXTI)', 'configuration')
S(r'(AHB|APB)(\d?)ENR', '<i>\\1\\2 clock ENable Register</i> : registre du RCC qui active l\'horloge des périphériques de ce bus', 'enable', key='ENR')
S(r'AHB\d?', '<i>Advanced High-performance Bus</i> : bus rapide qui relie le processeur à la mémoire et aux GPIO', 'high-perf', key='AHB')
S(r'APB\d?', '<i>Advanced Peripheral Bus</i> : bus plus lent des périphériques (APB1 et APB2)', 'peripheral bus', key='APB')
S(r'PLL', '<i>Phase-Locked Loop</i> : circuit qui multiplie la fréquence d\'horloge', 'phase')
S(r'HSI', '<i>High-Speed Internal</i> : l\'oscillateur interne de 16 MHz', 'internal')
S(r'PCLK\d?', '<i>Peripheral CLocK</i> : l\'horloge du bus des périphériques (PCLK1 pour APB1, PCLK2 pour APB2)', 'peripheral clock', key='PCLK')
S(r'GPIO[A-H]?', '<i>General-Purpose Input/Output</i> : les broches d\'entrée/sortie numériques (ports A, B, C…)', 'general', key='GPIO')
S(r'P([A-H])(\d{1,2})', 'broche (<i>pin</i>) \\2 du port \\1', 'broche', key='pin')
S(r'MODER', '<i>MODE Register</i> : choisit entrée, sortie, fonction alternative ou analogique pour chaque broche', 'mode register')
S(r'OTYPER', '<i>Output TYPE Register</i> : sortie push-pull ou open-drain', 'type')
S(r'PUPDR', '<i>Pull-Up/Pull-Down Register</i> : active une résistance de rappel vers 1 ou vers 0', 'pull')
S(r'IDR', '<i>Input Data Register</i> : on y lit l\'état des broches', 'input data')
S(r'ODR', '<i>Output Data Register</i> : on y écrit l\'état des sorties', 'output data')
S(r'BSRR', '<i>Bit Set/Reset Register</i> : met une broche à 1 ou à 0 sans toucher aux autres', 'set/reset')
S(r'AF', '<i>Alternate Function</i> : la broche est pilotée par un périphérique (UART, timer…)', 'alternate')
S(r'OD', '<i>Open-Drain</i> : sortie qui peut seulement tirer vers 0', 'open-drain')
S(r'ASCII', '<i>American Standard Code for Information Interchange</i> : code qui associe un nombre à chaque caractère', 'american')
# --- Timers
S(r'TIM(\d+|x)', '<i>TIMer</i> numéro \\1 : un des périphériques timers', 'timer', key='TIM')
S(r'PSC', '<i>PreSCaler</i> : prédiviseur, divise l\'horloge du timer par PSC + 1', 'prescaler')
S(r'ARR', '<i>Auto-Reload Register</i> : valeur maximale du compteur avant de revenir à 0', 'auto-reload')
S(r'CNT', '<i>CouNTer</i> : le compteur du timer', 'counter')
S(r'CCR(\d|x)?', '<i>Capture/Compare Register</i> : valeur comparée au compteur (compare) ou copie du compteur lors d\'un front (capture)', 'capture', key='CCR')
S(r'CH(\d)', '<i>CHannel</i> : canal \\1 du timer, relié à une broche', 'channel', key='CH')
S(r'DIER', '<i>DMA/Interrupt Enable Register</i> : autorise chaque flag du timer à déclencher une interruption (ou un DMA)', 'enable register')
S(r'SR', '<i>Status Register</i> : registre des flags du périphérique', 'status')
S(r'CR1', '<i>Control Register 1</i> : registre de configuration principal du périphérique', 'control')
S(r'UIF', '<i>Update Interrupt Flag</i> : flag levé quand le compteur déborde', 'update interrupt flag')
S(r'UIE', '<i>Update Interrupt Enable</i> : autorise UIF à déclencher une interruption', 'update interrupt enable')
S(r'UEV', '<i>Update EVent</i> : l\'événement de débordement du compteur', 'event')
S(r'CC(\d|x)IF', '<i>Capture/Compare \\1 Interrupt Flag</i> : flag d\'une capture ou d\'une comparaison sur le canal \\1', 'interrupt flag', key='CCIF')
S(r'CC(\d|x)IE', '<i>Capture/Compare \\1 Interrupt Enable</i> : autorise ce flag à déclencher une interruption', 'interrupt enable', key='CCIE')
S(r'OCM', '<i>Output Compare Mode</i> : les bits qui choisissent ce que fait la sortie quand CNT = CCR', 'output compare')
S(r'OCREF', '<i>Output Compare REFerence</i> : le signal interne produit par la comparaison, avant la polarité', 'reference')
S(r'ARPE', '<i>Auto-Reload Preload Enable</i> : la nouvelle valeur d\'ARR ne s\'applique qu\'au prochain débordement', 'preload')
S(r'CEN', '<i>Counter ENable</i> : bit qui démarre le compteur', 'enable')
S(r'RCR', '<i>Repetition Counter Register</i> : compte les débordements avant un update (timers avancés)', 'repetition')
S(r'TRGO', '<i>TRiGger Output</i> : signal de déclenchement envoyé par le timer à un autre périphérique (DAC, ADC)', 'trigger')
S(r'PWM\d?', '<i>Pulse Width Modulation</i> : modulation de largeur d\'impulsion, un signal carré dont on règle le temps à 1', 'pulse', key='PWM')
S(r'LED', '<i>Light-Emitting Diode</i> : diode électroluminescente', 'light')
S(r'DEL', 'diode électroluminescente (LED en anglais)', 'diode')
S(r'RGB', '<i>Red Green Blue</i> : rouge, vert, bleu', 'red')
# --- Convertisseurs et DMA
S(r'DAC', '<i>Digital-to-Analog Converter</i> : convertisseur numérique → analogique, transforme un nombre en tension', 'digital-to-analog')
S(r'ADC\d?', '<i>Analog-to-Digital Converter</i> : convertisseur analogique → numérique, mesure une tension et la transforme en nombre', 'analog-to-digital', key='ADC')
S(r'CNA', 'Convertisseur Numérique-Analogique (DAC en anglais)', 'convertisseur')
S(r'CAN', 'Convertisseur Analogique-Numérique (ADC en anglais)', 'convertisseur')
S(r'DMA\d?', '<i>Direct Memory Access</i> : accès direct à la mémoire, un circuit qui copie des données sans passer par le CPU', 'direct memory', key='DMA')
S(r'LSB', '<i>Least Significant Bit</i> : bit de poids faible ; pour un convertisseur, le plus petit pas de tension', 'least')
S(r'MSB', '<i>Most Significant Bit</i> : bit de poids fort', 'most')
S(r'LUT', '<i>Look-Up Table</i> : table de valeurs calculées d\'avance (ex. un sinus)', 'look-up')
S(r'SAR', '<i>Successive Approximation Register</i> : ADC qui trouve la valeur par recherche binaire, un bit par cycle', 'successive')
S(r'RC', 'circuit Résistance-Condensateur', 'résistance')
S(r'EOC', '<i>End Of Conversion</i> : flag de fin de conversion', 'end of')
S(r'SMPR\d?', '<i>SaMPle time Register</i> : règle la durée d\'échantillonnage de chaque canal', 'sample', key='SMPR')
S(r'DHR\w*', '<i>Data Holding Register</i> : registre où l\'on écrit la valeur à convertir (12R1 = 12 bits, alignée à droite, canal 1)', 'holding', key='DHR')
S(r'DR', '<i>Data Register</i> : registre de données du périphérique', 'data')
S(r'CMAR', '<i>Channel Memory Address Register</i> : adresse en mémoire du transfert DMA', 'memory address')
S(r'CPAR', '<i>Channel Peripheral Address Register</i> : adresse du périphérique pour le DMA', 'peripheral address')
S(r'CNDTR', '<i>Channel Number of Data To transfer Register</i> : nombre de données à transférer', 'number')
S(r'NDT', '<i>Number of Data to Transfer</i> : nombre de données à transférer', 'number')
S(r'HT', '<i>Half Transfer</i> : la moitié du transfert est faite', 'half')
S(r'TC', '<i>Transfer Complete</i> : transfert (ou transmission) terminé', 'complete')
S(r'TE', '<i>Transfer Error</i> : erreur de transfert', 'error')
S(r'MIDI', '<i>Musical Instrument Digital Interface</i> : norme qui numérote les notes de musique', 'musical')
S(r'IN(\d+)', '<i>INput</i> \\1 : entrée (canal) \\1 de l\'ADC', 'input', key='IN')
# --- Communication
S(r'UART\d*', '<i>Universal Asynchronous Receiver-Transmitter</i> : liaison série sans horloge partagée (fils TX et RX)', 'asynchronous', key='UART')
S(r'USART(?:\d|x)?', '<i>Universal Synchronous/Asynchronous Receiver-Transmitter</i> : UART qui peut aussi fonctionner avec une horloge', 'synchronous', key='USART')
S(r'TX', '<i>Transmit</i> : le fil d\'émission', 'transmi')
S(r'RX', '<i>Receive</i> : le fil de réception', 'receiv')
S(r'GND', '<i>GrouND</i> : la masse (0 V commun)', 'ground')
S(r'RXNE', '<i>Receive data register Not Empty</i> : un octet reçu attend d\'être lu', 'not empty')
S(r'TXE', '<i>Transmit data register Empty</i> : on peut écrire l\'octet suivant', 'empty')
S(r'ORE', '<i>OverRun Error</i> : un octet est arrivé avant que le précédent soit lu', 'overrun')
S(r'BRR', '<i>Baud Rate Register</i> : registre qui fixe la vitesse de l\'UART', 'baud rate')
S(r'OVER8', '<i>OVERsampling by 8</i> : échantillonnage de chaque bit 8 fois au lieu de 16', 'oversampling')
S(r'USARTDIV', '<i>USART DIVider</i> : diviseur de l\'horloge qui donne le baudrate', 'divider')
S(r'I2C\d?', '<i>Inter-Integrated Circuit</i> : bus série à 2 fils (SDA, SCL), avec adresses', 'inter-integrated', key='I2C')
S(r'SDA', '<i>Serial DAta</i> : la ligne de données de l\'I2C', 'serial data')
S(r'SCL', '<i>Serial CLock</i> : la ligne d\'horloge de l\'I2C', 'serial clock')
S(r'ACK', '<i>ACKnowledge</i> : accusé de réception', 'acknowledge')
S(r'NACK', '<i>Not ACKnowledge</i> : pas d\'accusé de réception', 'not ack')
S(r'SPI\d?', '<i>Serial Peripheral Interface</i> : bus série synchrone rapide, 1 maître et des esclaves', 'serial peripheral', key='SPI')
S(r'SCLK', '<i>Serial CLocK</i> : l\'horloge du SPI', 'serial clock')
S(r'MOSI', '<i>Master Out Slave In</i> : données du maître vers l\'esclave', 'master out')
S(r'MISO', '<i>Master In Slave Out</i> : données de l\'esclave vers le maître', 'master in')
S(r'SS', '<i>Slave Select</i> : ligne qui choisit l\'esclave (active à 0)', 'slave select')
S(r'CS', '<i>Chip Select</i> : sélection de puce (même rôle que SS) ; dans un paquet, CS veut aussi dire <i>checksum</i> (somme de contrôle)', 'chip select')
S(r'CPOL', '<i>Clock POLarity</i> : niveau de l\'horloge au repos', 'polarity')
S(r'CPHA', '<i>Clock PHAse</i> : front sur lequel on lit les données', 'phase')
S(r'MPU', '<i>Motion Processing Unit</i> : le MPU-6050 est le capteur de mouvement (accéléromètre + gyroscope)', 'motion')
S(r'AD0', '<i>ADdress bit 0</i> : broche du MPU-6050 qui choisit le dernier bit de son adresse', 'address')
S(r'USB', '<i>Universal Serial Bus</i>', 'universal')
S(r'RS', '<i>Recommended Standard</i> : normes de liaison série (RS-232, RS-422, RS-485)', 'recommended')
S(r'LCD', '<i>Liquid Crystal Display</i> : écran à cristaux liquides', 'liquid')
# --- Nombres et DSP
S(r'IEEE', '<i>Institute of Electrical and Electronics Engineers</i> : l\'organisme qui a écrit la norme 754 des nombres flottants', 'institute')
S(r'NaN', '<i>Not a Number</i> : résultat invalide (ex. 0/0)', 'not a number')
S(r'U?Q(?:\d+|[mac])\.(?:\d+|[nbd])', 'notation de la virgule fixe : Q = nombre à virgule fixe signé, UQ = non signé (<i>Unsigned</i>) ; le chiffre avant le point = bits de la partie entière, après = bits de la fraction', 'virgule fixe', key='Qmn')
S(r'Q(7|15|31)', 'format virgule fixe signé de CMSIS avec \\1 bits de fraction (valeurs entre −1 et 1)', 'fraction', key='Qcmsis')
S(r'DSP', '<i>Digital Signal Processing</i> : traitement numérique du signal ; ici, instructions spéciales pour calculer vite (multiplier-accumuler, saturer)', 'digital signal')
S(r'SIMD', '<i>Single Instruction, Multiple Data</i> : une instruction qui traite plusieurs petites valeurs à la fois', 'single instruction')
S(r'FIR', '<i>Finite Impulse Response</i> : filtre numérique qui fait une somme pondérée des derniers échantillons', 'finite')
S(r'FFT', '<i>Fast Fourier Transform</i> : calcul rapide du spectre d\'un signal', 'fast')
S(r'GE', '<i>Greater or Equal</i> : flags mis par les instructions SIMD, un par octet ou demi-mot', 'greater')
S(r'GCC', '<i>GNU Compiler Collection</i> : le compilateur C/C++', 'compiler')
# --- Divers
S(r'QCM', 'Questions à Choix Multiples', 'choix multiples')

GRP = r'(?:/[A-Za-z]\w*|-\w+|\+\d+)+'
GLUE = r'(?:</?(?:b|i|strong|em|span|u|mark|small)(?:\s[^>]*)?>)+'

SKIP_TAGS = {'script', 'style', 'title', 'head', 'pre', 'svg', 'summary', 'nav',
             'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'select', 'option', 'textarea', 'th', 'input'}
SKIP_CLASSES = {'crumb', 'map', 'topbar', 'src', 'toolbar', 'fields', 'blank',
                'diagram', 'frame', 'arrow', 'blk', 'seg', 'explorer', 'diff', 'sigle'}
AFTER_TAGS = {'code', 'kbd', 'sub', 'sup', 'a'}  # on insère après la balise fermante
VOID = {'br', 'img', 'input', 'meta', 'hr', 'wbr', 'source', 'link', 'col', 'area', 'base', 'embed', 'track', 'param'}


def strip(h):
    h = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', h, flags=re.S)
    h = re.sub(r'<[^>]+>', ' ', h)
    h = h.replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&').replace('&nbsp;', ' ')
    return ' '.join(h.split())


class P(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src
        self.lines = [0]
        for m in re.finditer('\n', src):
            self.lines.append(m.end())
        self.stack = []      # (tag, classes, start_offset)
        self.done = set()    # clés déjà introduites
        self.ins = []        # (offset, html)
        self.pending = {}    # id(stack entry) -> list of html to insert after end tag
        self.glossary = []   # (affichage, expansion)
        self.inbody = False
        self.seen = {}

    def off(self):
        l, c = self.getpos()
        return self.lines[l - 1] + c

    def handle_starttag(self, tag, attrs):
        if tag == 'body':
            self.inbody = True
        if tag in VOID:
            return
        cls = set((dict(attrs).get('class') or '').split())
        self.stack.append([tag, cls, []])

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                ent = self.stack[i]
                if ent[2]:
                    end = self.src.index('>', self.off()) + 1
                    for h in ent[2]:
                        self.ins.append((end, h))
                del self.stack[i:]
                return

    def skipped(self):
        for t, cls, _ in self.stack:
            if t in SKIP_TAGS or cls & SKIP_CLASSES:
                return True
        return False

    def handle_data(self, data):
        if not self.inbody or any(t in ('script', 'style', 'head', 'title') for t, _, _ in self.stack):
            return
        if self.skipped():
            for e in E:
                if e['key'] not in self.done and e['key'] not in self.seen:
                    m = e['rx'].search(data)
                    if m and not e['ctx'] and not e['nctx']:
                        self.seen[e['key']] = (m.group(0), m.expand(e['exp']))
            return
        base = self.off()
        hits = []
        for e in E:
            if e['key'] in self.done:
                continue
            for m in e['rx'].finditer(data):
                g = re.match(GRP, data[m.end():])
                if g and not all(re.fullmatch(r'[A-Z][A-Z0-9x]*', w) for w in re.findall(r'/([\w]+)', g.group(0))):
                    continue  # ex. « DMA/Interrupt » : partie d'une expression déjà expliquée
                a = base + m.start()
                lb = re.sub(GLUE + '$', '', self.src[max(0, a - 300):a])
                la = re.sub('^' + GLUE, '', self.src[a + len(m.group(0)):a + 300])
                if (lb and lb[-1].isalnum()) or (la and la[0].isalnum()):
                    continue
                ctxwin = strip(self.src[max(0, a - 300):a])[-60:] + ' ' + m.group(0) + ' ' + strip(self.src[a + len(m.group(0)):a + 400])[:60]
                if e['ctx'] and not re.search(e['ctx'], ctxwin):
                    continue
                if e['nctx'] and re.search(e['nctx'], ctxwin):
                    continue
                hits.append((m.start(), m, e))
                break
        hits.sort(key=lambda h: h[0])
        for pos, m, e in hits:
            if e['key'] in self.done:
                continue
            # PC-reg et PC-ordi partagent le mot : une seule intro par occurrence
            self.done.add(e['key'])
            exp = m.expand(e['exp']).replace('(', '[').replace(')', ']')
            disp = m.group(0)
            a = base + m.end()
            after = strip(self.src[a:a + 600])[:170].lower()
            before = strip(self.src[max(0, a - 400):base + m.start()])[-90:].lower()
            self.glossary.append((disp, exp))
            if e['check'] and (e['check'] in after or e['check'] in before):
                continue  # déjà expliqué sur place
            g = re.match(GRP, data[m.end():])
            if g:
                a += len(g.group(0))
            while a < len(self.src) and unicodedata.combining(self.src[a]):
                a += 1
            html = (disp, exp, bool(g))
            # insérer après une balise inline englobante (code, a…)
            target = None
            for ent in reversed(self.stack):
                if ent[0] in AFTER_TAGS:
                    target = ent
                elif ent[0] in {'strong', 'b', 'em', 'i', 'span'}:
                    continue
                else:
                    break
            if target is not None:
                target[2].append(html)
            else:
                self.ins.append((a, html))


CSS = '''  .sigle { color:#bfb0e6; font-size:0.86em; font-weight:normal; font-style:normal; }
  .sigle i { color:#d6cbf3; }
  .sigle code { font-size:0.95em; }
  table.lexique td:first-child { font-family: ui-monospace, Consolas, monospace; white-space:nowrap; color:#d6cbf3; }
'''


def process(path):
    src = open(path, encoding='utf-8').read()
    if 'class="sigle"' in src:
        print('déjà traité :', path); return
    p = P(src)
    p.feed(src)
    for k, g in p.seen.items():
        if k not in p.done:
            p.glossary.append(g)
    out = src
    byoff = {}
    for off, h in p.ins:
        byoff.setdefault(off, []).append(h)
    for off in sorted(byoff, reverse=True):
        hs = byoff[off]
        multi = len(hs) > 1 or hs[0][2]
        txt = ' ; '.join((d + ' : ' + x) if multi else x for d, x, _ in hs)
        out = out[:off] + ' <span class="sigle">(' + txt + ')</span>' + out[off:]
    # CSS
    out = out.replace('</style>', CSS + '</style>', 1)
    # lexique
    rows = '\n'.join('<tr><td>%s</td><td>%s</td></tr>' % (d, x) for d, x in sorted(p.glossary, key=lambda g: g[0].lower()))
    lex = ('\n<h2 id="lexique">Lexique des sigles de ce document</h2>\n'
           '<p>Chaque sigle est expliqué entre parenthèses la première fois qu\'il apparaît. '
           'Ce tableau les regroupe, par ordre alphabétique, pour les retrouver vite.</p>\n'
           '<table class="lexique">\n<tr><th>Sigle</th><th>Signification</th></tr>\n' + rows + '\n</table>\n')
    i = out.rindex('</main>')
    out = out[:i] + lex + out[i:]
    open(path, 'w', encoding='utf-8').write(out)
    print('%-40s %3d sigles, %3d insertions' % (path.split('/')[-1], len(p.glossary), len(p.ins)))


if __name__ == '__main__':
    for f in sys.argv[1:]:
        process(f)
