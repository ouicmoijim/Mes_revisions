#!/usr/bin/env python3
"""Construit 1_mes_documents/examen_final_2024.html : l'examen final d'automne 2024
(ELE3312_final_2024.pdf, 16 questions, 90 points) réécrit au format des examens
pratiques : cases à remplir, correction automatique, corrigé détaillé, explication
de la démarche, liens « Pour revoir cette matière ».

Style et moteur JS : repris de examen_pratique_2.html (version d'avant les
infobulles, gardée dans outils/_base_examen.html), avec en plus les listes
déroulantes (select.s) pour les questions « Associez ».
Ensuite : python outils/ajouter_sigles.py ... puis python outils/ajouter_infobulles.py ...
"""
import re, os, html

ICI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(ICI, '_base_examen.html')
OUT = os.path.join(ICI, '..', '1_mes_documents', 'examen_final_2024.html')

src = open(BASE, encoding='utf-8').read()
STYLE = src[src.index('<style>'):src.index('</style>')]
STYLE = '\n'.join(l for l in STYLE.split('\n') if '.sigle' not in l and 'table.lexique' not in l)
STYLE += '''
  select.s { font: inherit; font-family: ui-monospace, Consolas, monospace; font-size: .88rem; background: var(--codebg); color: var(--ink); border: 1px solid var(--line); border-radius: 6px; padding: 3px 6px; min-width: 220px; }
  select.s.ok { background: var(--okbg); border-color: var(--okline); color: var(--okink); }
  select.s.miss { border-style: dashed; border-color: #6b7380; }
  input.f.sm, input.t.sm { width: 120px; }
  input.t.bits1 { width: 48px; } input.t.bits8 { width: 120px; } input.t.bits7 { width: 110px; }
  table.sar input { width: 110px; }
  table.sar td, table.sar th { text-align: center; }
  .asm td { font-family: ui-monospace, Consolas, monospace; font-size: .88rem; }
'''
SCRIPT = src[src.index('<script>', src.index('<div id="toast">')):src.index('</script>', src.index('<div id="toast">')) + len('</script>')]
# --- adaptations du moteur
R = [
    ("var KEY = 'ele3312_examen2_';", "var KEY = 'ele3312_examen2024_';"),
    ("q.querySelectorAll('input, textarea').forEach(function (el, i) {", "q.querySelectorAll('input, textarea, select').forEach(function (el, i) {"),
    ("if (el.type === 'radio' || el.type === 'checkbox') el.checked = false; else el.value = '';",
     "if (el.type === 'radio' || el.type === 'checkbox') el.checked = false; else el.value = (el.tagName === 'TEXTAREA' ? el.defaultValue : '');"),
    ("q.querySelectorAll('input, textarea').forEach(function (el) {", "q.querySelectorAll('input, textarea, select').forEach(function (el) {"),
    ("    var pwm = q.querySelectorAll('input[data-group=\"pwm\"]');\n    if (pwm.length) {\n      var p = parseNum(pwm[0].value)",
     "    q.querySelectorAll('select.s[data-ans]').forEach(function (s) { var ok = s.value === s.dataset.ans; mark(s, ok); total++; if (ok) good++; });\n    var pwm = q.querySelectorAll('input[data-group=\"pwm\"]');\n    if (pwm.length) {\n      var p = parseNum(pwm[0].value)"),
    ("    q.querySelectorAll('textarea').forEach(function (ta) { out.push(",
     "    q.querySelectorAll('select.s').forEach(function (s) { out.push((s.dataset.label || 'choix') + ' = ' + (s.value || '(vide)')); });\n    q.querySelectorAll('textarea').forEach(function (ta) { out.push("),
    ("      var pwm = q.querySelectorAll('input[data-group=\"pwm\"]');\n      if (pwm.length) {",
     "      q.querySelectorAll('select.s[data-ans]').forEach(function (s) {\n        var v = s.value, ok = v === s.dataset.ans;\n        body.push((s.dataset.label || 'choix') + ' ' + tag(v, ok) + ' ma réponse = ' + (v || '(vide)') + (ok ? '' : '  |  attendu = ' + s.dataset.ans));\n      });\n      var pwm = q.querySelectorAll('input[data-group=\"pwm\"]');\n      if (pwm.length) {"),
    ("'EXAMEN PRATIQUE ' + KEY.match(/examen(\\d+)/)[1] + ' ELE3312 : mes réponses ('", "'ANCIEN EXAMEN FINAL 2024 ELE3312 : mes réponses ('"),
    ("var v = ta.value.trim(); if (v) nCode++;", "var v = ta.value.trim(); if (v === ta.defaultValue.trim()) v = ''; if (v) nCode++;"),
]
for a, b in R:
    assert a in SCRIPT, 'moteur : ' + a[:60]
    SCRIPT = SCRIPT.replace(a, b)

E = html.escape


def refs(*items):
    return ('<div class="refs"><strong>Pour revoir cette matière :</strong> ' +
            ' · '.join('<a href="%s" target="_blank">%s</a>' % (h, t) for h, t in items) + '</div>')


def bar(chk=True):
    return ('<div class="bar">' + ('<button class="chk">Vérifier</button>' if chk else '') +
            '<button class="ask">Demander à Claude si ma réponse est bonne</button><span class="res"></span></div>')


def sol(body, why):
    return ('<details class="sol"><summary>Corrigé détaillé</summary><div class="solbody">\n' + body +
            '\n</div></details>\n<details class="why"><summary>Explication de la démarche</summary><div class="whybody">' +
            why + '</div></details>')


def section(num, pts, mins, title, body):
    return ('<section class="q dev" id="q%d" data-pts="%s" data-title="Q%d %s">\n'
            '  <h3>Question no %d <span class="pts">(%s points, maximum %d minutes)</span></h3>\n%s\n</section>\n'
            % (num, pts, num, title, num, pts, mins, body))


def sel(label, ans, opts):
    o = '<option value="">Choisir…</option>' + ''.join('<option>%s</option>' % E(x) for x in opts)
    assert ans in opts, ans
    return '<select class="s" data-ans="%s" data-label="%s">%s</select>' % (E(ans), E(label), o)


def fill(label, ans, dlabel, tol=None, cls='f', extra=''):
    t = ' data-tol="%s"' % tol if tol else ''
    attr = 'data-text' if cls.startswith('t') else 'data-ans'
    return '<label>%s</label><input class="%s" %s="%s"%s data-label="%s">%s' % (label, cls, attr, E(ans), t, E(dlabel), extra)


# ======================================================================== code commun Q1-Q3
FINAL_ASM = '''    int Final(int Tab[], int width, int height) {
0x080003E6 E92D4FF0  PUSH    {r4-r11,lr}
0x080003EA 4682      MOV     r10,r0
0x080003EC 460E      MOV     r6,r1
0x080003EE 4693      MOV     r11,r2
0x080003F0 2700      MOVS    r7,#0x00
0x080003F2 2500      MOVS    r5,#0x00
0x080003F4 F1A60901  SUB     r9,r6,#0x01
0x080003F8 E012      B       0x08000420
0x080003FA 2300      MOVS    r3,#0x00
0x080003FC F1AB0801  SUB     r8,r11,#0x01
0x08000400 E00B      B       0x0800041A
0x08000402 FB035006  MLA     r0,r3,r6,r5
0x08000406 EB0A0480  ADD     r4,r10,r0,LSL #2
0x0800040A 6820      LDR     r0,[r4,#0x00]
0x0800040C 6861      LDR     r1,[r4,#0x04]
0x0800040E F8542026  LDR     r2,[r4,r6,LSL #2]
0x08000412 F002F807  BL.W    0x08002424 Match
0x08000416 4407      ADD     r7,r7,r0
0x08000418 1C5B      ADDS    r3,r3,#1
0x0800041A 4543      CMP     r3,r8
0x0800041C DBF1      BLT     0x08000402
0x0800041E 1C6D      ADDS    r5,r5,#1
0x08000420 454D      CMP     r5,r9
0x08000422 DBEA      BLT     0x080003FA
0x08000424 4638      MOV     r0,r7
0x08000426 E8BD8FF0  POP     {r4-r11,pc}'''

MATCH_ASM = '''    int Match(int a, int b, int c) {
0x08002424 4288      CMP     r0,r1
0x08002426 DC03      BGT     0x08002430
0x08002428 4290      CMP     r0,r2
0x0800242A DC01      BGT     0x08002430
0x0800242C 2001      MOVS    r0,#0x01
0x0800242E 4770      BX      lr
0x08002430 2000      MOVS    r0,#0x00
0x08002432 4770      BX      lr'''

GABARIT = '''int Final(int Tab[], int width, int height) {
    int count = 0;

    int x;
    for (...; ...; ...) {
        int y;
        for (...; ...; ...) {
            int pos = ...;
            int *pVal = ...;

            int valA = ...;
            int valB = ...;
            int valC = ...;

            count += ...;
        }
    }
    return ...;
}'''

# lignes à commenter (celles qui modifient un registre r0 à r14)
COMMENTER = {'PUSH', 'MOV', 'MOVS', 'SUB', 'MLA', 'ADD', 'LDR', 'ADDS'}
lines = []
for l in FINAL_ASM.split('\n')[1:]:
    op = l.split()[2]
    c = ''
    if op in COMMENTER and 'pc}' not in l:
        c = '; r10(Tab) = r0(Tab)   (exemple)' if 'r10,r0' in l else '; '
    lines.append((l.ljust(47) + c).rstrip() + (' ' if c == '; ' else ''))
Q1_TA = FINAL_ASM.split('\n')[0] + '\n' + '\n'.join(lines)

