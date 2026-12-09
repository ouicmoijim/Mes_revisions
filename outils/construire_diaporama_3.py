#!/usr/bin/env python3
"""Construit 1_mes_documents/diaporama_3_cpp_asm.html (diaporama animé du thème 3)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_commun import *  # noqa

OUT = os.path.join(os.path.dirname(__file__), '..', '1_mes_documents', 'diaporama_3_cpp_asm.html')
S = []


def reg(x, y, name, txt, hl='', w=150, sub=''):
    """Registre du CPU : nom à gauche, valeur changeante (data-txt)."""
    h = ' data-hl="%s"' % hl if hl else ''
    out = '<g%s><rect class="bx" x="%d" y="%d" width="%d" height="38" rx="6"/></g>' % (h, x, y, w)
    out += T(x - 10, y + 25, name, 15, 'end', 'mono')
    out += '<text x="%d" y="%d" font-size="15" text-anchor="middle" class="mono" fill="#f6e3a8" data-txt="%s"></text>' % (x + w / 2, y + 25, txt)
    if sub:
        out += T(x + w + 10, y + 25, sub, 12, cls='q')
    return out


# ---------------------------------------------------------------- 1. Accueil
plan = [(2, 'Une méthode reçoit this dans R0'), (3, 'Les attributs en mémoire : padding'),
        (4, 'Lire un nom décoré (name mangling)'), (5, 'Une boucle for en assembleur'),
        (6, 'Charger avec le bon type : LDRSH, BHS ou BGE'), (7, 'SIMD : deux calculs de 16 bits à la fois'),
        (8, 'Produit scalaire avec SMLALD'), (9, 'Révision : Counter::update pas à pas'),
        (10, 'Révision : pour ta feuille de notes'), (11, 'Lexique des sigles')]
planh = ''.join('<li><a href="#" data-go="%d"><span class="pn">%d</span>%s</a></li>' % (n, n, t) for n, t in plan)
S.append(slide(0, 'Accueil du diaporama',
    head('Thème 3 sur 7 · Diaporama', 'Classes C++ et assembleur, en images',
         'voir ce que devient un objet C++ dans la mémoire et dans les registres, et comment le DSP accélère les calculs.')
    + '<div class="content">' + chips(3, THEMES) + '<div class="cols2">'
    '<div><div class="card b"><div class="ct">Comment avancer</div>'
    '<p><span class="key">→</span> ou <span class="key">Espace</span> : étape suivante. <span class="key">←</span> : revenir. <span class="key">R</span> : recommencer la diapo.</p></div>'
    '<div class="card y"><div class="ct">Ce que l\'examen demande</div><p>Structure C équivalente, offsets et sizeof, registres des paramètres, puis la méthode écrite en assembleur (exercice Counter::update, environ 6 points). Bonus : produit scalaire optimisé avec SMLALD.</p></div>'
    '<div class="card"><div class="ct">À quoi sert ce diaporama</div><p>À <b>visualiser</b> la matière. Les explications et les exercices sont dans <a href="revision_3_cpp_asm.html">revision_3_cpp_asm.html</a>.</p></div></div>'
    '<div class="card"><div class="ct">Plan (clique pour y aller)</div><ol class="plan">' + planh + '</ol></div>'
    '</div></div>'
    + sig('<b>C++</b> : le langage C avec des classes · <b>DSP</b> = <i>Digital Signal Processing</i>, traitement numérique du signal (instructions spéciales du Cortex-M4)')))

# ---------------------------------------------------------------- 2. this dans R0
g = T(0, 18, 'mémoire (RAM)', 14, cls='q')
g += '<g data-hl="2-"><rect class="bx" x="0" y="30" width="250" height="150" rx="8"/></g>' + T(125, 52, 'objet c', 15, 'middle', fill='#cfe3f7')
g += '<g data-hl="3,5"><rect class="bx y" x="20" y="64" width="210" height="44" rx="5"/></g>' + T(30, 92, '+0 value', 14, cls='mono')
g += '<text x="220" y="92" font-size="15" text-anchor="end" class="mono" fill="#f6e3a8" data-txt="0=0|5=1">0</text>'
g += '<g data-hl="4"><rect class="bx y" x="20" y="118" width="210" height="44" rx="5"/></g>' + T(30, 146, '+4 step', 14, cls='mono')
g += T(220, 146, '1', 15, 'end', 'mono', '#f6e3a8')
g += T(0, 206, 'adresse de c : 0x20000100', 13, cls='mono q')
g += reg(420, 40, 'R0', '0=?|1=0x20000100', '1-', 150, '= this')
g += reg(420, 90, 'R1', '0=?|3=0|5=1', '3,5', 150, 'value')
g += reg(420, 140, 'R2', '0=?|4=1', '4', 150, 'step')
g += '<path class="wire" data-s="2" data-hl="2-" d="M378,59 C320,59 300,70 252,80" marker-end="url(#ahy)"/>'
code = [('c.increment();', '0-1', 'C++ : aucun argument visible'), ('increment(&amp;c);', '1', 'ce que le compilateur fait vraiment'), ('', ''),
        ('_ZN7Counter9incrementEv:', '', ''), ('  LDR R1, [R0]', '3', 'value (+0)'), ('  LDR R2, [R0, #4]', '4', 'step (+4)'),
        ('  ADD R1, R1, R2', '5', ''), ('  STR R1, [R0]', '5', 'value += step'), ('  BX  LR', '5', '')]
S.append(slide(5, 'this dans R0',
    head('Méthodes', 'Une méthode reçoit l\'objet en argument caché : this, dans R0',
         'voir comment c.increment() trouve l\'objet sur lequel travailler.')
    + '<div class="content split8"><div>' + codebox(code) +
    '<div class="card small" data-s="5"><div class="ct">À retenir</div><p>Les arguments visibles sont décalés : 1er dans R1, 2e dans R2, 3e dans R3. Ex. <span class="mono">p.move(3, 4)</span> : R0 = &amp;p, R1 = 3, R2 = 4.</p></div></div>'
    '<svg viewBox="-10 0 720 230" width="720" height="230">' + g + '</svg></div>'
    + caps(['En C++, on écrit c.increment() sans argument. Pourtant la méthode doit modifier c.value.',
            'Le compilateur ajoute un argument caché : l\'adresse de l\'objet, this, toujours dans R0.',
            'R0 pointe vers l\'objet en mémoire. Les attributs sont à des décalages fixes depuis cette adresse.',
            'LDR R1, [R0] : lire value (décalage 0).',
            'LDR R2, [R0, #4] : lire step (décalage 4).',
            'Additionner et réécrire à la même adresse : c.value vaut maintenant 1.'])
    + sig('<b>LDR / STR</b> : lire / écrire un mot de 32 bits en mémoire · <b>this</b> : pointeur vers l\'objet courant · <b>RAM</b> = <i>Random Access Memory</i>, mémoire vive où vivent les objets')))

# ---------------------------------------------------------------- 3. Padding
attrs = [('mode', 0, 1, 'uint8_t', 1), ('value', 4, 4, 'int32_t', 2), ('step', 8, 2, 'int16_t', 3),
         ('enabled', 10, 1, 'uint8_t', 4), ('limit', 12, 4, 'int32_t', 5)]
pads = [(1, 3, 2), (11, 1, 5)]
g = ''
for i in range(16):
    x = 20 + i * 70
    g += '<rect class="bx" x="%d" y="40" width="64" height="60" rx="4"/>' % x
    g += T(x + 32, 30, '+%d' % i, 13, 'middle', 'mono q')
colors = {'uint8_t': 'v', 'int32_t': 'b', 'int16_t': 'g'}
for n, off, sz, ty, st in attrs:
    x = 20 + off * 70
    g += '<g data-s="%d"><rect class="bx %s" x="%d" y="40" width="%d" height="60" rx="4"/>' % (st, colors[ty], x, sz * 70 - 6)
    g += T(x + (sz * 70 - 6) / 2, 68, n, 15, 'middle') + T(x + (sz * 70 - 6) / 2, 88, ty, 11, 'middle', 'mono q') + '</g>'
for off, sz, st in pads:
    x = 20 + off * 70
    g += '<g data-s="%d"><rect class="bx gap" x="%d" y="40" width="%d" height="60" rx="4"/>' % (st, x, sz * 70 - 6)
    g += T(x + (sz * 70 - 6) / 2, 76, 'padding', 13, 'middle', fill='#ff8b80') + '</g>'
g += '<g data-s="6"><path d="M20,116 L20,124 L1134,124 L1134,116" fill="none" stroke="#f2cc60"/>' + T(577, 146, 'sizeof(Counter) = 16 (multiple de 4, l\'alignement le plus grand)', 15, 'middle', fill='#f6e3a8') + '</g>'
cls = [('class Counter {', ''), ('private:   uint8_t mode;', '1'), ('protected: int32_t value;', '2'), ('           int16_t step;', '3'),
       ('public:    uint8_t enabled;', '4'), ('private:   int32_t limit;', '5'), ('  /* + méthodes : pas dans l\'objet */', '6'), ('};', '')]
S.append(slide(6, 'Padding',
    head('Attributs en mémoire', 'Où sont rangés les attributs ? Ordre, alignement, padding',
         'placer chaque attribut à un décalage multiple de sa taille et calculer sizeof.')
    + '<div class="content"><svg viewBox="0 0 1160 156" width="1160" height="156">' + g + '</svg>'
    '<div class="cols2" style="margin-top:6px">' + codebox(cls) +
    '<div><div class="card y"><div class="ct">Les règles</div><p>1. Ordre de déclaration (private / public ne changent rien).<br>2. Un attribut de taille t commence à un multiple de t.<br>3. sizeof arrondi au plus grand alignement.</p></div>'
    '<div class="mcq" data-s="6"><div class="qq">struct { char x, y, z; int time; short scale; } : sizeof ?</div>'
    '<div class="opts"><button class="opt">9</button><button class="opt">10</button><button class="opt" data-ok>12</button><button class="opt">16</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : x, y, z à 0, 1, 2 ; padding à 3 ; time à 4 (multiple de 4) ; scale à 8 ; total 10, arrondi au multiple de 4 : 12.</div></div></div>'
    '</div></div>'
    + caps(['Une classe en mémoire n\'est qu\'une suite d\'octets. On place les attributs dans l\'ordre où ils sont déclarés.',
            'mode (1 octet) au décalage 0.',
            'value (4 octets) doit commencer à un multiple de 4 : pas à +1. Le compilateur laisse 3 octets vides : le padding.',
            'step (2 octets) à +8 : 8 est pair, aucun trou.',
            'enabled (1 octet) se place n\'importe où : +10.',
            'limit (4 octets) doit être à un multiple de 4 : 1 octet de padding, puis +12.',
            'Total 16 octets. Les méthodes ne prennent aucune place dans l\'objet. À toi : un autre cas.'])))

# ---------------------------------------------------------------- 4. Name mangling
parts = [('_Z', 'préfixe de tout nom C++', 1, 'v'), ('N', 'début d\'un nom imbriqué (Classe::méthode)', 2, 'b'),
         ('7Counter', '7 lettres : Counter', 3, 'b'), ('6update', '6 lettres : update', 4, 'b'),
         ('E', 'fin du nom imbriqué', 5, 'b'), ('j', 'unsigned int (n)', 6, 'g'), ('i', 'int (factor)', 6, 'g')]
g = ''
x = 40
for t, d, st, c in parts:
    w = 20 * len(t) + 30
    g += '<g data-hl="%d"><rect class="bx %s" x="%d" y="30" width="%d" height="64" rx="6"/></g>' % (st, c, x, w)
    g += T(x + w / 2, 70, t, 22, 'middle', 'mono')
    g += '<g data-s="%d">' % st + '<line x1="%d" y1="94" x2="%d" y2="%d" stroke="#4a5263"/>' % (x + w / 2, x + w / 2, 120 + 26 * (parts.index((t, d, st, c)))) + \
         T(x + w / 2 + 6, 124 + 26 * parts.index((t, d, st, c)), d, 13, fill='#cfe3f7') + '</g>'
    x += w + 8
S.append(slide(6, 'Name mangling',
    head('Name mangling', 'Lire le nom décoré _ZN7Counter6updateEji',
         'découper un symbole C++ en morceaux et savoir l\'écrire comme étiquette en assembleur.')
    + '<div class="content split9"><svg viewBox="0 0 820 320" width="820" height="320">' + g + '</svg>'
    '<div><table class="ex"><tr><th>Code</th><th>Type</th></tr><tr><td class="mono">v</td><td>void (aucun paramètre)</td></tr>'
    '<tr><td class="mono">i / j</td><td>int / unsigned int</td></tr><tr><td class="mono">s / t</td><td>short / unsigned short</td></tr>'
    '<tr><td class="mono">c / h</td><td>char / unsigned char</td></tr><tr><td class="mono">l / m</td><td>long / unsigned long</td></tr>'
    '<tr><td class="mono">f / d</td><td>float / double</td></tr><tr><td class="mono">P…</td><td>pointeur vers…</td></tr></table>'
    '<div class="fill" data-s="6" style="margin-top:8px"><div class="qq">Nom décoré de Point::move(int, int) ?</div>'
    '<input data-ans="_ZN5Point4moveEii" placeholder="_Z..." style="width:210px"><button class="chk">Vérifier</button><button class="rst">Recommencer</button><span class="sol">_ZN5Point4moveEii</span>'
    '<div class="why">Explication : _Z, N, 5Point (5 lettres), 4move (4 lettres), E, puis un i par paramètre int.</div></div></div></div>'
    + caps(['En C++, plusieurs fonctions peuvent s\'appeler move. Le linker a besoin de noms uniques : le compilateur fabrique un nom qui encode tout.',
            '_Z : tous les noms C++ décorés commencent ainsi.',
            'N : le nom qui suit est imbriqué (une méthode dans une classe).',
            'Chaque nom est précédé de sa longueur : 7Counter.',
            '6update : la méthode, 6 lettres.',
            'E ferme le nom imbriqué.',
            'Puis un code par type de paramètre (this n\'apparaît pas). En assembleur, ce nom sert d\'étiquette ; extern "C" supprime la décoration.'])
    + sig('<b>extern "C"</b> : demande au compilateur C++ de garder le nom tel quel (sans décoration), pour être appelé depuis du C')))

# ---------------------------------------------------------------- 5. Boucle for
nodes = [('i = 0', 30, 'MOV R3, #0', '1'), ('i &lt; n ?', 120, 'CMP R3, R1', '2'), ('corps', 230, '…', '4'), ('i++', 320, 'ADD R3, R3, #1', '5')]
g = ''
for t, y, a, h in nodes:
    shape = '<rect class="bx%s" x="80" y="%d" width="220" height="56" rx="%d"/>' % (' y' if 'n ?' in t else '', y, 28 if 'n ?' in t else 6)
    g += '<g data-hl="%s">%s</g>' % (h, shape) + T(190, y + 34, t, 17, 'middle')
    g += T(330, y + 34, a, 14, cls='mono', fill='#cfe3f7', extra=' data-s="%s"' % h.split(',')[0])
g += '<path class="wire" d="M190,86 L190,118" marker-end="url(#ah)"/><path class="wire" d="M190,176 L190,228" marker-end="url(#ah)"/>'
g += '<path class="wire" d="M190,286 L190,318" marker-end="url(#ah)"/>'
g += '<path class="wire" data-hl="6" d="M80,348 L30,348 L30,148 L78,148" marker-end="url(#ah)"/>' + T(24, 250, 'B boucle', 13, 'end', 'mono', extra=' data-s="6"')
g += '<path class="wire" data-hl="3" d="M300,148 L640,148 L640,420 L310,420" marker-end="url(#ah)"/>'
g += T(545, 140, 'faux (i ≥ n) : BHS fin', 13, 'middle', 'mono', '#ff8b80', ' data-s="3"')
g += '<rect class="bx" x="80" y="400" width="220" height="44" rx="6"/>' + T(190, 428, 'fin', 16, 'middle')
g += T(200, 210, 'vrai', 13, fill='#7ee787', extra=' data-s="4"')
code = [('    MOV R3, #0', '1', 'i = 0'), ('boucle:', '', ''), ('    CMP R3, R1', '2', 'i ? n'), ('    BHS fin', '3', 'sortir si i ≥ n (non signé)'),
        ('    @ corps', '4', ''), ('    ADD R3, R3, #1', '5', 'i++'), ('    B   boucle', '6', 'revenir au test'), ('fin:', '3', '')]
S.append(slide(6, 'Boucle for',
    head('La recette de traduction', 'Une boucle for devient un test et deux sauts',
         'traduire for (i = 0; i < n; i++) en assembleur avec CMP, un saut conditionnel et un saut de retour.')
    + '<div class="content split10"><svg viewBox="0 0 660 450" width="600" height="410">' + g + '</svg>'
    '<div>' + codebox(code) +
    '<div class="card y small" data-s="3"><div class="ct">Le saut teste la condition inverse</div><p>On reste dans la boucle tant que i &lt; n, donc on <b>saute dehors</b> si i ≥ n. Non signé (uint32_t) : BHS / BLO. Signé (int) : BGE / BLT.</p></div></div></div>'
    + caps(['Il n\'y a pas d\'instruction « for » en assembleur : seulement des comparaisons et des sauts.',
            'Initialisation : i dans un registre libre (R3), à 0.',
            'Le test : CMP compare i et n et met à jour les flags.',
            'Si la condition est fausse (i ≥ n), on saute à la fin. C\'est la condition inverse qui provoque le saut.',
            'Sinon, on continue tout droit : le corps de la boucle.',
            'i++ ...',
            '... puis un saut inconditionnel qui revient au test.'])
    + sig('<b>CMP</b> : comparer (soustraction qui ne garde que les flags) · <b>BHS</b> = <i>Branch if Higher or Same</i>, saut si ≥ non signé · <b>BGE</b> = <i>Branch if Greater or Equal</i>, saut si ≥ signé')))

# ---------------------------------------------------------------- 6. Charger avec le bon type
g = T(0, 18, 'mémoire : step (int16_t) = −1', 14, cls='q')
for i, (b, lab) in enumerate([('FF', '+8'), ('FF', '+9')]):
    g += '<rect class="bx g" x="%d" y="30" width="80" height="50" rx="5"/>' % (i * 86) + T(i * 86 + 40, 62, b, 20, 'middle', 'mono') + T(i * 86 + 40, 98, lab, 12, 'middle', 'mono q')
g += '<g data-s="1">' + T(250, 18, 'LDRH R5, [R0, #8]   (non signé : complète avec des 0)', 14, cls='mono', fill='#ff8b80')
for i, b in enumerate('0000FFFF'):
    g += '<rect class="bx%s" x="%d" y="30" width="44" height="50" rx="4"/>' % (' gap' if i < 4 else '', 250 + i * 48) + T(272 + i * 48, 62, b, 20, 'middle', 'mono')
g += T(250 + 8 * 48 + 10, 62, '= 65 535', 16, cls='mono', fill='#ff8b80') + '</g>'
g += '<g data-s="2">' + T(250, 128, 'LDRSH R5, [R0, #8]   (signé : recopie le bit de signe)', 14, cls='mono', fill='#7ee787')
for i, b in enumerate('FFFFFFFF'):
    g += '<rect class="bx%s" x="%d" y="140" width="44" height="50" rx="4"/>' % (' v' if i < 4 else '', 250 + i * 48) + T(272 + i * 48, 172, b, 20, 'middle', 'mono')
g += T(250 + 8 * 48 + 10, 172, '= −1', 16, cls='mono', fill='#7ee787') + '</g>'
tab = ('<table class="ex" data-s="3"><tr><th>Type C</th><th>Instruction</th></tr>'
       '<tr><td class="mono">uint8_t / int8_t</td><td class="mono">LDRB / LDRSB</td></tr>'
       '<tr><td class="mono">uint16_t / int16_t</td><td class="mono">LDRH / LDRSH</td></tr>'
       '<tr><td class="mono">int32_t, pointeur</td><td class="mono">LDR</td></tr></table>')
cmp = ('<div data-s="4"><table class="ex"><tr><th>Comparaison</th><th>Non signée (uint)</th><th>Signée (int)</th></tr>'
       '<tr><td>a ≥ b</td><td class="mono">BHS</td><td class="mono">BGE</td></tr><tr><td>a &lt; b</td><td class="mono">BLO</td><td class="mono">BLT</td></tr>'
       '<tr><td>a &gt; b</td><td class="mono">BHI</td><td class="mono">BGT</td></tr><tr><td>a ≤ b</td><td class="mono">BLS</td><td class="mono">BLE</td></tr></table>'
       '<p class="small q">0xFFFFFFFF vaut 4 294 967 295 en non signé mais −1 en signé : le même CMP, un autre saut.</p></div>')
S.append(slide(5, 'Bon type',
    head('Taille et signe', 'Charger avec le bon type : LDRH ou LDRSH, BHS ou BGE',
         'voir pourquoi un int16_t négatif doit être chargé avec LDRSH, et quel saut choisir pour une comparaison.')
    + '<div class="content"><svg viewBox="0 0 1100 200" width="1100" height="200">' + g + '</svg>'
    '<div class="cols2" style="margin-top:8px;align-items:start"><div>' + tab +
    '<div class="mcq" data-s="5" style="margin-top:10px"><div class="qq">for (uint32_t i = 0; i &lt; n; i++) : quel saut pour sortir de la boucle ?</div>'
    '<div class="opts"><button class="opt" data-ok>BHS</button><button class="opt">BGE</button><button class="opt">BLT</button><button class="opt">BLE</button></div>'
    '<div class="act"><button class="chk">Vérifier</button><button class="rst">Recommencer</button></div>'
    '<div class="why">Explication : i et n sont des uint32_t, donc comparaison non signée ; on sort quand i ≥ n : BHS.</div></div></div>' + cmp + '</div></div>'
    + caps(['step est un int16_t qui vaut −1 : en mémoire, deux octets FF FF. Le registre fait 32 bits : que mettre dans les 16 bits du haut ?',
            'LDRH remplit le haut avec des 0 : le registre vaut 65 535. value augmenterait au lieu de diminuer.',
            'LDRSH recopie le bit de signe dans le haut : 0xFFFFFFFF = −1. C\'est le bon choix pour un type signé.',
            'Une instruction de chargement par taille et par signe.',
            'Même logique pour les sauts : le CMP est le même, mais le saut choisi décide si les nombres sont lus signés ou non.',
            'À toi.'])
    + sig('<b>LDRB / LDRH</b> : lire 1 octet / 2 octets (B = <i>Byte</i>, H = <i>Halfword</i>), complété par des 0 · <b>LDRSB / LDRSH</b> : idem, signé (S = <i>Signed</i>) · <b>BLO / BHI / BLS</b> : sauts non signés &lt;, &gt;, ≤ · <b>BLT / BGT / BLE</b> : sauts signés')))

# ---------------------------------------------------------------- 7. SIMD
def lanes(y, label, top, bot, cls='bx', hl='', s=''):
    h = ' data-hl="%s"' % hl if hl else ''
    ss = ' data-s="%s"' % s if s else ''
    o = '<g%s>' % ss + T(150, y + 32, label, 15, 'end', 'mono')
    o += '<g%s><rect class="%s" x="170" y="%d" width="300" height="50" rx="5"/><rect class="%s" x="476" y="%d" width="300" height="50" rx="5"/></g>' % (h, cls, y, cls, y)
    o += '<text x="320" y="%d" font-size="18" text-anchor="middle" class="mono" data-txt="%s"></text>' % (y + 32, top)
    o += '<text x="626" y="%d" font-size="18" text-anchor="middle" class="mono" data-txt="%s"></text></g>' % (y + 32, bot)
    return o


g = T(320, 20, 'T (bits 31-16)', 13, 'middle', 'q') + T(626, 20, 'B (bits 15-0)', 13, 'middle', 'q')
g += lanes(30, 'R1', '0=30 000|1=30 000', '0=5|1=5')
g += lanes(90, 'R2', '0=10 000|1=10 000', '0=7|1=7')
g += '<g data-s="1"><line x1="170" y1="148" x2="776" y2="148" stroke="#6b7280"/></g>'
g += lanes(160, 'R0', '0=|2=−25 536|4=32 767', '0=|2=12|4=12', 'bx', '2-', '2')
g += '<g data-s="2">' + T(800, 192, '<tspan data-txt="2=SADD16 : repliement|4=QADD16 : saturation">SADD16</tspan>', 15, fill='#f6e3a8') + '</g>'
g += '<g data-s="3"><rect class="bx gap" x="170" y="160" width="300" height="50" rx="5"/></g>'
g += '<g data-s="3" data-e="3">' + T(320, 240, '40 000 &gt; 32 767 : le résultat « fait le tour » et devient négatif', 13, 'middle', fill='#ff8b80') + '</g>'
g += '<g data-s="4">' + T(320, 240, 'bloqué au maximum 32 767, et le flag Q passe à 1', 13, 'middle', fill='#7ee787') + '</g>'
fam = ('<table class="ex small" data-s="5"><tr><th>Instruction</th><th>Effet sur chaque moitié</th></tr>'
       '<tr><td class="mono">SADD16 / SSUB16</td><td>addition / soustraction, repliement</td></tr>'
       '<tr><td class="mono">QADD16 / QSUB16</td><td>avec saturation</td></tr>'
       '<tr><td class="mono">SHADD16</td><td>(a + b) / 2, sans débordement</td></tr>'
       '<tr><td class="mono">SMULBB, SMULTB…</td><td>une moitié × une moitié (B ou T)</td></tr>'
       '<tr><td class="mono">SMLAD</td><td>Ra + T×T + B×B</td></tr></table>')
S.append(slide(5, 'SIMD',
    head('Instructions DSP / SIMD', 'Deux additions de 16 bits en une seule instruction',
         'voir le registre comme deux moitiés, et la différence entre repliement et saturation.')
    + '<div class="content split11"><svg viewBox="0 0 1000 260" width="860" height="224">' + g + '</svg>' + fam + '</div>'
    + caps(['Un échantillon audio fait 16 bits, un registre 32. On range deux échantillons par registre : moitié haute T et moitié basse B.',
            'Les deux moitiés sont des nombres indépendants (int16_t, de −32 768 à 32 767).',
            'SADD16 R0, R1, R2 : deux additions séparées en une instruction. En bas, 5 + 7 = 12. En haut, 30 000 + 10 000 = 40 000…',
            '… qui ne tient pas sur 16 bits signés : le résultat se replie et devient −25 536. Il n\'y a pas de retenue d\'une moitié vers l\'autre.',
            'QADD16 sature : le résultat reste bloqué à 32 767 (bien mieux pour un signal audio qu\'un saut au négatif).',
            'La famille à connaître.'])
    + sig('<b>SIMD</b> = <i>Single Instruction, Multiple Data</i>, une instruction pour plusieurs données · <b>T / B</b> = <i>Top / Bottom</i>, moitié haute / basse du registre · <b>Q</b> : flag de saturation (reste à 1 jusqu\'à ce qu\'on l\'efface)')))

# ---------------------------------------------------------------- 8. Produit scalaire SMLALD
a = [1, 2, 3, 4]
b = [5, 6, 7, 8]
g = T(0, 18, 'int16_t a[] (R0)', 13, cls='q') + T(0, 108, 'int16_t b[] (R1)', 13, cls='q')
for i in range(4):
    hl = '1-2' if i < 2 else '3-4'
    g += '<g data-hl="%s"><rect class="bx b" x="%d" y="28" width="90" height="44" rx="4"/></g>' % (hl, i * 96) + T(i * 96 + 45, 56, 'a[%d]=%d' % (i, a[i]), 14, 'middle', 'mono')
    g += '<g data-hl="%s"><rect class="bx g" x="%d" y="118" width="90" height="44" rx="4"/></g>' % (hl, i * 96) + T(i * 96 + 45, 146, 'b[%d]=%d' % (i, b[i]), 14, 'middle', 'mono')
g += '<g data-s="1">' + T(470, 18, 'LDR R7, [R0], #4 : deux int16 d\'un coup', 13, fill='#cfe3f7') + '</g>'
g += lanes(28, 'R7', '0=|1=a[1]=2|3=a[3]=4', '0=|1=a[0]=1|3=a[2]=3', s='1').replace('x="170"', 'x="530"').replace('x="476"', 'x="736"').replace('x="320"', 'x="630"').replace('x="626"', 'x="836"').replace('width="300"', 'width="200"').replace('T(150', 'T(510')
g += lanes(118, 'R8', '0=|1=b[1]=6|3=b[3]=8', '0=|1=b[0]=5|3=b[2]=7', s='1').replace('x="170"', 'x="530"').replace('x="476"', 'x="736"').replace('x="320"', 'x="630"').replace('x="626"', 'x="836"').replace('width="300"', 'width="200"')
g = g.replace('x="150" y="60"', 'x="510" y="60"').replace('x="150" y="150"', 'x="510" y="150"')
g += '<g data-s="2"><rect class="bx y" x="530" y="210" width="406" height="50" rx="6"/>' + T(510, 242, 'R3:R2', 15, 'end', 'mono') + \
     '<text x="733" y="242" font-size="17" text-anchor="middle" class="mono" fill="#f6e3a8" data-txt="0=0|2=0 + 2×6 + 1×5 = 17|4=17 + 4×8 + 3×7 = 70">0</text></g>'
g += '<g data-s="2">' + T(733, 285, 'SMLALD R2, R3, R7, R8 : somme sur 64 bits += T×T + B×B', 13, 'middle', fill='#cfe3f7') + '</g>'
code = [('boucle:', ''), ('  LDR    R7, [R0], #4', '1,3', 'a[i], a[i+1]'), ('  LDR    R8, [R1], #4', '1,3', 'b[i], b[i+1]'),
        ('  SMLALD R2, R3, R7, R8', '2,4', '2 produits + somme 64 bits'), ('  ADD    R4, R4, #2', '2,4', 'i += 2'),
        ('  CMP R4, R5 ; BLT boucle', '5', '')]
S.append(slide(5, 'SMLALD',
    head('Bonus DSP de l\'examen', 'Produit scalaire int16 → int64 avec SMLALD',
         'voir comment LDR charge deux éléments à la fois et SMLALD fait deux multiplications-accumulations.')
    + '<div class="content"><svg viewBox="0 0 950 300" width="920" height="290" style="display:block;margin:0 auto">' + g + '</svg><div class="cols2">' + codebox(code) +
    '<div class="card small" data-s="5"><div class="ct">Version simple, pour comparer</div><p>Par élément : LDRSH, LDRSH, MUL, ASR #31 (pour les 32 bits du haut), ADDS, ADC. SMLALD remplace tout ça pour deux éléments.</p></div></div></div>'
    + caps(['On veut s = a[0]×b[0] + a[1]×b[1] + … avec des int16_t, et une somme sur 64 bits.',
            'LDR (32 bits) lit deux éléments à la fois. Little-endian : a[0] va dans la moitié basse B, a[1] dans la moitié haute T.',
            'SMLALD multiplie T×T et B×B et ajoute les deux produits à la somme de 64 bits R3:R2. Puis i += 2.',
            'Deuxième tour : le post-incrément #4 a avancé les pointeurs, on charge a[2], a[3] et b[2], b[3].',
            '17 + 32 + 21 = 70. Deux fois moins de tours de boucle et beaucoup moins d\'instructions.',
            'La boucle s\'arrête quand i atteint n (comparaison signée ici, car i et n sont des int).'])
    + sig('<b>SMLALD</b> = <i>Signed Multiply Accumulate Long Dual</i> : deux multiplications 16 × 16, somme ajoutée à 64 bits · <b>MUL</b> : multiplication 32 bits · <b>ADDS / ADC</b> : addition qui produit / utilise la retenue (somme sur 64 bits)')))

# ---------------------------------------------------------------- 9. Révision Counter::update
# état : enabled=1, value=10, step=-1, limit=20, n=2, factor=3
st = [  # (R3 i, R4 value, R5 step, R6 produit, R7 limit, mémoire value, ligne)
    ('?', '?', '?', '?', '?', '10'),
    ('0', '?', '?', '?', '?', '10'),
    ('0', '10', '−1', '−3', '?', '10'),
    ('0', '7', '−1', '−3', '20', '7'),
    ('1', '7', '−1', '−3', '20', '7'),
    ('1', '4', '−1', '−3', '20', '4'),
    ('2', '4', '−1', '−3', '20', '4'),
]


def tx(col):
    return '|'.join('%d=%s' % (k, s[col]) for k, s in enumerate(st))


g = T(0, 16, 'registres', 13, cls='q')
for k, (r, sub) in enumerate([('R0', 'this'), ('R1', 'n = 2'), ('R2', 'factor = 3')]):
    g += reg(40, 26 + k * 46, r, '0=' + ['0x20000100', '2', '3'][k], '', 120, sub)
for k, (r, sub) in enumerate([('R3', 'i'), ('R4', 'value'), ('R5', 'step'), ('R6', 'step×factor'), ('R7', 'limit')]):
    hl = ['1,4,6', '2-3,5', '2', '2', '3'][k]
    g += reg(40, 170 + k * 46, r, tx(k), hl, 120, sub)
g += T(330, 16, 'objet en mémoire', 13, cls='q')
mem = [('+0', 'enabled', '1'), ('+4', 'value', None), ('+8', 'step', '−1 (0xFFFF)'), ('+12', 'limit', '20')]
for k, (o, n, v) in enumerate(mem):
    y = 26 + k * 46
    g += '<g data-hl="%s"><rect class="bx" x="330" y="%d" width="230" height="38" rx="5"/></g>' % ('3,5' if n == 'value' else '', y)
    g += T(340, y + 25, o + ' ' + n, 13, cls='mono q')
    if v:
        g += T(550, y + 25, v, 14, 'end', 'mono', '#f6e3a8')
    else:
        g += '<text x="550" y="%d" font-size="14" text-anchor="end" class="mono" fill="#f6e3a8" data-txt="%s"></text>' % (y + 25, tx(5))
code = [('  LDRB  R3, [R0]', '', 'enabled'), ('  CMP R3, #0 ; BEQ fin', '', ''), ('  MOV   R3, #0', '1', 'i = 0'),
        ('boucle:', '', ''), ('  CMP R3, R1 ; BHS fin', '1,4,6', 'i ≥ n ? (non signé)'), ('  LDR   R4, [R0, #4]', '2,5', 'value'),
        ('  LDRSH R5, [R0, #8]', '2', 'step (signé !)'), ('  MUL   R6, R5, R2', '2,5', ''), ('  ADD R4, R4, R6 ; STR R4, [R0, #4]', '3,5', ''),
        ('  LDR   R7, [R0, #12]', '3', 'limit'), ('  CMP R4, R7 ; BLE suivant', '3,5', 'signé'), ('suivant: ADD R3, R3, #1 ; B boucle', '4,6', ''),
        ('fin: LDR R0, [R0, #4] ; POP ; BX LR', '6', 'retour value')]
S.append(slide(6, 'Révision : Counter::update',
    head('Révision · exercice d\'ancien examen', 'Counter::update(n = 2, factor = 3), pas à pas',
         'suivre les registres et la mémoire pendant l\'exécution de la solution (6 points, maximum 20 minutes).')
    + '<div class="content split13"><div class="code3">' + codebox(code) + '</div>'
    '<svg viewBox="-20 0 600 410" width="560" height="384">' + g + '</svg></div>'
    + caps(['Objet : enabled = 1, value = 10, step = −1, limit = 20. Appel update(2, 3). Offsets 0, 4, 8, 12 (padding après enabled et après step). Prévois chaque registre avant d\'avancer.',
            'enabled ≠ 0 : on entre. i = 0 dans R3. Premier test : 0 &lt; 2 (BHS ne saute pas).',
            'value = 10, step = −1 grâce à LDRSH (avec LDRH, ce serait 65 535), step × factor = −3.',
            'value = 7, réécrit en mémoire. 7 &gt; 20 ? Non (BLE, comparaison signée) : pas de saturation.',
            'i = 1, retour au test : 1 &lt; 2.',
            'Deuxième tour : value = 4.',
            'i = 2 : BHS saute à fin. La valeur de retour (4) est rechargée dans R0, puis POP {R4-R7} et BX LR.'])))

# ---------------------------------------------------------------- 10. Feuille de notes
S.append(slide(0, 'Feuille de notes',
    head('Révision · synthèse', 'Pour ta feuille de notes', 'tout le thème sur une page, à recopier à la main.')
    + '<div class="content"><div class="sumgrid">'
    '<div class="card b"><div class="ct">Méthode</div><p>this dans R0, arguments dans R1-R3, retour dans R0 (R1:R0 sur 64 bits). Si la méthode appelle une fonction : PUSH {R4, LR}, this copié dans R4.</p></div>'
    '<div class="card b"><div class="ct">Mémoire</div><p>Ordre de déclaration ; décalage multiple de la taille ; sizeof arrondi au plus grand alignement. Méthodes et static : pas dans l\'objet.</p></div>'
    '<div class="card b"><div class="ct">Name mangling</div><p>_ZN + longueur + Classe + longueur + méthode + E + types (v i j s t c h l m f d P). Libre : _Z3maxii.</p></div>'
    '<div class="card y"><div class="ct">Bon type</div><p>LDRB / LDRSB, LDRH / LDRSH, LDR. Non signé : BHS BLO BHI BLS. Signé : BGE BLT BGT BLE.</p></div>'
    '<div class="card y"><div class="ct">Recette</div><p>Boucle = CMP + saut si condition inverse + corps + B. PUSH/POP de R4-R11 utilisés. Résultat dans R0.</p></div>'
    '<div class="card g"><div class="ct">DSP</div><p>T = bits 31-16, B = 15-0. LDR charge a[0] en B, a[1] en T. SMLALD RdLo, RdHi, Rn, Rm : += T×T + B×B. Q… = saturation.</p></div>'
    '</div></div>'))

S.append(lexique([
    ('BHS / BLO', 'Branch if Higher or Same / LOwer : sauts non signés ≥ et &lt;'),
    ('BGE / BLT', 'Branch if Greater or Equal / Less Than : sauts signés ≥ et &lt;'),
    ('CMP', 'CoMPare : soustraction qui ne garde que les flags'),
    ('C++', 'langage C avec des classes'),
    ('DSP', 'Digital Signal Processing : traitement numérique du signal'),
    ('LDRB / LDRH', 'LoaD Register Byte / Halfword : lire 1 ou 2 octets (complété par des 0)'),
    ('LDRSB / LDRSH', 'LoaD Register Signed Byte / Halfword : idem, avec le signe recopié'),
    ('RAM', 'Random Access Memory : mémoire vive'),
    ('Q (flag)', 'flag de saturation du Cortex-M4'),
    ('SIMD', 'Single Instruction, Multiple Data'),
    ('SMLALD', 'Signed Multiply Accumulate Long Dual'),
    ('T / B', 'Top / Bottom : moitié haute / basse d\'un registre'),
    ('extern "C"', 'nom de fonction gardé sans décoration')]))

EXTRA = '''
.split8{display:grid;grid-template-columns:470px 1fr;gap:20px}
.split9{display:grid;grid-template-columns:820px 1fr;gap:16px}
.split10{display:grid;grid-template-columns:600px 1fr;gap:20px}
.split11{display:grid;grid-template-columns:860px 1fr;gap:16px;align-items:start}
.split12{display:grid;grid-template-columns:480px 1fr;gap:20px}
.split13{display:grid;grid-template-columns:600px 1fr;gap:16px}
.code3 .cline{font-size:13px;padding:1px 6px}
'''

ecrire(OUT, 'ELE3312 – Diaporama 3 : classes C++ et assembleur', '<a href="revision_3_cpp_asm.html">Thème 3/7 · C++ ⇄ assembleur</a>', S, CSS2 + EXTRA)
