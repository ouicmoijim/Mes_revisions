#!/usr/bin/env python3
"""Infobulles de vocabulaire (essai sur examen_pratique_2.html, 10 déc. 2026).

Remplace les explications entre parenthèses (<span class="sigle">) par des mots
mis en évidence : en passant la souris dessus, un petit encadré apparaît au-dessus
du mot avec une description rapide. Couvre les sigles (dictionnaire de
ajouter_sigles.py) ET le vocabulaire important (dictionnaire VOCAB ci-dessous).

Chaque terme est marqué à sa première apparition dans chaque question
(<section class="q">), et une fois dans le reste de la page, pour qu'on ait
l'explication peu importe la question où l'on arrive.

Usage : python outils/ajouter_infobulles.py 1_mes_documents/examen_pratique_2.html
Le script refuse un fichier déjà traité (class="vt").
"""
import re, sys, os
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ajouter_sigles as AS  # dictionnaire des sigles (E) et fonction strip

# ---------------------------------------------------------------- vocabulaire
V = []
# Règle (demandée le 10 déc. 2026, « plus léger ») : seulement les mots TECHNIQUES
# qu'on ne devine pas. Pas les mots courants du cours (timer, front, interruption,
# pile, flag, priorité, canal, méthode, attribut, bus, trame, plage, débordement…).
def W(rx, tip, case=False, ctx=None, nctx=None, key=None, show=None):
    """rx : expression du mot (insensible à la casse sauf case=True) ;
    tip : description courte (HTML) ; show : nom affiché dans l'encadré et le lexique."""
    fl = 0 if case else re.I
    V.append(dict(rx=re.compile(r'(?<![\w\-])(?:' + rx + r')(?![\w])', fl), tip=tip,
                  ctx=ctx, nctx=nctx, key='v:' + (key or rx), show=show, kind='vocab'))

# --- Interruptions
W(r'routines? d\'interruption', 'la fonction exécutée automatiquement quand l\'interruption arrive (= ISR)', show='routine d\'interruption')
W(r'table des vecteurs', 'tableau en mémoire à l\'adresse 0 : <code>0x0</code> = SP initial, <code>0x4</code> = adresse de Reset_Handler, puis une adresse d\'ISR par exception', show='table des vecteurs')
W(r'préemption', 'une interruption plus urgente interrompt une ISR déjà en cours', show='préemption')
W(r'HardFault', 'exception déclenchée par une erreur grave (accès mémoire invalide, instruction illégale…) ; priorité fixe −1', case=True)
W(r'Reset_Handler', 'première fonction exécutée après le reset (dans le fichier de démarrage en assembleur) : initialise la RAM puis appelle <code>main()</code>', case=True)
W(r'SysTick', '<i>System Tick timer</i> : décompteur de 24 bits intégré au cœur ARM, qui donne une interruption régulière (toutes les 1 ms dans Pac-Man)', case=True)
W(r'(?:mode )?Thread', 'mode normal du processeur, celui du programme principal (main, tâches) ; pile MSP ou PSP selon CONTROL.SPSEL', case=True, show='mode Thread')
W(r'(?:mode )?Handler', 'mode du processeur pendant une ISR ; il utilise <b>toujours le MSP</b>', case=True, show='mode Handler')
W(r'empilement(?: automatique)?|empilés?', 'à l\'entrée d\'une interruption, le matériel copie 8 registres (R0-R3, R12, LR, PC, xPSR = 32 octets) sur la pile en cours', show='empilement automatique')
W(r'volatile', 'mot clé C : la variable peut changer à tout moment (ex. dans une ISR) ; le compilateur doit la relire en mémoire à chaque accès au lieu d\'en garder une copie dans un registre', case=True)
W(r'polling', 'attendre en vérifiant sans arrêt un flag ; le CPU ne fait rien d\'autre pendant ce temps')
W(r'bloquante?s?', 'la fonction ne rend la main qu\'une fois le travail fini ; le CPU attend', show='bloquant')
W(r'tail-chaining', 'deux ISR qui se suivent s\'enchaînent sans dépiler puis réempiler les registres entre les deux')
W(r'registres? de masquage', 'PRIMASK, FAULTMASK et BASEPRI : registres qui bloquent des interruptions', show='registres de masquage')

