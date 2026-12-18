#!/usr/bin/env python3
"""Construit « exercices/examen_formatif_final_corrige.html » : cahier d'examen formatif du prof, mise en page
d'origine en fond sombre, minuterie, pointage en direct et corrigé du prof (étape par étape) avec commentaires.
Sources : prof/*.pdf ; figures du prof extraites dans outils/figures_examen/. Contenu : contenu_examen_cahier.py ;
CSS et moteur : gabarit_examen_cahier.html. Lancer avec : python -X utf8"""
import base64
import html
import os
import re

from contenu_examen_cahier import contenu

ICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ICI, '..', 'exercices', 'examen_formatif_final_corrige.html')

# ------------------------------------------------------------------ mini TeX -> MathML
SYM = {'times': '×', 'cdot': '·', 'approx': '≈', 'Rightarrow': '⇒', 'angle': '∠', 'gg': '≫', 'lt': '&lt;', 'gt': '&gt;'}
LET = {'pi': 'π', 'Delta': 'Δ', 'varphi': 'φ', 'eta': 'η', 'beta': 'β', 'omega': 'ω', 'theta': 'θ', 'eps': 'ε', 'ell': 'ℓ', 'cos': 'cos', 'sin': 'sin'}
TOK = re.compile(r"\\[a-zA-Z]+|\d[\d~]*(?:\.\d+)?|\s+|.")


def mml(src, display=False):
    t = TOK.findall(src)
    pos = [0]

    def brut():
        assert t[pos[0]] == '{', src
        pos[0] += 1
        o = ''
        while t[pos[0]] != '}':
            o += t[pos[0]]
            pos[0] += 1
        pos[0] += 1
        return o

    def blancs():
        while pos[0] < len(t) and t[pos[0]].isspace():
            pos[0] += 1

    def groupe():
        blancs()
        if t[pos[0]] == '{':
            pos[0] += 1
            r = rang()
            assert t[pos[0]] == '}', src
            pos[0] += 1
            return r
        return atome(True)[0]

    def atome(debut):
        """renvoie (mathml, vrai si un « - » qui suit est un signe)"""
        x = t[pos[0]]
        pos[0] += 1
        if x[0] == '\\' and len(x) > 1:
            c = x[1:]
            if c == 'frac':
                a = groupe()
                return '<mfrac>%s%s</mfrac>' % (a, groupe()), False
            if c == 'sqrt':
                return '<msqrt>%s</msqrt>' % groupe(), False
            if c == 'b':
                return '<mrow class="ov">%s</mrow>' % groupe(), False
            if c == 'r':
                return '<mi mathvariant="normal">%s</mi>' % brut(), False
            if c == 'u':
                return '<mrow><mspace width="0.22em"/><mtext>%s</mtext></mrow>' % brut().replace('.', '·'), False
            if c == 'quad':
                return '<mspace width="1.6em"/>', True
            if c in LET:
                return '<mi>%s</mi>' % LET[c], False
            if c == 'angle':
                return '<mo lspace="0" rspace="0">∠</mo>', True
            return '<mo>%s</mo>' % SYM[c], True
        if x == '{':
            pos[0] -= 1
            return groupe(), False
        if x[0].isdigit():
            return '<mn>%s</mn>' % x.replace('~', '\u202f'), False
        if x.isalpha():
            return '<mi>%s</mi>' % x, False
        if x == '-':
            return ('<mo form="prefix" lspace="0" rspace="0">−</mo>' if debut else '<mo form="infix">−</mo>'), True
        if x == '°':
            return '<mtext>°</mtext>', False
        if x == '%':
            return '<mtext>\u202f%</mtext>', False
        if x == '|':
            return '<mo stretchy="false" lspace="0" rspace="0">|</mo>', False
        return '<mo>%s</mo>' % html.escape(x), x != ')'

    def rang():
        o, op = [], True
        while True:
            blancs()
            if pos[0] >= len(t) or t[pos[0]] == '}':
                break
            a, op = atome(op)
            sub, sup = '', ''
            while pos[0] < len(t) and t[pos[0]] in ('_', '^', "'"):
                k = t[pos[0]]
                pos[0] += 1
                if k == "'":
                    sup = '<mo>′</mo>'
                elif k == '_':
                    sub = groupe()
                else:
                    sup = groupe()
            if sub and sup:
                a = '<msubsup>%s%s%s</msubsup>' % (a, sub, sup)
            elif sub:
                a = '<msub>%s%s</msub>' % (a, sub)
            elif sup:
                a = '<msup>%s%s</msup>' % (a, sup)
            o.append(a)
        return '<mrow>%s</mrow>' % ''.join(o)

    r = rang()
    assert pos[0] == len(t), src
    return '<math%s>%s</math>' % (' display="block"' if display else '', r)


