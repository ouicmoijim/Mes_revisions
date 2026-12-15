#!/usr/bin/env python3
"""Construit les documents d'exercices des ch. 7 et 8 dans exercices/.

Chaque document : 1. questions de compréhension (relier, choix multiple, ordre, classement, vrai/faux, petits calculs),
2. trois problèmes courts, 3. un problème de type examen (points, chrono, indice et solution par sous-question),
4. feuille de notes, 5. liste de contrôle, lexique.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doc_commun import *  # noqa

DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'exercices')
N3 = '../notes%20de%20cours/notes_ch3_transformateur_monophase.html'
N4 = '../notes%20de%20cours/notes_ch4_triphase_equilibre.html'
N5 = '../notes%20de%20cours/notes_ch5_triphase_desequilibre.html'
N7 = '../notes%20de%20cours/notes_ch7_machine_asynchrone.html'
N8 = '../notes%20de%20cours/notes_ch8_transformateurs_triphases.html'
EXAM = 'examen_formatif_final_corrige.html'


def T(x, y, t, size=13, anchor='middle', fill='#e3e6eb', weight=''):
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s" fill="%s"%s style="font-family:system-ui,sans-serif">%s</text>' % (
        x, y, size, anchor, fill, (' font-weight="%s"' % weight) if weight else '', t)


def coil(x, y, n=4, r=7, col='#e3e6eb', vertical=False):
    h = ''
    for i in range(n):
        if vertical:
            h += '<path d="M%d,%d a%d,%d 0 0,1 0,%d" fill="none" stroke="%s" stroke-width="2"/>' % (x, y + 2 * r * i, r, r, 2 * r, col)
        else:
            h += '<path d="M%d,%d a%d,%d 0 0,1 %d,0" fill="none" stroke="%s" stroke-width="2"/>' % (x + 2 * r * i, y, r, r, 2 * r, col)
    return h


def res(x, y, w=40, col='#e3e6eb', vertical=False):
    pts = []
    for i in range(7):
        o = 0 if i in (0, 6) else (6 if i % 2 else -6)
        pts.append('%s,%s' % ((x + o, y + w * i / 6) if vertical else (x + w * i / 6, y + o)))
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>' % (' '.join(pts), col)


W = 'stroke="#c9d1d9" stroke-width="2" fill="none"'


def sub(t):
    return '<tspan baseline-shift="sub" font-size="9">%s</tspan>' % t


def fig(svg, cap):
    return '<div class="fig">%s<div class="cap">%s</div></div>' % (svg, cap)


def revoir(liens):
    return '<div class="revoir"><b>Pour revoir cette matière :</b> ' + ' · '.join('<a href="%s" target="_blank">%s</a>' % (h, t) for t, h in liens) + '</div>'


def partie(lettre, pts, texte, hint, sol, fields, fb):
    """Sous-question d'un problème type examen."""
    return ('<div class="q">\n<h4>%s) <span style="color:var(--warn)">[%s points]</span></h4>\n%s\n<details class="hint"><summary>Indice</summary>%s</details>\n'
            '<details><summary>Solution</summary>%s</details>\n</div>\n%s' % (lettre, pts, texte, hint, sol, fillq('', fields, fb, 'Tes réponses ' + lettre)))


def checklist(prefix, items):
    return '<ul class="check">' + ''.join('<li><input type="checkbox" id="%s%d"><label for="%s%d">%s</label></li>' % (prefix, i, prefix, i, t) for i, t in enumerate(items)) + '</ul>'


def entete(titre, byline, intro, examen_txt, sections):
    nav = '<nav><strong>Sommaire</strong><ol>' + ''.join('<li><a href="#%s">%s</a></li>' % s for s in sections) + '</ol></nav>'
    return ('<h1>%s</h1>\n<div class="byline">%s</div>\n%s\n<div class="box key"><strong>Comment utiliser ce document</strong>%s</div>\n'
            '<div class="box tip"><strong>À l\'examen</strong>%s</div>\n%s\n' % (titre, byline, VTNOTE, intro, examen_txt, nav))


INTRO = ('Trois étapes, de la plus facile à la plus proche de l\'examen. <b>1. Compréhension</b> : relier, choix multiples, remettre dans l\'ordre, classer, vrai ou faux, petits calculs ; '
         'chaque bloc se corrige tout seul et affiche l\'explication de la démarche. <b>2. Problèmes courts</b> (5 à 10 min chacun) : essaie, puis ouvre l\'indice, puis la solution, '
         'et entre tes résultats dans les cases (point ou virgule, environ 1 % de tolérance). <b>3. Problème de type examen</b> : lance le chrono et fais-le d\'un bloc, comme le jour J. '
         'Tes réponses ne sont pas sauvegardées : « Recommencer toutes les questions » remet tout à zéro.')