H = []
# ------------------------------------------------------------------------ Q1
H.append(section(1, 8, 12, 'commenter l\'assembleur', '''
  <div class="qtext">
    <p>Le compilateur Keil a produit le code assembleur suivant pour les fonctions <em>Match</em> et <em>Final</em> :</p>
<pre><code>''' + E(MATCH_ASM) + '\n\n' + E(FINAL_ASM) + '''</code></pre>
    <p>On vous donne aussi le gabarit du code source de la fonction <em>Final</em> :</p>
<pre><code>''' + E(GABARIT) + '''</code></pre>
    <p><strong>On vous demande :</strong> pour chaque ligne en assembleur de la fonction <em>Final</em> <strong>qui modifie un registre r0 à r14</strong>, ajoutez un commentaire qui fait apparaître l'opération réalisée sur les registres. Indiquez les noms des variables C équivalentes entre parenthèses pour chaque registre, quand c'est possible.</p>
    <p>Exemple : l'instruction <code>MOV r10,r0</code> recopie r0 dans r10. Comme r0 représente la variable <code>Tab</code> et que r10 contient ensuite cette même valeur, on écrit en commentaire <code>r10(Tab) = r0(Tab)</code>.</p>
  </div>
  <div class="lbl">Complète les commentaires après chaque <code>;</code> (la touche Tab insère des espaces) :</div>
  <textarea class="code" data-label="commentaires de Final" style="min-height:560px">''' + E(Q1_TA) + '''</textarea>
  ''' + bar(False) + '\n  ' + sol('''
<pre><code>PUSH  {r4-r11,lr}        ; sp(r13) = sp − 36 : sauvegarde r4-r11 et lr (9 registres × 4 octets)
MOV   r10,r0             ; r10(Tab) = r0(Tab)
MOV   r6,r1              ; r6(width) = r1(width)
MOV   r11,r2             ; r11(height) = r2(height)
MOVS  r7,#0x00           ; r7(count) = 0
MOVS  r5,#0x00           ; r5(x) = 0
SUB   r9,r6,#0x01        ; r9(width−1) = r6(width) − 1        borne de la boucle sur x
B     0x08000420         ;   (aller au test de la boucle x)
MOVS  r3,#0x00           ; r3(y) = 0
SUB   r8,r11,#0x01       ; r8(height−1) = r11(height) − 1     borne de la boucle sur y
B     0x0800041A         ;   (aller au test de la boucle y)
MLA   r0,r3,r6,r5        ; r0(pos) = r3(y) × r6(width) + r5(x)
ADD   r4,r10,r0,LSL #2   ; r4(pVal) = r10(Tab) + 4 × r0(pos)   = &amp;Tab[pos]
LDR   r0,[r4,#0x00]      ; r0(valA) = mem32[r4(pVal)]          = pVal[0]
LDR   r1,[r4,#0x04]      ; r1(valB) = mem32[r4(pVal) + 4]      = pVal[1]
LDR   r2,[r4,r6,LSL #2]  ; r2(valC) = mem32[r4(pVal) + 4 × r6(width)] = pVal[width]
BL.W  Match              ;   (appel : r0 = Match(valA, valB, valC), lr écrasé)
ADD   r7,r7,r0           ; r7(count) = r7(count) + r0(Match(...))
ADDS  r3,r3,#1           ; r3(y) = r3(y) + 1
CMP   r3,r8              ;   (y &lt; height−1 ? on recommence)
BLT   0x08000402
ADDS  r5,r5,#1           ; r5(x) = r5(x) + 1
CMP   r5,r9              ;   (x &lt; width−1 ? on recommence)
BLT   0x080003FA
MOV   r0,r7              ; r0(valeur de retour) = r7(count)
POP   {r4-r11,pc}        ;   (pas de commentaire demandé)</code></pre>
    <p>Barème indicatif : environ 0,5 point par ligne, surtout pour les noms de variables. Les lignes clés sont <code>MLA</code> (pos = y × width + x), le <code>ADD … LSL #2</code> (adresse = base + 4 × indice, car un <code>int</code> fait 4 octets) et le dernier <code>LDR</code> (décalage de <code>width</code> cases = la ligne suivante du tableau 2D).</p>
''', '''On commence par repérer le rôle de chaque registre à l'entrée (AAPCS : r0, r1, r2 = Tab, width, height), puis on suit leurs copies : r10, r6 et r11 gardent les arguments parce que r0 à r3 seront écrasés par l'appel à Match. Ensuite, chaque compteur se reconnaît à son motif « mis à 0, puis +1, puis CMP/BLT » (r5 = x, r3 = y). Enfin, un <code>LSL #2</code> signale toujours un indice de tableau d'<code>int</code> : on multiplie l'indice par 4 pour obtenir un décalage en octets.''') + '\n  ' +
    refs(('revision_3_cpp_asm.html#s5', 'Révision 3, § 5 : recette de traduction'), ('revision_3_cpp_asm.html#s1', '§ 1 : rappels de l\'intra'), ('diaporama_0_bases_intra.html', 'Diaporama 0 : bases de l\'intra (boucles, BL/LR, pile)'))))

# ------------------------------------------------------------------------ Q2
H.append(section(2, 8, 12, 'retrouver le code C', '''
  <div class="qtext">
    <p>Toujours avec le même code assembleur des fonctions <em>Match</em> et <em>Final</em> (question 1, recopié ici) :</p>
<pre><code>''' + E(MATCH_ASM) + '\n\n' + E(FINAL_ASM) + '''</code></pre>
    <p>Retrouvez le code C original en remplaçant les « ... » par leur code source dans le gabarit suivant.</p>
    <p><strong>Important :</strong> il n'est pas permis de modifier la structure du code. Limitez-vous à remplacer les « ... » par le code source original.</p>
  </div>
  <div class="lbl">Ton code C :</div>
  <textarea class="code" data-label="code C de Match et Final" style="min-height:520px">''' + E('int Match(int a, int b, int c) {\n    if ( ... )\n        return ...;\n    else\n        return ...;\n}\n\n' + GABARIT) + '''</textarea>
  ''' + bar(False) + '\n  ' + sol('''
<pre><code>int Match(int a, int b, int c) {
    if ( (a &lt;= b) &amp;&amp; (a &lt;= c) )      // BGT = « si a &gt; b (ou a &gt; c), aller au return 0 »
        return 1;
    else
        return 0;
}

int Final(int Tab[], int width, int height) {
    int count = 0;

    int x;
    for (x = 0; x &lt; width - 1; x++) {          // r5 = x, r9 = width − 1
        int y;
        for (y = 0; y &lt; height - 1; y++) {     // r3 = y, r8 = height − 1
            int pos = y * width + x;            // MLA r0, r3, r6, r5
            int *pVal = &amp;Tab[pos];              // ADD r4, r10, r0, LSL #2  (ou Tab + pos)

            int valA = pVal[0];                 // LDR r0, [r4, #0]
            int valB = pVal[1];                 // LDR r1, [r4, #4]
            int valC = pVal[width];             // LDR r2, [r4, r6, LSL #2]

            count += Match(valA, valB, valC);   // BL Match ; ADD r7, r7, r0
        }
    }
    return count;                               // MOV r0, r7
}</code></pre>
    <p>Équivalents acceptés : <code>if (!(a &gt; b) &amp;&amp; !(a &gt; c))</code> ; <code>int *pVal = Tab + pos;</code> ; <code>valA = *pVal;</code>. La fonction compte les cases du tableau 2D (largeur <code>width</code>) qui sont inférieures ou égales à leur voisine de droite et à leur voisine du dessous.</p>
''', '''Les comparaisons sont signées (BGT) parce que les paramètres sont des <code>int</code>. Le compilateur saute vers « return 0 » quand la condition est fausse : il faut donc <em>inverser</em> le test (a &gt; b devient a &lt;= b) et relier les deux tests par un ET, car il faut passer les deux pour arriver à « return 1 ». Pour les boucles, Keil place le test à la fin (le <code>B</code> du début saute directement au test) : c'est la forme compilée normale d'un <code>for</code>, et la borne se lit dans le registre comparé (r9 = width − 1, r8 = height − 1).''') + '\n  ' +
    refs(('revision_3_cpp_asm.html#s5', 'Révision 3, § 5 : recette de traduction'), ('revision_3_cpp_asm.html#s1', '§ 1 : rappels de l\'intra (conditions signées)'), ('0_resumes_cours.html#c6', 'Résumé du cours 6'))))

# ------------------------------------------------------------------------ Q3
H.append(section(3, 2, 3, 'appel de Final', '''
  <div class="qtext">
    <p>Si, dans la fonction <code>main</code>, on trouve l'appel suivant : <code>Final(Tab, 2, 2);</code></p>
    <p>a) Combien de fois la fonction <em>Match</em> sera-t-elle appelée ?<br>b) Quelle sera la valeur retournée par la fonction si le tableau <code>Tab</code> contient les nombres de 0 à 99 (dans l'ordre) ?</p>
  </div>
  <div class="fill">
    ''' + fill('a) nombre d\'appels de Match', '1', 'a) appels de Match') + '\n    ' + fill('b) valeur retournée', '1', 'b) valeur retournée') + '''
  </div>
  ''' + bar() + '\n  ' + sol('''
    <p><strong>a) 1 fois.</strong> x va de 0 tant que x &lt; width − 1 = 1 : seulement x = 0. De même y = 0 seulement. Une seule itération, donc un seul appel.</p>
    <p><strong>b) 1.</strong> pos = 0 × 2 + 0 = 0 ; valA = Tab[0] = 0, valB = Tab[1] = 1, valC = Tab[width] = Tab[2] = 2. Match(0, 1, 2) : 0 ≤ 1 et 0 ≤ 2, donc 1. count = 1.</p>
''', 'Le piège est la borne « − 1 » : les deux boucles s\'arrêtent une case avant le bord, parce que chaque case est comparée à sa voisine de droite (pVal[1]) et à sa voisine du dessous (pVal[width]) ; sans ce − 1, on lirait en dehors du tableau. Avec un tableau croissant, chaque case est plus petite que ses voisines, donc Match vaut toujours 1 et le résultat est simplement le nombre d\'appels.') + '\n  ' +
    refs(('revision_3_cpp_asm.html#s5', 'Révision 3, § 5 : recette de traduction'))))