def tx(s):
    """texte avec $maths$ et **gras**"""
    s = re.sub(r'\$([^$]+)\$', lambda m: mml(m.group(1)), s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return re.sub(r' ([;:?!»%])', '\u00a0\\1', s).replace('« ', '«\u00a0')


# ------------------------------------------------------------------ champs du bandeau RÉSULTAT
def _in(kind, ans, w, unit='', tol='', cls='', lab=''):
    return ('<input class="a %s" type="text" autocomplete="off" spellcheck="false" data-k="%s" data-a="%s" data-w="%s" data-u="%s" data-t="%s" aria-label="%s">'
            % (cls, kind, ans, w, unit, tol, lab))


def _f(label, corps, unit=''):
    return '<span class="f"><span class="l">%s</span>%s%s<span class="gain"></span></span>' % (
        tx(label), corps, '<span class="u">%s</span>' % unit if unit else '')


def N(label, ans, unit, w, abs_=None):
    """nombre : tolérance relative 0.5 %, ou absolue si abs_ est donné"""
    tol = abs_ if abs_ is not None else max(abs(ans) * 0.005, 0.0005)
    return w, _f(label + ' =', _in('n', ans, w, unit, round(tol, 6), lab='réponse'), unit)


def PH(label, mod, ang, unit, w, ta=0.2):
    """phaseur module / angle, moitié des points chacun"""
    return w, _f(label + ' =', _in('n', mod, w / 2, unit, round(mod * 0.005, 6), lab='module') + '<span class="u">∠</span>'
                 + _in('g', ang, w / 2, '°', ta, 'ang', 'angle'), '° ' + unit)


def ANG(label, ang, w):
    return w, _f(label + ' =', _in('g', ang, w, '°', 0.2, 'ang', 'angle'), '°')


def TXT(label, ans, w):
    return w, _f(label + ' :', _in('t', ans, w, lab='dénomination'))


def CH(label, choix, ans, w):
    o = '<option value=""></option>' + ''.join('<option>%s</option>' % c for c in choix)
    return w, _f(label + ' :', '<select class="a" autocomplete="off" data-k="s" data-a="%s" data-w="%s" aria-label="choix">%s</select>' % (ans, w, o))


def JU(label, w):
    """partie à justifier : cochée par la personne elle-même"""
    return w, '<span class="f"><label class="ju"><input class="a" type="checkbox" autocomplete="off" data-k="c" data-w="%s"> %s</label><span class="gain"></span></span>' % (w, tx(label))


PAGE = [0]
TOTAL = 31


def feuille(corps, cls='', ident=''):
    PAGE[0] += 1
    return ('<section class="sheet %s"%s><div class="hd"><span>Matricule : <i></i></span><span>ELE3400 · Examen formatif</span><span>Nom : <i></i></span></div>\n'
            '%s\n<div class="ft">Page %d sur %d</div></section>\n' % (cls, ' id="%s"' % ident if ident else '', corps, PAGE[0], TOTAL))


def probleme(n, titre, chap, pts, minutes, enonce, cap, donnees, bareme):
    with open(os.path.join(ICI, 'figures_examen', 'p%d.png' % n), 'rb') as f:
        img = base64.b64encode(f.read()).decode()
    assert sum(b[1] for b in bareme) == pts
    c = '<div class="titre"><h2>PROBLÈME P%d · %s</h2><div>%s<span>%d points</span><span>durée conseillée %d min</span></div></div>' % (n, titre, chap, pts, minutes)
    c += ''.join('<p>%s</p>' % tx(p) for p in enonce)
    c += '<figure class="fig%d"><img alt="%s" src="data:image/png;base64,%s"><figcaption>Figure P%d : %s</figcaption></figure>' % (n, html.escape(cap), img, n, cap)
    c += '<div class="data">%s</div>' % ''.join('<div>%s</div>' % tx(d) for d in donnees)
    c += '<div class="bt">Barème du problème P%d</div><table class="bar">%s</table>' % (n, ''.join(
        '<tr><td><a href="#p%d%s">P%d.%s</a></td><td>%s</td><td>%d points</td></tr>' % (n, 'abcdef'[i], n, 'abcdef'[i], tx(b[0]), b[1]) for i, b in enumerate(bareme)))
    return feuille(c, 'pb', 'p%d' % n)


def question(code, pts, enonce, champs, repere, etapes, resultat):
    assert abs(sum(c[0] for c in champs) - pts) < 1e-9, (code, sum(c[0] for c in champs))
    n, l = code[1], code[3]
    st = []
    for e in etapes + [['R:' + resultat]]:
        h = ''
        for b in e:
            if b.startswith('$$'):
                h += '<div class="eq">%s</div>' % mml(b[2:], True)
            elif b.startswith('//'):
                h += '<div class="com"><b>Commentaire.</b> %s</div>' % tx(b[2:].strip())
            elif b.startswith('R:'):
                h += '<div class="rf"><b>RÉSULTAT</b>&nbsp; %s</div>' % tx(b[2:])
            else:
                h += '<p>%s</p>' % tx(b)
        st.append('<div class="st" hidden>%s</div>' % h)
    c = '<div class="q" data-q="%s" data-p="%s" data-max="%d">' % (code, n, pts)
    c += '<p class="en"><b>%s)</b> %s&ensp;[%d&nbsp;points]</p><div class="rl">Réponse · %s</div>' % (code, tx(enonce), pts, code)
    c += '<div class="rep"><textarea aria-label="Réponse %s" autocomplete="off" spellcheck="false"></textarea><div class="res"><b>RÉSULTAT</b><div class="ch">%s</div></div></div>' % (code, ''.join(x[1] for x in champs))
    c += ('<div class="note"><label>Points : <input class="pt" type="text" inputmode="decimal" autocomplete="off" aria-label="Points obtenus, %s"> / %d</label>'
          '<span class="mode"></span><button class="auto" hidden>Remettre en automatique</button>'
          '<span class="bc"><span>Corrigé</span><button class="nx">Première étape</button><button class="al">Tout afficher</button><button class="hi" disabled>Masquer</button></span></div>' % (code, pts))
    c += '<div class="cor" hidden><div class="rm">Repère aide-mémoire · %s</div><div class="cb">%s</div></div></div>' % (tx(repere), ''.join(st))
    return feuille(c, 'qs', 'p%s%s' % (n, l))


if __name__ == '__main__':
    corps = contenu(globals())
    for i in range(1, 5):
        corps += feuille('<p class="en"><b>FEUILLE SUPPLÉMENTAIRE %d</b> · indiquez clairement le numéro de la question</p><div class="rep" style="margin-top:8px"><textarea aria-label="Feuille supplémentaire %d" autocomplete="off" spellcheck="false"></textarea><div class="res"><b>RÉSULTAT</b></div></div>' % (i, i))
    assert PAGE[0] == TOTAL, PAGE
    assert corps.count('class="q"') == 22
    with open(os.path.join(ICI, 'gabarit_examen_cahier.html'), encoding='utf-8') as f:
        g = f.read()
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(g.replace('<!--CORPS-->', corps))
    print('ok', os.path.getsize(OUT))