# --- Timers
W(r'prescaler|prédiviseur', 'diviseur placé avant le compteur : f_cnt = f_clk / (PSC + 1)', show='prescaler (prédiviseur)')
W(r'rapports? cycliques?|duty cycle', 'fraction du temps où le signal est à 1 pendant une période (ex. 25 %)', show='rapport cyclique')
W(r'largeur d\'impulsion', 'durée pendant laquelle le signal reste à 1 ; la PWM la fait varier pour régler une puissance', show='largeur d\'impulsion')
W(r'input capture', 'à chaque front choisi, le timer copie CNT dans CCR : il note « l\'heure » de l\'événement', show='input capture')
W(r'output compare', 'quand CNT atteint CCR, le timer agit sur une broche (mettre à 1, à 0, inverser)', show='output compare')
W(r'toggle', 'inverser la sortie (0 → 1, 1 → 0) ; donne toujours un rapport cyclique de 50 %')
W(r'preload|registre tampon', 'copie d\'attente : la nouvelle valeur n\'est appliquée qu\'au prochain événement de mise à jour', show='preload (registre tampon)')

# --- Nombres
W(r'simple précision', 'flottant de 32 bits : 1 bit de signe, 8 d\'exposant, 23 de fraction, biais 127 (le seul que la FPU du M4 calcule)')
W(r'biais', 'nombre soustrait au champ E pour obtenir l\'exposant réel (127 en simple précision) ; permet des exposants négatifs sans bit de signe')
W(r'mantisse', 'flottant : les bits après la virgule du nombre normalisé 1,xxx (le 1 n\'est pas stocké)', nctx=r'USARTDIV|BRR|baud|UART', key='mantisse-float')
W(r'mantisse', 'UART : partie entière de USARTDIV, placée dans les bits 15-4 de BRR', ctx=r'USARTDIV|BRR|baud|UART', key='mantisse-uart')
W(r'1 implicite', 'le 1 avant la virgule des flottants normaux : jamais stocké, on gagne ainsi un bit de précision')
W(r'sous-normaux|sous-normal', 'flottants avec E = 0 et F ≠ 0 : pas de 1 implicite, valeur = 0,F × 2<sup>−126</sup> ; permettent d\'approcher 0', show='sous-normal')
W(r'complément à 2', 'codage des entiers signés : le bit de poids fort vaut −2<sup>N−1</sup> ; pour changer le signe : inverser tous les bits puis ajouter 1')
W(r'décalage arithmétique', 'décalage à droite (ASR, <code>&gt;&gt;</code> sur un signé) qui recopie le bit de signe : divise un nombre signé par 2<sup>n</sup>')
W(r'saturation|saturer|sature|saturé', 'si le résultat dépasse la plage, on le remplace par la valeur extrême la plus proche (au lieu de déborder et de changer de signe)', show='saturation')
W(r'flag Q', 'bit de l\'APSR mis à 1 par une instruction qui a saturé ; « collant » : il reste à 1 jusqu\'à ce que le logiciel l\'efface', case=True)
W(r'troncature|tronquer', 'couper les bits en trop sans arrondir (on garde la partie entière vers le bas)', show='troncature')