def ch7():
    B = []
    FP = vt('FP', 'facteur de puissance P/S')
    B.append(entete('Exercices · Ch. 7 · Machine asynchrone',
                    'ELE3400 · Électrotechnique · Document autonome : tous les énoncés et schémas sont ici',
                    INTRO,
                    'Le chapitre 7 est dans l\'aide-mémoire et vaut un problème complet (25 points dans l\'examen formatif) : glissement, bilan de puissance, schéma équivalent, démarrage, V/f. '
                    'Les chiffres ci-dessous sont différents de ceux de l\'examen formatif, que tu peux faire ensuite dans <a href="' + EXAM + '#p4">le corrigé de l\'examen (problème 4)</a>.',
                    [('s1', 'Compréhension'), ('s2', 'Problèmes courts'), ('s3', 'Problème de type examen'), ('s4', 'Pour ta feuille de notes'), ('s5', 'Liste de contrôle'), ('lexique', 'Lexique')]))
    B.append(head_sec(1, 's1', 'Compréhension', 'vérifier les relations du glissement et du bilan de puissance, et les comportements au démarrage.',
                      'relier chaque grandeur à sa formule, remettre le bilan dans l\'ordre et prévoir l\'effet d\'une baisse de tension.', 2))
    B.append(match('Relie chaque grandeur à sa relation (p = nombre <b>total</b> de pôles).', [
        ('vitesse de synchronisme n<sub>s</sub>', '120 f/p'), ('glissement s', '(n<sub>s</sub> − n)/n<sub>s</sub>'), ('fréquence rotorique f<sub>r</sub>', 's f'),
        ('pertes Joule au rotor p<sub>jr</sub>', 's P<sub>tr</sub>'), ('puissance électromagnétique P<sub>em</sub>', '(1 − s) P<sub>tr</sub>'), ('couple électromagnétique T<sub>em</sub>', 'P<sub>tr</sub>/ω<sub>s</sub>'),
        ('pertes Joule au stator p<sub>js</sub>', '1.5 R<sub>LL</sub> I<sub>L</sub>²')],
        'Le glissement est la clé : il partage P<sub>tr</sub> entre pertes rotor (s) et mécanique (1 − s). Le couple se calcule soit P<sub>tr</sub>/ω<sub>s</sub>, soit P<sub>em</sub>/ω : c\'est la même valeur, car P<sub>em</sub> = (1 − s)P<sub>tr</sub> et ω = (1 − s)ω<sub>s</sub>.'))
    B.append(mcq('Comment inverse-t-on le sens de rotation d\'un moteur asynchrone triphasé ?', ['On inverse la polarité de la tension', 'On permute deux des trois phases d\'alimentation', 'On passe de l\'étoile au triangle', 'On réduit la fréquence'], 1,
                 'Permuter deux phases inverse la séquence (abc devient acb) : le champ tourne dans l\'autre sens, et le rotor le suit.', first=True))
    B.append(mcq('La tension du réseau baisse de 10 %. Que devient le couple de démarrage ?', ['Il baisse de 10 %', 'Il baisse d\'environ 19 % (× 0.81)', 'Il ne change pas', 'Il augmente'], 1,
                 'Le courant de démarrage est proportionnel à V et le couple à I², donc à V² : 0.9² = 0.81. Un réseau faible peut empêcher un démarrage en charge.'))
    B.append(mcq('Démarrage étoile-triangle d\'un moteur prévu pour fonctionner en triangle : courant de ligne et couple au démarrage sont…', ['divisés par √3', 'divisés par 3', 'multipliés par 3', 'inchangés'], 1,
                 'En étoile, chaque enroulement voit V<sub>L</sub>/√3 : son courant est divisé par √3 ; et le courant de ligne en triangle valait √3 fois le courant d\'enroulement. Au total le courant de ligne est divisé par 3, et le couple (∝ V²) aussi.'))
    B.append(mcq('La charge mécanique d\'un moteur asynchrone augmente (zone de fonctionnement normale). Lesquelles de ces grandeurs augmentent ? (plusieurs réponses)', ['Le glissement', 'La vitesse', 'Le courant absorbé', 'La fréquence rotorique', 'La vitesse de synchronisme'], [0, 2, 3],
                 'Plus de couple demandé ⇒ le rotor ralentit un peu ⇒ s augmente ⇒ courants rotoriques et f<sub>r</sub> = s f augmentent ⇒ le stator absorbe plus. n<sub>s</sub> ne dépend que de f et du nombre de pôles.', multi=True))
    B.append(order('Remets dans l\'ordre le bilan de puissance, de la prise au bout de l\'arbre.', [
        'P<sub>a</sub> = √3 V<sub>L</sub> I<sub>L</sub> FP', 'retirer p<sub>js</sub> (cuivre du stator)', 'retirer p<sub>fer</sub> (fer du stator) → P<sub>tr</sub>', 'retirer p<sub>jr</sub> = s P<sub>tr</sub> → P<sub>em</sub>', 'retirer p<sub>méc</sub> → P<sub>u</sub>'],
        'Tout ce qui se perd dans le stator est retiré avant l\'entrefer ; ce qui traverse l\'entrefer est P<sub>tr</sub>. Les pertes fer du rotor sont négligées (f<sub>r</sub> très basse).', ['retirer p<sub>jr</sub> = s P<sub>a</sub>']))
    B.append(sort('Classe chaque perte selon l\'endroit où elle se produit.', ['Stator', 'Rotor', 'Arbre et paliers'], [
        ('p<sub>js</sub> = 3 R<sub>1</sub> I<sub>1</sub>²', 0), ('p<sub>fer</sub> (hystérésis et courants de Foucault à 60 Hz)', 0), ('p<sub>jr</sub> = s P<sub>tr</sub>', 1), ('frottements des roulements', 2), ('ventilation', 2)],
        'Les pertes fer sont attribuées au stator, car le rotor est traversé par un champ à la fréquence f<sub>r</sub> = s f, de l\'ordre du hertz. Frottements et ventilation forment les pertes mécaniques.'))
    B.append(grid('Vrai ou faux ?', ['Vrai', 'Faux'], [
        ('Un moteur asynchrone ne peut jamais tourner exactement à la vitesse de synchronisme en moteur.', 0),
        ('Au démarrage, le glissement vaut 1.', 0),
        ('Doubler la fréquence à tension constante garde le flux constant.', 1),
        ('Avec une commande V/f constante, la courbe couple-vitesse se décale sans changer de forme (environ).', 0),
        ('Le couple maximal dépend de R<sub>2</sub>\', mais le glissement auquel il se produit n\'en dépend pas.', 1)],
        'À n = n<sub>s</sub>, il n\'y aurait plus de courant induit, donc plus de couple. Le flux est proportionnel à V/f : il faut changer V et f ensemble. C\'est l\'inverse pour R<sub>2</sub>\' : T<sub>max</sub> n\'en dépend pas, mais s<sub>max</sub> lui est proportionnel (rotor à résistance élevée = couple max au démarrage).'))
    B.append(fillq('Petits calculs (60 Hz).', [
        ('n<sub>s</sub> d\'un moteur à 8 pôles (tr/min)', '900', 0.001), ('glissement si n = 873 tr/min', '0.03', 0.01), ('f<sub>r</sub> (Hz) à ce point', '1.8', 0.01), ('ω<sub>s</sub> (rad/s) de ce moteur', '94.248', 0.003)],
        'n<sub>s</sub> = 120 × 60/8 = 900 tr/min ; s = 27/900 = 0.030 ; f<sub>r</sub> = 0.03 × 60 = 1.8 Hz ; ω<sub>s</sub> = 2π × 900/60 = 94.25 rad/s.'))
    B.append(revoir([('Notes 7 · glissement', N7 + '#s2'), ('Notes 7 · bilan', N7 + '#s3'), ('Notes 7 · démarrage', N7 + '#s5'), ('Notes 7 · V/f', N7 + '#s6')]))

    B.append(head_sec(2, 's2', 'Problèmes courts', 'faire chaque morceau du problème d\'examen séparément.', 'résoudre chaque problème en moins de 8 minutes.', 3))
    B.append(probleme('Problème court 1 · Lecture de plaque (4 min)',
        '<p>Plaque d\'un moteur : 460 V, 60 Hz, 1 755 tr/min. Calcule a) le nombre de pôles, b) la vitesse de synchronisme, c) le glissement nominal, d) la fréquence des courants rotoriques.</p>',
        'La vitesse nominale est juste sous une vitesse de synchronisme possible (3 600, 1 800, 1 200, 900 tr/min à 60 Hz).',
        '<span class="eq">a-b) 1 755 tr/min est juste sous 1 800 tr/min → n<sub>s</sub> = 1 800 tr/min, p = 120 × 60/1 800 = 4 pôles\nc) s = (1 800 − 1 755)/1 800 = 0.025\nd) f<sub>r</sub> = 0.025 × 60 = 1.5 Hz</span>',
        [('a) nombre de pôles', '4', 0.001), ('b) n<sub>s</sub> (tr/min)', '1800', 0.001), ('c) s', '0.025', 0.01), ('d) f<sub>r</sub> (Hz)', '1.5', 0.01)],
        'Le glissement nominal d\'un moteur industriel est de 1 à 5 % : la vitesse de synchronisme est donc la valeur possible juste au-dessus de la vitesse de plaque.', 4))
    B.append(probleme('Problème court 2 · Du glissement au couple (7 min)',
        '<p>Un moteur à 6 pôles, 60 Hz, reçoit P<sub>tr</sub> = 18 kW à travers l\'entrefer avec un glissement de 4 %. Ses pertes mécaniques valent 250 W. Calcule a) p<sub>jr</sub>, b) P<sub>em</sub>, c) P<sub>u</sub>, d) T<sub>em</sub>, e) la vitesse, f) T<sub>u</sub>.</p>',
        'p<sub>jr</sub> = s P<sub>tr</sub> ; T<sub>em</sub> = P<sub>tr</sub>/ω<sub>s</sub> ; T<sub>u</sub> = P<sub>u</sub>/ω.',
        '<span class="eq">a) p<sub>jr</sub> = 0.04 × 18 000 = 720 W\nb) P<sub>em</sub> = 18 000 − 720 = 17 280 W\nc) P<sub>u</sub> = 17 280 − 250 = 17 030 W\nd) ω<sub>s</sub> = 2π × 1 200/60 = 125.66 rad/s → T<sub>em</sub> = 18 000/125.66 = 143.24 N·m\ne) n = 1 200 × (1 − 0.04) = 1 152 tr/min\nf) ω = 120.64 rad/s → T<sub>u</sub> = 17 030/120.64 = 141.17 N·m</span>',
        [('a) p<sub>jr</sub> (W)', '720', 0.01), ('b) P<sub>em</sub> (W)', '17280', 0.005), ('c) P<sub>u</sub> (W)', '17030', 0.005), ('d) T<sub>em</sub> (N·m)', '143.24', 0.005), ('e) n (tr/min)', '1152', 0.002), ('f) T<sub>u</sub> (N·m)', '141.17', 0.005)],
        'T<sub>em</sub> se calcule avec la vitesse du <b>champ</b> (P<sub>tr</sub> traverse l\'entrefer à ω<sub>s</sub>), T<sub>u</sub> avec la vitesse du <b>rotor</b>. La petite différence entre les deux couples correspond aux pertes mécaniques.', 7))
    B.append(probleme('Problème court 3 · Trois façons de démarrer (6 min)',
        '<p>Un moteur couplé en triangle a un courant nominal de 30 A. En démarrage direct, I<sub>d</sub> = 6 I<sub>n</sub> et T<sub>d</sub> = 1.8 T<sub>n</sub>. Calcule le courant de ligne au démarrage et le couple de démarrage (en multiple de T<sub>n</sub>) a) en démarrage étoile-triangle, b) avec un autotransformateur réglé à 70 % de la tension (courant de ligne côté réseau), c) en direct, mais avec un réseau tombé à 90 % de sa tension.</p>',
        'Étoile-triangle : ÷ 3 pour le courant de ligne et le couple. Autotransformateur de rapport k : × k² pour le courant réseau et le couple. Tension réduite seule : courant × k, couple × k².',
        '<span class="eq">a) I<sub>d</sub> = 180/3 = 60 A · T<sub>d</sub> = 1.8/3 = 0.60 T<sub>n</sub>\nb) I<sub>réseau</sub> = 180 × 0.7² = 88.2 A · T<sub>d</sub> = 1.8 × 0.49 = 0.882 T<sub>n</sub>\nc) I<sub>d</sub> = 180 × 0.9 = 162 A · T<sub>d</sub> = 1.8 × 0.81 = 1.458 T<sub>n</sub></span>',
        [('a) I<sub>d</sub> (A)', '60', 0.01), ('a) T<sub>d</sub>/T<sub>n</sub>', '0.6', 0.01), ('b) I<sub>réseau</sub> (A)', '88.2', 0.01), ('b) T<sub>d</sub>/T<sub>n</sub>', '0.882', 0.01), ('c) I<sub>d</sub> (A)', '162', 0.01), ('c) T<sub>d</sub>/T<sub>n</sub>', '1.458', 0.01)],
        'Le couple suit toujours le carré de la tension aux bornes des enroulements. L\'autotransformateur réduit en plus le courant côté réseau par k (rapport de transformation), d\'où k² au total. Avec 0.6 T<sub>n</sub>, l\'étoile-triangle ne convient qu\'à une charge qui démarre à vide ou presque (ventilateur, pompe).', 6))
    B.append(revoir([('Notes 7 · glissement et plaque', N7 + '#s2'), ('Notes 7 · bilan', N7 + '#s3'), ('Notes 7 · démarrage', N7 + '#s5')]))

    f = '<svg viewBox="0 0 640 230" width="640">'
    f += '<path d="M40,50 H300 M360,50 H420 M500,50 H560 V85 M560,155 V190 H40" %s/>' % W
    f += '<circle cx="40" cy="50" r="4" fill="#e3e6eb"/><circle cx="40" cy="190" r="4" fill="#e3e6eb"/>' + T(28, 125, 'V̄' + sub('φ'), 15, 'end')
    f += '<path d="M130,50 V95 M130,151 V190" %s/>' % W + coil(130, 95, 4, 7, '#d2a8ff', True) + T(148, 125, 'jX' + sub('m') + ' = j30 Ω', 12, 'start', '#d2a8ff')
    f += res(305, 50, 50, '#f2cc60') + T(330, 34, 'R' + sub('1') + ' = 0.30 Ω', 12, fill='#f2cc60')
    f += coil(420, 50, 5, 8, '#6cb6ff') + T(460, 34, 'jX' + sub('éq') + ' = j1.6 Ω', 12, fill='#6cb6ff')
    f += res(560, 85, 70, '#7ee787', True) + T(578, 125, 'R' + sub('2') + '\'/s', 13, 'start', '#7ee787') + T(578, 143, '(0.25 Ω/s)', 11, 'start', '#9aa4b2')
    f += T(70, 40, 'Ī' + sub('L') + ' →', 12, fill='#ff8b80') + T(220, 40, 'Ī' + sub('2') + '\' →', 12, fill='#ff8b80') + T(150, 210, 'Ī' + sub('m') + ' ↓', 12, fill='#ff8b80')
    f += '</svg>'
    B.append(head_sec(3, 's3', 'Problème de type examen', 'faire un problème complet de machine asynchrone d\'un bloc, en 35 minutes.', 'utiliser le schéma équivalent pour trouver courant, FP, bilan, couples et démarrage.', 4))
    B.append('<div class="q"><h4>Question no 1 (25 points, maximum 35 minutes)</h4><div class="timer" data-min="35"></div>'
             '<p>Un moteur asynchrone triphasé à cage entraîne un convoyeur. Plaque : 460 V, 60 Hz, 4 pôles, couplage étoile. Au point de fonctionnement étudié, il tourne à <b>1 746 tr/min</b>. '
             'On utilise le schéma équivalent par phase en L de la Figure 2 (branche de magnétisation aux bornes). Les pertes fer, p<sub>fer</sub> = 350 W, et les pertes mécaniques, p<sub>méc</sub> = 200 W, ne figurent pas dans le schéma : on les compte à part.</p>'
             + fig(f, 'Figure 2 : schéma équivalent par phase (étoile).') +
             '<table class="bareme"><tr><td>a) Glissement, tension de phase, R<sub>2</sub>\'/s</td><td>3 points</td></tr><tr><td>b) Courants Ī<sub>2</sub>\', Ī<sub>m</sub>, Ī<sub>L</sub> et ' + FP + '</td><td>7 points</td></tr>'
             '<tr><td>c) Bilan : P<sub>tr</sub>, p<sub>js</sub>, P<sub>a</sub>, P<sub>u</sub>, η</td><td>7 points</td></tr><tr><td>d) Couples électromagnétique et utile</td><td>3 points</td></tr><tr><td>e) Démarrage direct</td><td>5 points</td></tr></table></div>')
    B.append(partie('a', 3, '<p>Calcule le glissement s, la tension de phase V<sub>φ</sub> et la résistance R<sub>2</sub>\'/s.</p>', 'Couplage étoile : V<sub>φ</sub> = V<sub>L</sub>/√3.',
        '<span class="eq">n<sub>s</sub> = 120 × 60/4 = 1 800 tr/min → s = (1 800 − 1 746)/1 800 = 0.030\nV<sub>φ</sub> = 460/√3 = 265.581 V\nR<sub>2</sub>\'/s = 0.25/0.03 = 8.333 Ω</span>',
        [('s', '0.03', 0.01), ('V<sub>φ</sub> (V)', '265.581', 0.002), ('R<sub>2</sub>\'/s (Ω)', '8.333', 0.005)],
        'Au point nominal, R<sub>2</sub>\'/s est grande (8.3 Ω) devant R<sub>1</sub> et X<sub>éq</sub> : le courant rotorique est presque en phase avec la tension.'))
    B.append(partie('b', 7, '<p>Calcule le courant rotorique ramené Ī<sub>2</sub>\' (module et angle), le courant magnétisant Ī<sub>m</sub>, le courant de ligne Ī<sub>L</sub> et le facteur de puissance.</p>',
        'Branche série : R<sub>1</sub> + R<sub>2</sub>\'/s + jX<sub>éq</sub>. Ī<sub>m</sub> = V̄<sub>φ</sub>/jX<sub>m</sub> est en retard de 90°. Additionne en rectangulaire.',
        '<span class="eq">Z̄ = 0.30 + 8.333 + j1.6 = 8.633 + j1.6 = 8.780∠10.50° Ω\nĪ<sub>2</sub>\' = 265.581/8.780∠10.50° = 30.247∠−10.50° A = 29.741 − j5.512\nĪ<sub>m</sub> = 265.581/j30 = 8.853∠−90° A = −j8.853\nĪ<sub>L</sub> = 29.741 − j14.365 = 33.028∠−25.78° A\nFP = cos 25.78° = 0.900 AR</span>',
        [('|I<sub>2</sub>\'| (A)', '30.247', 0.005), ('angle de Ī<sub>2</sub>\' (°)', '-10.50', 0.05), ('|I<sub>m</sub>| (A)', '8.853', 0.005), ('|I<sub>L</sub>| (A)', '33.028', 0.005), ('FP', '0.900', 0.005)],
        'Le courant magnétisant, en quadrature, est ce qui dégrade le FP d\'un moteur asynchrone (surtout à faible charge, où I<sub>2</sub>\' est petit). Piège classique : additionner les modules (30.2 + 8.9 = 39.1 A) au lieu des phaseurs.'))
    B.append(partie('c', 7, '<p>Calcule la puissance transmise P<sub>tr</sub>, les pertes Joule au stator p<sub>js</sub>, la puissance absorbée P<sub>a</sub>, la puissance utile P<sub>u</sub> et le rendement η.</p>',
        'P<sub>tr</sub> = 3 I<sub>2</sub>\'² R<sub>2</sub>\'/s. Dans le modèle en L, R<sub>1</sub> est parcourue par I<sub>2</sub>\'. P<sub>a</sub> = P<sub>tr</sub> + p<sub>js</sub> + p<sub>fer</sub>.',
        '<span class="eq">P<sub>tr</sub> = 3 × 30.247² × 8.333 = 22 872 W\np<sub>js</sub> = 3 × 0.30 × 30.247² = 823.4 W\nP<sub>a</sub> = 22 872 + 823.4 + 350 = 24 046 W\n   (contrôle : 3 V<sub>φ</sub> I<sub>L</sub> cos φ = 23 696 W, plus p<sub>fer</sub> = 350 W → 24 046 W ✓)\np<sub>jr</sub> = 0.03 × 22 872 = 686.2 W → P<sub>em</sub> = 22 186 W\nP<sub>u</sub> = 22 186 − 200 = 21 986 W\nη = 21 986/24 046 = 91.43 %</span>',
        [('P<sub>tr</sub> (W)', '22872', 0.005), ('p<sub>js</sub> (W)', '823.4', 0.01), ('P<sub>a</sub> (W)', '24046', 0.005), ('P<sub>u</sub> (W)', '21986', 0.005), ('η (%)', '91.43', 0.003)],
        'Toute la puissance absorbée par R<sub>2</sub>\'/s est la puissance transmise. Comme le schéma ne contient pas de résistance de pertes fer, la puissance électrique calculée avec Ī<sub>L</sub> ne les inclut pas : il faut les ajouter pour avoir P<sub>a</sub>.'))
    B.append(partie('d', 3, '<p>Calcule le couple électromagnétique T<sub>em</sub> et le couple utile T<sub>u</sub>.</p>', 'T<sub>em</sub> = P<sub>tr</sub>/ω<sub>s</sub> ; T<sub>u</sub> = P<sub>u</sub>/ω.',
        '<span class="eq">ω<sub>s</sub> = 2π × 1 800/60 = 188.496 rad/s → T<sub>em</sub> = 22 872/188.496 = 121.34 N·m\nω = 2π × 1 746/60 = 182.841 rad/s → T<sub>u</sub> = 21 986/182.841 = 120.25 N·m</span>',
        [('T<sub>em</sub> (N·m)', '121.34', 0.005), ('T<sub>u</sub> (N·m)', '120.25', 0.005)],
        'Vérifie que T<sub>em</sub> = P<sub>em</sub>/ω donne la même chose : 22 186/182.841 = 121.34 N·m. L\'écart T<sub>em</sub> − T<sub>u</sub> est le couple des pertes mécaniques.'))
    B.append(partie('e', 5, '<p>Démarrage direct sous 460 V. En négligeant la branche de magnétisation, calcule le courant de démarrage, son rapport au courant de la question b, et le couple de démarrage. Le convoyeur demande 110 N·m dès l\'arrêt : le moteur démarre-t-il ?</p>',
        's = 1 : la branche série devient R<sub>1</sub> + R<sub>2</sub>\' + jX<sub>éq</sub>. T<sub>d</sub> = 3 I<sub>d</sub>² R<sub>2</sub>\'/ω<sub>s</sub>.',
        '<span class="eq">Z̄<sub>d</sub> = 0.55 + j1.6 → |Z<sub>d</sub>| = 1.692 Ω (X<sub>m</sub> = 30 Ω est 18 fois plus grand : on la néglige)\nI<sub>d</sub> = 265.581/1.692 = 156.97 A → I<sub>d</sub>/I<sub>L</sub> = 156.97/33.028 = 4.75\nT<sub>d</sub> = 3 × 156.97² × 0.25/188.496 = 98.04 N·m</span>'
        '<p><b>Non</b> : T<sub>d</sub> = 98 N·m &lt; 110 N·m demandés par le convoyeur. Le rotor ne décolle pas, le moteur reste bloqué à 157 A et chauffe. Il faudrait un rotor plus résistif (double cage) ou un démarreur électronique qui garde V/f constant.</p>',
        [('|Z<sub>d</sub>| (Ω)', '1.692', 0.005), ('I<sub>d</sub> (A)', '156.97', 0.005), ('I<sub>d</sub>/I<sub>L</sub>', '4.75', 0.01), ('T<sub>d</sub> (N·m)', '98.04', 0.005)],
        'Au démarrage, la petite résistance R<sub>2</sub>\' (au lieu de R<sub>2</sub>\'/s) laisse passer un fort courant, mais ce courant est surtout réactif : il produit peu de couple. Comparer T<sub>d</sub> au couple résistant de la charge à l\'arrêt est la question qui revient à l\'examen.'))
    B.append(revoir([('Notes 7 · schéma équivalent', N7 + '#s4'), ('Notes 7 · problème type examen', N7 + '#s8'), ('Notes 7 · démarrage', N7 + '#s5'), ('Examen formatif P4', EXAM + '#p4')]))

    B.append('<h2 id="s4">4. Pour ta feuille de notes</h2><p class="goal"><strong>But :</strong> les relations clés (elles sont aussi dans l\'aide-mémoire : vérifie que tu sais où).</p>'
             '<pre><code>ns = 120 f/p (p total)     s = (ns − n)/ns     fr = s f     ωs = 2π ns/60\nPa = √3 VL IL FP     pjs = 1.5 RLL IL²     Ptr = Pa − pjs − pfer\npjr = s Ptr     Pem = (1 − s) Ptr     Pu = Pem − pméc     Tem = Ptr/ωs     Tu = Pu/ω\nschéma en L : I2\' = Vφ/(R1 + R2\'/s + jXéq)   Im = Vφ/jXm   IL = I2\' + Im   Ptr = 3 I2\'² R2\'/s\ndémarrage : T, Id ∝ V² et V     Y-Δ : ÷ 3     autotransfo k : × k²     V/f constant : ns − n constant</code></pre>')
    B.append('<h2 id="s5">5. Liste de contrôle</h2><p class="goal"><strong>But :</strong> coche ce que tu maîtrises ; ce qui reste décoché est à revoir.</p>' + checklist('c7', [
        'Je trouve n<sub>s</sub>, s et f<sub>r</sub> à partir de la plaque.', 'Je fais le bilan de puissance complet dans le bon ordre.', 'Je calcule I<sub>L</sub> et le FP avec le schéma en L (somme de phaseurs).',
        'Je distingue T<sub>em</sub> = P<sub>tr</sub>/ω<sub>s</sub> et T<sub>u</sub> = P<sub>u</sub>/ω.', 'Je calcule I<sub>d</sub> et T<sub>d</sub> et je compare au couple de la charge.', 'Je calcule l\'effet d\'un démarrage étoile-triangle, d\'un autotransformateur et d\'une commande V/f.']))
    B.append(lexique([('FP', 'facteur de puissance'), ('n<sub>s</sub>, ω<sub>s</sub>', 'vitesse de synchronisme en tr/min, en rad/s'), ('s', 'glissement'), ('f<sub>r</sub>', 'fréquence des courants rotoriques'),
                      ('P<sub>tr</sub>', 'puissance transmise au rotor par l\'entrefer'), ('P<sub>em</sub>', 'puissance électromagnétique (convertie en mécanique)'), ('p<sub>js</sub>, p<sub>jr</sub>', 'pertes Joule stator, rotor'),
                      ('R<sub>LL</sub>', 'résistance mesurée entre deux bornes du stator'), ('X<sub>m</sub>', 'réactance magnétisante'), ('V/f', 'commande à rapport tension sur fréquence constant')],
                     [('cage', 'rotor fait de barres court-circuitées par deux anneaux'), ('modèle en L', 'schéma équivalent où la branche de magnétisation est placée aux bornes')]))
    ecrire(os.path.join(DOSSIER, 'exercices_ch7_machine_asynchrone.html'),
           page('ELE3400 – Exercices ch. 7 : machine asynchrone', 'Exercices ch. 7', '\n'.join(B), 'ele3400-ex7'))


