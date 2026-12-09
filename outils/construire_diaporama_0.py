#!/usr/bin/env python3
"""Construit 1_mes_documents/diaporama_0_bases_intra.html : ce qu'il fallait savoir de l'intra (assembleur ARM Thumb-2, C ⇄ assembleur)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(__file__), '..', '1_mes_documents', 'diaporama_0_bases_intra.html')
S = []
TH = ['0. Bases de l\'intra'] + THEMES


def box(x, y, w, h, cls='', hl='', s='', rx=6):
    a = (' data-hl="%s"' % hl if hl else '') + (' data-s="%s"' % s if s else '')
    return '<g%s><rect class="bx %s" x="%s" y="%s" width="%s" height="%s" rx="%s"/></g>' % (a, cls, x, y, w, h, rx)


def dyn(x, y, txt, size=15, anchor='middle', fill='#f6e3a8', cls='mono'):
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s" class="%s" fill="%s" data-txt="%s"></text>' % (x, y, size, anchor, cls, fill, txt)


def mcq(q, opts, ok, why, s_, col=True):
    o = ''.join('<button class="opt"%s>%s</button>' % (' data-ok' if i == ok else '', t) for i, t in enumerate(opts))
    st = ' style="flex-direction:column"' if col else ''
    return ('<div class="mcq" data-s="%d"><div class="qq">%s</div><div class="opts"%s>%s</div>'
            '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div><div class="why">%s</div></div>') % (s_, q, st, o, why)


def fill(q, ans, ph, sol, why, s_):
    return ('<div class="fill" data-s="%d"><div class="qq">%s</div><input data-ans="%s" placeholder="%s"><button class="chk">Vérifier</button>'
            '<button class="rst">Recommencer</button><span class="sol">%s</span><div class="why">%s</div></div>') % (s_, q, ans, ph, sol, why)


# ---------------------------------------------------------------- 1. Accueil
plan = [(2, 'Les registres et les flags'), (3, 'La mémoire : little-endian et modes d\'adressage'),
        (4, 'Décalages et masques de bits'), (5, 'Les branchements : if / else en assembleur'),
        (6, 'Appeler une fonction : BL, LR et la pile'), (7, 'Traduire une boucle C en assembleur, puis l\'optimiser'),
        (8, 'Révision : trois questions'), (9, 'Révision : pour ta feuille de notes'), (10, 'Lexique des sigles')]
planh = ''.join('<li><a href="#" data-go="%d"><span class="pn">%d</span>%s</a></li>' % (n, n, t) for n, t in plan)
S.append(slide(0, 'Accueil du diaporama',
    head('Bases de l\'intra · Diaporama', 'Ce que tu étais censé savoir avant les cours 6 à 12',
         'revoir en images l\'assembleur ARM Thumb-2 et la traduction C ⇄ assembleur, qui reviennent partout au final.')
    + '<div class="content">' + chips(1, TH) + '<div class="cols2">'
    '<div><div class="card b"><div class="ct">Comment avancer</div>'
    '<p><span class="key">→</span> ou <span class="key">Espace</span> : étape suivante. <span class="key">←</span> : revenir. <span class="key">R</span> : recommencer la diapo.</p></div>'
    '<div class="card y"><div class="ct">Pourquoi revoir l\'intra ?</div><p>Le final demande encore de traduire du C en assembleur (avec optimisation), et toute la matière d\'après (ISR, classes C++, calculs en virgule fixe, instructions DSP) s\'écrit avec ces instructions.</p></div>'
    '<div class="card"><div class="ct">Les autres diaporamas</div><p>Commence par celui-ci si l\'assembleur est loin. Le thème 3 (C++ ⇄ assembleur) part de ces bases.</p></div></div>'
    '<div class="card"><div class="ct">Plan (clique pour y aller)</div><ol class="plan">' + planh + '</ol></div>'
    '</div></div>'
    + sig('<b>ARM</b> = <i>Advanced RISC Machine</i>, famille de processeurs · <b>RISC</b> = <i>Reduced Instruction Set Computer</i>, jeu d\'instructions simple · '
          '<b>Thumb-2</b> : jeu d\'instructions du Cortex-M, mélange d\'instructions de 16 et 32 bits · <b>C ⇄ asm</b> : C et assembleur')))

# ---------------------------------------------------------------- 2. Registres et flags
g = T(20, 18, 'registres du processeur (32 bits chacun)', 13, cls='q')
regs = [('R0', '0=?|2=0x80000000|3=0x00000000', 'g'), ('R1', '0=0x7FFFFFFF', 'g'), ('R2', '0=0x00000001', 'g'), ('R3', '0=0xFFFFFFFF', 'g'),
        ('R4', '0=…', 'b'), ('R5', '0=…', 'b'), ('R6', '0=…', 'b'), ('R7', '0=…', 'b'),
        ('R8', '0=…', 'b'), ('R9', '0=…', 'b'), ('R10', '0=…', 'b'), ('R11', '0=…', 'b'),
        ('R12', '0=…', ''), ('SP = R13', '0=pile', 'y'), ('LR = R14', '0=retour', 'y'), ('PC = R15', '0=instruction', 'y')]
for k, (n, v, c) in enumerate(regs):
    x, y = 20 + (k % 4) * 150, 30 + (k // 4) * 70
    hl = {'R0': '2-3', 'R1': '1-2', 'R2': '1-3', 'R3': '3'}.get(n, '')
    g += box(x, y, 140, 60, c, hl) + T(x + 10, y + 22, n, 13, cls='mono q') + dyn(x + 130, y + 47, v, 14, 'end')
g += T(20, 322, 'vert : arguments / écrasables · bleu : à préserver · jaune : rôles spéciaux', 12, cls='q')
g += box(660, 30, 520, 70, 'v') + T(676, 54, 'instruction exécutée', 13, cls='q') + dyn(676, 84, '0=—|1=valeurs de départ|2=ADDS R0, R1, R2|3=ADDS R0, R3, R2', 20, 'start')
g += T(660, 132, 'xPSR : les flags (le S de ADDS les met à jour)', 13, cls='q')
for k, (f, t, h, d) in enumerate([('N', '0=0|2=1|3=0', '2', 'négatif : bit 31'), ('Z', '0=0|3=1', '3', 'zéro'),
                                  ('C', '0=0|3=1', '3', 'retenue : non signé'), ('V', '0=0|2=1|3=0', '2', 'débordement : signé')]):
    x = 660 + k * 132
    g += box(x, 142, 122, 76, 'y', h) + T(x + 14, 172, f, 22, cls='mono') + dyn(x + 100, 172, t, 22) + T(x + 61, 204, d, 11, 'middle', 'q')
g += '<g data-s="2" data-e="2">' + T(660, 252, 'signé : 2 147 483 647 + 1 donne −2 147 483 648 : faux, V = 1', 14, fill='#ffd2cc') + T(660, 276, 'non signé : 2 147 483 647 + 1 = 2 147 483 648 : juste, C = 0', 14, fill='#d4f5dc') + '</g>'
g += '<g data-s="3">' + T(660, 252, 'non signé : 4 294 967 295 + 1 = 0 avec une retenue : C = 1', 14, fill='#ffd2cc') + T(660, 276, 'signé : −1 + 1 = 0 : juste, V = 0 ; résultat nul : Z = 1', 14, fill='#d4f5dc') + '</g>'
g += '<g data-s="4">' + T(660, 312, 'C sert aux comparaisons non signées (BHS, BLO), N et V aux signées (BGE, BLT).', 13, fill='#cfe3f7') + '</g>'
S.append(slide(4, 'Registres et flags',
    head('Le processeur', 'Les 16 registres et les 4 flags N, Z, C, V',
         'savoir quel registre sert à quoi, et prédire les flags après une addition.')
    + '<div class="content"><svg viewBox="0 0 1190 330" width="1190" height="330">' + g + '</svg>'
    '<div class="card small" data-s="4" style="margin-top:6px"><div class="ct">Les mêmes 32 bits, deux lectures</div><p>Le processeur ne sait pas si un nombre est signé : il calcule les deux flags C et V à chaque fois. C\'est l\'instruction de branchement choisie après (signée ou non) qui décide quelle lecture compte.</p></div></div>'
    + caps(['Le Cortex-M4 a 16 registres de 32 bits. R0 à R3 portent les arguments, R4 à R11 doivent être préservés, SP, LR et PC ont un rôle spécial.',
            'R1 contient le plus grand int32_t positif, R2 contient 1.',
            'ADDS additionne et met à jour les flags. Le bit 31 passe à 1 : N = 1. En signé, le résultat est faux : V = 1 (débordement signé).',
            'Avec R3 = 0xFFFFFFFF (−1 en signé, 4 294 967 295 en non signé) : le résultat est 0, avec une retenue sortante. Z = 1 et C = 1, mais V = 0.',
            'Retenir : C = débordement non signé, V = débordement signé.'])
    + sig('<b>SP / LR / PC</b> = <i>Stack Pointer / Link Register / Program Counter</i> : pointeur de pile, adresse de retour, instruction courante · '
          '<b>xPSR</b> = <i>Program Status Register</i>, registre d\'état · <b>N, Z, C, V</b> = <i>Negative, Zero, Carry, oVerflow</i>')))

# ---------------------------------------------------------------- 3. Mémoire
words = [['78', '56', '34', '12'], ['05', '00', '00', '00'], ['F0', 'FF', 'FF', 'FF'], ['0A', '00', '00', '00']]
hls = [['1,2', '1', '1', '1'], ['3'] * 4, ['4-6', '4-5', '4-5', '4-5'], [''] * 4]
g = ''.join(T(222 + j * 96, 26, '+%d' % j, 12, 'middle', 'mono q') for j in range(4))
for r in range(4):
    y = 40 + r * 66
    g += T(20, y + 32, '0x2000 00%02X' % (r * 4), 14, cls='mono q')
    for j in range(4):
        g += box(180 + j * 96, y, 86, 52, '', hls[r][j]) + T(223 + j * 96, y + 33, words[r][j], 18, 'middle', 'mono')
rows = {0: 0, 1: 0, 2: 0, 3: 0, 4: 2, 5: 3, 6: 3}
g += '<g data-pos="%s"><path d="M640,66 L572,66" stroke="#7ee787" stroke-width="3" marker-end="url(#ahg)"/>' % '|'.join('%d=0,%d' % (k, v * 66) for k, v in rows.items()) + T(650, 71, 'R0', 15, cls='mono', fill='#d4f5dc') + '</g>'
g += box(720, 40, 460, 64, 'v') + T(736, 62, 'instruction', 12, cls='q') + dyn(736, 92, '0=—|1=LDR R1, [R0]|2=LDRB R1, [R0]|3=LDR R1, [R0, #4]|4=LDR R1, [R0, #8]!|5=LDR R1, [R0], #4|6=LDRSB R1, [R0, #-4]', 20, 'start')
g += box(720, 120, 225, 64, 'g', '4-5') + T(736, 142, 'R0', 12, cls='q') + dyn(736, 172, '0=0x20000000|4=0x20000008|5=0x2000000C', 18, 'start')
g += box(955, 120, 225, 64, 'b', '1-6') + T(971, 142, 'R1', 12, cls='q') + dyn(971, 172, '0=?|1=0x12345678|2=0x00000078|3=0x00000005|4=0xFFFFFFF0|5=0xFFFFFFF0|6=0xFFFFFFF0', 18, 'start')
g += dyn(720, 222, '0=|1=Le mot est lu à l\'envers : octet de poids faible en premier.|2=B = un seul octet, complété par des 0.|3=Décalage : lit R0 + 4, R0 ne bouge pas.|4=Pré-indexé (!) : R0 += 8, puis lecture.|5=Post-indexé : lecture à R0, puis R0 += 4.|6=Lit l\'octet F0 à R0 − 4 et recopie son signe : −16.', 14, 'start', '#cfe3f7', '')
S.append(slide(6, 'Mémoire',
    head('La mémoire', 'Little-endian, et les trois façons de calculer une adresse',
         'prédire la valeur lue et la nouvelle valeur du pointeur pour chaque mode d\'adressage.')
    + '<div class="content"><svg viewBox="0 0 1190 310" width="1190" height="310">' + g + '</svg>'
    '<table class="ex small" data-s="6" style="width:auto"><tr><th>Écriture</th><th>Adresse lue</th><th>R0 après</th><th>Usage typique</th></tr>'
    '<tr><td class="mono">[R0, #4]</td><td>R0 + 4</td><td>inchangé</td><td>attribut d\'une struct, élément fixe</td></tr>'
    '<tr><td class="mono">[R0, #4]!</td><td>R0 + 4</td><td>R0 + 4</td><td>avancer puis lire</td></tr>'
    '<tr><td class="mono">[R0], #4</td><td>R0</td><td>R0 + 4</td><td>parcourir un tableau (t++)</td></tr></table></div>'
    + caps(['La mémoire contient des octets. Un mot de 32 bits occupe 4 adresses. R0 pointe sur 0x2000 0000.',
            'Little-endian : l\'octet de poids faible (78) est à la plus petite adresse. Le mot lu vaut donc 0x12345678.',
            'LDRB lit un seul octet (byte), sans signe : 0x78.',
            'Mode décalage : on lit à R0 + 4, mais R0 ne change pas.',
            'Mode pré-indexé (point d\'exclamation) : R0 avance d\'abord de 8, puis on lit. R0 vaut maintenant 0x2000 0008.',
            'Mode post-indexé : on lit à R0, puis R0 avance de 4. Parfait pour parcourir un tableau.',
            'LDRSB lit un octet signé : F0 devient 0xFFFFFFF0 = −16. Avec LDRB, on aurait 0xF0 = 240.'])
    + sig('<b>LDR / STR</b> : lire / écrire un mot (load / store) ; suffixes <b>B</b> = byte (8 bits), <b>H</b> = halfword (16 bits), <b>S</b> = signé')))

# ---------------------------------------------------------------- 4. Décalages et masques
rowsb = [('R0', '10110100', '−76 en signé (180 en non signé)', '0-'),
         ('LSL #1', '01101000', '× 2 (le 1 sorti va dans C)', '1-'),
         ('LSR #1', '01011010', '÷ 2 non signé : entre un 0', '2-'),
         ('ASR #1', '11011010', '÷ 2 signé : recopie le signe → −38', '3-'),
         ('ORR #0x08', '10111100', 'met le bit 3 à 1', '4-'),
         ('BIC #0x04', '10110000', 'met le bit 2 à 0', '5-'),
         ('EOR #0xFF', '01001011', 'inverse tous les bits', '6-')]
orig = '10110100'
g = ''.join(T(150 + (7 - b) * 36 + 16, 16, str(b), 11, 'middle', 'mono q') for b in range(8))
for k, (lab, bits, com, s_) in enumerate(rowsb):
    y = 24 + k * 44
    gg = T(20, y + 26, lab, 14, cls='mono')
    for i, b in enumerate(bits):
        ch = k > 0 and b != orig[i]
        gg += '<rect x="%d" y="%d" width="32" height="34" rx="4" fill="%s" stroke="%s"/>' % (150 + i * 36, y, '#2a2412' if ch else '#171a21', '#f2cc60' if ch else '#3a4250')
        gg += T(166 + i * 36, y + 23, b, 16, 'middle', 'mono')
    gg += T(450, y + 23, com, 13, fill='#cfe3f7')
    g += '<g data-s="%s">' % s_.rstrip('-') + gg + '</g>'
g += T(20, 336, 'Illustré sur 8 bits ; les registres en ont 32. Les trois dernières lignes partent de la valeur de départ.', 12, cls='q')
S.append(slide(7, 'Décalages et masques',
    head('Manipuler des bits', 'Décalages et masques : multiplier, diviser, allumer ou éteindre un bit',
         'choisir le bon décalage (LSR ou ASR) et la bonne opération logique pour un bit donné.')
    + '<div class="content" style="display:grid;grid-template-columns:770px 1fr;gap:20px"><svg viewBox="0 0 770 345" width="770" height="345">' + g + '</svg>'
    '<div><div class="card small"><div class="ct">Les bits changés sont en jaune</div><p>TST R0, #masque fait un AND sans garder le résultat : il met seulement Z à jour (Z = 1 si le bit testé vaut 0).</p></div>'
    + mcq('Mettre à 0 le bit 5 de R0 sans toucher aux autres :', ['ORR R0, R0, #0x20', 'BIC R0, R0, #0x20', 'AND R0, R0, #0x20', 'EOR R0, R0, #0x20'], 1,
          'Explication : BIC (bit clear) fait R0 AND NOT 0x20. ORR mettrait le bit à 1, EOR l\'inverserait, AND effacerait tous les AUTRES bits. Ce même geste efface un flag de périphérique : TIM2-&gt;SR &amp;= ~UIF.', 7)
    + '</div></div>'
    + caps(['La valeur de départ, vue bit par bit (bit 7 à gauche).',
            'LSL décale à gauche : multiplie par 2. Le bit qui sort à gauche va dans le flag C (si on met le S).',
            'LSR décale à droite en faisant entrer des 0 : division par 2 d\'un nombre non signé.',
            'ASR recopie le bit de signe : division par 2 d\'un nombre signé (−76 / 2 = −38). Indispensable en virgule fixe signée.',
            'ORR avec un masque met à 1 les bits du masque, sans toucher les autres.',
            'BIC (bit clear) met à 0 les bits du masque.',
            'EOR inverse les bits du masque (ici tous).',
            'À toi.'])
    + sig('<b>LSL / LSR / ASR</b> = <i>Logical Shift Left / Logical Shift Right / Arithmetic Shift Right</i> · <b>ORR / EOR / BIC</b> : OU, OU exclusif, effacement de bits · <b>UIF</b> = <i>Update Interrupt Flag</i>')))

# ---------------------------------------------------------------- 5. Branchements
cc = codebox([('if (a &gt; b)', '1', 'a : R0, b : R1, int32_t'), ('    m = a;', '3', 'm : R2'), ('else', '4', ''), ('    m = b;', '4', '')])
ca = codebox([('      CMP   R0, R1', '1', 'calcule R0 − R1, garde les flags'), ('      BLE   sinon', '2', 'condition INVERSE'), ('      MOV   R2, R0', '3', ''),
              ('      B     fin', '3', 'sauter par-dessus le else'), ('sinon:', '4', ''), ('      MOV   R2, R1', '4', ''), ('fin:', '', '')])
ci = codebox([('      CMP   R0, R1', '5', ''), ('      ITE   GT', '5', 'If-Then-Else'), ('      MOVGT R2, R0', '5', 'si GT'), ('      MOVLE R2, R1', '5', 'sinon')])
tab = ('<table class="ex small"><tr><th>Condition C</th><th>signé</th><th>non signé</th></tr>'
       '<tr><td>a &lt; b</td><td class="mono">BLT</td><td class="mono">BLO</td></tr><tr><td>a ≤ b</td><td class="mono">BLE</td><td class="mono">BLS</td></tr>'
       '<tr><td>a &gt; b</td><td class="mono">BGT</td><td class="mono">BHI</td></tr><tr><td>a ≥ b</td><td class="mono">BGE</td><td class="mono">BHS</td></tr>'
       '<tr><td>a == b / a != b</td><td class="mono" colspan="2">BEQ / BNE</td></tr></table>')
S.append(slide(6, 'Branchements',
    head('Les branchements', 'if / else en assembleur : comparer, puis sauter si la condition est FAUSSE',
         'traduire un if / else avec la bonne condition (inverse, signée ou non signée), avec ou sans bloc IT.')
    + '<div class="content" style="display:grid;grid-template-columns:330px 420px 1fr;gap:18px">'
    '<div><div class="pt">Code C</div>' + cc + '<div class="pt">Avec un bloc IT (sans saut)</div><div data-s="5">' + ci + '</div></div>'
    '<div><div class="pt">Assembleur</div>' + ca + '<div class="card small" data-s="2"><div class="ct">Pourquoi l\'inverse ?</div><p>Le code du « then » suit le test. On saute seulement pour l\'éviter, donc quand a &gt; b est faux, c\'est-à-dire a ≤ b.</p></div></div>'
    '<div>' + tab + mcq('if (x &lt; y) avec uint32_t x, y : quel saut vers le else ?', ['BGE', 'BHS', 'BLT', 'BLO'], 1,
                       'Explication : on saute si la condition est fausse, donc si x ≥ y. Les variables sont non signées : HS (higher or same). BGE serait faux pour 0xFFFFFFFF, lu comme −1.', 6)
    + '</div></div>'
    + caps(['Un if / else en C. En assembleur, il n\'y a que des comparaisons et des sauts.',
            'CMP fait la soustraction R0 − R1 sans garder le résultat : seuls les flags changent.',
            'On saute vers le else si la condition est FAUSSE : a &gt; b devient BLE. C\'est la source d\'erreur numéro 1.',
            'Le « then » s\'exécute, puis B fin saute par-dessus le else.',
            'Le else, atteint seulement par le saut BLE.',
            'Pour un bloc court, un bloc IT évite les sauts : ITE GT rend la 1re instruction conditionnelle (GT) et la 2e à la condition contraire (LE).',
            'À toi.'])
    + sig('<b>CMP</b> = compare · <b>IT</b> = <i>If-Then</i> : rend les 1 à 4 instructions suivantes conditionnelles · <b>GT / LE / HS / LO</b> = <i>Greater Than / Less or Equal / Higher or Same / LOwer</i>')))

# ---------------------------------------------------------------- 6. Appel de fonction et pile
code = codebox([('0x0800011C  MOVS R0, #3', '1', 'argument 1'), ('0x0800011E  MOVS R1, #4', '1', 'argument 2'), ('0x08000120  BL   f', '2', 'LR = adresse suivante'),
                ('0x08000124  ...', '5', 'retour ici, résultat dans R0'), ('', '', ''), ('f:', '', ''), ('0x08000200  PUSH {R4, LR}', '3', 'sauver'),
                ('0x08000202  ADDS R4, R0, R1', '4', 'f utilise R4'), ('0x08000204  BL   g', '4', 'écrase LR !'), ('0x08000208  ...', '', ''), ('0x0800020E  POP  {R4, PC}', '5', 'restaurer et revenir')])
g = ''
for k, (n, v, h) in enumerate([('R0', '0=?|1=3', '1'), ('R1', '0=?|1=4', '1'), ('R4', '0=0x0000000A|4=0x00000007|5=0x0000000A', '4-5'),
                               ('LR', '0=…|2=0x08000124|4=0x08000208', '2,4'), ('SP', '0=0x20002000|3=0x20001FF8|5=0x20002000', '3,5'),
                               ('PC', '0=0x0800011C|1=0x08000120|2=0x08000200|3=0x08000202|4=dans g|5=0x08000124', '')]):
    y = 10 + k * 54
    g += box(0, y, 250, 46, 'b' if n in ('R4',) else ('y' if n in ('LR', 'SP', 'PC') else 'g'), h) + T(12, y + 29, n, 14, cls='mono q') + dyn(238, y + 30, v, 16, 'end')
g += T(300, 0, 'pile (mémoire)', 13, cls='q')
cells = [('0x20002000', 'pile de main', 'gap', ''), ('0x20001FFC', '0=|3=0x08000124 (LR)', '', '3'), ('0x20001FF8', '0=|3=0x0000000A (R4)', '', '3'), ('0x20001FF4', '0=', '', '')]
for k, (a, v, c, h) in enumerate(cells):
    y = 10 + k * 60
    g += T(300, y + 31, a, 13, cls='mono q') + box(400, y, 210, 50, c, h)
    g += (T(505, y + 31, v, 13, 'middle', 'q') if k == 0 else dyn(505, y + 31, v, 14))
spy = {0: 0, 1: 0, 2: 0, 3: 2, 4: 2, 5: 0}
g += '<g data-pos="%s"><path d="M680,%d L618,%d" stroke="#f2cc60" stroke-width="3" marker-end="url(#ahy)"/>' % ('|'.join('%d=0,%d' % (k, v * 60) for k, v in spy.items()), 35, 35) + T(688, 40, 'SP', 15, cls='mono', fill='#f6e3a8') + '</g>'
g += T(300, 270, 'adresses hautes en haut : la pile descend', 12, cls='q')
S.append(slide(5, 'Appel de fonction',
    head('Appeler une fonction', 'BL, LR et la pile : comment une fonction sait où revenir',
         'suivre SP, LR et la pile pendant un appel, et savoir quand il faut sauvegarder LR et R4 à R11.')
    + '<div class="content" style="display:grid;grid-template-columns:470px 1fr;gap:20px">' + code
    + '<svg viewBox="0 0 720 340" width="720" height="340">' + g + '</svg></div>'
    + caps(['main va appeler f(3, 4). SP pointe sur le dernier mot utilisé par main. R4 contient une valeur de main (0x0A).',
            'Convention AAPCS : les arguments vont dans R0, R1, R2, R3, dans l\'ordre.',
            'BL saute à f et range l\'adresse de retour dans LR (avec le bit 0 à 1 qui signale le mode Thumb, non montré).',
            'f appelle elle-même g et utilise R4 : elle empile R4 et LR. SP descend de 8 octets ; le plus petit registre va à la plus petite adresse.',
            'BL g écrase LR. Sans le PUSH, l\'adresse de retour vers main serait perdue. f peut modifier R4 sans souci.',
            'POP {R4, PC} remet R4 et met l\'ancien LR directement dans PC : c\'est le retour. SP remonte ; les valeurs restent en mémoire mais sont considérées libres.'])
    + sig('<b>BL</b> = <i>Branch with Link</i>, appel de fonction · <b>AAPCS</b> = <i>Procedure Call Standard for the Arm Architecture</i>, convention d\'appel · <b>PUSH / POP</b> : empiler / dépiler')))

# ---------------------------------------------------------------- 7. Traduction C → asm
cc = codebox([('int32_t somme(int16_t *t, uint32_t n) {', '1', ''), ('  int32_t s = 0;', '1', ''), ('  for (uint32_t i = 0; i &lt; n; i++)', '2', ''),
              ('    s += t[i];', '3', ''), ('  return s;', '4', ''), ('}', '', '')])
ca = codebox([('somme:  MOVS  R2, #0', '1', 's = 0'), ('        MOVS  R3, #0', '1', 'i = 0'), ('boucle: CMP   R3, R1', '2', 'i &lt; n ?'), ('        BHS   fin', '2', 'non signé'),
              ('        LDRSH R12, [R0, R3, LSL #1]', '3', 't + 2·i'), ('        ADD   R2, R2, R12', '3', ''), ('        ADDS  R3, R3, #1', '2', 'i++'), ('        B     boucle', '2', ''),
              ('fin:    MOV   R0, R2', '4', 'retour dans R0'), ('        BX    LR', '4', '')])
co = codebox([('somme:  MOVS  R2, #0', '', ''), ('        CBZ   R1, fin', '5', 'n == 0 ?'), ('boucle: LDRSH R3, [R0], #2', '5', 't[i], puis t++'), ('        ADD   R2, R2, R3', '', ''),
              ('        SUBS  R1, R1, #1', '5', 'compte à rebours'), ('        BNE   boucle', '5', 'les flags de SUBS'), ('fin:    MOV   R0, R2', '', ''), ('        BX    LR', '', '')])
S.append(slide(5, 'Traduction C → asm',
    head('Traduire du C en assembleur', 'Une boucle sur un tableau d\'int16_t, puis la version optimisée',
         'appliquer la recette : registres des variables, boucle = test + saut, adresse = base + i × taille, retour dans R0.')
    + '<div class="content tight" style="display:grid;grid-template-columns:560px 1fr;gap:20px"><div><div class="pt">Code C</div>' + cc + '<div class="pt">Version directe</div>' + ca + '</div>'
    '<div data-s="5"><div class="pt">Version optimisée (6 instructions dans la boucle → 4)</div>' + co +
    '<div class="card g small"><div class="ct">Ce qui a été gagné</div><p>Le post-indexé fait avancer le pointeur avec la lecture. Le compte à rebours fusionne « i++ » et « i &lt; n » : SUBS met Z à 1 quand n arrive à 0. CBZ traite le cas n = 0 avant d\'entrer.</p></div>'
    '<div class="card small"><div class="ct">Fonction feuille</div><p>somme n\'appelle personne et n\'utilise que R0 à R3 et R12 : pas de PUSH / POP.</p></div></div></div>'
    + caps(['La fonction C à traduire.',
            'Arguments : t dans R0, n dans R1. On choisit des registres écrasables pour s (R2) et i (R3).',
            'La boucle for devient : test (CMP), sortie si faux (BHS, car i et n sont non signés), corps, i++, retour au test.',
            't[i] est un int16_t : adresse = t + 2·i (LSL #1) et lecture signée de 16 bits : LDRSH.',
            'Le retour va dans R0, puis BX LR revient à l\'appelant.',
            'Optimisation : post-indexé et compte à rebours.'])
    + sig('<b>LDRSH</b> : lire un halfword signé · <b>CBZ</b> = <i>Compare and Branch if Zero</i> (saut vers l\'avant seulement) · <b>BX LR</b> : sauter à l\'adresse dans LR (retour)')))

# ---------------------------------------------------------------- 8. Révision
S.append(slide(3, 'Révision',
    head('Révision · format de l\'examen', 'Trois questions rapides sur les bases',
         'répondre sans regarder les diapos précédentes, puis lire l\'explication.')
    + '<div class="content"><div class="q3">'
    + fill('R0 = 0x20000010. Après LDR R1, [R0], #4, que vaut R0 (en hexadécimal) ?', '0x20000014', '0x...', '0x20000014',
           'Explication : post-indexé, la lecture se fait à 0x20000010, puis R0 avance de 4. Avec [R0, #4]! la lecture aurait été à 0x20000014.', 1)
    + mcq('Quelle instruction lit un attribut int8_t situé à l\'offset 2 de l\'objet pointé par R0 ?', ['LDRB R1, [R0, #2]', 'LDRSB R1, [R0, #2]', 'LDRSH R1, [R0, #2]', 'LDR R1, [R0, #2]'], 1,
          'Explication : 8 bits signés = LDRSB. LDRB laisserait −1 (0xFF) devenir 255. LDRSH et LDR liraient trop d\'octets.', 2)
    + fill('R0 = 2, R1 = 5. Après CMP R0, R1, que vaut le flag C (0 ou 1) ?', '0', '0 ou 1', '0',
           'Explication : CMP calcule 2 − 5. Sur ARM, C = 1 signifie « pas d\'emprunt ». Ici il y a un emprunt (2 &lt; 5 en non signé), donc C = 0 : BLO serait pris.', 3)
    + '</div></div>'
    + caps(['Trois questions qui reviennent dans les traductions du final.', 'Question 1 : mode d\'adressage.', 'Question 2 : le bon chargement.', 'Question 3 : les flags après CMP.'])))

# ---------------------------------------------------------------- 9. Feuille de notes
S.append(slide(0, 'Feuille de notes',
    head('Révision · synthèse', 'Pour ta feuille de notes', 'les bases de l\'intra sur une page, à recopier à la main.')
    + '<div class="content"><div class="sumgrid">'
    '<div class="card b"><div class="ct">Registres (AAPCS)</div><p>R0-R3 arguments et retour (R1:R0 sur 64 bits) ; R4-R11 à préserver ; R12 libre ; SP pile (descendante) ; LR retour ; PC.</p></div>'
    '<div class="card b"><div class="ct">Flags</div><p>N bit 31 ; Z résultat nul ; C retenue (non signé ; après SUB, C = 1 si pas d\'emprunt) ; V débordement signé. S = mettre à jour.</p></div>'
    '<div class="card y"><div class="ct">Mémoire</div><p>Little-endian. LDR/LDRH/LDRSH/LDRB/LDRSB. [R0,#4] ; [R0,#4]! (avant) ; [R0],#4 (après). t[i] : [Rb, Ri, LSL #k], taille 2^k.</p></div>'
    '<div class="card y"><div class="ct">Bits</div><p>LSL × 2 ; LSR ÷ 2 non signé ; ASR ÷ 2 signé. ORR met à 1, BIC met à 0, EOR inverse, TST teste (Z).</p></div>'
    '<div class="card g"><div class="ct">Branchements</div><p>Sauter si la condition est fausse. Signé : LT LE GT GE. Non signé : LO LS HI HS. EQ/NE. IT : 1 à 4 instructions conditionnelles.</p></div>'
    '<div class="card v"><div class="ct">Fonctions</div><p>BL range le retour dans LR. Si on appelle une autre fonction : PUSH {R4-…, LR} … POP {R4-…, PC}. Boucle optimisée : post-indexé + SUBS/BNE.</p></div>'
    '</div></div>'))

S.append(lexique([
    ('AAPCS', 'Procedure Call Standard for the Arm Architecture : convention d\'appel'),
    ('ARM', 'Advanced RISC Machine'),
    ('BL / BX', 'Branch with Link (appel) / Branch and eXchange (retour par BX LR)'),
    ('CBZ', 'Compare and Branch if Zero'),
    ('IT', 'If-Then : bloc d\'instructions conditionnelles'),
    ('LSL / LSR / ASR', 'Logical Shift Left / Right, Arithmetic Shift Right'),
    ('N, Z, C, V', 'Negative, Zero, Carry, oVerflow : les flags'),
    ('RISC', 'Reduced Instruction Set Computer'),
    ('SP / LR / PC', 'Stack Pointer / Link Register / Program Counter'),
    ('UIF', 'Update Interrupt Flag (timer)'),
    ('xPSR', 'Program Status Register : registre d\'état')]))

EXTRA = '''
.q3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;align-items:start}
.q3 .fill input{width:150px}
.tight .cline{font-size:13.5px;padding:0 6px}.tight .code2{padding:5px 10px;margin-bottom:6px}.tight .pt{margin-bottom:3px}
'''

ecrire(OUT, 'ELE3312 – Diaporama 0 : bases de l\'intra', '<a href="revision_3_cpp_asm.html">Bases de l\'intra</a>', S, CSS2 + EXTRA)
