#!/usr/bin/env python3
"""Construit « recapitulatif/ancien_examen_corrige.html ».

L'ancien examen final du prof (5 problèmes, 100 points, 2 h 30) au format du devoir récapitulatif. Pour chaque problème :
1. le problème recopié avec son contexte, sa figure, ses données, ses volets et une question « Devine d'abord » ;
2. les liens vers la section exacte des notes de cours, du diaporama, du devoir récapitulatif et de l'examen formatif ;
3. un corrigé en trois étapes cachées : formules et variables, indice, démarche complète avec réponses encadrées.
Les figures sont reprises de construire_examen_formatif.py (même questionnaire).
Lancer avec : python -X utf8 outils/construire_ancien_examen.py
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doc_commun import *  # noqa
from construire_exercices import T  # noqa
from construire_devoir_recapitulatif import CSS_DEV, rep, eq, figure, svg, FLOW6, SB  # noqa
import construire_examen_formatif as FX

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'recapitulatif', 'ancien_examen_corrige.html')
N3 = '../notes%20de%20cours/notes_ch3_transformateur_monophase.html'
N4 = '../notes%20de%20cours/notes_ch4_triphase_equilibre.html'
N5 = '../notes%20de%20cours/notes_ch5_triphase_desequilibre.html'
N7 = '../notes%20de%20cours/notes_ch7_machine_asynchrone.html'
N8 = '../notes%20de%20cours/notes_ch8_transformateurs_triphases.html'
D = '../r%C3%A9sum%C3%A9s%20Diaporama/'
D3, D4, D5, D7, D8 = (D + 'diaporama_ch3_transformateur_monophase.html', D + 'diaporama_ch4_triphase_equilibre.html',
                      D + 'diaporama_ch5_triphase_desequilibre.html', D + 'diaporama_ch7_machine_asynchrone.html',
                      D + 'diaporama_ch8_transformateurs_triphases.html')
EXAM = '../exercices/examen_formatif_final_corrige.html'
EX7 = '../exercices/exercices_ch7_machine_asynchrone.html'
EX8 = '../exercices/exercices_ch8_transformateurs_triphases.html'
DEV = 'devoir_recapitulatif.html'

SIG = {
    'HT': ('HT', 'haute tension : le côté du transformateur qui a le plus de spires et la tension la plus élevée'),
    'BT': ('BT', 'basse tension : le côté qui a le moins de spires'),
    'FP': ('FP', 'facteur de puissance : FP = cos φ = P/S, entre 0 et 1'),
    'AR': ('AR', 'arrière : le courant est en retard sur la tension (charge inductive, Q &gt; 0)'),
    'AV': ('AV', 'avant : le courant est en avance sur la tension (charge capacitive, Q &lt; 0)'),
    'Dy': ('Dy', 'couplage triangle (D) côté HT et étoile (y) côté BT ; la majuscule désigne toujours le côté HT'),
    'MAS': ('MAS', '<i>machine asynchrone</i> : moteur à induction, le rotor tourne un peu moins vite que le champ'),
    'Vf': ('V/f', 'commande à V/f constant : un variateur change la fréquence et la tension dans la même proportion, ce qui garde le flux constant'),
    'AEP': ('AEP', 'calculatrice approuvée par l\'École polytechnique (non programmable)'),
}
VOC = {
    'boucherot': ('Boucherot', 'méthode de Boucherot : on additionne séparément les P et les Q de toutes les charges (jamais les S)'),
    'millman': ('Millman', 'théorème de Millman : la tension du point commun d\'une étoile sans neutre est la moyenne des tensions pondérée par les admittances'),
    'admittance': ('admittance', 'Ȳ = 1/Z̄, en siemens (S) : plus elle est grande, plus la branche laisse passer de courant'),
    'compsym': ('composantes symétriques', 'décomposition de trois phaseurs déséquilibrés en trois systèmes simples : direct (1), inverse (2) et homopolaire (0)'),
    'glissement': ('glissement', 's = (n<sub>s</sub> − n)/n<sub>s</sub> : de combien le rotor est en retard sur le champ tournant, en fraction'),
    'kapp': ('schéma de Kapp', 'schéma simplifié du transformateur : branche magnétisante aux bornes du primaire, puis R<sub>éq</sub> + jX<sub>éq</sub> en série'),
    'phaseur': ('phaseur', 'nombre complexe qui représente une tension ou un courant sinusoïdal : module = valeur efficace, angle = déphasage'),
    'indice': ('indice horaire', 'h = retard de la tension BT sur la tension HT homologue, en multiples de 30° (comme les heures d\'une horloge)'),
    'banc': ('banc', 'trois transformateurs monophasés identiques raccordés pour former un transformateur triphasé'),
}


def s(k):
    w, t = SIG[k]
    return vt(w, t, label=w)


def v(k, word=None):
    w, t = VOC[k]
    return vt(word or w, t, True, w)


def markers(pref, cols):
    """Pointes de flèche, une par couleur (id = pref + couleur sans #)."""
    return '<defs>' + ''.join('<marker id="%s%s" markerUnits="userSpaceOnUse" markerWidth="11" markerHeight="11" refX="10" refY="5.5" orient="auto"><path d="M0,0 L11,5.5 L0,11 z" fill="%s"/></marker>'
                              % (pref, c[1:], c) for c in cols) + '</defs>'


def ang(a):
    """Tolérance relative équivalente à ±0.6° pour un angle a (en degrés)."""
    return round(max(0.004, 0.6 / abs(a)), 4)


CSS_ANC = '''<style>
  table.parts td:nth-child(2) { width: 3.6em; }
  table.parts td:last-child { white-space: nowrap; color: var(--quiet); font-size: .9rem; text-align: right; }
  .map5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; margin: 10px 0; }
  .map5 a { display: block; border: 1px solid var(--line); border-radius: 8px; background: var(--surface); padding: 8px 10px; text-decoration: none; color: var(--ink); font-size: .9rem; }
  .map5 a b { color: #cfe3f7; display: block; }
  .map5 a i { color: var(--quiet); display: block; font-style: normal; font-size: .86rem; }
  table.bouch td:not(:first-child), table.bouch th:not(:first-child) { text-align: right; font-family: ui-monospace, Consolas, monospace; }
  table.bouch tr.tot td { border-top: 2px solid #3d6a9c; font-weight: 700; color: #cfe3f7; }
  table.recap td:first-child { white-space: nowrap; font-weight: 700; color: var(--warn); }
</style>'''


# ---------- gabarit d'un problème (même chemin que les questions du devoir récapitulatif) ----------
def probleme(pid, titre, chap, pts, minutes, diff, contexte, enonce, fig, donnees, volets, devine, liens, formules, indice, demarche, champs):
    nd = {1: 'très facile', 2: 'facile', 3: 'moyenne', 4: 'difficile', 5: 'très difficile'}[diff]
    h = ('<div class="qhead"><h2 id="%s">Problème %s · %s</h2><div class="meta">%s · <b>%d points</b> · durée conseillée <b>%d min</b> · <b>Difficulté %d/5</b> · %s</div></div>\n'
         % (pid.lower(), pid, titre, chap, pts, minutes, diff, nd))
    h += '<div class="timer" data-min="%d"></div>\n' % minutes
    # 1. problème et contexte
    h += '<h3 class="etape">1. Le problème et son contexte</h3>\n'
    h += '<div class="ctx"><b>Le contexte :</b> %s</div>\n' % contexte
    h += enonce + fig
    h += '<div class="data">%s</div>\n' % donnees
    h += ('<table class="parts"><tr><th></th><th>Volet</th><th>Ce qu\'on demande (énoncé du prof)</th><th>Points</th></tr>'
          + ''.join('<tr><td>%s)</td><td>%s.%s</td><td>%s</td><td>%d pts</td></tr>' % (l, pid, l, t, p) for l, t, p in volets) + '</table>\n')
    h += devine
    # 2. liens
    h += '<h3 class="etape">2. Où est la matière</h3>\n'
    h += '<div class="revoir"><b>Pour apprendre cette matière (nouvel onglet) :</b><ul class="lienliste">' + ''.join(
        '<li><a href="%s" target="_blank">%s</a> : %s</li>' % (u, t, d) for t, u, d in liens) + '</ul></div>\n'
    # 3. corrigé
    h += '<h3 class="etape">3. Corrigé détaillé</h3>\n'
    h += '<p>Essaie d\'abord avec les cases ci-dessous (garde trois chiffres après le point, comme le demande le prof), puis ouvre les étapes une à une, seulement si tu bloques.</p>\n'
    h += fillq('Tes réponses (point ou virgule ; environ 1 % de tolérance, environ 0.5° pour un angle) :', champs,
               'Compare avec l\'étape 3 : chaque réponse y est encadrée, avec le calcul qui y mène.', '%s · tes réponses' % pid)
    h += ('<details class="f1"><summary>Étape 1 · Les formules et leurs variables</summary><table class="ftab"><tr><th>Formule</th><th>Variables</th></tr>'
          + ''.join('<tr><td>%s</td><td>%s</td></tr>' % f for f in formules) + '</table></details>\n')
    h += '<details class="hint"><summary>Étape 2 · Indice</summary>%s</details>\n' % indice
    h += '<details class="sol"><summary>Étape 3 · Démarche complète</summary>%s</details>\n' % demarche
    return h


def p(t):
    return '<p>%s</p>' % t


P = []

# ============================================================ P1
TAB_P1 = ('<table class="bouch"><tr><th>Élément</th><th>P (kW)</th><th>Q (kvar)</th><th>Nature</th></tr>'
          '<tr><td>Charge en étoile Z̄<sub>Y</sub></td><td>14.449</td><td>+10.837</td><td>inductive</td></tr>'
          '<tr><td>Charge en triangle Z̄<sub>Δ</sub></td><td>13.004</td><td>−17.339</td><td>capacitive</td></tr>'
          '<tr><td>Moteur</td><td>20.000</td><td>+15.000</td><td>inductive</td></tr>'
          '<tr class="tot"><td>Atelier (barre BT)</td><td>47.453</td><td>+8.498</td><td>S = 48.208 kVA</td></tr>'
          '<tr><td>Ligne HT (P1.f)</td><td>1.614</td><td>+2.017</td><td>3RI², 3XI²</td></tr>'
          '<tr class="tot"><td>Réseau (source)</td><td>49.067</td><td>+10.515</td><td>S<sub>s</sub> = 50.181 kVA</td></tr></table>'
          '<p class="cap" style="color:var(--quiet);font-size:.88rem">Le tableau de Boucherot de tout le problème : une ligne par élément, P et Q additionnés séparément. Le banc, supposé idéal, ne prend ni P ni Q.</p>')

P.append(probleme(
    'P1', 'Atelier alimenté par une ligne et un banc de transformateurs', 'Ch. 4 et 8 · circuits triphasés et transformateurs triphasés', 25, 35, 4,
    'Un atelier reçoit le courant du réseau en trois étapes : une <b>ligne</b> HT (des câbles qui ont une petite impédance), un ' + v('banc') + ' de trois transformateurs qui abaisse la tension, '
    'puis une <b>barre BT</b> où sont branchées trois machines. On remonte le chemin à l\'envers : d\'abord ce que consomment les machines (méthode de ' + v('boucherot') + '), '
    'puis les courants de chaque côté du banc, ses pertes, et enfin ce que le réseau doit fournir pour compenser la ligne. '
    'C\'est le problème « tout-en-un » des chapitres 4 et 8 : il réutilise exactement les questions 3, 4 et 8 du devoir récapitulatif. '
    'Le piège principal : la plaque d\'une unité (2400 V/347 V) donne la tension d\'un <b>enroulement</b>, pas forcément la tension de ligne.',
    p('Un atelier est alimenté par le réseau à travers une ligne triphasée, puis par un banc de trois transformateurs monophasés identiques (Figure P1). '
      'Les enroulements ' + s('HT') + ' du banc sont couplés en triangle et les enroulements ' + s('BT') + ' en étoile (banc ' + s('Dy') + '). '
      'Le banc est supposé idéal pour le passage des tensions, des courants et des puissances ; ses pertes ne servent qu\'au calcul de son rendement (P1.e).')
    + p('L\'atelier comprend trois charges triphasées équilibrées raccordées à la barre BT. La tension de ligne de cette barre est maintenue à sa valeur assignée.'),
    figure(FX.f1, 'Figure P1 : alimentation de l\'atelier (schéma unifilaire : chaque trait représente les trois phases).'),
    '<p>Chaque unité : 2 400 V/347 V, 25 kVA, 60 Hz ; pertes par unité : P<sub>0</sub> = 120 W à vide et P<sub>cc</sub> = 420 W en charge au courant assigné</p>'
    '<p>Ligne d\'alimentation HT : Z̄<sub>ℓ</sub> = 4 + j5 Ω par phase</p><p>Charge en étoile : Z̄<sub>Y</sub> = 16 + j12 Ω par phase ; charge en triangle : Z̄<sub>Δ</sub> = 30 − j40 Ω par phase</p>'
    '<p>Moteur : 25 kVA absorbés, ' + s('FP') + ' = 0.80 ' + s('AR') + '</p>',
    [('a', 'Déterminer les tensions de ligne assignées du banc côté HT et côté BT et la tension aux bornes d\'un enroulement de chaque côté. '
           'Calculer le rapport de transformation par colonne m, le rapport global m<sub>g</sub> et la puissance assignée S<sub>n</sub> du banc.', 4),
     ('b', 'Calculer les puissances active et réactive absorbées par chacune des trois charges de l\'atelier, en respectant le signe de la puissance réactive.', 5),
     ('c', 'Établir le bilan de l\'atelier : P, Q, S et facteur de puissance (préciser AR ou AV). Calculer le taux de charge β du banc. Le banc est-il suffisant ? Justifier.', 4),
     ('d', 'Calculer le courant de ligne côté BT I<sub>L2</sub> et le courant de ligne côté HT I<sub>L1</sub>, puis le courant qui parcourt un enroulement HT et un enroulement BT du banc.', 4),
     ('e', 'Calculer les pertes p<sub>t</sub> du banc et son rendement η dans ces conditions.', 3),
     ('f', 'Calculer les puissances active et réactive absorbées par la ligne, puis la tension de ligne V<sub>Ls</sub> que doit fournir le réseau pour maintenir la tension assignée '
           'à la barre de l\'atelier. Le banc est supposé idéal pour ce calcul.', 5)],
    mcq('Devine d\'abord : les enroulements BT (347 V chacun) sont couplés en étoile. La tension de ligne de la barre BT vaut…',
        ['601 V (√3 × 347 V)', '347 V', '200.3 V (347/√3)', '1041 V (3 × 347 V)'],
        0, 'En étoile, chaque enroulement est entre une ligne et le neutre : il voit la tension simple. La tension de ligne est √3 fois plus grande : √3 × 347 = 601 V, '
        'la tension normalisée « 600 V ». Côté HT, en triangle, l\'enroulement est entre deux lignes : V<sub>L1</sub> = 2400 V directement.', first=True),
    [('Notes 8, section 1 · Banc ou transformateur à trois colonnes', N8 + '#s1', 'ce que donne la plaque d\'une unité, et S<sub>n</sub> = 3 × 25 kVA'),
     ('Notes 8, section 2 · Couplages et rapport global', N8 + '#s2', 'volet a) : m, m<sub>g</sub> et la règle Dy : m<sub>g</sub> = m/√3'),
     ('Notes 4, section 2 · Étoile et triangle', N4 + '#s2', 'volet b) : quelle tension voit chaque impédance selon son couplage'),
     ('Notes 4, section 4 · Puissances et méthode de Boucherot', N4 + '#s4', 'volets b) et c) : P = 3RI², Q = 3XI², bilan P, Q, S, FP'),
     ('Notes 8, section 3 · Courants de ligne et d\'enroulement', N8 + '#s3', 'volet d) : I<sub>L1</sub> = I<sub>L2</sub>/m<sub>g</sub> et le facteur √3 du triangle'),
     ('Notes 8, section 6 · Installation complète, pertes et rendement', N8 + '#s6', 'volets e) et f) : β, pertes du banc, ligne et V<sub>Ls</sub> (relations (8.8), (8.9))'),
     ('Diaporamas 4 et 8 (10 min chacun)', D8, 'les couplages et les courants en animation (le diaporama 4 : <a href="' + D4 + '" target="_blank">ici</a>)'),
     ('Devoir récapitulatif, questions 3, 4 et 8', DEV + '#q3', 'les trois morceaux de ce problème, chacun seul et plus simple : <a href="' + DEV + '#q4" target="_blank">Q4 ligne</a>, <a href="' + DEV + '#q8" target="_blank">Q8 banc</a>'),
     ('Examen formatif corrigé, problème P1', EXAM + '#p1', 'le même problème en conditions d\'examen (chrono, barème, compteur de points)')],
    [('Triangle : V<sub>enr</sub> = V<sub>L</sub>,  I<sub>enr</sub> = I<sub>L</sub>/√3', 'un enroulement (ou une impédance) branché entre deux lignes'),
     ('Étoile : V<sub>enr</sub> = V<sub>L</sub>/√3,  I<sub>enr</sub> = I<sub>L</sub>', 'un enroulement (ou une impédance) entre une ligne et le neutre'),
     ('m = V<sub>enr,1</sub>/V<sub>enr,2</sub>', 'rapport par colonne = rapport des spires (plaque d\'une unité)'),
     ('m<sub>g</sub> = V<sub>L1</sub>/V<sub>L2</sub> ; Dy : m<sub>g</sub> = m/√3', 'rapport global des tensions de ligne (Dd, Yy : m ; Yd : √3 m)'),
     ('S<sub>n</sub> = 3 S<sub>unité</sub>', 'puissance assignée du banc'),
     ('P = 3 R I<sub>ph</sub>²,  Q = 3 X I<sub>ph</sub>²,  I<sub>ph</sub> = V<sub>ph</sub>/|Z|', 'puissances d\'une charge de trois impédances R + jX ; Q a le signe de X'),
     ('P = S cos φ,  Q = S sin φ', 'charge donnée par S et FP ; Q &gt; 0 si AR'),
     ('P<sub>tot</sub> = ΣP,  Q<sub>tot</sub> = ΣQ,  S = √(P² + Q²),  FP = P/S', 'méthode de Boucherot'),
     ('β = S/S<sub>n</sub>', 'taux de charge du banc (c\'est S, pas P, qui chauffe le banc)'),
     ('I<sub>L</sub> = S/(√3 V<sub>L</sub>),  I<sub>L1</sub> = I<sub>L2</sub>/m<sub>g</sub>', 'courants de ligne de chaque côté'),
     ('p<sub>t</sub> = P<sub>0</sub> + β² P<sub>cc</sub>,  η = P/(P + p<sub>t</sub>)', 'P<sub>0</sub>, P<sub>cc</sub> du banc complet = 3 × valeurs par unité'),
     ('P<sub>ℓ</sub> = 3 R<sub>ℓ</sub> I<sub>L1</sub>²,  Q<sub>ℓ</sub> = 3 X<sub>ℓ</sub> I<sub>L1</sub>²', 'pertes et réactif de la ligne HT (8.8)'),
     ('V<sub>Ls</sub> = S<sub>s</sub>/(√3 I<sub>L1</sub>)', 'tension à la source (8.9) : même courant, plus de puissance')],
    '<p><b>Commence par le couplage</b> : HT en triangle (2400 V par enroulement = tension de ligne), BT en étoile (347 V par enroulement, donc √3 × 347 V entre lignes). '
    'Garde V<sub>L2</sub> = 601.022 V avec tous ses chiffres : il sert partout ensuite.</p>'
    '<p><b>Pour chaque charge</b>, demande-toi quelle tension voit une impédance : 347 V en étoile, 601 V en triangle. Puis fais le tableau de Boucherot (une ligne par charge, une colonne P, une colonne Q). '
    'Le −j40 de la charge en triangle donne un Q <b>négatif</b>.</p>'
    '<p><b>Pour la ligne</b> : elle est côté HT, donc parcourue par I<sub>L1</sub> (le petit courant), pas par I<sub>L2</sub>. Ajoute-la comme une charge de plus dans le tableau, puis V<sub>Ls</sub> = S<sub>s</sub>/(√3 I<sub>L1</sub>).</p>',
    '<h4>a) Tensions, rapports et puissance du banc</h4>'
    + p('HT en triangle : chaque enroulement est entre deux lignes. HT en étoile : entre une ligne et le neutre.')
    + eq('V<sub>enr,1</sub> = 2400 V  →  V<sub>L1</sub> = 2400 V   (triangle)\nV<sub>enr,2</sub> = 347 V   →  V<sub>L2</sub> = √3 × 347 = 601.022 V   (étoile)\n'
         'm = 2400/347 = 6.916\nm<sub>g</sub> = V<sub>L1</sub>/V<sub>L2</sub> = 2400/601.022 = 3.993   (= m/√3, car Dy)\nS<sub>n</sub> = 3 × 25 = 75 kVA')
    + rep('V<sub>L1</sub> = 2400 V · V<sub>L2</sub> = 601.0 V · m = 6.916 · m<sub>g</sub> = 3.993 · S<sub>n</sub> = 75 kVA')
    + p('Le rapport global n\'égale le rapport des spires que si les deux côtés ont le même couplage. Ici, le √3 de l\'étoile BT « relève » la tension de ligne BT, donc m<sub>g</sub> &lt; m.')
    + '<h4>b) Puissances de chaque charge</h4>'
    + eq('Étoile : V<sub>ph</sub> = 601.022/√3 = 347 V, |Z̄<sub>Y</sub>| = √(16² + 12²) = 20 Ω\n'
         '        I<sub>Y</sub> = 347/20 = 17.350 A\n        P<sub>Y</sub> = 3 × 16 × 17.350² = 14 449 W   Q<sub>Y</sub> = 3 × 12 × 17.350² = +10 837 var\n'
         'Triangle : V<sub>ph</sub> = 601.022 V, |Z̄<sub>Δ</sub>| = √(30² + 40²) = 50 Ω\n'
         '        I<sub>Δ</sub> = 601.022/50 = 12.020 A   (courant de branche)\n        P<sub>Δ</sub> = 3 × 30 × 12.020² = 13 004 W   Q<sub>Δ</sub> = −3 × 40 × 12.020² = −17 339 var\n'
         'Moteur : S = 25 kVA, cos φ = 0.80, sin φ = √(1 − 0.8²) = 0.60\n        P<sub>M</sub> = 25 × 0.80 = 20.000 kW   Q<sub>M</sub> = 25 × 0.60 = +15.000 kvar')
    + rep('P<sub>Y</sub> = 14.449 kW, Q<sub>Y</sub> = +10.837 kvar · P<sub>Δ</sub> = 13.004 kW, Q<sub>Δ</sub> = −17.339 kvar · P<sub>M</sub> = 20.000 kW, Q<sub>M</sub> = +15.000 kvar')
    + p('Le signe de Q suit celui de X : la charge en triangle (−j40) est capacitive, elle <b>fournit</b> du réactif aux autres charges. Le barème demande explicitement ce signe.')
    + '<h4>c) Bilan de l\'atelier et taux de charge</h4>'
    + eq('P = 14.449 + 13.004 + 20.000 = 47.453 kW\nQ = 10.837 − 17.339 + 15.000 = 8.498 kvar\nS = √(47.453² + 8.498²) = 48.208 kVA\n'
         'FP = 47.453/48.208 = 0.984 AR   (Q &gt; 0 : globalement inductif)\nβ = S/S<sub>n</sub> = 48.208/75 = 0.643')
    + rep('P = 47.453 kW · Q = 8.498 kvar · S = 48.208 kVA · FP = 0.984 AR · β = 0.643')
    + p('<b>Le banc est suffisant</b> : il travaille à 64.3 % de sa puissance assignée (réserve de 36 %). La justification attendue compare S (et non P) à S<sub>n</sub>, car c\'est le courant, donc S, qui fixe l\'échauffement.')
    + TAB_P1
    + '<h4>d) Courants de ligne et d\'enroulement</h4>'
    + eq('I<sub>L2</sub> = S/(√3 V<sub>L2</sub>) = 48 208/(√3 × 601.022) = 46.309 A\nI<sub>L1</sub> = I<sub>L2</sub>/m<sub>g</sub> = 46.309/3.993 = 11.597 A\n'
         'enroulement HT (triangle) : I<sub>1</sub> = I<sub>L1</sub>/√3 = 11.597/√3 = 6.696 A\nenroulement BT (étoile)   : I<sub>2</sub> = I<sub>L2</sub> = 46.309 A')
    + rep('I<sub>L2</sub> = 46.309 A · I<sub>L1</sub> = 11.597 A · I<sub>enr,HT</sub> = 6.696 A · I<sub>enr,BT</sub> = 46.309 A')
    + p('Vérification sur une colonne : m × I<sub>1</sub> = 6.916 × 6.696 = 46.31 A = I<sub>2</sub>. Ce contrôle attrape presque toutes les erreurs de √3. '
        'Autre chemin : I<sub>L1</sub> = S/(√3 × 2400) = 11.597 A, même réponse.')
    + '<h4>e) Pertes et rendement du banc</h4>'
    + eq('banc complet : P<sub>0</sub> = 3 × 120 = 360 W, P<sub>cc</sub> = 3 × 420 = 1260 W\np<sub>t</sub> = 360 + 0.643² × 1260 = 360 + 520.6 = 880.6 W\n'
         'η = P/(P + p<sub>t</sub>) = 47 453/(47 453 + 880.6) = 0.9818')
    + rep('p<sub>t</sub> = 880.6 W · η = 98.18 %')
    + p('Piège : les pertes de la plaque sont <b>par unité</b>. Oublier le facteur 3 donne η = 99.4 %, trop beau pour être vrai. Les pertes fer sont constantes ; les pertes cuivre suivent β².')
    + '<h4>f) Ligne et tension de la source</h4>'
    + eq('P<sub>ℓ</sub> = 3 × 4 × 11.597² = 1613.9 W\nQ<sub>ℓ</sub> = 3 × 5 × 11.597² = 2017.4 var\n'
         'P<sub>s</sub> = 47.453 + 1.614 = 49.067 kW   Q<sub>s</sub> = 8.498 + 2.017 = 10.515 kvar\nS<sub>s</sub> = √(49.067² + 10.515²) = 50.181 kVA\n'
         'V<sub>Ls</sub> = S<sub>s</sub>/(√3 I<sub>L1</sub>) = 50 181/(√3 × 11.597) = 2498.2 V')
    + rep('P<sub>ℓ</sub> = 1613.9 W · Q<sub>ℓ</sub> = 2017.4 var · S<sub>s</sub> = 50.181 kVA · V<sub>Ls</sub> = 2498 V')
    + p('Le réseau doit fournir 4.1 % de plus que les 2400 V assignés. Le banc étant idéal, il transmet P et Q sans rien prendre : le tableau de Boucherot traverse le banc tel quel. '
        'Erreur classique : utiliser I<sub>L2</sub> = 46.3 A dans la ligne HT, ce qui donne des pertes 16 fois trop grandes (m<sub>g</sub>²).'),
    [('a) V<sub>L2</sub> (V)', '601.022', 0.003), ('a) m', '6.916', 0.005), ('a) m<sub>g</sub>', '3.993', 0.005), ('a) S<sub>n</sub> (kVA)', '75', 0.005),
     ('b) Q<sub>Y</sub> (kvar)', '10.837', 0.01), ('b) Q<sub>Δ</sub> (kvar, avec signe)', '-17.339', 0.01), ('c) P (kW)', '47.453', 0.005), ('c) Q (kvar)', '8.498', 0.01),
     ('c) FP', '0.984', 0.003), ('c) β', '0.643', 0.01), ('d) I<sub>L1</sub> (A)', '11.597', 0.01), ('d) I<sub>enr,HT</sub> (A)', '6.696', 0.01),
     ('e) η (%)', '98.18', 0.002), ('f) P<sub>ℓ</sub> (W)', '1613.9', 0.01), ('f) V<sub>Ls</sub> (V)', '2498.2', 0.003)]))

# ============================================================ P2
_c, _k = (210, 175), 1.05


def _pt(mod, deg):
    from math import cos, sin, radians
    return _c[0] + _k * mod * cos(radians(deg)), _c[1] - _k * mod * sin(radians(deg))


fp2 = markers('fa2', ['#6cb6ff', '#7ee787', '#ff8b80'])
_A, _B, _C, _n = _pt(120, 0), _pt(120, -120), _pt(120, 120), _pt(47.458, -168.09)
fp2 += '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#30363d" stroke-dasharray="4 4"/>' % (_A + _B + _C)
for P_, lab in [(_A, 'a'), (_B, 'b'), (_C, 'c')]:
    fp2 += '<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="#6cb6ff" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#fa26cb6ff)"/>' % (_c + P_)
    fp2 += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#7ee787" stroke-width="2.2" marker-end="url(#fa27ee787)"/>' % (_n + P_)
fp2 += '<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="#ff8b80" stroke-width="2.5" marker-end="url(#fa2ff8b80)"/>' % (_c + _n)
fp2 += '<circle cx="%d" cy="%d" r="4" fill="#e3e6eb"/>' % _c + T(_c[0] + 8, _c[1] + 16, 'N', 13, 'start') + '<circle cx="%.1f" cy="%.1f" r="4" fill="#ff8b80"/>' % _n + T(_n[0] - 6, _n[1] + 18, 'n', 13, 'end', '#ff8b80')
fp2 += T(_A[0] + 6, _A[1] - 8, 'a', 13, 'start') + T(_B[0] + 8, _B[1] + 6, 'b', 13, 'start') + T(_C[0] + 8, _C[1] - 2, 'c', 13, 'start')
fp2 += T(_A[0] - 20, _A[1] + 26, '|V' + SB('an') + '| = 166.7 V', 11, 'end', '#7ee787') + T(_B[0] - 30, _B[1] + 4, '95.1 V', 11, 'end', '#7ee787') + T(_C[0] - 30, _C[1] + 4, '114.5 V', 11, 'end', '#7ee787')
fp2 += T(410, 40, 'tiretés bleus : 120 V (source, K fermé)', 11, 'start', '#6cb6ff') + T(410, 58, 'traits verts : tensions de la charge, K ouvert', 11, 'start', '#7ee787') + T(410, 76, 'flèche rouge : V̄' + SB('nN') + ' = 47.5∠−168° V', 11, 'start', '#ff8b80')
FIGP2 = figure(svg(680, 330, fp2), 'Diagramme des phaseurs du volet c) à l\'échelle. Le point n de la charge glisse loin de a : la phase a reçoit 166.7 V au lieu de 120 V.')

P.append(probleme(
    'P2', 'Charge déséquilibrée et rupture du neutre', 'Ch. 5 · circuits triphasés déséquilibrés', 20, 25, 4,
    'Dans un bâtiment, chaque phase alimente des appareils différents : ici une résistance (phase a), une charge inductive (b) et une charge capacitive (c). '
    'Les trois impédances ont le même module (10 Ω) mais pas le même angle : la charge est <b>déséquilibrée</b>. Avec le neutre (K fermé), chaque phase reçoit ses 120 V et le neutre ramène la somme des courants. '
    'Le prof demande aussi de décomposer ces courants en ' + v('compsym') + ', l\'outil qui sert à analyser les défauts. '
    'Si le neutre casse (K ouvert), le point commun n de la charge se déplace (théorème de ' + v('millman') + ') : une phase est en surtension et risque de brûler ses appareils. '
    'Tout se calcule en complexes, avec des ' + v('phaseur', 'phaseurs') + '. C\'est la question 5 du devoir récapitulatif, avec en plus les composantes symétriques.',
    p('Une source triphasée équilibrée, couplée en étoile et de séquence directe, alimente une charge déséquilibrée couplée en étoile (Figure P2). '
      'Le neutre n de la charge est relié au neutre N de la source par un conducteur de neutre d\'impédance négligeable, muni d\'un interrupteur K. Les impédances des lignes sont négligeables.'),
    figure(FX.f2, 'Figure P2 : charge en étoile à quatre fils ; K ouvert simule la rupture du neutre.'),
    '<p>Tensions de phase de la source : V̄<sub>a</sub> = 120∠0° V, V̄<sub>b</sub> = 120∠−120° V, V̄<sub>c</sub> = 120∠120° V</p>'
    '<p>Charge : Z̄<sub>a</sub> = 10 Ω, Z̄<sub>b</sub> = 8 + j6 Ω, Z̄<sub>c</sub> = 6 − j8 Ω ; opérateur a = 1∠120°</p>',
    [('a', 'L\'interrupteur K est fermé. Déterminer les courants de ligne Ī<sub>a</sub>, Ī<sub>b</sub>, Ī<sub>c</sub> et le courant de neutre Ī<sub>N</sub>, sous forme polaire.', 5),
     ('b', 'K fermé. Calculer les composantes symétriques Ī<sub>0</sub>, Ī<sub>1</sub> et Ī<sub>2</sub> des courants de ligne. Vérifier que Ī<sub>N</sub> = 3 Ī<sub>0</sub>.', 5),
     ('c', 'Le conducteur de neutre se rompt (K ouvert). Calculer la tension V̄<sub>nN</sub> du point neutre de la charge par le théorème de Millman, '
           'puis les tensions V̄<sub>an</sub>, V̄<sub>bn</sub> et V̄<sub>cn</sub> aux bornes des trois phases de la charge.', 6),
     ('d', 'Calculer les puissances active P et réactive Q absorbées par la charge, K fermé puis K ouvert. Quelle phase est la plus exposée lorsque le neutre est rompu ? Justifier.', 4)],
    mcq('Devine d\'abord : K fermé, les trois courants valent tous 12 A (même module d\'impédance). Le courant de neutre est-il nul ?',
        ['Non : les courants ne sont plus décalés de 120°, leur somme en phaseurs n\'est pas nulle',
         'Oui : les trois modules sont égaux', 'Oui : la source est équilibrée', 'On ne peut le savoir qu\'avec Millman'],
        0, 'Un système est équilibré si les modules sont égaux <b>et</b> les angles décalés de 120°. Ici Ī<sub>b</sub> est à −156.87° et Ī<sub>c</sub> à 173.13° : '
        'ils ne sont qu\'à 30° l\'un de l\'autre et s\'additionnent presque. On trouvera |I<sub>N</sub>| = 11.43 A, presque autant qu\'un courant de phase.', first=True),
    [('Notes 5, section 1 · Étoile à quatre fils : phase par phase', N5 + '#s1', 'volet a) : chaque phase seule, puis Ī<sub>N</sub> (5.3), (5.4)'),
     ('Notes 5, section 5 · Les composantes symétriques', N5 + '#s5', 'volet b) : Ī<sub>0</sub>, Ī<sub>1</sub>, Ī<sub>2</sub> avec l\'opérateur a, et Ī<sub>N</sub> = 3Ī<sub>0</sub>'),
     ('Notes 5, section 2 · Neutre coupé : la méthode de Millman', N5 + '#s2', 'volet c) : V̄<sub>nN</sub> avec les admittances (5.6), (5.7), avec un simulateur'),
     ('Notes 5, section 4 · Puissances en déséquilibré', N5 + '#s4', 'volet d) : additionner P et Q phase par phase'),
     ('Diaporama 5 (10 min)', D5, 'le déplacement du point n en animation'),
     ('Devoir récapitulatif, question 5', DEV + '#q5', 'la même démarche (neutre fermé puis rompu) sur une autre charge'),
     ('Examen formatif corrigé, problème P2', EXAM + '#p2', 'le même problème en conditions d\'examen')],
    [('Ī<sub>k</sub> = V̄<sub>k</sub>/Z̄<sub>k</sub>  (k = a, b, c)', 'courant de chaque phase avec neutre ; diviser : modules divisés, angles soustraits'),
     ('Ī<sub>N</sub> = Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub>', 'courant de neutre, somme en forme rectangulaire (x + jy)'),
     ('a = 1∠120°,  a² = 1∠240° = 1∠−120°', 'opérateur de rotation : multiplier par a ajoute +120° à l\'angle'),
     ('Ī<sub>0</sub> = (Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub>)/3', 'composante homopolaire (commune aux trois phases)'),
     ('Ī<sub>1</sub> = (Ī<sub>a</sub> + a Ī<sub>b</sub> + a² Ī<sub>c</sub>)/3', 'composante directe (séquence abc)'),
     ('Ī<sub>2</sub> = (Ī<sub>a</sub> + a² Ī<sub>b</sub> + a Ī<sub>c</sub>)/3', 'composante inverse (séquence acb)'),
     ('Ȳ<sub>k</sub> = 1/Z̄<sub>k</sub>', v('admittance') + ' de chaque phase (S)'),
     ('V̄<sub>nN</sub> = (V̄<sub>a</sub>Ȳ<sub>a</sub> + V̄<sub>b</sub>Ȳ<sub>b</sub> + V̄<sub>c</sub>Ȳ<sub>c</sub>)/(Ȳ<sub>a</sub> + Ȳ<sub>b</sub> + Ȳ<sub>c</sub>)', 'Millman (5.6)'),
     ('V̄<sub>kn</sub> = V̄<sub>k</sub> − V̄<sub>nN</sub>', 'tension aux bornes de chaque phase de la charge, neutre rompu (5.7)'),
     ('P = Σ R<sub>k</sub> I<sub>k</sub>²,  Q = Σ X<sub>k</sub> I<sub>k</sub>²', 'puissances totales, phase par phase, avec le courant réel de chaque phase')],
    '<p>Écris d\'abord les impédances en polaire : Z̄<sub>b</sub> = 10∠36.87°, Z̄<sub>c</sub> = 10∠−53.13°. Les courants s\'obtiennent alors de tête (module 12 A, angle = angle de V − angle de Z). '
    'Passe-les en rectangulaire pour faire la somme.</p>'
    '<p>Pour Ī<sub>1</sub> et Ī<sub>2</sub>, fais tourner les angles (a : +120°, a² : +240°) avant d\'additionner : a Ī<sub>b</sub> = 12∠−36.87° et a² Ī<sub>c</sub> = 12∠53.13° donnent des nombres ronds (9.6, 7.2).</p>'
    '<p>Raccourci de Millman : le numérateur ΣV̄<sub>k</sub>Ȳ<sub>k</sub> est exactement Ī<sub>N</sub> du volet a). Il reste à le diviser par ΣȲ<sub>k</sub> = 0.24 + j0.02 S.</p>',
    '<h4>a) K fermé : courants de ligne et de neutre</h4>'
    + p('Avec le neutre (impédance nulle), n est au potentiel de N : chaque phase de la charge est sous la tension de phase de la source, indépendamment des autres.')
    + eq('Z̄<sub>a</sub> = 10∠0° Ω   Z̄<sub>b</sub> = 8 + j6 = 10∠36.870° Ω   Z̄<sub>c</sub> = 6 − j8 = 10∠−53.130° Ω\n'
         'Ī<sub>a</sub> = 120∠0°/10∠0° = 12.000∠0° A              = 12.000 + j0.000\n'
         'Ī<sub>b</sub> = 120∠−120°/10∠36.870° = 12.000∠−156.870° A = −11.035 − j4.714\n'
         'Ī<sub>c</sub> = 120∠120°/10∠−53.130° = 12.000∠173.130° A  = −11.914 + j1.435\n'
         'Ī<sub>N</sub> = (12.000 − 11.035 − 11.914) + j(0 − 4.714 + 1.435) = −10.949 − j3.278 A\n|I<sub>N</sub>| = √(10.949² + 3.278²) = 11.430 A, angle = −180° + 16.67° = −163.33°')
    + rep('Ī<sub>a</sub> = 12∠0° A · Ī<sub>b</sub> = 12∠−156.87° A · Ī<sub>c</sub> = 12∠173.13° A · Ī<sub>N</sub> = 11.430∠−163.33° A')
    + p('Attention à l\'angle de Ī<sub>N</sub> : les deux parties sont négatives, on est dans le 3<sup>e</sup> quadrant. arctan(3.278/10.949) = 16.67° donne seulement l\'angle de référence ; il faut retirer 180°.')
    + '<h4>b) K fermé : composantes symétriques</h4>'
    + eq('Ī<sub>0</sub> = Ī<sub>N</sub>/3 = 11.430∠−163.33°/3 = 3.810∠−163.33° A\n'
         'a Ī<sub>b</sub> = 12∠(−156.87° + 120°) = 12∠−36.87° = 9.600 − j7.200\n'
         'a² Ī<sub>c</sub> = 12∠(173.13° + 240°) = 12∠53.13° = 7.200 + j9.600\n'
         'Ī<sub>1</sub> = (12 + 9.600 − j7.200 + 7.200 + j9.600)/3 = (28.800 + j2.400)/3 = 9.600 + j0.800 = 9.633∠4.76° A\n'
         'a² Ī<sub>b</sub> = 12∠(−156.87° + 240°) = 12∠83.13° = 1.435 + j11.914\n'
         'a Ī<sub>c</sub> = 12∠(173.13° + 120°) = 12∠293.13° = 4.714 − j11.035\n'
         'Ī<sub>2</sub> = (12 + 1.435 + j11.914 + 4.714 − j11.035)/3 = (18.149 + j0.879)/3 = 6.050 + j0.293 = 6.057∠2.77° A\n'
         'Vérification : 3 Ī<sub>0</sub> = 11.430∠−163.33° A = Ī<sub>N</sub>')
    + rep('Ī<sub>0</sub> = 3.810∠−163.33° A · Ī<sub>1</sub> = 9.633∠4.76° A · Ī<sub>2</sub> = 6.057∠2.77° A · 3Ī<sub>0</sub> = Ī<sub>N</sub>')
    + p('Pourquoi Ī<sub>N</sub> = 3Ī<sub>0</sub> ? Les composantes directe et inverse forment chacune trois phaseurs égaux décalés de 120° : leur somme sur les trois phases est nulle. '
        'Seule l\'homopolaire, identique dans les trois phases, s\'additionne et revient par le neutre. Contrôle utile : Ī<sub>0</sub> + Ī<sub>1</sub> + Ī<sub>2</sub> doit redonner Ī<sub>a</sub> = 12∠0°.')
    + '<h4>c) K ouvert : Millman et tensions de la charge</h4>'
    + eq('Ȳ<sub>a</sub> = 1/10 = 0.100 S\nȲ<sub>b</sub> = 1/(8 + j6) = (8 − j6)/100 = 0.080 − j0.060 S\nȲ<sub>c</sub> = 1/(6 − j8) = (6 + j8)/100 = 0.060 + j0.080 S\n'
         'ΣȲ = 0.240 + j0.020 = 0.2408∠4.76° S\nΣV̄Ȳ = Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub> (volet a) = 11.430∠−163.33° A\n'
         'V̄<sub>nN</sub> = 11.430∠−163.33°/0.2408∠4.76° = 47.458∠−168.09° V = −46.438 − j9.790 V\n'
         'V̄<sub>an</sub> = 120 − (−46.438 − j9.790) = 166.438 + j9.790 = 166.725∠3.37° V\n'
         'V̄<sub>bn</sub> = (−60 − j103.923) − (−46.438 − j9.790) = −13.562 − j94.133 = 95.105∠−98.20° V\n'
         'V̄<sub>cn</sub> = (−60 + j103.923) − (−46.438 − j9.790) = −13.562 + j113.713 = 114.519∠96.80° V')
    + rep('V̄<sub>nN</sub> = 47.458∠−168.09° V · V̄<sub>an</sub> = 166.725∠3.37° V · V̄<sub>bn</sub> = 95.105∠−98.20° V · V̄<sub>cn</sub> = 114.519∠96.80° V')
    + FIGP2
    + p('Contrôle : sans neutre, les nouveaux courants (16.673∠3.37°, 9.510∠−135.07°, 11.452∠149.93° A) doivent faire une somme nulle. C\'est le cas : c\'est justement la condition que Millman impose.')
    + '<h4>d) Puissances et phase la plus exposée</h4>'
    + eq('K fermé (12 A dans chaque phase) :\n  P = (10 + 8 + 6) × 12² = 1440 + 1152 + 864 = 3456 W\n  Q = (0 + 6 − 8) × 12² = 864 − 1152 = −288 var\n'
         'K ouvert (I<sub>a</sub> = 166.725/10 = 16.673 A, I<sub>b</sub> = 95.105/10 = 9.510 A, I<sub>c</sub> = 114.519/10 = 11.452 A) :\n'
         '  P = 10 × 16.673² + 8 × 9.510² + 6 × 11.452² = 2779.7 + 723.6 + 786.9 = 4290.2 W\n  Q = 6 × 9.510² − 8 × 11.452² = 542.7 − 1049.2 = −506.5 var')
    + rep('K fermé : P = 3456 W, Q = −288 var (AV) · K ouvert : P = 4290.2 W, Q = −506.5 var (AV)')
    + p('<b>La phase a est la plus exposée</b> : sa tension passe de 120 V à 166.7 V (+39 %) et sa puissance de 1440 W à 2780 W (presque le double). Ses appareils risquent la surchauffe ou le claquage. '
        'Les phases b et c sont au contraire en sous-tension (95 V et 115 V). Raison : le point n a glissé vers −168°, à l\'opposé de V̄<sub>a</sub>, ce qui allonge V̄<sub>an</sub> (voir la figure). '
        'C\'est pourquoi on ne met jamais de fusible ni d\'interrupteur sur un neutre qui alimente des charges déséquilibrées.'),
    [('a) |I<sub>N</sub>| (A)', '11.430', 0.01), ('a) angle de Ī<sub>N</sub> (°)', '-163.33|196.67', ang(163.33)), ('a) angle de Ī<sub>b</sub> (°)', '-156.87|203.13', ang(156.87)),
     ('b) |I<sub>1</sub>| (A)', '9.633', 0.01), ('b) |I<sub>2</sub>| (A)', '6.057', 0.01), ('b) |I<sub>0</sub>| (A)', '3.810', 0.01),
     ('c) |V<sub>nN</sub>| (V)', '47.458', 0.01), ('c) angle de V̄<sub>nN</sub> (°)', '-168.09|191.91', ang(168.09)), ('c) |V<sub>an</sub>| (V)', '166.725', 0.005),
     ('c) |V<sub>bn</sub>| (V)', '95.105', 0.005), ('c) |V<sub>cn</sub>| (V)', '114.519', 0.005),
     ('d) P K fermé (W)', '3456', 0.005), ('d) Q K fermé (var)', '-288', 0.01), ('d) P K ouvert (W)', '4290.2', 0.005), ('d) Q K ouvert (var)', '-506.5', 0.01)]))

# ============================================================ P3
P.append(probleme(
    'P3', 'Transformateur monophasé d\'un poste de distribution', 'Ch. 3 · transformateur monophasé', 20, 25, 3,
    'Le transformateur sur le poteau devant un commerce abaisse 7200 V à 240 V. Pour connaître ses paramètres internes sans l\'ouvrir, on fait deux essais : '
    '<b>à vide</b> côté BT (le courant ne fait que magnétiser le fer : on obtient R<sub>fe</sub> et X<sub>m</sub>, et les pertes fer) et '
    '<b>en court-circuit</b> côté HT (le courant ne traverse que le cuivre : on obtient R<sub>éq</sub>, X<sub>éq</sub> et les pertes cuivre). '
    'Avec ces paramètres et le ' + v('kapp') + ', on prédit ensuite la tension à appliquer au primaire en charge (la <b>régulation</b>) et le <b>rendement</b>. '
    'C\'est exactement l\'enchaînement des questions 1 et 2 du devoir récapitulatif, en un seul problème.',
    p('Un transformateur monophasé alimente un petit bâtiment commercial. Pour le caractériser, on a réalisé l\'essai à vide côté basse tension et l\'essai en court-circuit côté haute tension. '
      'On utilise ensuite le schéma équivalent simplifié de Kapp de la Figure P3, dont les paramètres sont ramenés au primaire (HT).'),
    figure(FX.f3, 'Figure P3 : schéma équivalent simplifié (Kapp) ramené au primaire.'),
    '<p>Plaque : 50 kVA, 7 200 V/240 V, 60 Hz</p><p>Essai à vide (côté BT, HT ouvert) : V<sub>0</sub> = 240 V, I<sub>0</sub> = 4.1 A, P<sub>0</sub> = 310 W</p>'
    '<p>Essai en court-circuit (côté HT, BT en court-circuit) : V<sub>cc</sub> = 252 V, I<sub>cc</sub> = 6.944 A, P<sub>cc</sub> = 720 W</p>'
    '<p>Charge du bâtiment : 40 kVA, ' + s('FP') + ' = 0.80 ' + s('AR') + ', sous V<sub>2</sub> = 240 V</p>',
    [('a', 'Calculer le rapport de transformation m et les courants nominaux I<sub>1n</sub> et I<sub>2n</sub>. L\'essai en court-circuit a-t-il été réalisé au courant nominal ?', 3),
     ('b', 'À partir de l\'essai à vide, calculer le facteur de puissance à vide, les courants I<sub>fe</sub> et I<sub>m</sub>, puis R<sub>fe</sub> et X<sub>m</sub> vus du côté BT. '
           'Ramener ces deux paramètres au primaire.', 5),
     ('c', 'À partir de l\'essai en court-circuit, calculer Z<sub>éq</sub>, R<sub>éq</sub> et X<sub>éq</sub> ramenés au primaire, ainsi que la tension de court-circuit relative u<sub>cc</sub> en %.', 4),
     ('d', 'Le transformateur alimente la charge du bâtiment (40 kVA, FP = 0.80 AR, V<sub>2</sub> = 240 V). À l\'aide du schéma de la Figure P3, calculer le courant Ī<sub>2</sub>′ '
           'ramené au primaire, la tension V̄<sub>1</sub> à appliquer au primaire (module et angle) et la régulation ε en %. Comparer avec la formule approchée.', 4),
     ('e', 'Calculer le rendement à cette charge. Déterminer ensuite le taux de charge x<sub>opt</sub> qui donne le rendement maximal, la puissance apparente correspondante '
           'et la valeur de ce rendement maximal pour le même facteur de puissance.', 4)],
    mcq('Devine d\'abord : R<sub>fe</sub> = 185.8 Ω est trouvée par l\'essai à vide, fait côté BT. Pour la ramener au primaire (HT), on la multiplie par…',
        ['m² = 900', 'm = 30', '1/m² = 1/900', 'rien : une résistance ne change pas'],
        0, 'Une impédance se ramène par le <b>carré</b> du rapport : la tension est multipliée par m et le courant divisé par m, donc V/I est multiplié par m². '
        'Vue du côté HT, R<sub>fe</sub>′ = 900 × 185.8 Ω = 167.2 kΩ. L\'essai en court-circuit, lui, est fait côté HT : R<sub>éq</sub> et X<sub>éq</sub> sont déjà au primaire.', first=True),
    [('Notes 3, section 3 · Schéma équivalent', N3 + '#s3', 'ramener une impédance, une tension, un courant ; le schéma de Kapp'),
     ('Notes 3, section 4 · Les essais à vide et en court-circuit', N3 + '#s4', 'volets a), b), c) : relations (3.23) à (3.26), avec un simulateur'),
     ('Notes 3, section 5 · La régulation de tension', N3 + '#s5', 'volet d) : V̄<sub>1</sub> = V̄<sub>2</sub>′ + Z̄<sub>éq</sub>Ī<sub>2</sub>′ et la formule approchée (3.28)'),
     ('Notes 3, section 6 · Pertes et rendement', N3 + '#s6', 'volet e) : η, x<sub>opt</sub> et η<sub>max</sub> (3.29), (3.30)'),
     ('Diaporama 3 (10 min)', D3, 'diapos « Les deux essais » et « Régulation et rendement »'),
     ('Devoir récapitulatif, questions 1 et 2', DEV + '#q1', 'les essais, puis le transformateur en charge (<a href="' + DEV + '#q2" target="_blank">Q2</a>), sur un autre transformateur'),
     ('Examen formatif corrigé, problème P3', EXAM + '#p3', 'le même problème en conditions d\'examen')],
    [('m = V<sub>1n</sub>/V<sub>2n</sub>,  I<sub>1n</sub> = S<sub>n</sub>/V<sub>1n</sub>,  I<sub>2n</sub> = S<sub>n</sub>/V<sub>2n</sub>', 'rapport et courants nominaux'),
     ('FP<sub>0</sub> = P<sub>0</sub>/(V<sub>0</sub> I<sub>0</sub>)', 'facteur de puissance à vide'),
     ('I<sub>fe</sub> = P<sub>0</sub>/V<sub>0</sub>,  I<sub>m</sub> = √(I<sub>0</sub>² − I<sub>fe</sub>²)', 'parties active et magnétisante du courant à vide'),
     ('R<sub>fe</sub> = V<sub>0</sub>/I<sub>fe</sub> = V<sub>0</sub>²/P<sub>0</sub>,  X<sub>m</sub> = V<sub>0</sub>/I<sub>m</sub>', 'branche magnétisante, du côté de l\'essai (BT)'),
     ('Z′ = m² Z', 'ramener une impédance du côté BT au côté HT'),
     ('Z<sub>éq</sub> = V<sub>cc</sub>/I<sub>cc</sub>,  R<sub>éq</sub> = P<sub>cc</sub>/I<sub>cc</sub>²,  X<sub>éq</sub> = √(Z<sub>éq</sub>² − R<sub>éq</sub>²)', 'impédance série, du côté de l\'essai (HT)'),
     ('u<sub>cc</sub> = V<sub>cc</sub>/V<sub>1n</sub> × 100 %', 'tension de court-circuit relative'),
     ('Ī<sub>2</sub>′ = (S/V<sub>2</sub>)/m ∠−φ,  V̄<sub>2</sub>′ = m V<sub>2</sub>∠0°', 'courant et tension secondaires ramenés au primaire ; −φ car AR'),
     ('V̄<sub>1</sub> = V̄<sub>2</sub>′ + (R<sub>éq</sub> + jX<sub>éq</sub>)Ī<sub>2</sub>′', 'loi des mailles dans le schéma de Kapp'),
     ('ε = (V<sub>1</sub>/m − V<sub>2</sub>)/V<sub>2</sub>', 'régulation (3.27)'),
     ('ε ≈ (R<sub>éq</sub> cos φ + X<sub>éq</sub> sin φ) I<sub>2</sub>′/V<sub>1n</sub>', 'formule approchée (3.28)'),
     ('η = P/(P + p<sub>fer</sub> + x² P<sub>cc</sub>),  x = S/S<sub>n</sub>', 'rendement ; p<sub>fer</sub> = P<sub>0</sub>, P<sub>cc</sub> = pertes cuivre nominales'),
     ('x<sub>opt</sub> = √(p<sub>fer</sub>/P<sub>cc</sub>)', 'rendement maximal quand pertes cuivre = pertes fer')],
    '<p><b>Volet a)</b> : compare I<sub>cc</sub> à I<sub>1n</sub>. S\'ils sont égaux, P<sub>cc</sub> = 720 W sont directement les pertes cuivre nominales (pas de correction (I<sub>n</sub>/I<sub>cc</sub>)²).</p>'
    '<p><b>Volets b) et c)</b> : à vide, circuit <b>parallèle</b> (sépare I<sub>0</sub> en I<sub>fe</sub> et I<sub>m</sub>, triangle rectangle). En court-circuit, circuit <b>série</b> (Z<sub>éq</sub> est l\'hypoténuse). '
    'Les résultats sont du côté où l\'essai a été fait.</p>'
    '<p><b>Volet d)</b> : tout au primaire. V̄<sub>2</sub>′ = 7200∠0°, Ī<sub>2</sub>′ = 40 000/7200 = 5.556 A à −36.87°. Écris Ī<sub>2</sub>′ en a − jb, multiplie par Z̄<sub>éq</sub>, ajoute 7200.</p>'
    '<p><b>Volet e)</b> : x = 40/50 = 0.8. Au rendement maximal, les pertes totales valent 2 × p<sub>fer</sub>.</p>',
    '<h4>a) Rapport et courants nominaux</h4>'
    + eq('m = 7200/240 = 30\nI<sub>1n</sub> = 50 000/7200 = 6.944 A\nI<sub>2n</sub> = 50 000/240 = 208.333 A')
    + rep('m = 30 · I<sub>1n</sub> = 6.944 A · I<sub>2n</sub> = 208.333 A')
    + p('I<sub>cc</sub> = 6.944 A = I<sub>1n</sub> : <b>oui</b>, l\'essai est fait au courant nominal, donc P<sub>cc</sub> = 720 W sont les pertes cuivre nominales. '
        'On voit aussi pourquoi on fait cet essai côté HT : il ne faut que 6.9 A, contre 208 A côté BT.')
    + '<h4>b) Essai à vide (côté BT)</h4>'
    + eq('FP<sub>0</sub> = 310/(240 × 4.1) = 310/984 = 0.315   (φ<sub>0</sub> = 71.64°)\nI<sub>fe</sub> = 310/240 = 1.292 A\nI<sub>m</sub> = √(4.1² − 1.292²) = √(16.810 − 1.668) = 3.891 A\n'
         'R<sub>fe</sub> = 240/1.292 = 185.806 Ω   (ou 240²/310)\nX<sub>m</sub> = 240/3.891 = 61.677 Ω\nau primaire (× m² = 900) : R<sub>fe</sub>′ = 167.226 kΩ   X<sub>m</sub>′ = 55.510 kΩ')
    + rep('FP<sub>0</sub> = 0.315 · I<sub>fe</sub> = 1.292 A · I<sub>m</sub> = 3.891 A · R<sub>fe</sub> = 185.806 Ω · X<sub>m</sub> = 61.677 Ω (BT) · R<sub>fe</sub>′ = 167.226 kΩ · X<sub>m</sub>′ = 55.510 kΩ')
    + p('Erreur classique : X<sub>m</sub> = V<sub>0</sub>/I<sub>0</sub> = 58.5 Ω. Elle oublie que I<sub>0</sub> contient aussi la partie active I<sub>fe</sub>, qui passe dans R<sub>fe</sub>. Le FP à vide très faible (0.315) montre que le courant à vide est surtout magnétisant.')
    + '<h4>c) Essai en court-circuit (côté HT)</h4>'
    + eq('Z<sub>éq</sub> = 252/6.944 = 36.290 Ω\nR<sub>éq</sub> = 720/6.944² = 720/48.219 = 14.932 Ω\nX<sub>éq</sub> = √(36.290² − 14.932²) = √(1316.97 − 222.96) = 33.076 Ω\nu<sub>cc</sub> = 252/7200 = 0.035')
    + rep('Z<sub>éq</sub> = 36.290 Ω · R<sub>éq</sub> = 14.932 Ω · X<sub>éq</sub> = 33.076 Ω (au primaire) · u<sub>cc</sub> = 3.5 %')
    + p('Il suffit de 3.5 % de la tension nominale pour faire passer le courant nominal : le flux est très faible, les pertes fer sont négligeables dans P<sub>cc</sub>. L\'essai étant fait côté HT, aucune conversion n\'est nécessaire.')
    + '<h4>d) Tension primaire et régulation</h4>'
    + eq('V̄<sub>2</sub>′ = 30 × 240 = 7200∠0° V\nI<sub>2</sub>′ = 40 000/7200 = 5.556 A, φ = arccos 0.80 = 36.870°\nĪ<sub>2</sub>′ = 5.556∠−36.870° = 4.444 − j3.333 A\n'
         'Z̄<sub>éq</sub>Ī<sub>2</sub>′ = (14.932 + j33.076)(4.444 − j3.333)\n         = (14.932 × 4.444 + 33.076 × 3.333) + j(33.076 × 4.444 − 14.932 × 3.333)\n         = 176.6 + j97.2 V\n'
         'V̄<sub>1</sub> = 7200 + 176.6 + j97.2 = 7376.6 + j97.2 = 7377.3∠0.76° V\n'
         'ε = (V<sub>1</sub>/m − V<sub>2</sub>)/V<sub>2</sub> = (7377.3/30 − 240)/240 = (245.91 − 240)/240 = 2.462 %\n'
         'approchée : ε ≈ (14.932 × 0.8 + 33.076 × 0.6) × 5.556/7200 = 31.791 × 5.556/7200 = 2.453 %')
    + rep('Ī<sub>2</sub>′ = 5.556∠−36.87° A · V̄<sub>1</sub> = 7377.3∠0.76° V · ε = 2.462 % (approchée : 2.453 %)')
    + p('La formule approchée ne garde que la projection de la chute sur V̄<sub>2</sub>′ (176.6 V) et néglige la partie en quadrature (97.2 V), qui ne change presque pas le module : écart de 0.01 point seulement, '
        'parce que u<sub>cc</sub> est petit. Pour le « comparer » demandé, écris les deux valeurs et l\'écart relatif (environ 0.4 %).')
    + '<h4>e) Rendement et rendement maximal</h4>'
    + eq('x = 40/50 = 0.8   P = 40 × 0.8 = 32 kW\np<sub>fer</sub> = 310 W   p<sub>cu</sub> = 0.8² × 720 = 460.8 W\nη = 32 000/(32 000 + 310 + 460.8) = 32 000/32 770.8 = 0.9765\n'
         'x<sub>opt</sub> = √(310/720) = 0.656   →   S<sub>opt</sub> = 0.656 × 50 = 32.808 kVA\nP<sub>opt</sub> = 32.808 × 0.8 = 26.247 kW, pertes = 310 + 310 = 620 W\nη<sub>max</sub> = 26 247/(26 247 + 620) = 0.9769')
    + rep('η = 97.65 % · x<sub>opt</sub> = 0.656 · S<sub>opt</sub> = 32.808 kVA · η<sub>max</sub> = 97.69 %')
    + p('À 80 % de charge, on est déjà au-dessus de l\'optimum (65.6 %) : les pertes cuivre (461 W) dépassent les pertes fer (310 W). Mais la courbe du rendement est très plate près du maximum : 0.04 point d\'écart seulement.'),
    [('a) I<sub>2n</sub> (A)', '208.333', 0.005), ('b) FP<sub>0</sub>', '0.315', 0.005), ('b) I<sub>m</sub> (A)', '3.891', 0.01), ('b) R<sub>fe</sub> BT (Ω)', '185.806', 0.01),
     ('b) X<sub>m</sub> BT (Ω)', '61.677', 0.01), ('b) X<sub>m</sub>′ au primaire (kΩ)', '55.510', 0.01), ('c) R<sub>éq</sub> (Ω)', '14.932', 0.01), ('c) X<sub>éq</sub> (Ω)', '33.076', 0.01),
     ('c) u<sub>cc</sub> (%)', '3.5', 0.005), ('d) |V<sub>1</sub>| (V)', '7377.3', 0.002), ('d) angle de V̄<sub>1</sub> (°)', '0.76', 0.15), ('d) ε (%)', '2.462|2.453', 0.01),
     ('e) η (%)', '97.65', 0.002), ('e) x<sub>opt</sub>', '0.656', 0.01), ('e) η<sub>max</sub> (%)', '97.69', 0.002)]))

# ============================================================ P4
P.append(probleme(
    'P4', 'Moteur asynchrone d\'une pompe', 'Ch. 7 · machine asynchrone', 25, 35, 4,
    'Un moteur asynchrone (' + s('MAS') + ') à cage entraîne une pompe : c\'est l\'usage industriel le plus courant. Le problème a trois parties. '
    '<b>Le bilan de puissance</b> (volets a à c) : de la puissance électrique absorbée, on retire les pertes une à une jusqu\'à la puissance sur l\'arbre, puis on en tire le couple ; le ' + v('glissement') + ' partage la puissance du rotor. '
    '<b>Le démarrage</b> (volet d) : rotor immobile (s = 1), le courant est énorme ; le prof demande de justifier qu\'on néglige la branche magnétisante. '
    '<b>Le variateur</b> (volet e) : en gardant ' + s('Vf') + ' constant, on fait tourner la pompe moins vite (moins de débit) avec la même vitesse de glissement. '
    'Ce sont les questions 6 et 7 du devoir récapitulatif réunies.',
    p('Un moteur asynchrone triphasé à cage entraîne une pompe. Les mesures au point nominal et les essais donnent les valeurs ci-dessous. '
      'Le schéma équivalent par phase du moteur (étoile équivalente, modèle en L) est celui de la Figure P4.'),
    figure(FX.f4, 'Figure P4 : schéma équivalent par phase en L (étoile équivalente).') + FLOW6,
    '<p>Plaque : 600 V, 60 Hz, 6 pôles (p = 6), couplage étoile</p><p>Point nominal : I<sub>L</sub> = 28 A, ' + s('FP') + ' = 0.85 ' + s('AR') + ', n = 1 176 tr/min</p>'
    '<p>Résistance mesurée entre deux bornes du stator : R<sub>LL</sub> = 0.50 Ω ; pertes fer p<sub>fer</sub> = 420 W ; pertes mécaniques p<sub>méc</sub> = 300 W</p>'
    '<p>Schéma équivalent par phase : R<sub>1</sub> = 0.25 Ω, R<sub>2</sub>′ = 0.28 Ω, X<sub>eq</sub> = 2.4 Ω, X<sub>m</sub> = 40 Ω</p>',
    [('a', 'Calculer la vitesse de synchronisme n<sub>s</sub>, le glissement nominal s et la fréquence f<sub>r</sub> des courants rotoriques.', 3),
     ('b', 'Calculer la puissance absorbée P<sub>a</sub>, les pertes Joule au stator p<sub>js</sub> et la puissance transmise au rotor P<sub>tr</sub> au point nominal.', 5),
     ('c', 'Poursuivre le bilan nominal : pertes Joule au rotor p<sub>jr</sub>, puissance électromagnétique P<sub>em</sub>, puissance utile P<sub>u</sub>, rendement η et couple utile T<sub>u</sub>.', 6),
     ('d', 'Démarrage direct sous 600 V (s = 1). Comparer l\'impédance de la branche de magnétisation à celle de la branche série au démarrage. En déduire un schéma équivalent simplifié '
           'pour le démarrage et justifier la simplification : quelles grandeurs change-t-elle, et de combien ? Avec ce schéma, calculer le courant de démarrage, son rapport au courant nominal '
           'et le couple de démarrage T<sub>d</sub>. Le moteur pourrait-il démarrer s\'il devait fournir dès l\'arrêt son couple utile nominal ? Justifier.', 6),
     ('e', 'Le moteur est alimenté par un variateur à V/f constant pour réduire le débit. À 45 Hz et au même couple (même vitesse de glissement), calculer la tension de ligne appliquée, '
           'la nouvelle vitesse de synchronisme et la vitesse du moteur.', 5)],
    mcq('Devine d\'abord : à V/f constant, on passe de 60 Hz à 45 Hz au même couple. Qu\'est-ce qui reste constant ?',
        ['La vitesse de glissement n<sub>s</sub> − n (24 tr/min)', 'Le glissement s (2 %)', 'La vitesse du moteur n', 'La tension de ligne'],
        0, 'À flux constant, la courbe couple-vitesse se translate sans changer de forme : à couple égal, l\'écart n<sub>s</sub> − n (en tr/min) est le même. '
        'Le glissement relatif, lui, augmente : 24/900 = 2.7 %. Garder s = 2 % donnerait 882 tr/min au lieu de 876.', first=True),
    [('Notes 7, section 2 · Le glissement', N7 + '#s2', 'volet a) : n<sub>s</sub> = 120f/p, s et f<sub>r</sub> = s f (7.1), (7.2)'),
     ('Notes 7, section 3 · Le bilan de puissance', N7 + '#s3', 'volets b) et c) : (7.5) à (7.8), avec un simulateur du bilan'),
     ('Notes 7, section 4 · Le schéma équivalent et les essais', N7 + '#s4', 'volet d) : le modèle en L, X<sub>m</sub> aux bornes'),
     ('Notes 7, section 5 · Le démarrage', N7 + '#s5', 'volet d) : s = 1, courant et couple de démarrage'),
     ('Notes 7, section 6 · Couple-vitesse et commande V/f', N7 + '#s6', 'volet e) : vitesse de glissement conservée (7.10), (7.11)'),
     ('Diaporama 7 (10 min)', D7, 'le champ tournant, le bilan et la courbe couple-vitesse qui glisse avec la fréquence'),
     ('Exercices 7', EX7, 'plaque, glissement, couple et démarrages : problèmes courts et problème d\'examen'),
     ('Devoir récapitulatif, questions 6 et 7', DEV + '#q6', 'le bilan de puissance, puis le schéma équivalent, le démarrage et V/f (<a href="' + DEV + '#q7" target="_blank">Q7</a>)'),
     ('Examen formatif corrigé, problème P4', EXAM + '#p4', 'le même problème en conditions d\'examen')],
    [('n<sub>s</sub> = 120 f/p', 'vitesse du champ (tr/min) ; p : nombre <b>total</b> de pôles'),
     ('s = (n<sub>s</sub> − n)/n<sub>s</sub>,  f<sub>r</sub> = s f', 'glissement ; fréquence des courants du rotor'),
     ('P<sub>a</sub> = √3 V<sub>L</sub> I<sub>L</sub> cos φ', 'puissance absorbée (W)'),
     ('p<sub>js</sub> = 1.5 R<sub>LL</sub> I<sub>L</sub>²', 'pertes Joule stator ; R<sub>LL</sub> entre deux bornes (= 3 R<sub>1</sub> I<sub>L</sub>² en étoile, R<sub>1</sub> = R<sub>LL</sub>/2)'),
     ('P<sub>tr</sub> = P<sub>a</sub> − p<sub>js</sub> − p<sub>fer</sub>', 'puissance transmise au rotor par l\'entrefer'),
     ('p<sub>jr</sub> = s P<sub>tr</sub>,  P<sub>em</sub> = (1 − s) P<sub>tr</sub>', 'partage de la puissance rotor'),
     ('P<sub>u</sub> = P<sub>em</sub> − p<sub>méc</sub>,  η = P<sub>u</sub>/P<sub>a</sub>', 'puissance utile et rendement'),
     ('T<sub>u</sub> = P<sub>u</sub>/ω,  ω = 2πn/60', 'couple utile, avec la vitesse <b>réelle</b>'),
     ('V = V<sub>L</sub>/√3', 'tension par phase de l\'étoile équivalente'),
     ('Z̄<sub>série</sub>(s = 1) = R<sub>1</sub> + R<sub>2</sub>′ + jX<sub>eq</sub>', 'branche série au démarrage'),
     ('I<sub>d</sub> = V/|Z̄<sub>série</sub>|,  T<sub>d</sub> = 3 I<sub>d</sub>² R<sub>2</sub>′/ω<sub>s</sub>', 'courant et couple de démarrage ; ω<sub>s</sub> = 2π n<sub>s</sub>/60'),
     ('V/f constant : V′ = V × f′/f,  n′ = n<sub>s</sub>′ − (n<sub>s</sub> − n)', 'tension et vitesse au même couple')],
    '<p>Suis la chaîne P<sub>a</sub> → P<sub>tr</sub> → P<sub>em</sub> → P<sub>u</sub> sans sauter d\'étape (voir le schéma du flux sous la figure). Les pertes fer sont retirées <b>au stator</b>, avant P<sub>tr</sub>.</p>'
    '<p>Pour le volet d), ne calcule pas une impédance parallèle compliquée : compare simplement |0.53 + j2.4| à 40 Ω. Dans le modèle en L, X<sub>m</sub> est aux bornes : '
    'elle ne change pas Ī<sub>2</sub>′, donc pas le couple, seulement le courant de ligne (on l\'ajoute en phaseurs pour chiffrer l\'écart).</p>'
    '<p>Pour « peut-il démarrer à couple nominal ? », compare T<sub>d</sub> à T<sub>u</sub> du volet c).</p>',
    '<h4>a) Vitesse de synchronisme, glissement, fréquence rotorique</h4>'
    + eq('n<sub>s</sub> = 120 × 60/6 = 1200 tr/min\ns = (1200 − 1176)/1200 = 24/1200 = 0.020\nf<sub>r</sub> = s f = 0.020 × 60 = 1.2 Hz')
    + rep('n<sub>s</sub> = 1200 tr/min · s = 0.020 (2 %) · f<sub>r</sub> = 1.2 Hz')
    + p('p = 6 est le nombre <b>total</b> de pôles (notation du cours), d\'où 120 f/p. Le rotor voit le champ défiler à seulement 24 tr/min : ses courants ont une fréquence très basse.')
    + '<h4>b) Puissance absorbée, pertes Joule stator, puissance transmise</h4>'
    + eq('P<sub>a</sub> = √3 × 600 × 28 × 0.85 = 24 733.7 W\np<sub>js</sub> = 1.5 × 0.50 × 28² = 588.0 W   (= 3 × 0.25 × 28², car R<sub>1</sub> = R<sub>LL</sub>/2)\nP<sub>tr</sub> = 24 733.7 − 588.0 − 420 = 23 725.7 W')
    + rep('P<sub>a</sub> = 24 733.7 W · p<sub>js</sub> = 588.0 W · P<sub>tr</sub> = 23 725.7 W')
    + '<h4>c) Fin du bilan nominal</h4>'
    + eq('p<sub>jr</sub> = s P<sub>tr</sub> = 0.020 × 23 725.7 = 474.5 W\nP<sub>em</sub> = (1 − s) P<sub>tr</sub> = 23 725.7 − 474.5 = 23 251.2 W\nP<sub>u</sub> = 23 251.2 − 300 = 22 951.2 W\n'
         'η = 22 951.2/24 733.7 = 0.9279\nω = 2π × 1176/60 = 123.150 rad/s\nT<sub>u</sub> = 22 951.2/123.150 = 186.37 N·m')
    + rep('p<sub>jr</sub> = 474.5 W · P<sub>em</sub> = 23 251.2 W · P<sub>u</sub> = 22 951.2 W · η = 92.79 % · T<sub>u</sub> = 186.37 N·m')
    + p('Le couple électromagnétique se calcule, lui, avec la vitesse du champ : T<sub>em</sub> = P<sub>tr</sub>/ω<sub>s</sub> = 23 725.7/125.664 = 188.80 N·m. L\'écart avec T<sub>u</sub> correspond aux frottements.')
    + '<h4>d) Démarrage direct</h4>'
    + eq('V = 600/√3 = 346.410 V\nbranche série à s = 1 : Z̄ = 0.25 + 0.28 + j2.4 = 0.53 + j2.4 = 2.458∠77.55° Ω\nbranche de magnétisation : X<sub>m</sub> = 40 Ω, soit 40/2.458 = 16.3 fois plus grande')
    + p('<b>Schéma simplifié</b> : on supprime la branche de magnétisation, il ne reste que la branche série. <b>Justification</b> : elle ne prend que I<sub>m</sub> = 346.410/40 = 8.660 A, '
        'contre environ 141 A dans la branche série. Elle est aux bornes du modèle en L, donc elle ne change <b>ni Ī<sub>2</sub>′ ni le couple</b>, seulement le courant de ligne : '
        'exact Ī<sub>L</sub> = Ī<sub>2</sub>′ + Ī<sub>m</sub> = 149.41∠−78.26° A, simplifié 140.94 A, soit environ 6 % de moins.')
    + eq('I<sub>d</sub> = 346.410/2.458 = 140.94 A   →   I<sub>d</sub>/I<sub>n</sub> = 140.94/28 = 5.03\nω<sub>s</sub> = 2π × 1200/60 = 125.664 rad/s\n'
         'T<sub>d</sub> = 3 × 140.94² × 0.28/125.664 = 132.79 N·m')
    + rep('|Z̄<sub>série</sub>| = 2.458 Ω ≪ 40 Ω · I<sub>d</sub> = 140.94 A (5.03 I<sub>n</sub>) · T<sub>d</sub> = 132.79 N·m')
    + p('<b>Démarrage à couple nominal ? Non</b> : T<sub>d</sub> = 132.8 N·m &lt; T<sub>u,n</sub> = 186.4 N·m, le moteur ne décollerait pas. Il démarre ici parce qu\'une pompe centrifuge '
        'demande un couple presque nul à l\'arrêt (son couple croît comme n²).')
    + '<h4>e) Variateur à V/f constant</h4>'
    + eq('V<sub>L</sub> = 600 × 45/60 = 450 V   (10 V/Hz conservés)\nn<sub>s</sub> = 120 × 45/6 = 900 tr/min\nvitesse de glissement : 1200 − 1176 = 24 tr/min (inchangée)\nn = 900 − 24 = 876 tr/min')
    + rep('V<sub>L</sub> = 450 V · n<sub>s</sub> = 900 tr/min · n = 876 tr/min')
    + p('Piège : garder s = 2 % donnerait 882 tr/min. À V/f constant, c\'est la vitesse de glissement en tr/min qui est conservée, pas le glissement en %.'),
    [('a) n<sub>s</sub> (tr/min)', '1200', 0.002), ('a) s', '0.02', 0.01), ('a) f<sub>r</sub> (Hz)', '1.2', 0.01),
     ('b) P<sub>a</sub> (W)', '24733.7', 0.003), ('b) p<sub>js</sub> (W)', '588', 0.005), ('b) P<sub>tr</sub> (W)', '23725.7', 0.003),
     ('c) p<sub>jr</sub> (W)', '474.5', 0.01), ('c) P<sub>u</sub> (W)', '22951.2', 0.003), ('c) η (%)', '92.79', 0.002), ('c) T<sub>u</sub> (N·m)', '186.37', 0.01),
     ('d) |Z̄<sub>série</sub>| (Ω)', '2.458', 0.01), ('d) I<sub>d</sub> (A)', '140.94', 0.01), ('d) T<sub>d</sub> (N·m)', '132.79', 0.01),
     ('e) V<sub>L</sub> (V)', '450', 0.005), ('e) n (tr/min)', '876', 0.003)]))

# ============================================================ P5
# horloge des phaseurs pour le 1er cas (Yd5)
fc = ''
from math import cos, sin, radians  # noqa: E402
cx, cy, R = 150, 165, 95
fc += '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#30363d"/>' % (cx, cy, R + 12)
for hh in range(12):
    a_ = radians(90 - 30 * hh)
    fc += T(cx + (R + 26) * cos(a_), cy - (R + 26) * sin(a_) + 4, str(hh if hh else 12), 10, fill='#6e7681')


def _ar(deg, col, lab, k=1.0, dash=False):
    x2, y2 = cx + k * R * cos(radians(deg)), cy - k * R * sin(radians(deg))
    return ('<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.4"%s marker-end="url(#fa5%s)"/>' % (cx, cy, x2, y2, col, ' stroke-dasharray="5 3"' if dash else '', col[1:])
            + (T(cx - 8, cy - k * R + 26, lab, 11, 'end', col) if deg == 90 else
               T(cx + (k * R + 16) * cos(radians(deg)), cy - (k * R + 16) * sin(radians(deg)) + 4, lab, 11, fill=col)))


def horloge(x0, titre, vecs, sous):
    h = '<g transform="translate(%d,0)">' % x0 + fc
    for deg, col, lab, k, dash in vecs:
        h += _ar(deg, col, lab, k, dash)
    return h + T(cx, 20, titre, 13, fill='#cfe3f7', weight='600') + T(cx, 320, sous, 11, fill='#9aa4b2') + '</g>'


# Convention de l'horloge : V̄_AB sur « midi » (vers le haut). Un angle θ (référence V̄_AB à 0°) est dessiné à 90° + θ.
HC = svg(640, 330, markers('fa5', ['#6cb6ff', '#7ee787']) +
         horloge(0, '1er cas : Yd5', [(90, '#6cb6ff', 'V̄' + SB('AB'), 1.0, False), (60, '#6cb6ff', 'V̄' + SB('AN') + ' et V̄' + SB('ca'), 0.62, True),
                                     (90 - 150, '#7ee787', 'V̄' + SB('ab'), 0.85, False)], 'V̄' + SB('ab') + ' sur 5 h : 150° de retard')
         + horloge(330, '2e cas : Dy11', [(90, '#6cb6ff', 'V̄' + SB('AB'), 1.0, False), (30, '#6cb6ff', 'V̄' + SB('AC') + ' et V̄' + SB('nc'), 0.62, True),
                                         (120, '#7ee787', 'V̄' + SB('ab'), 0.85, False)], 'V̄' + SB('ab') + ' sur 11 h : 30° d\'avance'))
FIGP5 = figure(HC, 'L\'horloge de l\'indice : V̄<sub>AB</sub> (bleu) sur midi, V̄<sub>ab</sub> (vert) indique l\'heure. En tirets, la colonne lue : tension HT de l\'enroulement et tension BT de la même colonne, en phase.')

P.append(probleme(
    'P5', 'Couplage et indice horaire de deux transformateurs triphasés', 'Ch. 8 · transformateurs triphasés', 10, 15, 3,
    'Deux transformateurs triphasés ne peuvent être branchés en parallèle que si leurs tensions BT sont <b>en phase</b>. La dénomination (par exemple Dyn11) le dit en abrégé : '
    'les lettres donnent le couplage de chaque côté (majuscule pour la HT), et l\'' + v('indice') + ' h donne le déphasage de la BT sur la HT, en multiples de 30°. '
    'Ici, on ne donne que le schéma de câblage : il faut d\'abord reconnaître étoile ou triangle de chaque côté, puis lire <b>une colonne</b> (deux enroulements de la même rangée, en phase) '
    'pour trouver l\'angle de V̄<sub>ab</sub>. Le prof exige les détails de la méthode : la réponse seule ne vaut presque rien.',
    p('Déterminer la dénomination complète des deux transformateurs triphasés de la Figure P5. Le système est triphasé, équilibré, en séquence directe.')
    + p('Sur chaque schéma, A, B et C sont les bornes de ligne HT et a, b, c les bornes de ligne BT. Les deux enroulements d\'une même rangée sont bobinés sur la même colonne du noyau : '
        'leurs tensions, comptées de la borne marquée (•) vers l\'autre borne, sont en phase. Aucun neutre n\'est sorti.')
    + p('<b>Des détails de votre analyse sur la détermination de l\'indice horaire doivent être fournis.</b>'),
    figure(FX.f5, 'Figure P5 : raccordement des enroulements des deux transformateurs (redessiné ; HT en bleu, BT en violet).'),
    '<p>Système triphasé équilibré, séquence directe ; repère du cours : V̄<sub>AB</sub> à 0°, h = (θ<sub>AB</sub> − θ<sub>ab</sub>)/30°</p>',
    [('a', 'Donner la dénomination complète du transformateur du 1er cas (lettres et indice horaire). Justifier l\'indice par la lecture d\'une colonne : angle de la tension de l\'enroulement HT, '
           'angle de la tension de l\'enroulement BT de la même colonne, angle de V̄<sub>ab</sub>, puis calcul de h.', 5),
     ('b', 'Même question pour le transformateur du 2e cas.', 5)],
    mcq('Devine d\'abord : un transformateur Yd ou Dy (couplages différents des deux côtés) a toujours un indice horaire…',
        ['impair (1, 5, 7, 11…)', 'pair (0, 2, 4…)', 'égal à 0 ou à 6', 'égal à 11'],
        0, 'Passer de l\'étoile au triangle ajoute toujours un décalage de 30° (ou 30° + un multiple de 60°) : l\'indice est impair. Yy et Dd donnent un indice pair. '
        'C\'est un contrôle rapide à écrire dans la justification.', first=True),
    [('Notes 8, section 2 · Couplages et rapport global', N8 + '#s2', 'reconnaître étoile et triangle sur un schéma, la notation Dyn'),
     ('Notes 8, section 4 · L\'indice horaire', N8 + '#s4', 'définition de h, règle de parité, horloge'),
     ('Notes 8, section 5 · Trouver l\'indice à partir d\'un schéma', N8 + '#s5', 'exactement cette question : la méthode en 4 étapes'),
     ('Diaporama 8 (10 min)', D8, 'l\'horloge de l\'indice en animation'),
     ('Exercices 8', EX8, 'désignation, parité et calcul de l\'indice horaire sur d\'autres schémas'),
     ('Examen formatif corrigé, problème P5', EXAM + '#p5', 'le même problème en conditions d\'examen')],
    [('V̄<sub>AB</sub> = V∠0°,  V̄<sub>BC</sub> = V∠−120°,  V̄<sub>CA</sub> = V∠+120°', 'tensions de ligne HT, séquence directe, référence du cours'),
     ('V̄<sub>AN</sub> = V̄<sub>AB</sub>/√3 ∠−30°', 'en étoile, la tension simple est 30° en retard sur la tension de ligne qui commence par la même lettre'),
     ('V̄<sub>XY</sub> = −V̄<sub>YX</sub> (+180°)', 'inverser le sens de lecture d\'un enroulement'),
     ('V̄<sub>bc</sub> = V̄<sub>ab</sub>∠−120°,  V̄<sub>ca</sub> = V̄<sub>ab</sub>∠+120°', 'tensions de ligne BT, séquence directe'),
     ('V̄<sub>ab</sub> = √3 V̄<sub>an</sub>∠+30°', 'en étoile côté BT'),
     ('h = (θ<sub>AB</sub> − θ<sub>ab</sub>)/30°, ramené entre 0 et 11', 'indice horaire : retard de V̄<sub>ab</sub> sur V̄<sub>AB</sub>')],
    '<p><b>Couplage</b> : une barre commune reliant une extrémité des trois enroulements = étoile (sans « n », car aucun neutre n\'est sorti). '
    'Enroulements raccordés bout à bout, chacun entre deux bornes de ligne = triangle.</p>'
    '<p><b>Lecture d\'une colonne</b> (rangée du haut) : écris la tension de l\'enroulement HT <b>de la borne marquée vers l\'autre borne</b> (par exemple V̄<sub>AN</sub> ou V̄<sub>AC</sub>), '
    'puis celle de l\'enroulement BT de la même rangée, dans le même sens. Elles ont le même angle. Ensuite, ramène-toi à V̄<sub>ab</sub> par ±120° (triangle) ou +30° (étoile).</p>'
    '<p>Piège du 2<sup>e</sup> cas : côté BT, les bornes marquées sont du côté du <b>point neutre</b>. La tension en phase est V̄<sub>nc</sub>, pas V̄<sub>cn</sub>.</p>',
    '<h4>a) 1er cas</h4>'
    + p('<b>Couplages.</b> HT : les extrémités gauches des trois enroulements sont reliées par une barre commune (point neutre non sorti) et les extrémités marquées vont à A, B, C : <b>étoile, Y</b>. '
        'BT : l\'enroulement de la rangée 1 va de c (marqué) vers a, celui de la rangée 2 de a vers b, celui de la rangée 3 de b vers c : une boucle fermée, <b>triangle, d</b>.')
    + eq('Étape 1 : V̄<sub>AB</sub> à 0°   →   V̄<sub>AN</sub> à −30°, V̄<sub>BN</sub> à −150°, V̄<sub>CN</sub> à +90°\n'
         'Étape 2 : colonne 1, enroulement HT de A (marqué) vers N : V̄<sub>AN</sub>, à −30°\n'
         'Étape 3 : enroulement BT de la colonne 1, de c (marqué) vers a : V̄<sub>ca</sub>, en phase, à −30°\n'
         '          V̄<sub>ca</sub> = V̄<sub>ab</sub>∠+120°   →   V̄<sub>ab</sub> = −30° − 120° = −150°\n'
         'Étape 4 : h = (0° − (−150°))/30° = 5   (impair : cohérent avec Yd)\n'
         'Contrôle, colonne 2 : HT V̄<sub>BN</sub> à −150° ; BT de a vers b : V̄<sub>ab</sub> à −150°   (même résultat)')
    + rep('1er cas : Yd5')
    + p('HT en étoile sans neutre sorti, BT en triangle, la tension BT est en retard de 150° (5 × 30°) sur la tension HT homologue.')
    + '<h4>b) 2e cas</h4>'
    + p('<b>Couplages.</b> HT : l\'enroulement de la rangée 1 va de A (marqué) vers C, celui de la rangée 2 de B vers A, celui de la rangée 3 de C vers B : chaque enroulement est entre deux lignes, <b>triangle, D</b>. '
        'BT : les extrémités marquées des trois enroulements sont reliées par une barre commune (neutre non sorti), les autres vont à c, a, b : <b>étoile, y</b>.')
    + eq('Étape 1 : V̄<sub>AB</sub> à 0°, V̄<sub>BC</sub> à −120°, V̄<sub>CA</sub> à +120°\n'
         'Étape 2 : colonne 1, enroulement HT de A (marqué) vers C : V̄<sub>AC</sub> = −V̄<sub>CA</sub>, à 120° − 180° = −60°\n'
         'Étape 3 : enroulement BT de la colonne 1, de n (marqué) vers c : V̄<sub>nc</sub>, en phase, à −60°\n'
         '          V̄<sub>cn</sub> = −V̄<sub>nc</sub> à +120°   →   V̄<sub>an</sub> = V̄<sub>cn</sub>∠−120° à 0°\n'
         '          V̄<sub>ab</sub> = √3 V̄<sub>an</sub>∠+30°   →   V̄<sub>ab</sub> à +30°\n'
         'Étape 4 : h = (0° − 30°)/30° = −1   →   −1 + 12 = 11   (impair : cohérent avec Dy)\n'
         'Contrôle, colonne 2 : HT de B vers A, V̄<sub>BA</sub> à 180° ; BT de n vers a, V̄<sub>na</sub> à 180°, donc V̄<sub>an</sub> à 0°   (même résultat)')
    + rep('2e cas : Dy11')
    + p('HT en triangle, BT en étoile sans neutre sorti (on écrit « y », pas « yn »), la tension BT est en avance de 30° sur la tension HT (h = 11, soit −30°).')
    + FIGP5,
    [('a) angle de V̄<sub>ab</sub> (°)', '-150|210', 0.004), ('a) indice h', '5', 0.001), ('a) dénomination (ex. Dyn1)', 'yd5', 0),
     ('b) angle de V̄<sub>ab</sub> (°)', '30', 0.02), ('b) indice h', '11', 0.001), ('b) dénomination', 'dy11', 0)]))


# ---------- tableau des réponses finales ----------
RECAP = [
    ('P1.a', 'V<sub>L1</sub> = 2400 V · V<sub>L2</sub> = 601.0 V · enroulements 2400 V et 347 V · m = 6.916 · m<sub>g</sub> = 3.993 · S<sub>n</sub> = 75 kVA'),
    ('P1.b', 'Étoile 14.449 kW, +10.837 kvar · triangle 13.004 kW, −17.339 kvar · moteur 20.000 kW, +15.000 kvar'),
    ('P1.c', 'P = 47.453 kW · Q = 8.498 kvar · S = 48.208 kVA · FP = 0.984 AR · β = 0.643 : banc suffisant'),
    ('P1.d', 'I<sub>L2</sub> = 46.309 A · I<sub>L1</sub> = 11.597 A · I<sub>enr,HT</sub> = 6.696 A · I<sub>enr,BT</sub> = 46.309 A'),
    ('P1.e', 'p<sub>t</sub> = 880.6 W · η = 98.18 %'),
    ('P1.f', 'P<sub>ℓ</sub> = 1613.9 W · Q<sub>ℓ</sub> = 2017.4 var · S<sub>s</sub> = 50.181 kVA · V<sub>Ls</sub> = 2498 V'),
    ('P2.a', 'Ī<sub>a</sub> = 12∠0° · Ī<sub>b</sub> = 12∠−156.87° · Ī<sub>c</sub> = 12∠173.13° · Ī<sub>N</sub> = 11.430∠−163.33° A'),
    ('P2.b', 'Ī<sub>0</sub> = 3.810∠−163.33° · Ī<sub>1</sub> = 9.633∠4.76° · Ī<sub>2</sub> = 6.057∠2.77° A · 3Ī<sub>0</sub> = Ī<sub>N</sub>'),
    ('P2.c', 'V̄<sub>nN</sub> = 47.458∠−168.09° · V̄<sub>an</sub> = 166.725∠3.37° · V̄<sub>bn</sub> = 95.105∠−98.20° · V̄<sub>cn</sub> = 114.519∠96.80° V'),
    ('P2.d', 'K fermé : 3456 W, −288 var · K ouvert : 4290.2 W, −506.5 var · phase a la plus exposée (166.7 V)'),
    ('P3.a', 'm = 30 · I<sub>1n</sub> = 6.944 A · I<sub>2n</sub> = 208.333 A · essai au courant nominal'),
    ('P3.b', 'FP<sub>0</sub> = 0.315 · I<sub>fe</sub> = 1.292 A · I<sub>m</sub> = 3.891 A · R<sub>fe</sub> = 185.806 Ω, X<sub>m</sub> = 61.677 Ω (BT) · 167.226 kΩ, 55.510 kΩ (HT)'),
    ('P3.c', 'Z<sub>éq</sub> = 36.290 Ω · R<sub>éq</sub> = 14.932 Ω · X<sub>éq</sub> = 33.076 Ω · u<sub>cc</sub> = 3.5 %'),
    ('P3.d', 'Ī<sub>2</sub>′ = 5.556∠−36.87° A · V̄<sub>1</sub> = 7377.3∠0.76° V · ε = 2.462 % (approchée 2.453 %)'),
    ('P3.e', 'η = 97.65 % · x<sub>opt</sub> = 0.656 · S<sub>opt</sub> = 32.808 kVA · η<sub>max</sub> = 97.69 %'),
    ('P4.a', 'n<sub>s</sub> = 1200 tr/min · s = 0.020 · f<sub>r</sub> = 1.2 Hz'),
    ('P4.b', 'P<sub>a</sub> = 24 733.7 W · p<sub>js</sub> = 588 W · P<sub>tr</sub> = 23 725.7 W'),
    ('P4.c', 'p<sub>jr</sub> = 474.5 W · P<sub>em</sub> = 23 251.2 W · P<sub>u</sub> = 22 951.2 W · η = 92.79 % · T<sub>u</sub> = 186.37 N·m'),
    ('P4.d', '|Z̄<sub>série</sub>| = 2.458 Ω ≪ 40 Ω · I<sub>d</sub> = 140.94 A (5.03 I<sub>n</sub>) · T<sub>d</sub> = 132.79 N·m &lt; T<sub>u</sub> : pas de démarrage à couple nominal'),
    ('P4.e', 'V<sub>L</sub> = 450 V · n<sub>s</sub> = 900 tr/min · n = 876 tr/min'),
    ('P5.a', 'Yd5 (V̄<sub>ab</sub> à −150°)'),
    ('P5.b', 'Dy11 (V̄<sub>ab</sub> à +30°)'),
]


def corps():
    B = []
    B.append('<h1>Ancien examen final : guide et corrigé détaillé</h1>')
    B.append('<div class="byline">ELE3400 · Électrotechnique · professeur Alex Mouapi · 5 problèmes · 100 points · 2 h 30 · ch. 3, 4, 5, 7 et 8</div>')
    B.append(VTNOTE)
    B.append('<div class="box key"><strong>Comment utiliser ce document</strong>'
             '<p>Chaque problème suit le même chemin que le devoir récapitulatif, en trois étapes :</p>'
             '<p><b>1. Le problème et son contexte</b> : l\'énoncé du prof recopié (figure, données, volets avec leurs points), à quoi ça sert dans la vraie vie, et une question « Devine d\'abord ».<br>'
             '<b>2. Où est la matière</b> : des liens (nouvel onglet) vers la section exacte des notes de cours, le diaporama, la question semblable du devoir récapitulatif et le même problème dans l\'examen formatif corrigé.<br>'
             '<b>3. Corrigé détaillé</b> : remplis d\'abord les cases (elles se corrigent toutes seules), puis ouvre, seulement au besoin, '
             '<b>Étape 1</b> (les formules et leurs variables), <b>Étape 2</b> (un indice), <b>Étape 3</b> (la démarche complète, volet par volet, réponses encadrées).</p>'
             '<p>Chaque problème a son chrono (durée conseillée par le prof). Si tu ouvres la démarche, referme-la et refais le calcul sans regarder.</p></div>')
    B.append('<div class="box tip"><strong>Même questionnaire que l\'examen formatif</strong>Le fichier de cet ancien examen est identique à l\'examen formatif du prof. '
             'Les deux documents se complètent : celui-ci sert à <b>apprendre</b> (contexte, indices, explications longues), '
             '<a href="' + EXAM + '" target="_blank">l\'examen formatif corrigé</a> sert à <b>t\'évaluer</b> en conditions réelles (chrono de 150 min, barème, compteur de points, export des réponses). '
             'Si tu n\'as pas encore fait l\'examen formatif, fais-le d\'abord en conditions réelles, puis reviens ici pour comprendre tes erreurs.</div>')
    B.append('<div class="box exam"><strong>Conditions de l\'examen du samedi 19 décembre, 13 h 30</strong>'
             '<ul style="margin:4px 0"><li>2 h 30 (150 min) ; les durées conseillées totalisent 135 min : garde 15 min pour lire le questionnaire et vérifier.</li>'
             '<li>Une feuille de notes personnelles recto verso (A4), <b>sans exemple ni exercice résolu</b>, et l\'aide-mémoire du prof (ch. 3 section 5, ch. 4, 5, 7, 8).</li>'
             '<li>Calculatrice non programmable (' + s('AEP') + '). Garde <b>trois chiffres après le point</b> dans tous les calculs.</li>'
             '<li>Précise toujours l\'unité et, le cas échéant, le sens ' + s('AR') + ' ou ' + s('AV') + '.</li></ul></div>')
    B.append('<h2 id="reperes">Repères : quel problème va avec quel chapitre</h2>')
    B.append('<div class="map5">'
             '<a href="#p1"><b>P1 · 25 pts · 35 min</b><i>Ch. 4 et 8 : atelier, banc Dy, ligne</i></a>'
             '<a href="#p2"><b>P2 · 20 pts · 25 min</b><i>Ch. 5 : déséquilibre, composantes, Millman</i></a>'
             '<a href="#p3"><b>P3 · 20 pts · 25 min</b><i>Ch. 3 : essais, régulation, rendement</i></a>'
             '<a href="#p4"><b>P4 · 25 pts · 35 min</b><i>Ch. 7 : bilan, démarrage, V/f</i></a>'
             '<a href="#p5"><b>P5 · 10 pts · 15 min</b><i>Ch. 8 : couplages et indice horaire</i></a></div>')
    B.append('<p>Ordre conseillé pour apprendre : P3 (le transformateur sert de base), P1 (réutilise P3 en triphasé), P5, P2, puis P4. '
             'Le jour de l\'examen, commence plutôt par le problème que tu maîtrises le mieux : les points rapides d\'abord.</p>')
    B.append('<nav><strong>Sommaire</strong><ol>' + ''.join('<li><a href="#%s">Problème %s · %s</a></li>' % (k.lower(), k, t) for k, t in [
        ('P1', 'Atelier alimenté par une ligne et un banc de transformateurs'), ('P2', 'Charge déséquilibrée et rupture du neutre'),
        ('P3', 'Transformateur monophasé d\'un poste de distribution'), ('P4', 'Moteur asynchrone d\'une pompe'),
        ('P5', 'Couplage et indice horaire de deux transformateurs triphasés')])
        + '<li><a href="#recap">Toutes les réponses finales</a></li><li><a href="#lexique">Lexique</a></li></ol></nav>')
    B.extend(P)
    B.append('<h2 id="recap">Toutes les réponses finales</h2><p class="goal"><strong>But :</strong> vérifier d\'un coup d\'œil tes réponses une fois l\'examen fini.</p>')
    B.append('<details><summary>Afficher le tableau des réponses</summary><table class="recap"><tr><th>Volet</th><th>Réponses</th></tr>'
             + ''.join('<tr><td>%s</td><td>%s</td></tr>' % r for r in RECAP) + '</table></details>')
    B.append(lexique(
        [('HT, BT', 'haute tension, basse tension'), ('FP', 'facteur de puissance, cos φ = P/S'), ('AR, AV', 'arrière (inductif, Q &gt; 0), avant (capacitif, Q &lt; 0)'),
         ('Dy, Yd', 'couplages triangle-étoile et étoile-triangle (majuscule = côté HT) ; « n » si le neutre est sorti'),
         ('MAS', 'machine asynchrone (moteur à induction)'), ('V/f', 'commande à rapport tension/fréquence constant'), ('AEP', 'calculatrice non programmable approuvée'),
         ('m, m<sub>g</sub>', 'rapport par colonne (spires), rapport global des tensions de ligne'), ('S<sub>n</sub>, β, x', 'puissance assignée, taux de charge S/S<sub>n</sub>'),
         ('P<sub>0</sub>, P<sub>cc</sub>', 'pertes à vide (fer), pertes en court-circuit au courant assigné (cuivre)'), ('p<sub>t</sub>', 'pertes totales'),
         ('R<sub>fe</sub>, X<sub>m</sub>', 'résistance des pertes fer, réactance magnétisante (branche parallèle)'),
         ('R<sub>éq</sub>, X<sub>éq</sub>, Z<sub>éq</sub>', 'résistance, réactance et impédance série équivalentes'), ('u<sub>cc</sub>', 'tension de court-circuit en % de la tension nominale'),
         ('ε', 'régulation de tension'), ('η', 'rendement'), ('V<sub>Ls</sub>, S<sub>s</sub>', 'tension de ligne et puissance apparente à la source'),
         ('Ī<sub>0</sub>, Ī<sub>1</sub>, Ī<sub>2</sub>', 'composantes homopolaire, directe et inverse'), ('V̄<sub>nN</sub>', 'tension entre le neutre n de la charge et le neutre N de la source'),
         ('s, f<sub>r</sub>', 'glissement, fréquence des courants rotoriques'), ('n<sub>s</sub>, ω<sub>s</sub>', 'vitesse du champ tournant en tr/min, en rad/s'),
         ('P<sub>a</sub>, P<sub>tr</sub>, P<sub>em</sub>, P<sub>u</sub>', 'puissances absorbée, transmise au rotor, électromagnétique, utile'),
         ('p<sub>js</sub>, p<sub>jr</sub>, p<sub>fer</sub>, p<sub>méc</sub>', 'pertes Joule stator, Joule rotor, fer, mécaniques'), ('R<sub>LL</sub>', 'résistance mesurée entre deux bornes du stator'),
         ('T<sub>u</sub>, T<sub>em</sub>, T<sub>d</sub>', 'couples utile, électromagnétique, de démarrage'), ('h', 'indice horaire')],
        [(VOC[k][0], VOC[k][1]) for k in VOC]))
    return '\n'.join(B)


if __name__ == '__main__':
    html = page('ELE3400 – Ancien examen final : guide et corrigé', 'Ancien examen final', corps(), 'ele3400-ancien-examen')
    html = html.replace('</style>\n</head>', '</style>\n' + CSS_DEV + '\n' + CSS_ANC + '\n</head>', 1)
    ecrire(OUT, html)