# --- C++ et assembleur
W(r'this', 'pointeur caché vers l\'objet sur lequel la méthode est appelée ; passé dans R0', case=True)
W(r'padding', 'octets vides ajoutés par le compilateur pour que chaque attribut commence à une adresse alignée')
W(r'alignement|alignée?s?', 'une donnée de k octets doit commencer à une adresse multiple de k ; la taille de l\'objet est arrondie au plus grand alignement', show='alignement')
W(r'noms? décorés?|name mangling', 'nom que le compilateur C++ donne à une fonction pour coder sa classe et les types de ses paramètres (ex. <code>_ZN5Point4moveEii</code>)', show='nom décoré (name mangling)')
W(r'surcharges?', 'plusieurs fonctions de même nom mais avec des paramètres différents', show='surcharge')
W(r'extern', '<code>extern "C"</code> : demande au compilateur C++ de ne pas décorer le nom, pour que du code C puisse appeler la fonction', case=True, show='extern "C"')
W(r'fonction feuille', 'fonction qui n\'en appelle aucune autre : LR n\'est pas écrasé, donc pas besoin de le sauvegarder')
W(r'post-incrément', '<code>[r0], #1</code> : lire à l\'adresse R0, puis R0 = R0 + 1 (le <code>*t++</code> du C)')
W(r'extension de signe', 'recopier le bit de signe dans les bits de poids fort quand on agrandit un nombre (LDRSB, LDRSH)')
W(r'linker', 'éditeur de liens : assemble les fichiers compilés et remplace chaque nom de fonction par son adresse')
W(r'pointeur statique', 'variable unique pour toute la classe (pas une par objet) qui mémorise l\'adresse d\'un objet ; dans Pac-Man : <code>activeX = this</code>')
W(r'bloc IT', 'instruction <code>IT</code> (If-Then) : rend conditionnelles les 1 à 4 instructions suivantes, sans saut', show='bloc IT')

# --- Communication
W(r'bits? de start', 'premier bit de la trame UART, toujours 0 : la ligne quitte le repos (1) et le récepteur se synchronise', show='bit de start')
W(r'bits? de stop', 'dernier bit de la trame UART, toujours 1 (retour au repos) ; lu à 0 → erreur de trame', show='bit de stop')
W(r'baud rate|baudrate|bauds?', 'nombre de bits transmis par seconde sur la ligne (start et stop compris)', show='baud rate')
W(r'framing error|erreur de trame', 'le bit de stop est lu à 0 : trame mal formée (souvent des baud rates différents)', show='erreur de trame (framing error)')
W(r'overrun', 'un nouvel octet arrive avant que le logiciel ait lu le précédent : il est perdu')
W(r'asynchrone', 'pas d\'horloge partagée : chaque côté utilise sa propre horloge au même baud rate (UART)')
W(r'synchrone', 'une ligne d\'horloge partagée cadence les bits (SPI, I2C)')
W(r'full-duplex', 'envoi et réception en même temps, sur deux fils séparés')
W(r'lignes? de sélection', 'ligne (une par esclave, active basse) que le maître met à 0 pour choisir l\'esclave à qui il parle', show='ligne de sélection')
W(r'open-drain', 'la broche peut seulement tirer la ligne à 0 ; une résistance de pull-up ramène la ligne à 1 (I2C, lignes du clavier)')
W(r'pull-up', 'résistance qui ramène une ligne à 1 quand personne ne la tire à 0')
W(r'Repeated START', 'nouveau START sans STOP avant : le maître passe d\'écriture à lecture sans lâcher le bus', case=True)
W(r'START', 'I2C : SDA passe de 1 à 0 pendant que SCL = 1 ; début d\'un échange', case=True, key='START-i2c', show='START (I2C)')
W(r'STOP', 'I2C : SDA passe de 0 à 1 pendant que SCL = 1 ; fin de l\'échange, le bus est libéré', case=True, key='STOP-i2c', show='STOP (I2C)')
W(r'WHO_AM_I', 'registre du MPU-6050 qui contient son identité (0x68) : sert à vérifier qu\'on parle au bon capteur', case=True)
W(r'buffer circulaire|mode circulaire|circulaire', 'quand on arrive au bout du tableau, on repart au début automatiquement (indice modulo la taille)', show='circulaire')
W(r'checksum', 'octet de contrôle calculé à partir des données (ex. somme modulo 256) : le récepteur le recalcule pour détecter une erreur')