# ------------------------------------------------------------------------ Q4
FINAL2_C = '''int Final2(int Tab[], int low, int high) {
    int result = 0;
    int i = low;
    int j = high;

    if (i >= j) return 0;
    else {
        while ( ( (Tab[i] & 1) == 0) && (i <= high - 1) ) {
            i++;
        }
        while ( ( (Tab[j] & 1) == 1) && (j >= low + 1) ) {
            j--;
        }
        if (i < j) {
            int temp = Tab[i];
            Tab[i] = Tab[j];
            Tab[j] = temp;
            result = Final2(Tab, i+1, j-1) + 1;
        }
    }
    return result;
}'''
FINAL2_ASM = '''    int Final2(int Tab[], int low, int high) {
0x0800042A B570      PUSH    {r4-r6,lr}
0x0800042C 460B      MOV     r3,r1
0x0800042E 2500      MOVS    r5,#0x00
0x08000430 4619      MOV     r1,r3
0x08000432 4291      CMP     r1,r2
0x08000434 DB01      BLT     0x0800043A
0x08000436 2000      MOVS    r0,#0x00
0x08000438 BD70      POP     {r4-r6,pc}
0x0800043A 1E54      SUBS    r4,r2,#1
0x0800043C E000      B       0x08000440
0x0800043E 1C49      ADDS    r1,r1,#1
0x08000440 F8106021  LDRB    r6,[r0,r1,LSL #2]
0x08000444 07F6      LSLS    r6,r6,#31
0x08000446 D101      BNE     0x0800044C
0x08000448 42A1      CMP     r1,r4
0x0800044A DDF8      BLE     0x0800043E
0x0800044C 1C5B      ADDS    r3,r3,#1
0x0800044E E000      B       0x08000452
0x08000450 1E52      SUBS    r2,r2,#1
0x08000452 F8104022  LDRB    r4,[r0,r2,LSL #2]
0x08000456 07E4      LSLS    r4,r4,#31
0x08000458 D001      BEQ     0x0800045E
0x0800045A 429A      CMP     r2,r3
0x0800045C DAF8      BGE     0x08000450
0x0800045E 4291      CMP     r1,r2
0x08000460 DA0C      BGE     0x0800047C
0x08000462 F8503021  LDR     r3,[r0,r1,LSL #2]
0x08000466 F8504022  LDR     r4,[r0,r2,LSL #2]
0x0800046A F8404021  STR     r4,[r0,r1,LSL #2]
0x0800046E F8403022  STR     r3,[r0,r2,LSL #2]
0x08000472 1E52      SUBS    r2,r2,#1
0x08000474 1C49      ADDS    r1,r1,#1
0x08000476 F7FFFFD8  BL.W    0x0800042A Final2
0x0800047A 1C45      ADDS    r5,r0,#1
0x0800047C 4628      MOV     r0,r5
0x0800047E BD70      POP     {r4-r6,pc}'''
REGS = ['r0', 'r1', 'r2', 'r3', 'r4', 'r5', 'r6', 'r1 et r3', 'r2 et r4']
Q4V = [('i', 'r1'), ('j', 'r2'), ('result', 'r5'), ('low', 'r1 et r3'), ('high', 'r2 et r4'), ('Tab', 'r0')]
H.append(section(4, 6, 8, 'variables et registres', '''
  <div class="qtext">
    <p>Le compilateur Keil a compilé la fonction C suivante <em>Final2</em> et produit le code assembleur qui suit :</p>
<pre><code>''' + E(FINAL2_C) + '''</code></pre>
    <p>Code assembleur produit :</p>
<pre><code>''' + E(FINAL2_ASM) + '''</code></pre>
    <p>Associez chacune des variables C suivantes avec le (<strong>ou les</strong>) registre(s) utilisé(s) pour la représenter.</p>
  </div>
  <div class="fill">
    ''' + '\n    '.join('<label><code>%s</code></label>%s' % (v, sel(v, a, REGS)) for v, a in Q4V) + '''
  </div>
  ''' + bar() + '\n  ' + sol('''
    <table class="asm"><tr><th>Variable</th><th>Registre(s)</th><th>Preuve dans le code</th></tr>
    <tr><td>i</td><td>r1</td><td><code>MOV r1,r3</code> (i = low), <code>ADDS r1,r1,#1</code> (i++), <code>LDRB r6,[r0,r1,LSL #2]</code> (Tab[i])</td></tr>
    <tr><td>j</td><td>r2</td><td>j = high reste dans r2 (aucune copie), <code>SUBS r2,r2,#1</code> (j--), <code>LDRB r4,[r0,r2,LSL #2]</code> (Tab[j])</td></tr>
    <tr><td>result</td><td>r5</td><td><code>MOVS r5,#0</code>, <code>ADDS r5,r0,#1</code> (result = Final2(...) + 1), <code>MOV r0,r5</code> (return)</td></tr>
    <tr><td>low</td><td>r1 et r3</td><td>low arrive dans r1 (2e argument), est copié dans r3 (<code>MOV r3,r1</code>) ; plus tard r3 devient low + 1 (<code>ADDS r3,r3,#1</code>)</td></tr>
    <tr><td>high</td><td>r2 et r4</td><td>high arrive dans r2 (3e argument, partagé avec j au début) ; r4 = high − 1 (<code>SUBS r4,r2,#1</code>) sert de borne au 1er while</td></tr>
    <tr><td>Tab</td><td>r0</td><td>1er argument, base de toutes les adresses <code>[r0, rX, LSL #2]</code></td></tr></table>
    <p>Remarque : selon le correcteur, « r3 » seul pour low et « r2 » ou « r4 » seul pour high peuvent aussi être acceptés ; l'important est de justifier avec le code.</p>
''', 'On part toujours de l\'AAPCS : les arguments arrivent dans r0, r1, r2 (Tab, low, high). Ensuite, on cherche où chaque valeur est copiée ou modifiée. Le compilateur économise des registres : comme <code>j = high</code> et que <code>high</code> ne sert plus ensuite que sous la forme <code>high − 1</code>, il garde j dans r2 et range seulement high − 1 dans r4. De même, low n\'est utilisé que pour <code>low + 1</code>, d\'où r3 = low puis low + 1.') + '\n  ' +
    refs(('revision_3_cpp_asm.html#s5', 'Révision 3, § 5 : recette de traduction'), ('revision_3_cpp_asm.html#s2', '§ 2 : arguments dans R0-R3'))))

# ------------------------------------------------------------------------ Q5
Q5 = [('0x0800042E 2500      MOVS  r5,#0x00', 'int result = 0;'),
      ('0x08000430 4619      MOV   r1,r3', 'int i = low;'),
      ('0x08000432 4291      CMP   r1,r2', 'if (i >= j)'),
      ('0x0800043A 1E54      SUBS  r4,r2,#1', 'high - 1'),
      ('0x0800043E 1C49      ADDS  r1,r1,#1', 'i++;'),
      ('0x08000440 F8106021  LDRB  r6,[r0,r1,LSL #2]', '(Tab[i] & 1) == 0'),
      ('0x08000450 1E52      SUBS  r2,r2,#1', 'j--;'),
      ('0x08000456 07E4      LSLS  r4,r4,#31', '(Tab[j] & 1) == 1'),
      ('0x0800045A 429A      CMP   r2,r3', 'j >= low + 1'),
      ('0x08000472 1E52      SUBS  r2,r2,#1', 'j-1 (argument de l\'appel)'),
      ('0x08000476 F7FFFFD8  BL.W  0x0800042A Final2', 'Final2(Tab, i+1, j-1)'),
      ('0x0800047C 4628      MOV   r0,r5', 'return result;')]
Q5OPT = sorted(set(c for _, c in Q5) | {'int j = high;', 'if (i < j)', 'Tab[i] = Tab[j];', 'result = Final2(...) + 1;'}, key=str.lower)
H.append(section(5, 6, 8, 'instructions et code C', '''
  <div class="qtext">
    <p>Toujours avec la fonction <em>Final2</em> de la question 4 (code C et assembleur recopiés ici), associez les instructions en assembleur suivantes au code C dont elles sont issues.</p>
<pre><code>''' + E(FINAL2_C) + '''</code></pre>
<pre><code>''' + E(FINAL2_ASM) + '''</code></pre>
  </div>
  <div class="fill">
    ''' + '\n    '.join('<label><code>%s</code></label>%s' % (E(a), sel(a.split()[0][-3:] + ' ' + a.split()[2], c, Q5OPT)) for a, c in Q5) + '''
  </div>
  ''' + bar() + '\n  ' + sol('''
    <table class="asm"><tr><th>Instruction</th><th>Code C</th><th>Pourquoi</th></tr>
    <tr><td>MOVS r5,#0</td><td>int result = 0;</td><td>r5 = result</td></tr>
    <tr><td>MOV r1,r3</td><td>int i = low;</td><td>r3 contient une copie de low ; <code>int j = high;</code> ne produit aucune instruction (j reste dans r2)</td></tr>
    <tr><td>CMP r1,r2 (0x432)</td><td>if (i &gt;= j)</td><td>suivi de BLT (sinon return 0)</td></tr>
    <tr><td>SUBS r4,r2,#1</td><td>high - 1</td><td>calculé une seule fois avant la boucle (borne du 1er while)</td></tr>
    <tr><td>ADDS r1,r1,#1</td><td>i++;</td><td>corps du 1er while</td></tr>
    <tr><td>LDRB r6,[r0,r1,LSL #2]</td><td>(Tab[i] &amp; 1) == 0</td><td>lit l'octet de poids faible de Tab[i] (little-endian : il contient le bit 0)</td></tr>
    <tr><td>SUBS r2,r2,#1 (0x450)</td><td>j--;</td><td>corps du 2e while</td></tr>
    <tr><td>LSLS r4,r4,#31</td><td>(Tab[j] &amp; 1) == 1</td><td>le bit 0 passe en bit 31 : Z = 1 si le bit valait 0 (BEQ sort de la boucle)</td></tr>
    <tr><td>CMP r2,r3</td><td>j &gt;= low + 1</td><td>r3 = low + 1, suivi de BGE</td></tr>
    <tr><td>SUBS r2,r2,#1 (0x472)</td><td>j-1 (argument de l'appel)</td><td>prépare le 3e argument, juste avant BL</td></tr>
    <tr><td>BL.W Final2</td><td>Final2(Tab, i+1, j-1)</td><td>l'appel récursif ; le « + 1 » vient ensuite (<code>ADDS r5,r0,#1</code>)</td></tr>
    <tr><td>MOV r0,r5</td><td>return result;</td><td>la valeur de retour va dans r0</td></tr></table>
''', 'Deux instructions identiques (<code>SUBS r2,r2,#1</code>) n\'ont pas le même sens : il faut regarder <em>où</em> elles sont. Celle de 0x450 est la cible du saut arrière BGE (corps de boucle : j--), celle de 0x472 est juste avant le BL (préparation d\'un argument : j − 1). Le truc <code>LSLS rX,rX,#31</code> est l\'astuce du compilateur pour tester le bit 0 sans masque : il ne garde que ce bit, en position 31, et met à jour le flag Z.') + '\n  ' +
    refs(('revision_3_cpp_asm.html#s5', 'Révision 3, § 5 : recette de traduction'), ('diaporama_0_bases_intra.html', 'Diaporama 0 : décalages, masques, conditions'))))