# ============================================================================ CH. 8
def ch8():
    B = []
    B.append(entete('Exercices · Ch. 8 · Transformateurs triphasés',
                    'ELE3400 · Électrotechnique · Document autonome : tous les énoncés et schémas sont ici',
                    INTRO,
                    'Le chapitre 8 est dans l\'aide-mémoire et apparaît deux fois dans l\'examen formatif : un problème d\'installation (banc + ligne + charges, 25 points) et un problème d\'indice horaire (10 points). '
                    'Pour la méthode de l\'indice horaire : V̄<sub>AB</sub> à 0°, h = (θ<sub>AB</sub> − θ<sub>ab</sub>)/30°. Fais ensuite <a href="' + EXAM + '#p1">les problèmes 1 et 5 de l\'examen formatif</a>.',
                    [('s1', 'Compréhension'), ('s2', 'Problèmes courts'), ('s3', 'Problème de type examen'), ('s4', 'Pour ta feuille de notes'), ('s5', 'Liste de contrôle'), ('lexique', 'Lexique')]))
    B.append(head_sec(1, 's1', 'Compréhension', 'lire une désignation, passer d\'un rapport à l\'autre et trouver un indice horaire.',
                      'décoder « Dyn11 », calculer m<sub>g</sub> à partir de m, et trouver h à partir des angles.', 2))
    B.append(match('Relie chaque morceau de la désignation à son sens.', [
        ('D (majuscule)', 'enroulements HT en triangle'), ('Y (majuscule)', 'enroulements HT en étoile'), ('d (minuscule)', 'enroulements BT en triangle'),
        ('y (minuscule)', 'enroulements BT en étoile'), ('n', 'neutre BT sorti (4 fils)'), ('z', 'enroulements BT en zigzag'), ('le chiffre (ex. 11)', 'retard de la BT sur la HT, en multiples de 30°')],
        'Majuscule = côté HT, minuscule = côté BT. Le chiffre est l\'indice horaire : la BT est en retard de h × 30° sur la HT (h = 11 : retard de 330°, soit 30° d\'avance).'))
    B.append(mcq('Transformateur Yd : chaque colonne a un rapport de spires m = N<sub>1</sub>/N<sub>2</sub>. Le rapport des tensions de ligne m<sub>g</sub> = V<sub>L1</sub>/V<sub>L2</sub> vaut :', ['m', '√3 m', 'm/√3', '3 m'], 1,
                 'HT en étoile : V<sub>L1</sub> = √3 V<sub>enr,1</sub>. BT en triangle : V<sub>L2</sub> = V<sub>enr,2</sub>. Donc m<sub>g</sub> = √3 m. Pour un Dy, c\'est l\'inverse : m<sub>g</sub> = m/√3. Yy et Dd : m<sub>g</sub> = m.', first=True))
    B.append(mcq('Quels couplages donnent forcément un indice horaire <b>impair</b> ? (plusieurs réponses)', ['Yy', 'Dd', 'Yd', 'Dy', 'Dz'], [2, 3],
                 'Passer d\'une étoile à un triangle introduit un décalage de 30° : Yd et Dy ont un indice impair (1, 5, 7, 11). Yy, Dd et Dz ont un indice pair (0, 2, 4, 6…).', multi=True))
    B.append(mcq('Banc de trois transformateurs monophasés de 50 kVA chacun. La puissance assignée du banc est :', ['50 kVA', '86.6 kVA', '150 kVA', 'Cela dépend du couplage'], 2,
                 'La puissance d\'un banc est toujours la somme des trois unités, quel que soit le couplage. Le couplage change les tensions et courants de ligne, pas la puissance.'))
    B.append(order('Remets dans l\'ordre la méthode pour trouver l\'indice horaire sur un schéma d\'enroulements.', [
        'Placer V̄<sub>AB</sub> à 0° et en déduire les angles des tensions HT (simples ou composées)',
        'Choisir une colonne et lire la tension de son enroulement HT, comptée depuis la borne marquée',
        'L\'enroulement BT de la même colonne a une tension en phase : en déduire l\'angle de V̄<sub>ab</sub>',
        'Calculer h = (θ<sub>AB</sub> − θ<sub>ab</sub>)/30°, ramener entre 0 et 11 et vérifier la parité'],
        'On ne compare jamais directement des tensions de natures différentes : on passe par une colonne, où les deux enroulements sont en phase, puis on revient aux tensions de ligne.'))
    B.append(sort('Classe chaque désignation selon la parité de son indice (vérifie qu\'elle est possible).', ['Indice pair', 'Indice impair'], [
        ('Yy0', 0), ('Dyn11', 1), ('Yd1', 1), ('Dd6', 0), ('Dyn5', 1), ('Yzn11', 1)],
        'Yy et Dd : pair. Yd, Dy et Yz : impair. Le zigzag côté BT avec une étoile côté HT décale aussi de 30°, d\'où Yzn11.'))
    B.append(grid('Vrai ou faux ?', ['Vrai', 'Faux'], [
        ('Un Dyn permet d\'alimenter des charges monophasées entre phase et neutre côté BT.', 0),
        ('Pour un même transformateur, les courants de ligne HT et BT sont dans le rapport m (par colonne).', 1),
        ('Deux transformateurs ne peuvent être mis en parallèle que s\'ils ont le même indice horaire (et les mêmes tensions).', 0),
        ('Les pertes à vide d\'un banc sont trois fois celles d\'une unité.', 0),
        ('Dans un Dy, le courant dans un enroulement HT est égal au courant de ligne HT.', 1)],
        'Les courants de <b>ligne</b> sont dans le rapport m<sub>g</sub> (S = √3 V<sub>L1</sub> I<sub>L1</sub> = √3 V<sub>L2</sub> I<sub>L2</sub>). Dans un triangle, le courant d\'enroulement est I<sub>L</sub>/√3. Indices différents en parallèle : courants de circulation énormes.'))
    B.append(fillq('Indice horaire à partir des angles (V̄<sub>AB</sub> à 0°). Entre h.', [
        ('θ<sub>ab</sub> = −30°', '1', 0.001), ('θ<sub>ab</sub> = +30°', '11', 0.001), ('θ<sub>ab</sub> = −150°', '5', 0.001), ('θ<sub>ab</sub> = 180°', '6', 0.001), ('θ<sub>ab</sub> = −210° (ou +150°)', '7', 0.001)],
        'h = (0 − θ<sub>ab</sub>)/30°, ramené entre 0 et 11 : 30/30 = 1 ; −30/30 = −1 → 11 ; 150/30 = 5 ; −180/30 = −6 → 6 ; 210/30 = 7.'))
    B.append(revoir([('Notes 8 · désignation', N8 + '#s2'), ('Notes 8 · m et m<sub>g</sub>', N8 + '#s2'), ('Notes 8 · indice horaire', N8 + '#s4'), ('Notes 8 · méthode', N8 + '#s5')]))

    # ---- problèmes courts
    B.append(head_sec(2, 's2', 'Problèmes courts', 'calculer rapports, courants et tensions BT avec le bon facteur √3.', 'résoudre chaque problème en moins de 8 minutes.', 3))
    B.append(probleme('Problème court 1 · Rapports et courants d\'un Yd (6 min)',
        '<p>Un transformateur triphasé Yd1 de 1 MVA abaisse 34.5 kV à 4.16 kV (tensions de ligne). Calcule a) la tension d\'un enroulement HT, b) le rapport par colonne m, c) le rapport global m<sub>g</sub>, d) les courants de ligne assignés HT et BT, e) le courant dans un enroulement BT.</p>',
        'Étoile : V<sub>enr</sub> = V<sub>L</sub>/√3 et I<sub>enr</sub> = I<sub>L</sub>. Triangle : V<sub>enr</sub> = V<sub>L</sub> et I<sub>enr</sub> = I<sub>L</sub>/√3.',
        '<span class="eq">a) V<sub>enr,1</sub> = 34 500/√3 = 19 918.6 V\nb) m = 19 918.6/4 160 = 4.788\nc) m<sub>g</sub> = 34 500/4 160 = 8.293 = √3 m\nd) I<sub>L1</sub> = 10⁶/(√3 × 34 500) = 16.735 A · I<sub>L2</sub> = 10⁶/(√3 × 4 160) = 138.79 A\ne) I<sub>enr,2</sub> = 138.79/√3 = 80.13 A</span>',
        [('a) V<sub>enr,1</sub> (V)', '19918.6', 0.002), ('b) m', '4.788', 0.003), ('c) m<sub>g</sub>', '8.293', 0.003), ('d) I<sub>L1</sub> (A)', '16.735', 0.005), ('d) I<sub>L2</sub> (A)', '138.79', 0.005), ('e) I<sub>enr,2</sub> (A)', '80.13', 0.005)],
        'Contrôle par colonne : m × I<sub>enr,1</sub> = 4.788 × 16.735 = 80.13 A = I<sub>enr,2</sub>. Les ampères-tours s\'équilibrent sur chaque colonne, ce qui relie les grandeurs d\'<b>enroulement</b> par m et les grandeurs de <b>ligne</b> par m<sub>g</sub>.', 6))
    B.append(probleme('Problème court 2 · Tension BT en module et en angle (5 min)',
        '<p>Un transformateur Dyn11 abaisse 13.8 kV à 480 V. On prend V̄<sub>AB</sub> = 13 800∠0° V. Donne a) l\'angle de V̄<sub>ab</sub>, b) le module de V̄<sub>an</sub>, c) l\'angle de V̄<sub>an</sub>. d) Même question a) si le transformateur était un Dyn5.</p>',
        'θ<sub>ab</sub> = θ<sub>AB</sub> − 30° h (modulo 360°). En séquence directe, V̄<sub>an</sub> est en retard de 30° sur V̄<sub>ab</sub>.',
        '<span class="eq">a) θ<sub>ab</sub> = 0 − 11 × 30 = −330° ≡ +30° → V̄<sub>ab</sub> = 480∠30° V\nb) V<sub>an</sub> = 480/√3 = 277.13 V\nc) θ<sub>an</sub> = 30° − 30° = 0° → V̄<sub>an</sub> = 277.13∠0° V\nd) Dyn5 : θ<sub>ab</sub> = −150°</span>',
        [('a) θ<sub>ab</sub> (°)', '30|-330', 0.02), ('b) V<sub>an</sub> (V)', '277.13', 0.003), ('c) θ<sub>an</sub> (°)', '0|360', 0.01), ('d) θ<sub>ab</sub> Dyn5 (°)', '-150|210', 0.005)],
        'Le module vient du rapport m<sub>g</sub>, l\'angle vient de l\'indice. Pour le Dyn11, la tension simple BT se retrouve en phase avec V̄<sub>AB</sub> : c\'est une propriété pratique pour vérifier un schéma.', 5))
    B.append(probleme('Problème court 3 · Banc de trois unités, rendement (8 min)',
        '<p>Trois transformateurs monophasés de 15 kVA, 8 000 V/277 V, sont couplés en banc Dyn. Pertes de chaque unité : 80 W à vide et 260 W en court-circuit au courant assigné. Le banc alimente une charge triphasée équilibrée de 36 kVA, FP 0.90 AR, sous sa tension assignée. Calcule a) la tension de ligne BT, b) m<sub>g</sub>, c) le taux de charge β, d) les courants de ligne BT et HT, e) les pertes et le rendement du banc.</p>',
        'Ne pas oublier ×3 sur les pertes (ou faire le calcul par unité avec le même β).',
        '<span class="eq">a) V<sub>L2</sub> = √3 × 277 = 479.78 V\nb) m<sub>g</sub> = 8 000/479.78 = 16.674   (m = 28.881)\nc) S<sub>n</sub> = 45 kVA → β = 36/45 = 0.80\nd) I<sub>L2</sub> = 36 000/(√3 × 479.78) = 43.32 A · I<sub>L1</sub> = 43.32/16.674 = 2.598 A\ne) p<sub>t</sub> = 3 × 80 + 0.80² × 3 × 260 = 240 + 499.2 = 739.2 W\n   P = 36 × 0.9 = 32.4 kW → η = 32 400/33 139.2 = 97.77 %</span>',
        [('a) V<sub>L2</sub> (V)', '479.78', 0.002), ('b) m<sub>g</sub>', '16.674', 0.003), ('c) β', '0.8', 0.005), ('d) I<sub>L2</sub> (A)', '43.32', 0.005), ('d) I<sub>L1</sub> (A)', '2.598', 0.005), ('e) η (%)', '97.77', 0.002)],
        'Les données d\'une unité sont des grandeurs d\'enroulement. Le couplage donne les grandeurs de ligne ; la puissance et les pertes du banc sont trois fois celles d\'une unité. Le courant dans un enroulement HT (triangle) vaut 2.598/√3 = 1.5 A.', 8))
    B.append(revoir([('Notes 8 · courants de ligne et d\'enroulement', N8 + '#s3'), ('Notes 8 · banc', N8 + '#s1'), ('Notes 8 · indice horaire', N8 + '#s4'), ('Notes 8 · pertes', N8 + '#s6')]))

    # ---- problème type examen
    f = '<svg viewBox="0 0 760 250" width="760">'
    f += '<rect x="20" y="70" width="110" height="60" rx="8" fill="#13202f" stroke="#6cb6ff"/>' + T(75, 96, 'Réseau', 14, fill='#cfe3f7', weight='600') + T(75, 116, 'V' + sub('Ls') + ' = ?', 13)
    f += '<path d="M130,100 H185 M245,100 H285 M355,100 H420" %s/>' % W
    f += '<rect x="185" y="86" width="60" height="28" rx="4" fill="#2a1d10" stroke="#ffa657"/>' + T(215, 105, 'Z' + sub('ℓ'), 13) + T(215, 76, '6 + j10 Ω par phase', 11, fill='#9aa4b2')
    f += '<circle cx="307" cy="100" r="20" fill="none" stroke="#d2a8ff" stroke-width="2"/><circle cx="333" cy="100" r="20" fill="none" stroke="#d2a8ff" stroke-width="2"/>'
    f += T(320, 60, 'Dyn1', 14, fill='#e4dafa', weight='600') + T(320, 140, '300 kVA', 11, fill='#9aa4b2') + T(320, 154, '13.8 kV/480 V', 11, fill='#9aa4b2')
    f += '<line x1="420" y1="100" x2="740" y2="100" stroke="#e3e6eb" stroke-width="5"/>' + T(680, 88, 'Barre 480 V', 12, fill='#cfe3f7', weight='600')
    for x, lab, l1, l2, c in [(480, 'M', 'Moteurs', '150 kW, FP 0.85 AR', '#6cb6ff'), (590, 'R', 'Chauffage', '60 kW, FP 1', '#f2cc60'), (700, 'C', 'Condensateurs Δ', '40 kvar', '#7ee787')]:
        f += '<path d="M%d,100 V160" %s/>' % (x, W)
        f += ('<circle cx="%d" cy="180" r="20" fill="#16263a" stroke="%s" stroke-width="2"/>' % (x, c) if lab == 'M' else '<rect x="%d" y="160" width="40" height="40" fill="#1a1d24" stroke="%s" stroke-width="2"/>' % (x - 20, c))
        f += T(x, 186, lab, 15, fill=c, weight='700') + T(x, 222, l1, 11, fill=c) + T(x, 238, l2, 11, fill='#9aa4b2')
    f += '</svg>'
    B.append(head_sec(3, 's3', 'Problème de type examen', 'faire un problème d\'installation complet d\'un bloc, en 35 minutes.', 'enchaîner rapports, Boucherot, courants, pertes, ligne et angle de la BT.', 4))
    B.append('<div class="q"><h4>Question no 1 (25 points, maximum 35 minutes)</h4><div class="timer" data-min="35"></div>'
             '<p>Une petite usine est alimentée par une ligne HT et un transformateur triphasé Dyn1 de 300 kVA, 13.8 kV/480 V, 60 Hz (Figure 3). Pertes du transformateur : P<sub>0</sub> = 900 W à vide, P<sub>cc</sub> = 3 600 W au courant assigné. '
             'La barre BT est maintenue à 480 V. Elle alimente des moteurs (150 kW, FP 0.85 AR), du chauffage résistif (60 kW) et un banc de condensateurs couplé en triangle (40 kvar). Pour les calculs de tension et de courant, le transformateur est supposé idéal.</p>'
             + fig(f, 'Figure 3 : alimentation de l\'usine (schéma unifilaire).') +
             '<table class="bareme"><tr><td>a) Rapports m, m<sub>g</sub> et courants assignés</td><td>4 points</td></tr><tr><td>b) Bilan de l\'usine, FP et taux de charge</td><td>5 points</td></tr>'
             '<tr><td>c) Courants de ligne et d\'enroulement</td><td>4 points</td></tr><tr><td>d) Capacité des condensateurs</td><td>3 points</td></tr><tr><td>e) Pertes et rendement du transformateur</td><td>3 points</td></tr><tr><td>f) Ligne et tension de la source</td><td>4 points</td></tr><tr><td>g) Phaseurs BT</td><td>2 points</td></tr></table></div>')
    B.append(partie('a', 4, '<p>Calcule la tension d\'un enroulement BT, le rapport par colonne m, le rapport global m<sub>g</sub> et les courants de ligne assignés I<sub>1n</sub> et I<sub>2n</sub>.</p>',
        'Dy : HT en triangle (enroulement = ligne), BT en étoile (enroulement = ligne/√3).',
        '<span class="eq">V<sub>enr,2</sub> = 480/√3 = 277.13 V · V<sub>enr,1</sub> = 13 800 V\nm = 13 800/277.13 = 49.796 · m<sub>g</sub> = 13 800/480 = 28.75\nI<sub>1n</sub> = 300 000/(√3 × 13 800) = 12.551 A · I<sub>2n</sub> = 300 000/(√3 × 480) = 360.84 A</span>',
        [('V<sub>enr,2</sub> (V)', '277.13', 0.003), ('m', '49.796', 0.003), ('m<sub>g</sub>', '28.75', 0.003), ('I<sub>1n</sub> (A)', '12.551', 0.005), ('I<sub>2n</sub> (A)', '360.84', 0.005)],
        'Pour un Dy, m<sub>g</sub> = m/√3 : 49.796/1.732 = 28.75 ✓. Les courants assignés de ligne se calculent directement avec S<sub>n</sub> = √3 V<sub>L</sub> I<sub>L</sub>.'))
    B.append(partie('b', 5, '<p>Fais le bilan de l\'usine : P, Q, S et FP. Calcule le taux de charge β du transformateur.</p>',
        'Q<sub>moteurs</sub> = P tan φ ; les condensateurs fournissent du réactif (Q &lt; 0).',
        '<span class="eq">Q<sub>M</sub> = 150 × tan(arccos 0.85) = 150 × 0.6197 = 92.962 kvar\nP = 150 + 60 = 210 kW · Q = 92.962 − 40 = 52.962 kvar\nS = √(210² + 52.962²) = 216.58 kVA · FP = 210/216.58 = 0.970 AR\nβ = 216.58/300 = 0.722</span>',
        [('P (kW)', '210', 0.005), ('Q (kvar)', '52.962', 0.005), ('S (kVA)', '216.58', 0.005), ('FP', '0.970', 0.003), ('β', '0.722', 0.005)],
        'Boucherot : P et Q s\'additionnent séparément, avec le signe de Q. Sans les condensateurs, on aurait S = 229.7 kVA et FP = 0.914 : la compensation soulage le transformateur et la ligne.'))
    B.append(partie('c', 4, '<p>Calcule les courants de ligne BT et HT et le courant dans un enroulement HT.</p>', 'I<sub>L1</sub> = I<sub>L2</sub>/m<sub>g</sub> ; triangle HT : I<sub>enr</sub> = I<sub>L</sub>/√3.',
        '<span class="eq">I<sub>L2</sub> = 216 575/(√3 × 480) = 260.50 A\nI<sub>L1</sub> = 260.50/28.75 = 9.061 A\nI<sub>enr,HT</sub> = 9.061/√3 = 5.231 A   (contrôle : m × 5.231 = 260.5 A = I<sub>enr,BT</sub> ✓)</span>',
        [('I<sub>L2</sub> (A)', '260.50', 0.005), ('I<sub>L1</sub> (A)', '9.061', 0.005), ('I<sub>enr,HT</sub> (A)', '5.231', 0.005)],
        'BT en étoile : le courant d\'enroulement BT est le courant de ligne BT. La vérification par colonne (m × I<sub>enr,1</sub> = I<sub>enr,2</sub>) est la meilleure protection contre un √3 oublié.'))
    B.append(partie('d', 3, '<p>Calcule le courant dans une branche du banc de condensateurs et la capacité C de chaque branche.</p>', 'En triangle, chaque condensateur est sous 480 V et fournit le tiers de 40 kvar. Q = ωCV².',
        '<span class="eq">Q par branche = 40 000/3 = 13 333 var\nI<sub>branche</sub> = 13 333/480 = 27.78 A\nC = Q/(ωV²) = 13 333/(377 × 480²) = 153.5 µF</span>',
        [('I<sub>branche</sub> (A)', '27.78', 0.005), ('C (µF)', '153.5', 0.005)],
        'La capacité nécessaire dépend du couplage : en étoile, chaque condensateur ne verrait que 277 V et il faudrait C trois fois plus grande (460 µF) pour la même puissance. C\'est pourquoi on couple les condensateurs en triangle.'))
    B.append(partie('e', 3, '<p>Calcule les pertes totales et le rendement du transformateur à cette charge.</p>', 'p<sub>t</sub> = P<sub>0</sub> + β² P<sub>cc</sub>.',
        '<span class="eq">p<sub>t</sub> = 900 + 0.722² × 3 600 = 900 + 1 876 = 2 776 W\nη = 210 000/(210 000 + 2 776) = 98.70 %</span>',
        [('p<sub>t</sub> (W)', '2776', 0.01), ('η (%)', '98.70', 0.002)],
        'Les pertes cuivre suivent β² ; ici elles dépassent les pertes fer (β = 0.72 &gt; √(900/3 600) = 0.5), donc on est au-delà du rendement maximal.'))
    B.append(partie('f', 4, '<p>La ligne HT a une impédance Z̄<sub>ℓ</sub> = 6 + j10 Ω par phase. Calcule les puissances active et réactive absorbées par la ligne et la tension de ligne V<sub>Ls</sub> à la source (transformateur idéal pour ce calcul).</p>',
        'La ligne est parcourue par I<sub>L1</sub>. Boucherot à la source, puis V<sub>Ls</sub> = S<sub>s</sub>/(√3 I<sub>L1</sub>).',
        '<span class="eq">P<sub>ℓ</sub> = 3 × 6 × 9.061² = 1 477.8 W · Q<sub>ℓ</sub> = 3 × 10 × 9.061² = 2 463.0 var\nP<sub>s</sub> = 210 000 + 1 477.8 = 211 478 W · Q<sub>s</sub> = 52 962 + 2 463 = 55 425 var\nS<sub>s</sub> = 218 620 VA → V<sub>Ls</sub> = 218 620/(√3 × 9.061) = 13 930 V</span>',
        [('P<sub>ℓ</sub> (W)', '1477.8', 0.01), ('Q<sub>ℓ</sub> (var)', '2463', 0.01), ('V<sub>Ls</sub> (V)', '13930', 0.002)],
        'La source doit fournir 13 930 V, soit 0.9 % de plus que l\'assigné, pour compenser la chute dans la ligne. Piège : utiliser I<sub>L2</sub> dans la ligne HT donnerait des pertes 826 fois trop grandes (28.75²).'))
    B.append(partie('g', 2, '<p>Avec V̄<sub>AB</sub> = 13 800∠0° V, donne l\'angle de V̄<sub>ab</sub> et celui de V̄<sub>an</sub> côté BT.</p>', 'Dyn1 : retard de 30° de V̄<sub>ab</sub> sur V̄<sub>AB</sub>.',
        '<span class="eq">V̄<sub>ab</sub> = 480∠−30° V · V̄<sub>an</sub> = 277.13∠−60° V</span>',
        [('θ<sub>ab</sub> (°)', '-30|330', 0.02), ('θ<sub>an</sub> (°)', '-60|300', 0.01)],
        'L\'indice 1 donne 30° de retard sur les tensions composées ; la tension simple est encore 30° derrière la composée (séquence directe).'))
    B.append(revoir([('Notes 8 · installation', N8 + '#s6'), ('Notes 8 · pertes et piège', N8 + '#s6'), ('Notes 8 · problème type examen', N8 + '#s7'), ('Examen formatif P1', EXAM + '#p1')]))

    B.append('<h2 id="s4">4. Pour ta feuille de notes</h2><p class="goal"><strong>But :</strong> les relations clés (vérifie où elles sont dans l\'aide-mémoire).</p>'
             '<pre><code>m = Venr1/Venr2 (spires)     mg = VL1/VL2     Yy, Dd : mg = m     Yd : mg = √3 m     Dy : mg = m/√3\nétoile : Venr = VL/√3, Ienr = IL     triangle : Venr = VL, Ienr = IL/√3\nS = √3 VL IL (des deux côtés)     IL1 = IL2/mg     par colonne : Ienr2 = m Ienr1\nbanc : Sn = 3 Sunité, P0 et Pcc × 3     pt = P0 + β² Pcc     β = S/Sn\nindice : VAB à 0°, h = (θAB − θab)/30°     θab = −30° h     Yd, Dy : h impair</code></pre>')
    B.append('<h2 id="s5">5. Liste de contrôle</h2><p class="goal"><strong>But :</strong> coche ce que tu maîtrises ; ce qui reste décoché est à revoir.</p>' + checklist('c8', [
        'Je décode une désignation (Dyn11, Yd1, Yzn11).', 'Je passe de m à m<sub>g</sub> selon le couplage.', 'Je calcule courants de ligne et d\'enroulement des deux côtés, avec la vérification par colonne.',
        'Je fais un bilan de Boucherot jusqu\'à la source en utilisant le courant HT dans la ligne HT.', 'Je calcule les pertes et le rendement d\'un banc (× 3).', 'Je trouve l\'indice horaire sur un schéma d\'enroulements avec la méthode en 4 étapes.']))
    B.append(lexique([('HT, BT', 'haute tension, basse tension'), ('m', 'rapport par colonne (spires)'), ('m<sub>g</sub>', 'rapport global des tensions de ligne'), ('h', 'indice horaire'),
                      ('β', 'taux de charge S/S<sub>n</sub>'), ('P<sub>0</sub>, P<sub>cc</sub>', 'pertes à vide (fer), pertes en court-circuit au courant assigné (cuivre)'), ('FP', 'facteur de puissance'), ('D, Y, Z / d, y, z', 'triangle, étoile, zigzag côté HT / BT ; n = neutre sorti')],
                     [('banc', 'trois transformateurs monophasés couplés pour former un transformateur triphasé'), ('Boucherot', 'méthode : on additionne les P et les Q séparément'), ('borne marquée', 'borne repérée par un point : les tensions comptées depuis elle sont en phase sur une colonne')]))
    ecrire(os.path.join(DOSSIER, 'exercices_ch8_transformateurs_triphases.html'),
           page('ELE3400 – Exercices ch. 8 : transformateurs triphasés', 'Exercices ch. 8', '\n'.join(B), 'ele3400-ex8'))


if __name__ == '__main__':
    ch7()
    ch8()