# --- Convertisseurs, DMA
W(r'échantillonnage|échantillons?|échantillonner', 'prendre la valeur du signal à un instant précis ; l\'ADC la garde fixe pendant la conversion', show='échantillonnage')
W(r'(?:mode )?balayage|scan', 'l\'ADC convertit plusieurs canaux l\'un après l\'autre, automatiquement', show='mode balayage (scan)')
W(r'Vref', 'tension de référence : la tension pleine échelle du convertisseur (code max ↔ Vref)', case=True)
W(r'incréments? d\'adresse|incrément(?:é|ée)?', 'DMA : après chaque transfert, l\'adresse (source ou destination) avance de la taille d\'une donnée ; un registre de périphérique, lui, reste à adresse fixe', show='incrément d\'adresse')
W(r'Half-word|demi-mot', '16 bits (2 octets) ; Byte = 8 bits, Word = 32 bits', show='Half-word (demi-mot)')
W(r'double buffer', 'tableau coupé en deux moitiés : le DMA lit l\'une pendant que le CPU remplit l\'autre (callbacks half / complete)')

# --- Pac-Man
W(r'cpp_main', 'fonction C++ appelée par <code>main()</code> : crée l\'objet Game et lance <code>Game::run()</code>', case=True)
W(r'Game::run', 'la boucle infinie du jeu : à chaque image (20 ms), lire les entrées, mettre à jour, dessiner', case=True)

# ---------------------------------------------------------------- sigles
S = []
FIX_NCTX = {'GE': r'GT|LT|LE|BGE|comparaison|signée'}  # GE = condition « plus grand ou égal », pas les flags SIMD
for e in AS.E:
    S.append(dict(rx=e['rx'], tip=e['exp'], ctx=e['ctx'], nctx=FIX_NCTX.get(e['key'], e['nctx']),
                  key='s:' + e['key'], show=None, kind='sigle'))
TERMS = S + V

SKIP_TAGS = AS.SKIP_TAGS | {'a', 'button', 'label', 'select'}
SKIP_CLASSES = AS.SKIP_CLASSES | {'refs', 'toolbar', 'byline', 'lt', 'pts', 'toc', 'vt', 'vtip', 'res', 'vtnote'}
VOID = AS.VOID