# ------------------------------------------------------------------------ Q6
SAR = [('100000', 2.5, 1), ('110000', 3.75, 1), ('111000', 4.375, 0), ('110100', 4.0625, 1), ('110110', 4.21875, 0), ('110101', 4.140625, 0)]
rows = ''
for k, (v, t, b) in enumerate(SAR):
    rows += ('<tr><td>%d</td><td><input class="f" data-ans="0b%s" data-label="vecteur %d"></td>'
             '<td><input class="f" data-ans="%s" data-tol="0.0006" data-label="tension %d (V)"></td>'
             '<td>bit %d</td><td><input class="f" data-ans="%d" data-label="bit %d"></td></tr>\n' % (k + 1, v, k + 1, t, k + 1, 5 - k, b, 5 - k))
H.append(section(6, 6, 8, 'ADC à approximations successives', '''
  <div class="qtext">
    <p><strong>Pour cette question, utilisez une précision minimale de 4 chiffres décimaux significatifs.</strong></p>
    <p>Un convertisseur analogique-numérique (ADC) à approximations successives est basé sur un DAC interne de 6 bits. La tension de référence Vref vaut 5 V. Par ailleurs, vous savez que lorsque le DAC interne reçoit la valeur d'entrée binaire <code>100000</code>, il produit une tension de Vref/2.</p>
    <p>Considérant une tension d'entrée Vin de 4,086 V, trouvez la séquence des six vecteurs binaires envoyés au DAC interne, les tensions produites par ce dernier, et finalement la valeur binaire produite (valeur finale de chaque bit).</p>
  </div>
  <table class="sar"><tr><th>Étape</th><th>Vecteur binaire (6 bits)</th><th>Tension du DAC (V)</th><th></th><th>Valeur finale</th></tr>
''' + rows + '''</table>
  ''' + bar() + '\n  ' + sol('''
    <p>Comme <code>100000</code> = 32 donne Vref/2, le DAC suit V = Vref × D / 2<sup>6</sup> = 5 × D / 64 (1 LSB = 0,078125 V). À chaque étape, on met le bit à essayer à 1 ; si Vin ≥ V<sub>DAC</sub>, le bit reste à 1, sinon il revient à 0.</p>
    <table class="asm"><tr><th>Étape</th><th>Vecteur</th><th>D</th><th>V<sub>DAC</sub></th><th>Comparaison</th><th>Bit</th></tr>
    <tr><td>1</td><td>100000</td><td>32</td><td>2,500</td><td>4,086 ≥ 2,500</td><td>b5 = 1</td></tr>
    <tr><td>2</td><td>110000</td><td>48</td><td>3,750</td><td>4,086 ≥ 3,750</td><td>b4 = 1</td></tr>
    <tr><td>3</td><td>111000</td><td>56</td><td>4,375</td><td>4,086 &lt; 4,375</td><td>b3 = 0</td></tr>
    <tr><td>4</td><td>110100</td><td>52</td><td>4,0625</td><td>4,086 ≥ 4,0625</td><td>b2 = 1</td></tr>
    <tr><td>5</td><td>110110</td><td>54</td><td>4,219</td><td>4,086 &lt; 4,219</td><td>b1 = 0</td></tr>
    <tr><td>6</td><td>110101</td><td>53</td><td>4,141</td><td>4,086 &lt; 4,141</td><td>b0 = 0</td></tr></table>
    <p>Résultat : <strong>110100</strong> (52). Vérification : 4,086 / 0,078125 = 52,3, on tombe bien sur 52 (troncature, ce qui est normal pour un SAR).</p>
''', 'Le SAR fait une recherche binaire, comme deviner un nombre entre 0 et 63 en demandant « plus grand ou plus petit ? » : chaque essai coupe l\'intervalle en deux, d\'où 6 étapes pour 6 bits. La phrase « 100000 donne Vref/2 » fixe la convention : on divise par 2<sup>6</sup> = 64 et non par 63. Un bit refusé repasse à 0 et on essaie le suivant ; un bit accepté reste à 1 pour toutes les étapes suivantes.') + '\n  ' +
    refs(('revision_5_convertisseurs.html#s7', 'Révision 5, § 7 : l\'ADC SAR'), ('revision_5_convertisseurs.html#s9', '§ 9 : la question 6 d\'un ancien examen'), ('0_resumes_cours.html#c9', 'Résumé du cours 9'))))

# ------------------------------------------------------------------------ Q7
H.append(section(7, 6, 10, 'baud rate de l\'USART', '''
  <div class="qtext">
    <p><strong>Sauf indication contraire, utilisez une précision de 6 chiffres décimaux significatifs.</strong></p>
    <p>Le USART d'un microcontrôleur de la famille STM32F4 est configuré en UART. Il est alimenté par une horloge de 84 MHz et doit être configuré comme suit : un bit de start ; chaque mot transmis contient 8 bits de donnée ; il n'y a pas de bit de parité ; 1 bit de stop ; débit (baud rate) demandé : 33250 bauds ; le bit de configuration OVER8 est faux (0).</p>
    <p>Rappel (manuel de référence du STM32F446) : baud = f<sub>PCLK</sub> / (8 × (2 − OVER8) × USARTDIV), et USARTDIV = mantisse + fraction / 16 quand OVER8 = 0 ; BRR = (mantisse &lt;&lt; 4) | fraction.</p>
  </div>
  <div class="fill">
    ''' + fill('a) durée du bit de start si le débit était exact (µs)', '30.0752', 'a) bit de start (us)', '0.0005') + '\n    ' +
    fill('b) mots transmis par seconde si le débit était exact', '3325', 'b) mots/s', '0.01') + '\n    ' +
    fill('c) USARTDIV idéal (sans limite de précision de BRR)', '157.895', 'c) USARTDIV ideal', '0.0006') + '\n    ' +
    fill('d) meilleur USARTDIV possible avec BRR', '157.875', 'd) USARTDIV reel', '0.0001') + '\n    ' +
    fill('e) valeur de BRR (entier de 16 bits)', '2526', 'e) BRR') + '\n    ' +
    fill('f) débit obtenu (2 décimales)', '33254.16', 'f) baud obtenu', '0.006') + '''
  </div>
  ''' + bar() + '\n  ' + sol('''
    <p><strong>a)</strong> 1 / 33 250 = <strong>30,0752 µs</strong>.</p>
    <p><strong>b)</strong> 8N1 = 1 start + 8 données + 1 stop = 10 bits par mot : 33 250 / 10 = <strong>3325,00 mots/s</strong>.</p>
    <p><strong>c)</strong> USARTDIV = 84 000 000 / (16 × 33 250) = 84 000 000 / 532 000 = <strong>157,895</strong>.</p>
    <p><strong>d)</strong> La fraction n'a que 4 bits (des seizièmes) : 0,894737 × 16 = 14,316 → arrondi à 14. USARTDIV = 157 + 14/16 = <strong>157,875</strong> (158 serait plus loin : écart 0,105 contre 0,020).</p>
    <p><strong>e)</strong> BRR = 157 × 16 + 14 = <strong>2526</strong> (<code>0x09DE</code> : mantisse 0x09D, fraction 0xE).</p>
    <p><strong>f)</strong> baud = 84 000 000 / (16 × 157,875) = 84 000 000 / 2526 = <strong>33 254,16 bauds</strong> (erreur de 0,013 %, sans problème pour l'UART).</p>
''', 'On travaille en trois temps : le débit idéal donne la durée d\'un bit (1/baud) et le nombre de mots (baud / bits par trame) ; ensuite, la formule du manuel donne le diviseur idéal ; enfin, on l\'arrondit à ce que le registre peut stocker (partie entière + seizièmes), et on refait le calcul à l\'envers pour connaître le débit réellement obtenu. Astuce : 16 × USARTDIV = BRR, donc baud réel = f<sub>PCLK</sub> / BRR directement.') + '\n  ' +
    refs(('revision_6_communication.html#s3', 'Révision 6, § 3 : débit et baudrate'), ('revision_6_communication.html#s2', '§ 2 : la trame'), ('0_resumes_cours.html#c10', 'Résumé du cours 10'))))

