#!/usr/bin/env python3
"""Construit 1_mes_documents/diaporama_6_communication.html (diaporama animé du thème 6)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(__file__), '..', '1_mes_documents', 'diaporama_6_communication.html')
S = []


def box(x, y, w, h, cls='', hl='', s='', rx=8):
    a = (' data-hl="%s"' % hl if hl else '') + (' data-s="%s"' % s if s else '')
    return '<g%s><rect class="bx %s" x="%s" y="%s" width="%s" height="%s" rx="%s"/></g>' % (a, cls, x, y, w, h, rx)


def wire(d, hl='', s='', cls='wire', end='ah'):
    a = (' data-hl="%s"' % hl if hl else '') + (' data-s="%s"' % s if s else '')
    m = ' marker-end="url(#%s)"' % end if end else ''
    return '<path class="%s"%s d="%s"%s/>' % (cls, a, d, m)


# ---------------------------------------------------------------- 1. Accueil
plan = [(2, 'Les trois bus côte à côte : UART, I2C, SPI'), (3, 'La trame UART, bit par bit'),
        (4, 'Baudrates différents : pourquoi on reçoit 254'), (5, 'Bloquant, interruption ou DMA : qui travaille ?'),
        (6, 'Le message de Pac-Man et le buffer circulaire'), (7, 'Une lecture I2C du MPU-6050'),
        (8, 'Le SPI : deux registres à décalage en anneau'), (9, 'Révision : le paquet du défi (bourrage)'),
        (10, 'Révision : pour ta feuille de notes'), (11, 'Lexique des sigles')]
planh = ''.join('<li><a href="#" data-go="%d"><span class="pn">%d</span>%s</a></li>' % (n, n, t) for n, t in plan)
S.append(slide(0, 'Accueil du diaporama',
    head('Thème 6 sur 7 · Diaporama', 'La communication série, en images',
         'voir les bits passer sur les fils : trames UART, transactions I2C, échanges SPI, et les messages de Pac-Man.')
    + '<div class="content">' + chips(6, THEMES) + '<div class="cols2">'
    '<div><div class="card b"><div class="ct">Comment avancer</div>'
    '<p><span class="key">→</span> ou <span class="key">Espace</span> : étape suivante. <span class="key">←</span> : revenir. <span class="key">R</span> : recommencer la diapo.</p></div>'
    '<div class="card y"><div class="ct">Ce que l\'examen demande</div><p>Dessiner une trame UART, calculer un débit utile, prévoir ce qui est reçu si les baudrates diffèrent, dérouler une lecture I2C, comparer les modes bloquant / IT / DMA, et le protocole de messages de Pac-Man.</p></div>'
    '<div class="card"><div class="ct">À quoi sert ce diaporama</div><p>À <b>visualiser</b> la matière. Les explications et les exercices sont dans <a href="revision_6_communication.html">revision_6_communication.html</a>.</p></div></div>'
    '<div class="card"><div class="ct">Plan (clique pour y aller)</div><ol class="plan">' + planh + '</ol></div>'
    '</div></div>'
    + sig('<b>UART</b> = <i>Universal Asynchronous Receiver-Transmitter</i>, liaison série sans horloge · <b>I2C</b> = <i>Inter-Integrated Circuit</i>, bus à 2 fils avec adresses · '
          '<b>SPI</b> = <i>Serial Peripheral Interface</i>, bus rapide à horloge et sélection par fil')))

# ---------------------------------------------------------------- 2. Les trois bus
g = ''
# UART
g += '<g data-s="1">' + T(170, 24, 'UART', 18, 'middle', fill='#cfe3f7') + box(30, 50, 110, 130, 'b') + T(85, 120, 'carte A', 14, 'middle') + box(200, 50, 110, 130, 'b') + T(255, 120, 'carte B', 14, 'middle')
g += wire('M140,80 L198,150', cls='wire hl', end='ahy') + wire('M198,80 L142,150', cls='wire hl', end='ahy')
g += T(150, 74, 'TX', 11, cls='mono') + T(190, 74, 'RX', 11, 'end', 'mono') + T(150, 168, 'RX', 11, cls='mono') + T(190, 168, 'TX', 11, 'end', 'mono')
g += '<line x1="140" y1="172" x2="200" y2="172" stroke="#6b7280" stroke-width="2"/>' + T(170, 196, 'GND commun', 11, 'middle', 'q')
g += T(170, 230, 'TX ↔ RX croisés, pas d\'horloge', 13, 'middle', fill='#cfe3f7') + T(170, 250, '1 émetteur ↔ 1 récepteur', 13, 'middle', fill='#cfe3f7') + '</g>'
# I2C
ox = 390
g += '<g data-s="2">' + T(ox + 180, 24, 'I2C', 18, 'middle', fill='#d4f5dc')
g += '<line x1="%d" y1="70" x2="%d" y2="70" stroke="#7ee787" stroke-width="3"/><line x1="%d" y1="100" x2="%d" y2="100" stroke="#7ee787" stroke-width="3"/>' % (ox, ox + 360, ox, ox + 360)
g += T(ox - 6, 74, 'SDA', 12, 'end', 'mono') + T(ox - 6, 104, 'SCL', 12, 'end', 'mono')
g += '<rect x="%d" y="30" width="14" height="30" fill="none" stroke="#6b7280"/><rect x="%d" y="30" width="14" height="60" fill="none" stroke="#6b7280"/>' % (ox + 300, ox + 330)
g += T(ox + 350, 26, 'pull-up', 11, 'end', 'q')
for k, (n, sub) in enumerate((('maître', 'STM32'), ('MPU-6050', 'adr 0x68'), ('esclave 2', 'adr …'))):
    x = ox + 10 + k * 120
    g += box(x, 140, 100, 70, 'g') + T(x + 50, 170, n, 13, 'middle') + T(x + 50, 190, sub, 11, 'middle', 'mono q')
    g += '<line x1="%d" y1="70" x2="%d" y2="140" stroke="#6b7280"/><line x1="%d" y1="100" x2="%d" y2="140" stroke="#6b7280"/>' % (x + 40, x + 40, x + 60, x + 60)
g += T(ox + 180, 230, '2 fils open-drain, adresses de 7 bits', 13, 'middle', fill='#d4f5dc') + T(ox + 180, 250, 'plusieurs maîtres et esclaves, ACK', 13, 'middle', fill='#d4f5dc') + '</g>'
# SPI
ox = 830
g += '<g data-s="3">' + T(ox + 160, 24, 'SPI', 18, 'middle', fill='#e4dafa') + box(ox, 50, 100, 150, 'v') + T(ox + 50, 130, 'maître', 14, 'middle')
for k, n in enumerate(('SCLK', 'MOSI', 'MISO')):
    y = 70 + k * 26
    g += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#d2a8ff" stroke-width="2"/>' % (ox + 100, y, ox + 230, y) + T(ox + 108, y - 4, n, 10, cls='mono')
g += '<line x1="%d" y1="160" x2="%d" y2="160" stroke="#d2a8ff" stroke-width="2" stroke-dasharray="4 3"/>' % (ox + 100, ox + 230) + T(ox + 108, 156, 'SS̄1', 10, cls='mono')
g += '<line x1="%d" y1="186" x2="%d" y2="186" stroke="#d2a8ff" stroke-width="2" stroke-dasharray="4 3"/>' % (ox + 100, ox + 230) + T(ox + 108, 182, 'SS̄2', 10, cls='mono')
g += box(ox + 230, 50, 100, 120, 'v') + T(ox + 280, 104, 'écran', 13, 'middle') + T(ox + 280, 122, '(esclave 1)', 11, 'middle', 'q')
g += T(ox + 165, 230, 'horloge, full-duplex, pas d\'ACK', 13, 'middle', fill='#e4dafa') + T(ox + 165, 250, '1 ligne SS̄ par esclave (actif bas)', 13, 'middle', fill='#e4dafa') + '</g>'
tab = ('<table class="ex small" data-s="4"><tr><th></th><th>UART</th><th>I2C</th><th>SPI</th></tr>'
       '<tr><td>Horloge</td><td>non (asynchrone)</td><td>SCL, du maître</td><td>SCLK, du maître</td></tr>'
       '<tr><td>Fils</td><td>TX, RX (+ GND)</td><td>SDA, SCL</td><td>SCLK, MOSI, MISO, SS̄ par esclave</td></tr>'
       '<tr><td>Choix de l\'esclave</td><td>aucun (point à point)</td><td>adresse 7 bits</td><td>ligne SS̄</td></tr>'
       '<tr><td>Ordre des bits</td><td>LSB en premier</td><td>MSB en premier</td><td>selon config (souvent MSB)</td></tr>'
       '<tr><td>Dans Pac-Man</td><td>UART5 (2 cartes), USART2 (printf)</td><td>I2C3 : MPU-6050</td><td>SPI1 : écran</td></tr></table>')
S.append(slide(4, 'Trois bus',
    head('Carte mentale', 'Trois façons de faire passer des octets sur des fils',
         'comparer d\'un coup d\'œil le câblage de l\'UART, de l\'I2C et du SPI.')
    + '<div class="content"><svg viewBox="0 0 1180 260" width="1180" height="260">' + g + '</svg>' + tab + '</div>'
    + caps(['Trois bus série : on envoie les bits un par un. Ce qui change : l\'horloge, le nombre de fils, la façon de choisir à qui on parle.',
            'UART : deux fils croisés (TX de l\'un vers RX de l\'autre) et une masse commune. Aucune horloge : les deux côtés doivent avoir le même baudrate.',
            'I2C : deux fils partagés par tous, en open-drain avec résistances de pull-up. Le maître choisit l\'esclave par son adresse.',
            'SPI : le maître donne l\'horloge, un bit part et un bit revient à chaque coup. Une ligne SS̄ par esclave, pas d\'adresse : le plus rapide.',
            'Le tableau à recopier.'])
    + sig('<b>TX / RX</b> = transmission / réception · <b>GND</b> = <i>ground</i>, masse · <b>SDA / SCL</b> = <i>Serial Data / Serial Clock</i> · <b>SCLK</b> = <i>Serial Clock</i> · '
          '<b>MOSI / MISO</b> = <i>Master Out Slave In / Master In Slave Out</i> · <b>SS̄</b> = <i>Slave Select</i>, actif bas · <b>ACK</b> = <i>acknowledge</i>, accusé de réception · <b>LSB / MSB</b> = bit de poids faible / fort')))

# ---------------------------------------------------------------- 3. Trame UART 0x32
bits = [('repos', 1, 0), ('start', 0, 1)] + [('b%d' % i, (0x32 >> i) & 1, 2 if i < 4 else 3) for i in range(8)] + [('stop', 1, 4), ('repos', 1, 4)]
BW, XS, YH, YL = 82, 70, 60, 140
g = ''
y_prev = YH
d = 'M%d,%d' % (XS, YH)
for k, (n, v, st) in enumerate(bits):
    x = XS + k * BW
    y = YH if v else YL
    seg = 'M%d,%d L%d,%d L%d,%d' % (x, y_prev, x, y, x + BW, y)
    g += '<path class="sig3" data-s="%d" d="%s"/>' % (st, seg)
    lab_col = '#f6e3a8' if n.startswith('b') else ('#ff8b80' if n == 'start' else '#cfe3f7')
    g += '<g data-s="%d">' % st + T(x + BW / 2, 34, n, 13, 'middle', 'mono', lab_col) + T(x + BW / 2, 170, str(v), 15, 'middle', 'mono') + '</g>'
    if n.startswith('b') or n in ('start', 'stop'):
        g += '<circle data-s="5" cx="%d" cy="%d" r="6" fill="#f2cc60"/>' % (x + BW / 2, y)
    y_prev = y
g += '<g data-s="2"><path d="M%d,196 L%d,196" stroke="#6cb6ff" stroke-width="2" marker-end="url(#ahb)"/>' % (XS + 2 * BW, XS + 10 * BW) + T(XS + 6 * BW, 216, 'LSB en premier : b0 … b7 = 0, 1, 0, 0, 1, 1, 0, 0 → 0011 0010 = 0x32', 13, 'middle', fill='#cfe3f7') + '</g>'
S.append(slide(6, 'Trame UART',
    head('L\'UART : la trame', 'Envoyer 0x32 en 8N1, bit par bit',
         'dessiner la ligne TX d\'un octet (start, 8 bits LSB en premier, stop) et voir où le récepteur échantillonne.')
    + '<div class="content"><svg viewBox="0 0 1150 230" width="1150" height="230">' + g + '</svg>'
    '<div class="cols2" style="margin-top:8px;align-items:start">'
    '<div class="card small" data-s="5"><div class="ct">Lire sans horloge</div><p>Le récepteur connaît le baudrate. Sur le front descendant du start, il démarre un compteur et lit chaque bit <b>au milieu</b> (points jaunes). Il tolère environ 10 % d\'écart d\'horloge. Stop absent → erreur de trame (framing error).</p></div>'
    '<div class="fill" data-s="6"><div class="qq">Parité paire pour 0x32 : valeur du bit de parité ?</div>'
    '<input data-ans="1" placeholder="0 ou 1"><button class="chk">Vérifier</button><button class="rst">Recommencer</button><span class="sol">1</span>'
    '<div class="why">Explication : 0x32 = 0011 0010 contient trois 1. En parité paire, le total des 1 (données + parité) doit être pair : le bit de parité vaut 1.</div></div></div></div>'
    + caps(['Au repos, la ligne UART est à 1.',
            'Le bit de start (0) crée un front descendant : il réveille le récepteur.',
            'Puis les données, LSB en premier : b0 = 0, b1 = 1, b2 = 0, b3 = 0…',
            '… b4 = 1, b5 = 1, b6 = 0, b7 = 0. Lu à l\'envers, c\'est 0011 0010 = 0x32.',
            'Le stop (1) ramène la ligne au repos, prête pour le start suivant. 8N1 = 8 données, pas de parité, 1 stop : 10 bits par octet.',
            'Le récepteur échantillonne au milieu de chaque bit.',
            'À toi.'])
    + sig('<b>8N1</b> : 8 bits de données, <i>No parity</i> (pas de parité), 1 bit de stop')))

# ---------------------------------------------------------------- 4. Baudrates différents
SC = 1.0  # px par µs
XS = 120
g = T(XS - 10, 64, 'TX 9600', 13, 'end', 'mono')
txb = [('start', 0)] + [('1', 1)] * 8 + [('stop', 1)]
d = 'M%d,40 L%d,40' % (XS - 40, XS)
for k, (n, v) in enumerate(txb):
    x0 = XS + k * 104
    y = 40 if v else 90
    d += ' L%d,%d L%d,%d' % (x0, y, x0 + 104, y)
g += '<path class="sig3" d="%s"/>' % d
for k, (n, v) in enumerate(txb):
    g += T(XS + k * 104 + 52, 112, n if n != '1' else 'b%d=1' % (k - 1), 11, 'middle', 'mono', '#ff8b80' if n == 'start' else '#8b949e')
g += '<g data-s="1">' + T(XS - 10, 164, 'RX 19200', 13, 'end', 'mono')
for k in range(10):
    x0 = XS + k * 52
    g += '<rect x="%d" y="140" width="50" height="34" rx="3" fill="#16263a" stroke="#6cb6ff"/>' % x0
    g += T(x0 + 25, 162, ['start'] + ['b%d' % i for i in range(8)] + ['stop'] and (['start'] + ['b%d' % i for i in range(8)] + ['stop'])[k], 11, 'middle', 'mono')
g += '</g>'
rx_vals = [0, 0, 1, 1, 1, 1, 1, 1, 1, 1]
g += '<g data-s="2">'
for k in range(10):
    x = XS + k * 52 + 26
    g += '<line x1="%d" y1="30" x2="%d" y2="140" stroke="#f2cc60" stroke-dasharray="3 3"/>' % (x, x)
    g += '<circle cx="%d" cy="%d" r="5" fill="#f2cc60"/>' % (x, 90 if rx_vals[k] == 0 else 40)
    g += T(x, 196, str(rx_vals[k]), 15, 'middle', 'mono', '#ff8b80' if k == 1 else '#f6e3a8')
g += '</g>'
g += '<g data-s="3"><rect x="%d" y="182" width="50" height="22" rx="4" fill="none" stroke="#ff8b80" stroke-width="2"/>' % (XS + 52) + \
     T(XS + 560, 162, 'b0 = 0, b1 à b7 = 1 → 1111 1110 = 254', 16, fill='#f6e3a8') + T(XS + 560, 186, 'le stop est bien lu à 1 : aucune erreur signalée', 13, fill='#cfe3f7') + '</g>'
S.append(slide(4, 'Baudrates différents',
    head('L\'UART : débit et baudrate', 'Émetteur à 9600, récepteur à 19 200 : on envoie 255',
         'placer les instants d\'échantillonnage du récepteur sur la trame de l\'émetteur (QCM du guide).')
    + '<div class="content"><svg viewBox="0 0 1180 215" width="1180" height="215">' + g + '</svg>'
    '<div class="cols2" style="margin-top:8px;align-items:start">'
    '<div class="mcq" data-s="1"><div class="qq">Devine avant de voir : que reçoit le récepteur ?</div>'
    '<div class="opts"><button class="opt">rien</button><button class="opt">255</button><button class="opt" data-ok>254</button><button class="opt">255 + erreur</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : le start de l\'émetteur dure deux bits du récepteur. Le récepteur prend la 2e moitié du start pour b0 (0), puis lit des 1.</div></div>'
    '<div class="card y small" data-s="4"><div class="ct">Débit utile</div><p>octets/s = baud / (1 start + données + parité + stops).<br>9600 bauds, 8N1 : 9600/10 = 960 octets/s.<br>19 200 bauds, 8 bits + parité : 19 200 / 11.</p></div></div></div>'
    + caps(['L\'émetteur envoie 255 à 9600 bauds : un bit dure 104 µs. Start à 0, puis huit 1, puis le stop.',
            'Le récepteur est réglé à 19 200 bauds : il croit que chaque bit dure 52 µs, deux fois moins.',
            'Il se cale sur le front du start et échantillonne au milieu de SES bits. Son b0 tombe encore dans le start de l\'émetteur : 0.',
            'Tous les autres bits, et même son stop, tombent sur des 1. Il reçoit 254, sans erreur.',
            'Le baudrate compte tous les bits de la trame : le débit utile en octets est plus petit.'])))

# ---------------------------------------------------------------- 5. Bloquant / IT / DMA
g = ''
rows = [('fil TX', 0, 'b'), ('CPU, bloquant', 1, 'r'), ('CPU, interruption', 2, 'y'), ('CPU, DMA', 3, 'g')]
for name, k, c in rows:
    y = 30 + k * 70
    g += '<g data-s="%d">' % k + T(190, y + 28, name, 14, 'end')
    g += '<line x1="200" y1="%d" x2="1150" y2="%d" stroke="#3a4150"/>' % (y + 40, y + 40)
    if k == 0:
        for j in range(8):
            g += '<rect class="bx b" x="%d" y="%d" width="104" height="36" rx="3"/>' % (210 + j * 112, y + 4) + T(262 + j * 112, y + 27, 'octet %d' % (j + 1), 12, 'middle')
    elif k == 1:
        g += '<rect class="bx r" x="210" y="%d" width="890" height="36" rx="3"/>' % (y + 4) + T(655, y + 27, 'attend le périphérique avant chaque octet : ne fait rien d\'autre', 13, 'middle', fill='#ffd2cc')
    elif k == 2:
        for j in range(8):
            g += '<rect class="bx y" x="%d" y="%d" width="16" height="36" rx="2"/>' % (306 + j * 112, y + 4)
        g += T(655, y + 60, 'une courte ISR par octet ; le reste du temps, le CPU travaille', 12, 'middle', fill='#f6e3a8')
    else:
        g += '<rect class="bx g" x="1100" y="%d" width="22" height="36" rx="2"/>' % (y + 4) + T(640, y + 27, 'le DMA copie les octets ; le CPU est libre', 13, 'middle', fill='#d4f5dc') + T(1111, y + 56, 'TxCplt', 11, 'middle', 'mono', '#d4f5dc')
    g += '</g>'
g += '<g data-s="4"><line x1="1102" y1="20" x2="1102" y2="290" stroke="#f2cc60" stroke-dasharray="5 4"/>' + T(1098, 18, 'même fin dans les trois cas', 12, 'end', fill='#f6e3a8') + '</g>'
code = [('HAL_UART_Transmit(&amp;h, buf, 8, 100);', '1', 'bloquant'), ('HAL_UART_Transmit_IT(&amp;h, buf, 8);', '2', 'callback HAL_UART_TxCpltCallback'), ('HAL_UART_Transmit_DMA(&amp;h, buf, 8);', '3', 'même callback, à la fin')]
S.append(slide(4, 'Bloquant, IT, DMA',
    head('Bloquant, interruption, DMA', 'Envoyer 8 octets : qui travaille pendant ce temps ?',
         'voir que le temps sur le fil est le même ; seule change la charge du CPU.')
    + '<div class="content"><svg viewBox="0 0 1160 300" width="1160" height="300">' + g + '</svg>' + codebox(code) + '</div>'
    + caps(['Sur le fil, chaque octet prend 10 bits / baudrate, quel que soit le mode.',
            'Bloquant (polling) : le CPU attend à chaque octet. Pac-Man émet ainsi (HAL_UART_Transmit) : simple, les trames sont courtes.',
            'Interruption : le périphérique interrompt le CPU quand il est prêt pour l\'octet suivant.',
            'DMA : le DMA fait les copies, le CPU n\'est averti qu\'à la fin (et à la moitié).',
            'Les trois finissent en même temps : le baudrate ne change pas. Phrase clé du guide.'])
    + sig('<b>IT</b> = interruption · <b>ISR</b> = <i>Interrupt Service Routine</i> · <b>HAL</b> = <i>Hardware Abstraction Layer</i>, bibliothèque de ST · <b>DMA</b> = <i>Direct Memory Access</i> · <b>CPU</b> = le processeur')))

# ---------------------------------------------------------------- 6. Message Pac-Man
frame = [('AA', 'sync', 'r', '1'), ('02', 'type', 'y', '1')] + [(v, 'p%d' % i, 'b', '2') for i, v in enumerate(['05', '00', '0A', '00', '00', '00', '00', '00'])] + [('11', 'CS', 'g', '3')]
g = ''
for k, (v, n, c, st) in enumerate(frame):
    x = 20 + k * 84
    g += box(x, 30, 78, 50, c, '', st) + '<g data-s="%s">' % st + T(x + 39, 62, '0x' + v, 15, 'middle', 'mono') + T(x + 39, 98, n, 12, 'middle', 'mono q') + '</g>'
g += '<g data-s="3">' + T(940, 124, 'CS = (type + somme du payload) mod 256 = 0x02 + 0x05 + 0x0A = 0x11', 13, 'end', 'mono', '#d4f5dc') + '</g>'
# réception
g += '<g data-s="4">' + box(20, 170, 200, 70, 'y') + T(120, 198, 'onRxComplete()', 14, 'middle', 'mono') + T(120, 220, 'ISR : range 1 octet', 12, 'middle', 'q')
for k in range(8):
    x = 330 + k * 56
    g += '<rect class="bx" x="%d" y="180" width="50" height="50" rx="4"/>' % x
    g += '<text x="%d" y="211" font-size="13" text-anchor="middle" class="mono" fill="#f6e3a8" data-txt="%s"></text>' % (x + 25, '|'.join(['0='] + ['4=' + (['AA', '02', '05', '00', '', '', '', ''][k])] + ['5=' + (['AA', '02', '05', '00', '0A', '00', '', ''][k])]))
g += T(554, 168, 'RingBuffer (simplifié à 8 cases)', 12, 'middle', 'q')
g += wire('M220,205 L328,205', cls='wire hl', end='ahy')
g += '<g data-pos="0=0,0|4=224,0|5=336,0"><path d="M355,262 L355,236" stroke="#f2cc60" stroke-width="3" marker-end="url(#ahy)"/>' + T(355, 278, 'writeIdx', 12, 'middle', 'mono', '#f6e3a8') + '</g>'
g += '<g data-pos="0=0,0|5=0,0"><path d="M355,292 L355,236" stroke="#7ee787" stroke-width="2" marker-end="url(#ahg)"/>' + T(355, 306, 'readIdx', 12, 'middle', 'mono', '#d4f5dc') + '</g>'
g += box(860, 170, 200, 70, 'g') + T(960, 198, 'Uart::poll()', 14, 'middle', 'mono') + T(960, 220, 'main : lit, vérifie', 12, 'middle', 'q')
g += wire('M806,205 L858,205', cls='wire hl', end='ahy') + '</g>'
S.append(slide(5, 'Message Pac-Man',
    head('Le protocole de Pac-Man', 'Un message de 11 octets, reçu un octet à la fois',
         'suivre un message Position de l\'envoi jusqu\'au main : format, checksum, buffer circulaire.')
    + '<div class="content"><svg viewBox="0 0 1100 315" width="1100" height="315">' + g + '</svg>'
    '<div class="card small" data-s="5"><div class="ct">Le piège du ré-armement</div><p><span class="mono">HAL_UART_Receive_IT(handle, &amp;rxByte, 1)</span> ne reçoit qu\'un octet. Le callback doit la rappeler à chaque fois, sinon plus rien n\'arrive.</p></div></div>'
    + caps(['L\'UART ne transporte qu\'un flux d\'octets. Il faut savoir où commence un message, sa taille, et s\'il est intact.',
            '0xAA marque le début (synchronisation), puis le type (2 = Position).',
            'Le payload a toujours 8 octets (MSG_PAYLOAD_SIZE) : une struct copiée avec memcpy. Ici x = 5, y = 10 en int16 little-endian.',
            'Le checksum : type + somme du payload, modulo 256 (automatique avec un uint8_t). Un faux départ sur un 0xAA du payload est rejeté par le checksum.',
            'Réception : l\'ISR range chaque octet dans un buffer circulaire et avance writeIdx. Elle ne fait rien d\'autre.',
            'Le main (Uart::poll) lit à partir de readIdx, reconstitue la trame et vérifie le checksum. Chaque indice n\'est écrit que par un seul côté : pas de conflit.'])
    + sig('<b>CS</b> = <i>checksum</i>, somme de contrôle · <b>payload</b> : les données utiles du message')))

# ---------------------------------------------------------------- 7. I2C
segs = [('S', 'START', 'm', 1, 40), ('1101000 0', 'adr 0x68 + W', 'm', 1, 130), ('A', 'ACK', 's', 1, 40),
        ('00111011', 'reg 0x3B', 'm', 2, 110), ('A', 'ACK', 's', 2, 40), ('Sr', 'rep. START', 'm', 3, 40),
        ('1101000 1', 'adr 0x68 + R', 'm', 3, 130), ('A', 'ACK', 's', 3, 40), ('11111110', '0xFE', 's', 4, 110),
        ('A', 'ACK', 'm', 4, 40), ('00001100', '0x0C', 's', 4, 110), ('N', 'NACK', 'm', 4, 40), ('P', 'STOP', 'm', 4, 40)]
g = ''
x = 20
for t, n, who, st, w in segs:
    c = 'b' if who == 'm' else 'g'
    g += box(x, 40, w - 4, 54, c, '', str(st), 4) + '<g data-s="%d">' % st + T(x + (w - 4) / 2, 72, t, 13, 'middle', 'mono') + T(x + (w - 4) / 2, 114, n, 11, 'middle', fill='#8b949e') + '</g>'
    x += w
g += T(20, 24, 'SDA piloté par :', 13, cls='q') + '<rect x="140" y="12" width="14" height="14" class="bx b"/>' + T(160, 24, 'le maître (STM32)', 12) + '<rect x="290" y="12" width="14" height="14" class="bx g"/>' + T(310, 24, 'l\'esclave (MPU-6050)', 12)
S.append(slide(5, 'Lecture I2C',
    head('L\'I2C et le MPU-6050', 'Lire deux octets à partir du registre 0x3B (ACCEL_XOUT_H)',
         'dérouler une lecture de registre I2C et reconstituer l\'entier de 16 bits.')
    + '<div class="content"><svg viewBox="0 0 1150 130" width="1150" height="130">' + g + '</svg>'
    '<div class="cols2" style="margin-top:8px;align-items:start"><div>'
    '<div class="card small" data-s="1"><div class="ct">START, STOP, ACK</div><p>START : SDA 1 → 0 pendant SCL = 1 ; STOP : SDA 0 → 1 pendant SCL = 1. ACK = le récepteur tire SDA à 0 au 9e coup d\'horloge. Bits MSB en premier.</p></div>'
    '<div class="card small" data-s="3"><div class="ct">Open-drain</div><p>On ne peut que tirer à 0 ou relâcher ; les pull-up ramènent à 1. Si un seul tire à 0, la ligne vaut 0 (wired-AND) : pas de court-circuit, ACK et arbitrage possibles.</p></div></div>'
    '<div><div class="calc" data-s="5">raw = (int16_t)(buff[0] &lt;&lt; 8 | buff[1])<br>= (int16_t)0xFE0C = <b>−500</b><br>g = raw / 16 384 ≈ −0,03 g</div>'
    '<p class="small q" data-s="5">Dans Pac-Man : HAL_I2C_Mem_Read(hi2c, 0x68 &lt;&lt; 1, 0x3B, 1, buff, 14, …) lit 14 octets (accéléro, température, gyro) en une transaction.</p></div></div></div>'
    + caps(['Le maître (le STM32) veut lire l\'accélération X, rangée dans les registres internes 0x3B et 0x3C du capteur.',
            'START, puis l\'adresse 7 bits 0x68 suivie du bit W (0 = écriture) : on va d\'abord écrire le numéro du registre. Le capteur répond ACK.',
            'Le numéro du registre : 0x3B. ACK.',
            'Repeated START (sans libérer le bus), puis l\'adresse avec le bit R (1 = lecture). Le sens s\'inverse.',
            'Le capteur envoie 0xFE puis 0x0C (il incrémente le registre tout seul). Le maître dit ACK pour continuer, NACK au dernier, puis STOP.',
            'On recolle les deux octets (poids fort d\'abord) et on interprète en signé.'])
    + sig('<b>W / R</b> : bit d\'écriture (0) / de lecture (1) · <b>NACK</b> = <i>not acknowledge</i>, SDA laissé à 1 · <b>MPU-6050</b> : capteur accéléromètre + gyroscope')))

# ---------------------------------------------------------------- 8. SPI anneau
m0, s0 = 0b10110001, 0b01011100
ks = [0, 1, 4, 8]


def ring(k):
    m = ((m0 << k) | (s0 >> (8 - k))) & 0xFF if k else m0
    s = ((s0 << k) | (m0 >> (8 - k))) & 0xFF if k else s0
    return format(m, '08b'), format(s, '08b')


g = ''
for side, ox, lab, c in ((0, 40, 'maître : registre à décalage', 'v'), (1, 640, 'esclave (écran) : registre à décalage', 'g')):
    g += T(ox, 60, lab, 13, cls='q')
    for i in range(8):
        x = ox + i * 60
        txt = '|'.join('%d=%s' % (st, ring(k)[side][i]) for st, k in enumerate(ks))
        g += '<rect class="bx %s" x="%d" y="72" width="54" height="54" rx="4"/>' % (c, x)
        g += '<text x="%d" y="107" font-size="20" text-anchor="middle" class="mono" data-txt="%s"></text>' % (x + 27, txt)
g += wire('M40,99 C10,99 10,200 300,200 L640,200 C1150,200 1150,99 1120,99', cls='wire hl', end='')
g += wire('M520,99 L638,99', cls='wire hl', end='ahy') + T(580, 90, 'MOSI', 12, 'middle', 'mono')
g += T(580, 222, 'MISO (de l\'esclave vers le maître)', 12, 'middle', 'mono')
g += T(580, 30, '<tspan data-txt="0=avant|1=après 1 coup de SCLK|2=après 4 coups|3=après 8 coups : échange complet">avant</tspan>', 16, 'middle', fill='#f6e3a8')
S.append(slide(4, 'SPI',
    head('Le SPI et l\'écran', 'Deux registres à décalage en anneau',
         'voir qu\'à chaque coup d\'horloge un bit part sur MOSI et un bit revient sur MISO.')
    + '<div class="content"><svg viewBox="0 0 1180 240" width="1180" height="240">' + g + '</svg>'
    '<div class="cols2" style="margin-top:6px;align-items:start">'
    '<div class="card small"><div class="ct">Pourquoi l\'écran est en SPI</div><p>Pas d\'adresse ni d\'ACK, lignes push-pull : très rapide. Pac-Man : SPI1, prescaler 2 → 84 MHz / 2 = 42 Mbit/s.</p></div>'
    '<div class="card small" data-s="4"><div class="ct">4 modes</div><p>CPOL (niveau de repos de l\'horloge) et CPHA (front où l\'on échantillonne) : maître et esclave doivent avoir le même mode. SS̄ à 0 = cet esclave écoute.</p></div></div></div>'
    + caps(['Le maître et l\'esclave ont chacun un registre de 8 bits, reliés en anneau par MOSI et MISO.',
            'Premier coup d\'horloge : le bit de poids fort du maître part vers l\'esclave, celui de l\'esclave revient vers le maître.',
            'Après 4 coups, la moitié des bits ont changé de côté.',
            'Après 8 coups, les deux octets ont été échangés : full-duplex. Pour seulement envoyer (l\'écran), on ignore ce qui revient.',
            'Les réglages à connaître.'])
    + sig('<b>CPOL / CPHA</b> = <i>Clock Polarity / Clock Phase</i> · <b>full-duplex</b> : envoi et réception en même temps')))

# ---------------------------------------------------------------- 9. Révision : défi bourrage
raw = [('27', 'tête', 'r'), ('1', 'type', 'y'), ('4', 'LP', 'y'), ('27', 'B0', 'b'), ('0', 'B1', 'b'), ('0', 'B2', 'b'), ('0', 'B3', 'b'), ('197', 'CS', 'g')]
g = ''
for k, (v, n, c) in enumerate(raw):
    x = 40 + k * 120
    pos = '0=0,0|4=120,0' if k >= 4 else ''
    pa = ' data-pos="%s"' % pos if pos else ''
    txt = '0=?|2=197' if n == 'CS' else ''
    g += '<g%s>' % pa + box(x, 50, 108, 60, c) + (('<text x="%d" y="88" font-size="20" text-anchor="middle" class="mono" data-txt="%s"></text>' % (x + 54, txt)) if txt else T(x + 54, 88, v, 20, 'middle', 'mono')) + T(x + 54, 134, n, 13, 'middle', 'mono q') + '</g>'
g += '<g data-s="4"><rect class="bx gap" x="520" y="50" width="108" height="60" rx="8"/>' + T(574, 88, '0', 20, 'middle', 'mono', '#ff8b80') + T(574, 134, 'bourrage', 13, 'middle', fill='#ff8b80') + '</g>'
g += '<g data-s="1">' + T(560, 180, '27 + 1 + 4 + 27 + 0 + 0 + 0 = 59', 16, 'middle', 'mono', '#cfe3f7') + '</g>'
g += '<g data-s="2">' + T(560, 206, 'CS = 256 − 59 = 197 (0xC5) : la somme de tous les octets vaut 0 mod 256', 15, 'middle', 'mono', '#d4f5dc') + '</g>'
g += '<g data-s="4">' + T(560, 236, 'transmis : 27, 1, 4, 27, 0, 0, 0, 0, 197 → 9 octets', 16, 'middle', 'mono', '#f6e3a8') + '</g>'
S.append(slide(5, 'Révision : défi',
    head('Révision · défi du cours 10', 'Le paquet 27 – 1 – LP – B0 – B1 – B2 – B3 – CS pour l\'entier 27',
         'calculer le checksum et appliquer le bourrage (un 0 inséré après chaque 27 qui n\'est pas une tête).')
    + '<div class="content"><svg viewBox="0 0 1120 250" width="1120" height="250">' + g + '</svg>'
    '<div class="cols2" style="margin-top:6px;align-items:start">'
    '<div class="card small" data-s="3"><div class="ct">Pourquoi le bourrage ?</div><p>Un récepteur désynchronisé pourrait prendre la donnée 27 pour une tête. Règle : « 27 suivi de 0 » = donnée ; « 27 suivi d\'autre chose » = début de paquet.</p></div>'
    '<div class="card small" data-s="5"><div class="ct">Comparé à Pac-Man</div><p>Bourrage : tête toujours unique, mais taille variable. Pac-Man : taille fixe, et c\'est le checksum qui rejette un faux départ sur un 0xAA du payload.</p></div></div></div>'
    + caps(['L\'entier 27 = 0x0000001B : B0 = 27 (poids faible), B1 à B3 = 0. LP = 4 octets de données. Essaie d\'abord.',
            'On additionne tous les octets sauf CS.',
            'CS est choisi pour que la somme totale fasse 256, soit 0 modulo 256.',
            'Problème : B0 vaut 27, comme la tête.',
            'On insère un 0 juste après B0. Ce 0 ne change pas la somme : CS reste 197.',
            'Les deux stratégies de synchronisation.'])))

# ---------------------------------------------------------------- 10. Feuille de notes
S.append(slide(0, 'Feuille de notes',
    head('Révision · synthèse', 'Pour ta feuille de notes', 'tout le thème sur une page, à recopier à la main.')
    + '<div class="content"><div class="sumgrid">'
    '<div class="card b"><div class="ct">Trame UART</div><p>Repos 1, start 0, 7/8/9 données LSB d\'abord, parité option, 1 ou 2 stops (1). Échantillonnage au milieu ; ~10 % de tolérance.</p></div>'
    '<div class="card b"><div class="ct">Débit</div><p>octets/s = baud / (1 + données + parité + stops). baud = f<sub>PCLK</sub> / (8(2 − OVER8)·USARTDIV). TX 9600 → RX 19200 : 255 lu 254.</p></div>'
    '<div class="card y"><div class="ct">Modes</div><p>Transmit / _IT / _DMA : même vitesse sur le fil, charge CPU différente. Callbacks TxCplt / RxCplt communs à IT et DMA.</p></div>'
    '<div class="card y"><div class="ct">Pac-Man</div><p>UART5 115 200 8N1 ; 0xAA + type + 8 payload + CS (type + Σ payload) = 11 octets. Réception IT 1 octet → RingBuffer ; ré-armer.</p></div>'
    '<div class="card g"><div class="ct">I2C</div><p>SDA, SCL open-drain + pull-up ; START, adr+W, ACK, reg, ACK, Sr, adr+R, ACK, données (ACK), NACK, STOP. MSB d\'abord. MPU 0x68 (&lt;&lt;1 pour la HAL).</p></div>'
    '<div class="card v"><div class="ct">SPI</div><p>SCLK, MOSI, MISO, SS̄ actif bas par esclave. Full-duplex, pas d\'ACK, CPOL/CPHA. Écran : SPI1 42 Mbit/s.</p></div>'
    '</div></div>'))

S.append(lexique([
    ('8N1', '8 données, pas de parité, 1 stop'),
    ('ACK / NACK', 'acknowledge / not acknowledge'),
    ('CPOL / CPHA', 'Clock Polarity / Clock Phase (SPI)'),
    ('CS', 'checksum : somme de contrôle'),
    ('GND', 'ground : masse'),
    ('HAL', 'Hardware Abstraction Layer : bibliothèque de ST'),
    ('I2C', 'Inter-Integrated Circuit'),
    ('ISR', 'Interrupt Service Routine'),
    ('LSB / MSB', 'Least / Most Significant Bit'),
    ('MOSI / MISO', 'Master Out Slave In / Master In Slave Out'),
    ('SCL / SDA', 'Serial Clock / Serial Data (I2C)'),
    ('SCLK', 'Serial Clock (SPI)'),
    ('SPI', 'Serial Peripheral Interface'),
    ('SS̄', 'Slave Select, actif bas'),
    ('TX / RX', 'transmission / réception'),
    ('UART', 'Universal Asynchronous Receiver-Transmitter')]))

EXTRA = '''
svg .sig3{fill:none;stroke:#f2cc60;stroke-width:3;stroke-linejoin:round}
'''

ecrire(OUT, 'ELE3312 – Diaporama 6 : la communication', '<a href="revision_6_communication.html">Thème 6/7 · Communication</a>', S, CSS2 + EXTRA)
