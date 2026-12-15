"""Aides communes aux diaporamas d'introduction visuelle (ch. 3, 4, 5, 7, 8) d'ELE3400.
Construits uniquement à partir des notes de cours du professeur (dossier « documents prof »)."""
import os
import math
from diapo_commun import *  # noqa

TH = ['3. Transfo monophasé', '4. Triphasé équilibré', '5. Triphasé déséquilibré', '7. Machine asynchrone', '8. Transfos triphasés']
DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'résumés Diaporama')
NOTES = '../notes%20de%20cours/'
GRIS = '#5a6273'

CSS_INTRO = '''
.small b{color:#f6e3a8}
.card .formula{margin:6px 0}
.exam{font-size:13.5px;line-height:1.4}
.exam li{margin:1px 0}
.next a{color:#7ee787}
svg .lit{stroke:#f2cc60!important}
svg text.big{font-size:22px;font-weight:700}
.card.o{background:#2a1d10;border-color:#a8642a;border-left-color:#ffa657}.card.o .ct{color:#ffd8b0}
'''


def sub(t):
    return '<tspan baseline-shift="sub" font-size="11">%s</tspan>' % t


def sup(t):
    return '<tspan baseline-shift="super" font-size="11">%s</tspan>' % t


def line(x1, y1, x2, y2, col=GRIS, w=2.5, extra=''):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, col, w, extra)


def poly(pts, col=GRIS, w=2.5, extra=''):
    return '<polyline fill="none" points="%s" stroke="%s" stroke-width="%s"%s/>' % (' '.join('%.1f,%.1f' % p for p in pts), col, w, extra)


def zh(cx, cy, lab, col='#e3e6eb', w=64, h=24, fillc='#171a21', size=13):
    """Impédance horizontale (rectangle) centrée en (cx, cy)."""
    return ('<rect x="%.1f" y="%.1f" width="%s" height="%s" rx="4" fill="%s" stroke="%s" stroke-width="2"/>' % (cx - w / 2, cy - h / 2, w, h, fillc, col)
            + T(cx, cy - h / 2 - 6, lab, size, 'middle', fill=col))


def zv(cx, cy, lab, col='#e3e6eb', w=24, h=60, fillc='#171a21', size=13, right=True):
    """Impédance verticale centrée en (cx, cy) ; étiquette à droite (ou à gauche)."""
    return ('<rect x="%.1f" y="%.1f" width="%s" height="%s" rx="4" fill="%s" stroke="%s" stroke-width="2"/>' % (cx - w / 2, cy - h / 2, w, h, fillc, col)
            + T(cx + (w / 2 + 6 if right else -w / 2 - 6), cy + 5, lab, size, 'start' if right else 'end', fill=col))


def source(cx, cy, lab='', col='#e3e6eb', r=18, left=True):
    s = '<circle cx="%s" cy="%s" r="%s" fill="#171a21" stroke="%s" stroke-width="2"/>' % (cx, cy, r, col)
    s += '<path d="M%s,%s q%s,-%s %s,0 t%s,0" fill="none" stroke="%s" stroke-width="2"/>' % (cx - 10, cy, 5, 9, 10, 10, col)
    if lab:
        s += T(cx - r - 6 if left else cx + r + 6, cy + 5, lab, 14, 'end' if left else 'start', fill=col)
    return s


def node(x, y, col='#e3e6eb', r=4):
    return '<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>' % (x, y, r, col)


def term(x, y, col='#e3e6eb'):
    return '<circle cx="%.1f" cy="%.1f" r="5" fill="#0f1115" stroke="%s" stroke-width="2"/>' % (x, y, col)


def winding(x, y0, n, col, half=24, pitch=11, w=4):
    """Enroulement dessiné sur une colonne verticale de noyau centrée en x."""
    return ''.join(line(x - half, y0 + k * pitch, x + half, y0 + k * pitch + 6, col, w) for k in range(n))


def lab_txt(x, y, t, col='#e3e6eb', size=14, anchor='middle', cls=''):
    return T(x, y, t, size, anchor, cls, col)


def exam_card(items, titre='Ce que l\'examen demande (examen formatif)'):
    return card(titre, '<ul class="exam" style="margin:2px 0;padding-left:18px">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>', 'y')


def next_card(fichier, texte):
    return card('Ensuite', '<p class="small next">Ce diaporama est une introduction visuelle. La matière détaillée, les exercices et les simulateurs sont dans les '
                '<a href="%s%s">notes de cours</a> : %s</p>' % (NOTES, fichier, texte), 'g')


def deck(nom, titre, crumb, slides):
    ecrire(os.path.join(DOSSIER, nom), titre, crumb, slides, CSS_INTRO)