# ------------------------------------------------------------------------ Q8
H.append(section(8, 6, 10, 'nombre d\'or en virgule fixe', '''
  <div class="qtext">
    <p>On souhaite représenter le nombre d'or (1,6180339887498948482045868343656…) en représentation « virgule fixe ».</p>
    <p>On souhaite ensuite trouver le format UQxx.yy qui minimise le nombre de bits nécessaires pour une erreur maximale de 1E-5.</p>
  </div>
  <div class="fill">
    ''' + fill('a) valeur hexadécimale qui minimise l\'erreur en UQ8.24 (8 chiffres)', '0x019E377A', 'a) UQ8.24 hex') + '\n    ' +
    fill('b) valeur absolue de l\'erreur (3 chiffres significatifs)', '1.642e-8', 'b) erreur UQ8.24', '3e-11') + '\n    ' +
    fill('c) plus petite valeur de xx', '1', 'c) xx') + '\n    ' +
    fill('d) plus petite valeur de yy', '16', 'd) yy') + '\n    ' +
    fill('e) encodage dans ce format (binaire, avec le point)', '1.1001111000110111', 'e) encodage UQxx.yy', None, 't') + '\n    ' +
    fill('f) valeur absolue de l\'erreur d\'encodage (3 chiffres significatifs)', '7.255e-6', 'f) erreur UQxx.yy', '3e-9') + '''
  </div>
  ''' + bar() + '\n  ' + sol('''
    <p><strong>a)</strong> φ × 2<sup>24</sup> = 1,6180339887 × 16 777 216 = 27 146 105,51… → arrondi 27 146 106 = <strong><code>0x019E377A</code></strong>.</p>
    <p><strong>b)</strong> |27 146 106 / 2<sup>24</sup> − φ| = <strong>1,64 × 10<sup>−8</sup></strong> (au plus ½ LSB = 2<sup>−25</sup> ≈ 2,98 × 10<sup>−8</sup>).</p>
    <p><strong>c)</strong> φ &lt; 2 : un seul bit entier suffit, <strong>xx = 1</strong>.</p>
    <p><strong>d)</strong> Avec arrondi, l'erreur maximale d'un format est ½ LSB = 2<sup>−(yy+1)</sup>. Il faut 2<sup>−(yy+1)</sup> ≤ 10<sup>−5</sup> : yy = 15 donne 1,53 × 10<sup>−5</sup> (trop), <strong>yy = 16</strong> donne 7,63 × 10<sup>−6</sup>. Format UQ1.16 (17 bits).</p>
    <p><strong>e)</strong> φ × 2<sup>16</sup> = 106 038,6 → 106 039 = <code>1 1001 1110 0011 0111</code> → <strong>1.1001111000110111</strong>.</p>
    <p><strong>f)</strong> |106 039 / 65 536 − φ| = <strong>7,26 × 10<sup>−6</sup></strong> (bien sous 10<sup>−5</sup>).</p>
    <p>Nuance : si on exige seulement que l'erreur <em>du nombre d'or</em> soit sous 10<sup>−5</sup> (et non l'erreur maximale du format), UQ1.13 suffit par chance (erreur 8,0 × 10<sup>−6</sup>). La lecture habituelle du cours est celle de l'erreur maximale du format (½ LSB).</p>
''', 'Encoder en virgule fixe, c\'est toujours la même recette : multiplier par 2<sup>n</sup>, arrondir à l\'entier, écrire cet entier en hex ou en binaire. L\'erreur vient de l\'arrondi : elle ne peut pas dépasser la moitié du pas (½ × 2<sup>−n</sup>). Pour choisir un format, on prend donc le plus petit n dont le demi-pas est sous la limite, et le plus petit nombre de bits entiers qui contient la partie entière.') + '\n  ' +
    refs(('revision_2_decimaux.html#s2', 'Révision 2, § 2 : formats UQm.n'), ('revision_2_decimaux.html#s3', '§ 3 : décoder et encoder'), ('0_resumes_cours.html#c11', 'Résumé du cours 11'))))

# ------------------------------------------------------------------------ Q9
def enc(lettre, txt, s, e, m):
    return ('<label>%s) %s</label><span>' % (lettre, txt) +
            '<input class="t bits1" data-text="%s" data-label="%s) signe"> ' % (s, lettre) +
            '<input class="t bits8" data-text="%s" data-label="%s) exposant"> ' % (e, lettre) +
            '<input class="t bits7" data-text="%s" data-label="%s) mantisse"></span>' % (m, lettre))
H.append(section(9, 7, 10, 'flottant de 16 bits', '''
  <div class="qtext">
    <p>Un microcontrôleur travaille avec un format spécialisé de virgule flottante. Ce format est très similaire au format <strong>IEEE-754 simple précision mais il n'en conserve que les 16 bits de gauche</strong> (1 bit de signe, 8 bits d'exposant et 7 bits de mantisse). Tous les nombres sont donc encodés sur 16 bits.</p>
    <p>Pour a) à d), donnez l'encodage binaire en trois cases : signe (1 bit) / exposant (8 bits) / mantisse (7 bits).</p>
  </div>
  <div class="fill">
    ''' + enc('a', 'le nombre 2', '0', '10000000', '0000000') + '\n    ' +
    enc('b', 'le nombre −32', '1', '10000100', '0000000') + '\n    ' +
    enc('c', 'le nombre 7,25', '0', '10000001', '1101000') + '\n    ' +
    enc('d', 'le plus grand nombre positif représentable (l\'infini n\'est pas un nombre)', '0', '11111110', '1111111') + '\n    ' +
    fill('e) valeur décimale de ce nombre (5 chiffres significatifs)', '3.3895e38', 'e) valeur max', '6e33') + '\n    ' +
    fill('f) plus grand nombre représentable strictement inférieur (5 chiffres significatifs)', '3.3762e38', 'f) valeur juste en dessous', '6e33') + '\n    ' +
    fill('g) erreur maximale sur le coefficient 0-10000001-1010011 (bien arrondi)', '0.015625', 'g) erreur max', '1e-7') + '''
  </div>
  ''' + bar() + '\n  ' + sol('''
    <p>Biais 127 (comme en simple précision). Valeur = (−1)<sup>S</sup> × 1,M × 2<sup>E − 127</sup>.</p>
    <p><strong>a)</strong> 2 = 1,0 × 2<sup>1</sup> → E = 128 = <code>10000000</code> : <strong>0 | 10000000 | 0000000</strong>.</p>
    <p><strong>b)</strong> −32 = −1,0 × 2<sup>5</sup> → E = 132 = <code>10000100</code> : <strong>1 | 10000100 | 0000000</strong>.</p>
    <p><strong>c)</strong> 7,25 = 111,01<sub>2</sub> = 1,1101 × 2<sup>2</sup> → E = 129 = <code>10000001</code> : <strong>0 | 10000001 | 1101000</strong>.</p>
    <p><strong>d)</strong> E = 255 est réservé (infini, NaN), donc E max = 254 et mantisse pleine : <strong>0 | 11111110 | 1111111</strong>.</p>
    <p><strong>e)</strong> (2 − 2<sup>−7</sup>) × 2<sup>127</sup> = 1,9921875 × 1,7014118 × 10<sup>38</sup> = <strong>3,3895 × 10<sup>38</sup></strong>.</p>
    <p><strong>f)</strong> Mantisse <code>1111110</code> : (2 − 2<sup>−6</sup>) × 2<sup>127</sup> = 1,984375 × 2<sup>127</sup> = <strong>3,3762 × 10<sup>38</sup></strong>.</p>
    <p><strong>g)</strong> E = <code>10000001</code> = 129 → 2<sup>2</sup>. Le pas entre deux nombres voisins est 2<sup>−7</sup> × 2<sup>2</sup> = 2<sup>−5</sup> = 0,03125. Bien arrondi, l'erreur est au plus la moitié : <strong>2<sup>−6</sup> = 0,015625</strong>. (Le coefficient vaut 1,1010011 × 4 = 6,59375.)</p>
''', 'Ce format (appelé bfloat16 dans l\'industrie) garde l\'exposant de 8 bits du float : la plage est la même (jusqu\'à environ 3,4 × 10<sup>38</sup>), seule la précision baisse (7 bits de mantisse au lieu de 23). Pour encoder, on normalise en 1,xxx × 2<sup>e</sup>, on ajoute le biais 127 et on recopie les bits après la virgule. Pour l\'erreur, le pas dépend de l\'exposant : 2<sup>−7</sup> × 2<sup>e</sup>, et l\'arrondi au plus proche divise ce pas par deux.') + '\n  ' +
    refs(('revision_2_decimaux.html#s7', 'Révision 2, § 7 : IEEE 754'), ('revision_2_decimaux.html#s9', '§ 9 : format flottant « jouet »'), ('revision_2_decimaux.html#s8', '§ 8 : valeurs spéciales et arrondis'))))

# ------------------------------------------------------------------------ Q10
H.append(section(10, 5, 6, 'instructions SIMD 8 bits', '''
  <div class="qtext">
    <p>Indiquez le contenu des registres R0 à R4 juste après l'exécution du code suivant sur votre microcontrôleur STM32F446. Utilisez le format à <strong>8 chiffres en hexadécimal SANS le préfixe 0x</strong>.</p>
<pre><code>LDR     R7,=0x01807FFF
LDR     R8,=0x02817FFE
UADD8   R0,R7,R8
UQADD8  R1,R7,R8
UHADD8  R2,R7,R8
SSUB8   R3,R7,R8
SHSUB8  R4,R7,R8</code></pre>
  </div>
  <div class="fill">
    ''' + '\n    '.join(fill('R%d = 0x' % i, a, 'R%d' % i) for i, a in enumerate(['0x0301FEFD', '0x03FFFEFF', '0x01807FFE', '0xFFFF0001', '0xFFFF0000'])) + '''
  </div>
  ''' + bar() + '\n  ' + sol('''
    <p>On découpe en 4 octets (de l'octet 3 à l'octet 0) : R7 = <code>01 | 80 | 7F | FF</code>, R8 = <code>02 | 81 | 7F | FE</code>. Chaque octet est calculé seul.</p>
    <table class="asm"><tr><th>Instruction</th><th>01 , 02</th><th>80 , 81</th><th>7F , 7F</th><th>FF , FE</th><th>Résultat</th></tr>
    <tr><td>UADD8 (non signé, modulo 256)</td><td>03</td><td>101 → 01</td><td>FE</td><td>1FD → FD</td><td><strong>0301FEFD</strong></td></tr>
    <tr><td>UQADD8 (non signé, saturé à FF)</td><td>03</td><td>FF</td><td>FE</td><td>FF</td><td><strong>03FFFEFF</strong></td></tr>
    <tr><td>UHADD8 ((a+b)/2 non signé, sans perte du 9e bit)</td><td>01</td><td>80</td><td>7F</td><td>FE</td><td><strong>01807FFE</strong></td></tr>
    <tr><td>SSUB8 (signé, a − b)</td><td>1 − 2 = −1 → FF</td><td>−128 − (−127) = −1 → FF</td><td>00</td><td>−1 − (−2) = 1 → 01</td><td><strong>FFFF0001</strong></td></tr>
    <tr><td>SHSUB8 ((a − b)/2 signé, vers −∞)</td><td>−1/2 → −1 → FF</td><td>FF</td><td>00</td><td>1/2 → 0 → 00</td><td><strong>FFFF0000</strong></td></tr></table>
''', 'Les instructions SIMD traitent un registre comme 4 petits nombres indépendants : aucune retenue ne passe d\'un octet à l\'autre. Le préfixe dit quoi faire du résultat : U/S = non signé ou signé, Q = saturer au lieu de tourner, H = diviser par 2 (« halving ») en gardant le 9e bit, ce qui évite tout débordement. Pour les versions signées, relis chaque octet en complément à 2 (0x80 = −128, 0xFF = −1) avant de calculer ; la division par 2 signée arrondit vers −∞ (−0,5 donne −1).') + '\n  ' +
    refs(('revision_3_cpp_asm.html#s7', 'Révision 3, § 7 : instructions DSP et SIMD'), ('0_resumes_cours.html#c12', 'Résumé du cours 12 : DSP et CMSIS'))))