class P(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src
        self.lines = [0] + [m.end() for m in re.finditer('\n', src)]
        self.stack = []          # (tag, classes, zone)
        self.done = set()        # (zone, key)
        self.ins = []            # (start, end, term, texte)
        self.inbody = False
        self.used = {}           # key -> (affiché, tip, kind)

    def off(self):
        l, c = self.getpos()
        return self.lines[l - 1] + c

    def zone(self):
        for t, cls, z in reversed(self.stack):
            if z:
                return z
        return 'page'

    def handle_starttag(self, tag, attrs):
        if tag == 'body':
            self.inbody = True
        if tag in VOID:
            return
        d = dict(attrs)
        cls = set((d.get('class') or '').split())
        z = d.get('id') if (tag == 'section' and 'q' in cls) else None
        if tag == 'h2' and d.get('id') == 'lexique':
            self.inbody = False  # rien à marquer après le lexique
        self.stack.append((tag, cls, z))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if not self.inbody:
            return
        for t, cls, _ in self.stack:
            if t in SKIP_TAGS or cls & SKIP_CLASSES:
                return
        z = self.zone()
        base = self.off()
        cands = []
        for T in TERMS:
            if (z, T['key']) in self.done:
                continue
            for m in T['rx'].finditer(data):
                if T['key'] == 's:Qcmsis' and re.match(r'\.\d', data[m.end():]):
                    continue  # « Q7 » de « Q7.8 » : c'est le format Qm.n, pas Q7 de CMSIS
                a = base + m.start()
                if T['ctx'] or T['nctx']:
                    win = AS.strip(self.src[max(0, a - 300):a])[-60:] + ' ' + m.group(0) + ' ' + \
                          AS.strip(self.src[a + len(m.group(0)):a + 400])[:60]
                    if T['ctx'] and not re.search(T['ctx'], win):
                        continue
                    if T['nctx'] and re.search(T['nctx'], win):
                        continue
                cands.append((m.start(), -(m.end() - m.start()), T['kind'] != 'sigle', m, T))
        cands.sort(key=lambda c: c[:3])
        last = -1
        for st, _, _, m, T in cands:
            if (z, T['key']) in self.done or st < last:
                continue
            self.done.add((z, T['key']))
            last = m.end()
            tip = m.expand(T['tip']) if T['kind'] == 'sigle' else T['tip']
            shown = T['show'] or m.group(0)
            self.ins.append((base + m.start(), base + m.end(), T, shown, tip))
            self.used.setdefault(T['key'], (shown, tip, T['kind']))


CSS = '''  /* Infobulles de vocabulaire (outils/ajouter_infobulles.py) */
  .vt { cursor: help; border-bottom: 1px dashed #8f7bc8; background: rgba(140,110,210,.10); border-radius: 3px; padding: 0 1px; }
  .vt.voc { border-bottom-color: #4fa3a0; background: rgba(70,160,155,.10); }
  .vt:hover, .vt:focus { background: rgba(140,110,210,.24); outline: none; }
  .vt.voc:hover, .vt.voc:focus { background: rgba(70,160,155,.24); }
  .vtip { display: none; }
  #vtbox { position: fixed; z-index: 50; max-width: 340px; padding: 7px 11px; border-radius: 7px; font-size: .86rem; line-height: 1.45;
           background: #1d1830; border: 1px solid #6b58a3; color: #ddd3f5; box-shadow: 0 6px 20px rgba(0,0,0,.55); pointer-events: none;
           opacity: 0; transition: opacity .12s; font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; font-weight: normal; font-style: normal; }
  #vtbox.voc { background: #13252a; border-color: #3d8582; color: #cdeceb; }
  #vtbox.on { opacity: 1; }
  #vtbox b.vth { display: block; color: #f0eaff; margin-bottom: 2px; font-size: .92rem; }
  #vtbox.voc b.vth { color: #e6fbfa; }
  #vtbox i { color: #c9bbf0; } #vtbox.voc i { color: #a9dedb; }
  #vtbox code { font-size: .9em; }
  #vtbox::after { content: ""; position: absolute; left: var(--ax, 50%); width: 10px; height: 10px; background: inherit; transform: translateX(-50%) rotate(45deg); }
  #vtbox.up::after { bottom: -6px; border-right: 1px solid; border-bottom: 1px solid; border-color: inherit; }
  #vtbox.down::after { top: -6px; border-left: 1px solid; border-top: 1px solid; border-color: inherit; }
  .vtnote { font-size: .9rem; color: var(--quiet); margin: 4px 0 14px; }
  table.lexique td:first-child { white-space: nowrap; color: #d6cbf3; font-weight: 600; }
  table.lexique.voc td:first-child { color: #bfe8e6; }
'''

JS = '''<script>
/* Infobulles de vocabulaire : un seul encadré, placé au-dessus du mot survolé */
(function () {
  var box = document.createElement('div'); box.id = 'vtbox'; document.body.appendChild(box);
  var cur = null;
  function show(el) {
    cur = el;
    var tip = el.querySelector('.vtip');
    box.className = el.classList.contains('voc') ? 'voc' : '';
    box.innerHTML = '<b class="vth">' + el.getAttribute('data-t') + '</b>' + tip.innerHTML;
    var r = el.getBoundingClientRect(), bw = box.offsetWidth, bh = box.offsetHeight, m = 8;
    var x = r.left + r.width / 2 - bw / 2;
    x = Math.max(m, Math.min(x, window.innerWidth - bw - m));
    var up = r.top - bh - 10 > 50;  /* 50 px : barre du haut fixe */
    var y = up ? r.top - bh - 9 : r.bottom + 9;
    box.style.left = x + 'px'; box.style.top = y + 'px';
    box.style.setProperty('--ax', Math.max(12, Math.min(bw - 12, r.left + r.width / 2 - x)) + 'px');
    box.classList.add(up ? 'up' : 'down', 'on');
  }
  function hide() { cur = null; box.classList.remove('on'); }
  document.addEventListener('mouseover', function (e) {
    var el = e.target.closest && e.target.closest('.vt');
    if (el && el !== cur) show(el); else if (!el && cur) hide();
  });
  document.addEventListener('focusin', function (e) { if (e.target.classList && e.target.classList.contains('vt')) show(e.target); });
  document.addEventListener('focusout', function (e) { if (e.target === cur) hide(); });
  window.addEventListener('scroll', hide, { passive: true });
})();
</script>
'''


def esc_attr(s):
    return re.sub(r'<[^>]+>', '', s).replace('&', '&amp;').replace('"', '&quot;')


def process(path):
    src = open(path, encoding='utf-8').read()
    if 'class="vt' in src:
        print('déjà traité :', path); return
    # 1. retirer les explications entre parenthèses et l'ancien lexique
    n0 = src.count('class="sigle"')
    src = re.sub(r' ?<span class="sigle">\((?:(?!</span>).)*\)</span>', '', src, flags=re.S)
    assert 'class="sigle"' not in src, 'span sigle non retiré'
    src = re.sub(r'\n<h2 id="lexique">.*?</table>\n', '\n', src, count=1, flags=re.S)
    # 2. repérer les termes
    p = P(src)
    p.feed(src)
    out = src
    for a, b, T, shown, tip in sorted(p.ins, key=lambda x: -x[0]):
        cls = 'vt' if T['kind'] == 'sigle' else 'vt voc'
        title = T['show'] or out[a:b]
        out = (out[:a] + '<span class="%s" tabindex="0" data-t="%s">' % (cls, esc_attr(title)) + out[a:b] +
               '<span class="vtip">' + tip + '</span></span>' + out[b:])
    # 3. CSS, note d'utilisation, lexique, JS
    out = out.replace('</style>', CSS + '</style>', 1)
    note = ('<p class="vtnote">Mots surlignés : passe la souris dessus (sans cliquer) pour voir une explication rapide. '
            '<span class="vt" tabindex="0" data-t="Violet">violet<span class="vtip">un sigle (abréviation) : son nom anglais complet et ce qu\'il veut dire</span></span> = sigle, '
            '<span class="vt voc" tabindex="0" data-t="Turquoise">turquoise<span class="vtip">un mot de vocabulaire important du cours</span></span> = vocabulaire. '
            'Chaque mot est surligné à sa première apparition dans chaque question. Tout est regroupé dans le <a href="#lexique">lexique</a> à la fin.</p>\n')
    i = out.index('</div>', out.index('class="byline"')) + len('</div>\n')
    out = out[:i] + note + out[i:]

    def table(kind, cls, head):
        rows = sorted((v for v in p.used.values() if v[2] == kind), key=lambda v: v[0].lower())
        seen, html = set(), []
        for shown, tip, _ in rows:
            if shown.lower() in seen:
                continue
            seen.add(shown.lower())
            html.append('<tr><td>%s</td><td>%s</td></tr>' % (shown, tip))
        return ('<table class="lexique %s">\n<tr><th>%s</th><th>Signification</th></tr>\n' % (cls, head) +
                '\n'.join(html) + '\n</table>\n'), len(html)
    ts, ns = table('sigle', '', 'Sigle')
    tv, nv = table('vocab', 'voc', 'Mot')
    lex = ('\n<h2 id="lexique">Lexique des sigles et du vocabulaire</h2>\n'
           '<p>Les mêmes explications que dans les encadrés, regroupées par ordre alphabétique.</p>\n'
           '<h3>Sigles</h3>\n' + ts + '<h3>Vocabulaire</h3>\n' + tv)
    i = out.rindex('</main>')
    out = out[:i] + lex + out[i:]
    # l'export des réponses ne doit pas recopier le texte caché des infobulles
    out = out.replace("c.querySelectorAll('.sigle')", "c.querySelectorAll('.sigle,.vtip')")
    i = out.rindex('</body>')
    out = out[:i] + JS + out[i:]
    open(path, 'w', encoding='utf-8').write(out)
    print('%s : %d parenthèses retirées, %d mots surlignés, lexique %d sigles + %d mots' %
          (os.path.basename(path), n0, len(p.ins), ns, nv))


if __name__ == '__main__':
    for f in sys.argv[1:]:
        process(f)