# ------------------------------------------------------------------------ Q11 à Q16 (réponses rédigées)
def writes(labels):
    return '\n  '.join('<div class="lbl">%s</div><textarea class="write" data-label="%s"></textarea>' % (l, E(l)) for l in labels)


H.append(section(11, 5, 8, 'labo : compteur sur bouton', '''
  <div class="qtext">
    <p>Le code suivant est extrait du laboratoire no 2 :</p>
<pre><code>int count = 0;
while (1) {    //EXP1
    while (HAL_GPIO_ReadPin(INPUT0_GPIO_Port, INPUT0_Pin) == GPIO_PIN_RESET);    //EXP2
    GPIOC-&gt;ODR = count;    //EXP3
    count = count+1;
    if (count == 16) count = 0;
    while (HAL_GPIO_ReadPin(INPUT0_GPIO_Port, INPUT0_Pin) == GPIO_PIN_SET);    //EXP4
}</code></pre>
    <p>a) De manière générale, expliquez ce que le code est supposé faire dans le contexte du laboratoire (1 pt).<br>
    b) Expliquez chaque ligne identifiée par le commentaire EXP… (4 lignes au total, 2 pts).<br>
    c) Expliquez pourquoi le code ne fonctionne pas comme prévu au laboratoire (1 pt).<br>
    d) Suggérez une amélioration et expliquez pourquoi cela fonctionnerait ainsi (1 pt).<br>
    (Soyez bref : une phrase ou deux au maximum par point.)</p>
  </div>
  ''' + writes(['a) but du code', 'b) EXP1', 'b) EXP2', 'b) EXP3', 'b) EXP4', 'c) pourquoi ça ne marche pas', 'd) amélioration']) + '\n  ' + bar(False) + '\n  ' + sol('''
    <p><strong>a)</strong> Un compteur binaire de 0 à 15 affiché sur 4 DEL branchées au port C : il avance de 1 à chaque appui sur le bouton INPUT0, puis revient à 0 après 15.</p>
    <p><strong>EXP1</strong> : boucle infinie du programme principal (un microcontrôleur ne « termine » jamais).<br>
    <strong>EXP2</strong> : attente active (polling) tant que le bouton n'est pas appuyé (broche lue à 0) : on attend le front d'appui.<br>
    <strong>EXP3</strong> : écrit count dans le registre de sortie ODR du port C : les 4 bits de poids faible allument les DEL (PC0 à PC3) selon la valeur binaire.<br>
    <strong>EXP4</strong> : attend que le bouton soit relâché, pour qu'un appui maintenu ne compte qu'une seule fois.</p>
    <p><strong>c)</strong> Les <strong>rebonds</strong> du bouton : un contact mécanique oscille pendant quelques millisecondes entre 0 et 1 à l'appui et au relâchement. Le code, très rapide, voit plusieurs appuis et le compteur saute plusieurs valeurs.</p>
    <p><strong>d)</strong> Ajouter un <strong>anti-rebond</strong> : par exemple <code>HAL_Delay(20);</code> après chaque détection (après EXP2 et après EXP4), ou vérifier que l'état reste stable pendant ~20 ms. Les rebonds sont finis avant la relecture, donc un appui = un seul changement. (Autre amélioration : écrire seulement les bits des DEL, avec un masque ou BSRR, au lieu d'écraser tout ODR.)</p>
''', 'Pour lire du code de labo, on cherche d\'abord ce qui entre (le bouton) et ce qui sort (le port C), puis l\'ordre des attentes : attendre l\'appui, agir, attendre le relâchement, c\'est le motif classique de détection d\'un appui par polling. Le défaut se trouve en se demandant ce que le matériel fait vraiment : un bouton réel rebondit, et un programme qui tourne à des millions d\'instructions par seconde voit chaque rebond comme un nouvel appui.') + '\n  ' +
    refs(('revision_7_labos.html#s10', 'Révision 7, § 10 : GPIO et memory-mapped I/O'), ('0_resumes_cours.html#labos', 'Résumé : laboratoires'))))

H.append(section(12, 5, 8, 'labo : fonction en assembleur', '''
  <div class="qtext">
    <p>Le code suivant est extrait du laboratoire no 3 :</p>
<pre><code>            PRESERVE8
            AREA |.data|, DATA
mycount     DCD 0                ;EXP1

            AREA |.text|, CODE, READONLY
            EXPORT fct_count     ;EXP2
            IMPORT HAL_Delay     ;EXP3

fct_count   PROC
            PUSH {lr}            ;EXP4 : en particulier, est-ce bien nécessaire ?
            LDR r0,=mycount
            LDR r1,[r0]
            LDR r2,=0x40020814   ;EXP5 : en particulier, pourquoi ce nombre ?
            STR r1,[r2]
            ADDS r1,r1,#1
            STR r1,[r0]
            MOV r0,#1000         ;EXP6 : en particulier, pourquoi ce nombre ?
            BL HAL_Delay
            POP {lr}
            BX lr
            ENDP
            END</code></pre>
    <p>a) De manière générale, expliquez ce que le code est supposé faire dans le contexte du laboratoire (1 pt).<br>
    b) Expliquez chaque ligne identifiée par le commentaire EXP… (6 lignes au total, 3 pts).<br>
    c) Que faut-il écrire dans la boucle infinie du <code>main()</code> pour que le projet fonctionne comme prévu ? (1 pt)</p>
  </div>
  ''' + writes(['a) but du code', 'b) EXP1', 'b) EXP2', 'b) EXP3', 'b) EXP4', 'b) EXP5', 'b) EXP6']) + '''
  <div class="lbl">c) Ton code C pour la boucle du main :</div><textarea class="code" data-label="c) boucle du main" style="min-height:120px"></textarea>
  ''' + bar(False) + '\n  ' + sol('''
    <p><strong>a)</strong> Une fonction en assembleur, appelée depuis le C, qui affiche la valeur d'un compteur sur les DEL du port C, incrémente ce compteur, puis attend 1 seconde. Appelée en boucle, elle fait un compteur qui avance d'une unité par seconde.</p>
    <p><strong>EXP1</strong> : réserve un mot de 32 bits en RAM (section de données), initialisé à 0 et nommé <code>mycount</code> : c'est une variable globale.<br>
    <strong>EXP2</strong> : rend le symbole <code>fct_count</code> visible des autres fichiers, pour que le linker puisse relier l'appel fait dans <code>main.c</code>.<br>
    <strong>EXP3</strong> : annonce que <code>HAL_Delay</code> est définie ailleurs (dans la HAL, en C) ; le linker fournira son adresse.<br>
    <strong>EXP4</strong> : sauvegarde LR sur la pile. <strong>Oui, c'est nécessaire</strong> : <code>BL HAL_Delay</code> écrase LR avec sa propre adresse de retour ; sans la sauvegarde, <code>BX lr</code> reviendrait juste après le BL (boucle infinie) au lieu de revenir au main. (Détail : l'AAPCS veut une pile alignée sur 8 octets aux appels ; <code>PUSH {r4, lr}</code> serait plus propre. On peut aussi finir par <code>POP {pc}</code>.)<br>
    <strong>EXP5</strong> : <code>0x40020814</code> = adresse du registre <strong>ODR du GPIOC</strong> (base GPIOC 0x40020800 + décalage 0x14). Écrire à cette adresse change les sorties du port C, donc les DEL (memory-mapped I/O).<br>
    <strong>EXP6</strong> : l'argument de <code>HAL_Delay</code> passe dans r0 (AAPCS) : 1000 ms = 1 s (le SysTick compte des millisecondes).</p>
    <p><strong>c)</strong></p>
<pre><code>extern void fct_count(void);   // déclaration (extern "C" si le fichier est en C++)

while (1) {
    fct_count();
}</code></pre>
''', 'Les directives (AREA, DCD, EXPORT, IMPORT) ne s\'exécutent pas : elles disent à l\'assembleur et au linker où ranger les choses et comment relier les fichiers. Pour une adresse « magique », on la découpe en base du périphérique + décalage du registre (0x40020800 = GPIOC, 0x14 = ODR). La question « PUSH {lr} est-il nécessaire ? » revient toujours à : la fonction contient-elle un BL ? Si oui, LR sera écrasé et doit être sauvegardé.') + '\n  ' +
    refs(('revision_7_labos.html#s10', 'Révision 7, § 10 : GPIO et memory-mapped I/O'), ('revision_1_interruptions.html#s9', 'Révision 1, § 9 : le piège du BL qui écrase LR'), ('revision_3_cpp_asm.html#s5', 'Révision 3, § 5 : recette (sauvegarder LR)'))))

H.append(section(13, 5, 8, 'labo : clavier matriciel', '''
  <div class="qtext">
    <p>Le code suivant est extrait du laboratoire no 4 :</p>
<pre><code>int keyPressed() {
    int rowPos;
    int rowValue;
    for (rowPos=1; rowPos &lt;= 4; rowPos++) {
        selectRow(rowPos);                    //EXP1
        HAL_Delay(10);                        //EXP2
        rowValue=readCol();                   //EXP3
        if (rowValue != 0) {                  //EXP4
            int result = 4*(rowPos-1);
            while (!(rowValue &amp; 1)) {         //EXP5
                result++;
                rowValue&gt;&gt;=1;
            }
            while (readCol() != 0);           //EXP6
            return result;
        }
    }
    return -1;
}</code></pre>
    <p>a) De manière générale, expliquez ce que le code est supposé faire dans le contexte du laboratoire (1 pt).<br>
    b) Expliquez chaque ligne identifiée par le commentaire EXP… (6 lignes au total, 3 pts).<br>
    c) Expliquez comment il faut configurer les 8 GPIO concernés par cette fonction, et pourquoi (1 pt).</p>
  </div>
  ''' + writes(['a) but du code', 'b) EXP1', 'b) EXP2', 'b) EXP3', 'b) EXP4', 'b) EXP5', 'b) EXP6', 'c) configuration des 8 GPIO']) + '\n  ' + bar(False) + '\n  ' + sol('''
    <p><strong>a)</strong> Balayer le clavier matriciel 4 × 4 : la fonction renvoie le numéro (0 à 15) de la touche enfoncée, ou −1 si aucune touche n'est enfoncée, et attend que la touche soit relâchée.</p>
    <p><strong>EXP1</strong> : active une seule ligne du clavier (la met à 0, les autres restent relâchées).<br>
    <strong>EXP2</strong> : attend 10 ms que les niveaux se stabilisent (temps de changement de la ligne, rebonds) avant de lire.<br>
    <strong>EXP3</strong> : lit les 4 colonnes ; chaque bit à 1 de rowValue signale une colonne reliée à la ligne active, donc une touche enfoncée.<br>
    <strong>EXP4</strong> : si au moins une colonne est active, une touche de cette ligne est enfoncée.<br>
    <strong>EXP5</strong> : cherche la position du premier bit à 1 (le numéro de colonne) en décalant vers la droite ; result = 4 × (ligne − 1) + colonne.<br>
    <strong>EXP6</strong> : attend le relâchement de la touche, pour ne la compter qu'une fois.</p>
    <p><strong>c)</strong> Les 4 <strong>lignes en sortie open-drain</strong> : une seule est tirée à 0 à la fois, les autres flottent ; si on appuie sur deux touches d'une même colonne, il n'y a pas de court-circuit entre une sortie à 1 et une sortie à 0. Les 4 <strong>colonnes en entrée avec résistance de pull-up</strong> : elles valent 1 au repos et passent à 0 seulement quand une touche les relie à la ligne active (readCol inverse ensuite la lecture). Dans Pac-Man : lignes PC4, PC5, PC6, PC8 en open-drain, colonnes PC0 à PC3 en pull-up.</p>
''', 'Un clavier matriciel économise des broches (8 au lieu de 16) : on ne peut pas lire toutes les touches d\'un coup, alors on interroge une ligne à la fois. Le numéro de touche se calcule comme une case dans un tableau 2D : 4 touches par ligne, d\'où 4 × (ligne − 1) + colonne. La configuration électrique découle de la sécurité : open-drain pour qu\'aucune broche ne force un 1 contre un 0, pull-up pour qu\'une colonne non reliée ait un niveau défini.') + '\n  ' +
    refs(('revision_7_labos.html#s6', 'Révision 7, § 6 : le clavier matriciel'), ('revision_7_labos.html#s10', '§ 10 : GPIO'), ('0_resumes_cours.html#labos', 'Résumé : laboratoires'))))

H.append(section(14, 5, 8, 'labo : machine à états SysTick', '''
  <div class="qtext">
    <p>Le code suivant est extrait du laboratoire no 7 :</p>
<pre><code>volatile int flag_systick_timer = 0;
volatile int current_state = 0;

void HAL_SYSTICK_Callback(void) {
    static int local_time = 0;
    local_time++;
    switch (current_state) {
    case 0: // state x
        if (local_time == 10000) {
            local_time = 0; flag_systick_timer = 1; current_state = 1; }
        break;
    case 1: // state y
        if (local_time == 2000) {
            local_time = 0; flag_systick_timer = 1; current_state = 2; }
        break;
    case 2: // state z
        if (local_time == 5000) {
            local_time = 0; flag_systick_timer = 1; current_state = 0; }
        break;
    }
}</code></pre>
    <p>a) De manière générale, expliquez ce que le code est supposé faire dans le contexte du laboratoire (1 pt).<br>
    b) À quoi sert le mot clé <code>volatile</code> dans ce contexte, et que se passerait-il si on ne le mettait pas ? (1 pt)<br>
    c) Dans quelles conditions (quand) ET par qui la fonction <code>HAL_SYSTICK_Callback()</code> est-elle appelée ? (1 pt)<br>
    d) Écrivez le code qu'on devrait mettre dans la boucle infinie du main pour afficher (avec un printf) en temps réel dans quel état on se trouve. Commentez votre code et expliquez son fonctionnement. (2 pts)</p>
  </div>
  ''' + writes(['a) but du code', 'b) volatile', 'c) quand et par qui']) + '''
  <div class="lbl">d) Ton code C (commenté) :</div><textarea class="code" data-label="d) boucle du main" style="min-height:200px"></textarea>
  ''' + bar(False) + '\n  ' + sol('''
    <p><strong>a)</strong> Une machine à états cadencée par le SysTick (1 ms) : on reste 10 s dans l'état x, puis 2 s dans l'état y, puis 5 s dans l'état z, et on recommence (comme un feu de circulation vert, jaune, rouge). À chaque changement d'état, le callback lève un flag pour prévenir le main.</p>
    <p><strong>b)</strong> Ces variables sont modifiées dans une interruption et lues dans le main. <code>volatile</code> oblige le compilateur à les relire en mémoire à chaque accès. Sans lui, l'optimiseur peut garder une copie dans un registre (ou supprimer le test, qui lui semble toujours faux) : le main ne verrait jamais le flag changer.</p>
    <p><strong>c)</strong> Toutes les 1 ms, à chaque interruption du SysTick (quand son décompteur passe à 0). Elle est appelée par le code d'interruption : <code>SysTick_Handler</code> (dont l'adresse est dans la table des vecteurs) appelle <code>HAL_IncTick()</code> et <code>HAL_SYSTICK_IRQHandler()</code>, qui appelle notre callback. Le main ne l'appelle jamais lui-même.</p>
    <p><strong>d)</strong></p>
<pre><code>while (1) {
    if (flag_systick_timer) {          // un changement d'état vient d'arriver
        flag_systick_timer = 0;        // on abaisse le flag : on ne traite qu'une fois
        switch (current_state) {       // on lit l'état (volatile : valeur à jour)
        case 0: printf("Etat x\\r\\n"); break;
        case 1: printf("Etat y\\r\\n"); break;
        case 2: printf("Etat z\\r\\n"); break;
        }
    }
    // le reste du main peut travailler ici
}</code></pre>
    <p>Fonctionnement : l'ISR fait le minimum (compter, lever un flag) et le travail lent (printf par l'UART) est fait dans le main. On n'affiche qu'au changement d'état, donc l'affichage suit le temps réel sans inonder la console.</p>
''', 'C\'est le patron « flag » du cours : l\'ISR remarque l\'événement, le main le traite. Le mot clé volatile est la condition pour que ce patron fonctionne : sans lui, le compilateur suppose que personne d\'autre ne modifie la variable. Pour le « par qui », suis la chaîne matérielle : le SysTick lève une exception, le processeur saute à l\'adresse de la table des vecteurs (SysTick_Handler), et la HAL relaie vers le callback.') + '\n  ' +
    refs(('revision_1_interruptions.html#s13', 'Révision 1, § 13 : le SysTick et les labos'), ('revision_4_timers.html#s8', 'Révision 4, § 8 : machine à états'), ('0_resumes_cours.html#c7', 'Résumé du cours 7'))))

H.append(section(15, 5, 8, 'ultrason par capture', '''
  <div class="qtext">
    <p>Dans le cadre du projet Pac-Man 2024, vous deviez mesurer la distance au moyen du capteur à ultrasons. Expliquez comment vous avez utilisé les ressources de type « Capture/Compare » et les interruptions pour réaliser cette mesure. Vous décrirez notamment :</p>
    <p>a) À quoi servent les signaux TRIG et ECHO ?<br>
    b) Comment avez-vous configuré la ressource qui s'occupe de TRIG ?<br>
    c) Comment avez-vous configuré la ressource qui s'occupe de ECHO ?<br>
    d) Ce qui se passe lorsque le timer atteint la valeur ARR, l'impact que cela peut avoir sur votre mesure, et comment gérer adéquatement cette situation.<br>
    e) Ce que la ou les routines d'interruption font, et comment elles sont déclenchées.</p>
  </div>
  ''' + writes(['a) TRIG et ECHO', 'b) configuration de TRIG', 'c) configuration de ECHO', 'd) quand le timer atteint ARR', 'e) routines d\'interruption']) + '\n  ' + bar(False) + '\n  ' + sol('''
    <p><strong>a)</strong> TRIG : impulsion d'au moins 10 µs envoyée au capteur pour lancer une mesure. ECHO : impulsion renvoyée par le capteur, dont la largeur est le temps d'aller-retour du son. Distance = v<sub>son</sub> × Δt / 2 (dans Pac-Man : 0,034 × Δt(µs) / 2 cm).</p>
    <p><strong>b)</strong> TIM2 canal 2 en <strong>PWM</strong> : PSC = 83 (84 MHz / 84 = 1 MHz, 1 µs par coup), ARR = 199 999 (période 200 ms = une mesure toutes les 200 ms), CCR = 10 (impulsion de 10 µs). Démarré avec <code>HAL_TIM_PWM_Start</code> : le matériel génère TRIG tout seul.</p>
    <p><strong>c)</strong> TIM2 canal 1 en <strong>input capture</strong>, polarité <strong>sur les deux fronts</strong>, avec interruption (<code>HAL_TIM_IC_Start_IT</code>). Au front montant de ECHO, CNT est copié dans CCR1 (début) ; au front descendant, CNT est copié dans CCR1 (fin).</p>
    <p><strong>d)</strong> À ARR, le compteur revient à 0 (débordement). Si l'impulsion commence avant et finit après, fin &lt; début et la différence simple est fausse (négative). Solution : si fin ≥ début, Δt = fin − début ; sinon Δt = (ARR + 1 − début) + fin. (On peut aussi compter les débordements avec l'interruption de mise à jour.)</p>
    <p><strong>e)</strong> Chaque front sur la broche ECHO lève le flag CC1IF ; comme l'interruption est autorisée, <code>TIM2_IRQHandler</code> s'exécute, appelle <code>HAL_TIM_IRQHandler</code>, qui appelle <code>HAL_TIM_IC_CaptureCallback</code>. Le callback lit la valeur capturée (<code>HAL_TIM_ReadCapturedValue</code>) : au front montant, il mémorise le début ; au front descendant, il calcule la durée et la distance, puis lève un flag pour le main.</p>
''', 'Un même timer fait les deux rôles parce qu\'il a plusieurs canaux : un canal en sortie (compare / PWM) produit TRIG au bon moment, un canal en entrée (capture) note l\'heure des fronts de ECHO. Mesurer une durée avec une capture revient toujours à soustraire deux « photos » du compteur ; il faut seulement penser au cas où le compteur a fait le tour entre les deux.') + '\n  ' +
    refs(('revision_4_timers.html#s6', 'Révision 4, § 6 : input capture et ultrason'), ('revision_4_timers.html#s5', '§ 5 : PWM'), ('revision_4_timers.html#s7', '§ 7 : les timers dans Pac-Man'))))

H.append(section(16, 5, 8, 'polling, interruptions, DMA', '''
  <div class="qtext">
    <p>Dans le cadre du projet Pac-Man 2024, vous deviez transférer des données entre les périphériques et la mémoire. Trois méthodes sont possibles : le <em>polling</em>, les interruptions et le DMA.</p>
    <p>a) Comment fonctionne le polling (considérer la lecture et l'écriture) ?<br>
    b) Comment fonctionne la méthode par interruptions (considérer la lecture seulement) ? Quel est son avantage par rapport au polling ?<br>
    c) Comment fonctionne la méthode par DMA (considérer la lecture seulement) ? Expliquez le rôle des interruptions dans ce cas.<br>
    d) Quel est l'avantage de la méthode par DMA par rapport à la méthode par interruptions ?<br>
    e) Pour la communication série, on vous a recommandé d'utiliser la méthode par DMA pour les envois et la méthode par interruptions pour les réceptions. Expliquez pourquoi il est plus intéressant d'agir ainsi dans ces circonstances.</p>
  </div>
  ''' + writes(['a) polling', 'b) interruptions', 'c) DMA', 'd) avantage du DMA', 'e) DMA pour envoyer, interruptions pour recevoir']) + '\n  ' + bar(False) + '\n  ' + sol('''
    <p><strong>a)</strong> Le CPU boucle en lisant un flag d'état du périphérique : en lecture, il attend RXNE (une donnée est arrivée) puis lit le registre de données ; en écriture, il attend TXE (le registre d'envoi est libre) puis écrit l'octet suivant. Pendant l'attente, le CPU ne fait rien d'autre.</p>
    <p><strong>b)</strong> On autorise l'interruption de réception : quand un octet arrive, le périphérique lève RXNE, le NVIC lance l'ISR, qui lit le registre de données (et le range dans un buffer). Avantage : le CPU est libre entre les octets, il n'y a plus d'attente active.</p>
    <p><strong>c)</strong> Le contrôleur DMA est relié au périphérique : à chaque donnée reçue, le périphérique envoie une requête et le DMA copie lui-même la donnée du registre de données vers la mémoire, en avançant l'adresse et en décomptant le nombre de données (NDTR). Les interruptions ne servent qu'à signaler la fin du bloc (transfer complete), la moitié (half transfer) ou une erreur.</p>
    <p><strong>d)</strong> Une seule interruption par bloc au lieu d'une par octet : beaucoup moins de travail pour le CPU (pas d'empilement et de dépilement à chaque octet) et des débits plus élevés possibles.</p>
    <p><strong>e)</strong> En envoi, on connaît le message et sa taille à l'avance : on lance un seul transfert DMA et le CPU est libre jusqu'à la fin. En réception, on ne sait ni quand ni combien d'octets vont arriver (messages de l'autre joueur à n'importe quel moment) : un DMA configuré pour N octets n'avertirait qu'après N octets. L'interruption octet par octet permet de traiter chaque octet dès son arrivée (buffer circulaire, recherche de l'octet de synchro 0xAA dans Pac-Man).</p>
''', 'Les trois méthodes déplacent les mêmes octets au même baud rate ; seule change la charge sur le CPU. Polling : le CPU attend. Interruptions : le CPU est dérangé une fois par octet. DMA : le CPU est dérangé une fois par bloc. Le bon choix dépend de ce qu\'on sait à l\'avance : une taille connue convient au DMA, des arrivées imprévisibles conviennent mieux aux interruptions.') + '\n  ' +
    refs(('revision_6_communication.html#s4', 'Révision 6, § 4 : bloquant, interruption, DMA'), ('revision_5_convertisseurs.html#s3', 'Révision 5, § 3 : le DMA'), ('revision_1_interruptions.html#s1', 'Révision 1, § 1 : polling ou interruption ?'), ('revision_6_communication.html#s5', 'Révision 6, § 5 : protocole de Pac-Man'))))

# ======================================================================== page
TOC = ' · '.join('<a href="#q%d">Q%d</a> %s (%s)' % (n, n, t, p) for n, t, p in [
    (1, 'commenter l\'assembleur', 8), (2, 'retrouver le C', 8), (3, 'appel de Final', 2), (4, 'variables et registres', 6),
    (5, 'instructions et C', 6), (6, 'ADC SAR', 6), (7, 'baud rate', 6), (8, 'virgule fixe', 6), (9, 'flottant 16 bits', 7),
    (10, 'SIMD 8 bits', 5), (11, 'labo : bouton', 5), (12, 'labo : asm', 5), (13, 'labo : clavier', 5), (14, 'labo : SysTick', 5),
    (15, 'ultrason', 5), (16, 'polling / IT / DMA', 5)])

PAGE = '''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ELE3312 – Examen final d'automne 2024 (réécrit, avec corrigé et liens)</title>
''' + STYLE + '''</style>
</head>
<body>
<div class="toolbar">
  <span class="crumb"><a href="../00_COMMENCER_ICI.html">Accueil</a> › Ancien examen final 2024 › <span id="cur">Début</span></span>
  <span id="score">Points vérifiés : 0</span>
  <span id="clock">150:00</span>
  <button id="startbtn">Démarrer le chrono</button>
  <button id="exportbtn">Exporter mes réponses</button>
</div>
<main>

<h1>Ancien examen final : automne 2024</h1>
<div class="byline">ELE3312 – Microcontrôleurs et applications · examen réel de décembre 2024 sur Moodle Examen · durée 150 minutes · 16 questions · 90 points</div>

<div class="reperes">
  <h2>Repères</h2>
  <div class="map"><span>1 Interruptions</span><span>2 Décimaux</span><span>3 C++ et asm</span><span>4 Timers</span><span>5 Convertisseurs</span><span>6 Communication</span><span>7 Labos et Pac-Man</span></div>
  <p><strong>Ce que c'est :</strong> le vrai examen final de l'automne 2024, recopié question par question (énoncés, codes, cases) et complété par un corrigé détaillé, une explication de la démarche et des liens vers la matière. C'est le meilleur indicateur de ton examen : même professeur, même format.</p>
  <p><strong>Ce qu'il contient :</strong> beaucoup d'assembleur ⇄ C (Q1 à Q5 : 30 points sur 90), des calculs (Q6 à Q10 : ADC, UART, virgule fixe, flottant, SIMD) et 6 questions rédigées sur les laboratoires et Pac-Man (Q11 à Q16, 30 points). Les labos 2024 ont des numéros différents des tiens, mais la matière (bouton, GPIO, clavier, SysTick, ultrason, DMA) est la même.</p>
  <p><strong>Comment l'utiliser :</strong> démarre le chrono et fais tout l'examen dans les conditions réelles. <em>Vérifier</em> corrige les cases de calcul et les listes ; pour le code et le texte, utilise <em>Demander à Claude si ma réponse est bonne</em> et écris la note qu'il te donne dans la petite case <em>Ma note</em> (ton total s'affiche en haut, à côté du chrono). En bas de la page, <em>Calculer ma note finale</em> fait le bilan. À la fin, <em>Exporter mes réponses</em> et colle le texte dans la conversation.</p>
  <div class="toc"><div>''' + TOC + '''</div></div>
  <p class="note"><button id="resetall">Tout effacer et recommencer l'examen</button></p>
</div>

<p class="note">Formats acceptés dans les cases de nombres : décimal (<code>176</code>, <code>51,6</code>, <code>1,64e-8</code>), hexadécimal (<code>0xB0</code> ou <code>B0</code>) ou binaire (<code>0b1010</code>). Les cases de bits (Q9) et l'encodage de Q8 e) se tapent en 0 et 1.</p>

''' + '\n'.join(H) + '''

<h2 id="fin">Fin de l'examen</h2>
<div class="box exam"><strong>Bilan</strong>
<p>Pour chaque question ratée, clique sur son lien <em>Pour revoir cette matière</em>, relis seulement cette section, puis refais la question avec <em>Recommencer</em>. Reporte l'erreur dans la case « Mes erreurs à moi » de ta feuille de notes.</p>
<p id="bilan" class="note"></p>
</div>

</main>
<div id="toast"></div>
''' + SCRIPT + '''
</body>
</html>
'''
open(OUT, 'w', encoding='utf-8').write(PAGE)
print('écrit :', os.path.normpath(OUT), len(PAGE), 'caractères')
