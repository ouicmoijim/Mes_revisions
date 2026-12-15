#!/usr/bin/env python3
"""Notes de cours interactives, chapitre 5 : circuits triphasés déséquilibrés (d'après Chapitre 5.pdf du professeur)."""
import os
import sys
import math
import cmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes_commun import *  # noqa

R3 = math.sqrt(3)
a = cmath.rect(1, math.radians(120))


def Pz(m, d):
    return cmath.rect(m, math.radians(d))


def ang(z):
    return math.degrees(cmath.phase(z))


B = []
VNN = vt('V̄<sub>nN</sub>', 'tension entre le neutre n de la charge et le neutre N de la source ; nulle si le neutre est relié', label='VnN')
NEMA = vt('NEMA', 'National Electrical Manufacturers Association : association américaine de normalisation des moteurs')
MIL = vt('théorème de Millman', 'tension d\'un nœud relié à plusieurs sources par des admittances : V = ΣYV/ΣY', True)
FORT = vt('composantes symétriques', 'décomposition (Fortescue) d\'un système déséquilibré en trois systèmes équilibrés : direct, inverse, homopolaire', True)
KEN = vt('Kennelly', 'transformation triangle-étoile (et inverse) valable même pour des impédances différentes', True)

B.append(entete(5, 'Triphasé déséquilibré', '≈ 2 h',
    'Dans la réalité, les charges monophasées (éclairage, prises, chauffage) ne se répartissent jamais parfaitement sur les trois phases, et un défaut (court-circuit, neutre coupé) déséquilibre brutalement un réseau. Ce chapitre apprend à calculer les courants, les tensions et les puissances quand les trois phases ne sont plus identiques.',
    'Il reprend le chapitre 4 en retirant l\'hypothèse d\'équilibre : l\'équivalent monophasé ne marche plus, on revient aux lois de Kirchhoff, phase par phase. Les composantes symétriques permettent ensuite de ramener un problème déséquilibré à trois problèmes équilibrés.',
    'Dans l\'examen formatif, le problème 2 (20 points) : une charge en étoile déséquilibrée sur un réseau à 4 fils. Il faut les trois courants, le courant de neutre, les composantes symétriques des courants, puis la tension de déplacement du neutre (Millman) quand le neutre est ouvert, et les puissances.',
    [('s1', 'Étoile à quatre fils : phase par phase'), ('s2', 'Neutre coupé : la méthode de Millman'), ('s3', 'Charge en triangle déséquilibrée'), ('s4', 'Puissances en déséquilibré'),
     ('s5', 'Les composantes symétriques'), ('s6', 'Réseaux de séquence et défaut monophasé'),
     ('s7', 'Exercices au format de l\'examen'), ('s8', 'Questions à réponse courte'), ('s9', 'Pour ta feuille de notes'), ('s10', 'Liste de contrôle'), ('lexique', 'Lexique')]))

# ============================================================ 1. Étoile 4 fils
B.append(head_sec(1, 's1', 'Étoile à quatre fils : phase par phase', 'calculer chaque courant d\'une étoile déséquilibrée avec neutre, puis le courant de neutre.',
                  'trouver Ī<sub>a</sub>, Ī<sub>b</sub>, Ī<sub>c</sub> et Ī<sub>N</sub> en module et en angle, en moins de 6 minutes.', 2))
B.append(mcq('Trois lampes de 100 W, 200 W et 300 W sont branchées entre chaque phase et le neutre d\'un réseau 120/208 V. Le fil de neutre porte-t-il un courant ?', ['Non, jamais en triphasé', 'Oui, car les courants ne s\'annulent plus', 'Seulement si une lampe grille', 'Oui, la somme arithmétique des trois courants'], 1,
             'Les trois courants n\'ont plus le même module : leur somme vectorielle n\'est plus nulle. Le neutre ramène cette différence vers la source (mais beaucoup moins que la somme arithmétique).', first=True))
B.append('<p>Avec un fil de neutre d\'impédance négligeable, le point commun n de la charge est forcé au potentiel du neutre N de la source : ' + VNN + ' = 0. Chaque impédance reste donc sous sa tension de phase, et chaque phase se calcule comme un <b>circuit monophasé indépendant</b>.</p>')
B.append(formule('Īa = V̄AN / Za      Īb = V̄BN / Zb      Īc = V̄CN / Zc\nĪN = Īa + Īb + Īc        (loi des nœuds au point n)'))
B.append(stepper('Exemple 5.1 du cours : réseau 120/208 V, neutre présent, Z<sub>a</sub> = 8∠20° Ω, Z<sub>b</sub> = 6∠10° Ω, Z<sub>c</sub> = 12∠30° Ω.', [
    ('Phase a', 'Ī<sub>a</sub> = 120∠0°/8∠20° = 15∠−20° A = 14.095 − j5.130 A.'),
    ('Phase b', 'Ī<sub>b</sub> = 120∠−120°/6∠10° = 20∠−130° A = −12.856 − j15.321 A.'),
    ('Phase c', 'Ī<sub>c</sub> = 120∠120°/12∠30° = 10∠90° A = j10 A.'),
    ('Neutre', 'Ī<sub>N</sub> = somme des formes cartésiennes = 1.239 − j10.451 = 10.52∠−83.24° A.')]))
B.append(box('tip', 'Méthode de calcul', 'Divise en polaire (modules divisés, angles soustraits), puis passe en cartésien pour additionner. Pour Ī<sub>N</sub>, additionne les parties réelles entre elles et les parties imaginaires entre elles, puis reviens en polaire.'))
B.append(fillq('Réseau 120/208 V, neutre présent : Z<sub>a</sub> = 10 Ω, Z<sub>b</sub> = 10 Ω, Z<sub>c</sub> = 20 Ω (résistances).', [
    ('|Ī<sub>c</sub>| (A)', '6', 0.01), ('|Ī<sub>N</sub>| (A)', '6', 0.01), ('angle de Ī<sub>N</sub> (degrés)', '-60', 0.01)],
    'Ī<sub>a</sub> = 12∠0°, Ī<sub>b</sub> = 12∠−120°, Ī<sub>c</sub> = 6∠120°. Si Ī<sub>c</sub> valait 12∠120°, la somme serait nulle ; il manque 6∠120°, donc Ī<sub>N</sub> = −6∠120° = 6∠−60° A.'))
B.append(grid('Vrai ou faux (neutre présent, impédance du neutre nulle) ?', ['Vrai', 'Faux'], [
    ('Modifier Z<sub>a</sub> change le courant Ī<sub>b</sub>.', 1), ('Chaque charge voit 120 V.', 0), ('|Ī<sub>N</sub>| peut dépasser le plus grand des trois courants de phase.', 0)],
    'Avec le neutre, les phases sont indépendantes. |Ī<sub>N</sub>| peut être grand si les charges ont des angles très différents (par exemple une phase très inductive et une très capacitive).'))

# ============================================================ 2. Millman
B.append(head_sec(2, 's2', 'Neutre coupé : la méthode de Millman', 'calculer le déplacement du neutre et les nouvelles tensions de chaque charge.',
                  'appliquer le ' + MIL + ' à une étoile sans neutre et trouver la charge en surtension.', 3))
B.append(mcq('On coupe le neutre de la question précédente (10 Ω, 10 Ω, 20 Ω). La charge de 20 Ω (la moins chargée) voit maintenant…', ['moins de 120 V', 'toujours 120 V', 'plus de 120 V', '0 V'], 2,
             'Sans neutre, le point n glisse vers les phases les plus chargées (plus faibles impédances). La phase la moins chargée se retrouve en surtension : ici 144 V. C\'est pourquoi un neutre coupé peut griller des appareils.', first=True))
B.append('<p>Sans fil de neutre (ou si le neutre a une impédance), le courant total doit être nul : Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub> = 0. Le point n prend la tension donnée par Millman, avec les admittances Y = 1/Z :</p>')
B.append(formule('V̄nN = (Ya V̄AN + Yb V̄BN + Yc V̄CN) / (Ya + Yb + Yc)\nV̄an = V̄AN − V̄nN     V̄bn = V̄BN − V̄nN     V̄cn = V̄CN − V̄nN\nĪa = V̄an Ya …   (et Īa + Īb + Īc = 0)'))
B.append(sim('millman', 'étoile déséquilibrée, neutre présent ou coupé', 'Réseau 120/208 V. Règle R et X de chaque phase, et coupe le neutre. Le dessin montre les tensions de la source (triangle) et la position du neutre n de la charge.',
             [slider('ra', 'R<sub>a</sub>', 1, 40, 1, 10), slider('xa', 'X<sub>a</sub>', -30, 30, 1, 0), slider('rb', 'R<sub>b</sub>', 1, 40, 1, 10), slider('xb', 'X<sub>b</sub>', -30, 30, 1, 0),
              slider('rc', 'R<sub>c</sub>', 1, 40, 1, 20), slider('xc', 'X<sub>c</sub>', -30, 30, 1, 0), check('n', 'neutre relié', True)],
             a_faire='décoche le neutre : n glisse et la phase c monte à 144 V. Remets les trois impédances égales : n revient en N même sans neutre (équilibre).'))
Y = [0.1, 0.1, 0.05]
VS = [Pz(120, 0), Pz(120, -120), Pz(120, 120)]
vnn = sum(y * v for y, v in zip(Y, VS)) / sum(Y)
B.append(fillq('Même charge (10, 10, 20 Ω), neutre coupé.', [('|V̄<sub>nN</sub>| (V)', ans(abs(vnn), 2), 0.01), ('angle de V̄<sub>nN</sub> (degrés)', ans(ang(vnn), 1), 0.01), ('|V̄<sub>cn</sub>| (V)', ans(abs(VS[2] - vnn), 1), 0.01)],
               'Numérateur : 0.1 × 120 + 0.1 × 120∠−120° + 0.05 × 120∠120° = 3 − j5.196 = 6∠−60°. Dénominateur : 0.25 S. V̄<sub>nN</sub> = 24∠−60° V. V̄<sub>cn</sub> = 120∠120° − 24∠−60° = 144∠120° V (les deux phaseurs sont opposés).'))
B.append(stepper('Exemple 5.2 du cours : la charge de l\'exemple 5.1, neutre ouvert.', [
    ('Admittances', 'Y<sub>a</sub> = 0.125∠−20°, Y<sub>b</sub> = 0.1667∠−10°, Y<sub>c</sub> = 0.0833∠−30° S.'),
    ('Millman', 'V̄<sub>nN</sub> = (Σ Y V̄)/(Σ Y) = 28.33∠−65.47° V.'),
    ('Nouvelles tensions', 'V̄<sub>an</sub> = 120 − 28.33∠−65.47° ≈ 111 V ; V̄<sub>bn</sub> ≈ 106 V ; V̄<sub>cn</sub> ≈ 148 V : la phase c (la moins chargée) est en surtension.')]))
B.append(order('Remets dans l\'ordre le calcul « neutre ouvert ».', ['calculer Y<sub>a</sub>, Y<sub>b</sub>, Y<sub>c</sub> = 1/Z', 'former Σ Y V̄ et Σ Y', 'V̄<sub>nN</sub> = Σ Y V̄ / Σ Y', 'V̄<sub>an</sub> = V̄<sub>AN</sub> − V̄<sub>nN</sub> (et b, c)', 'Ī<sub>a</sub> = V̄<sub>an</sub>/Z<sub>a</sub> (et b, c), vérifier Σ Ī = 0'],
               'La vérification Σ Ī = 0 attrape presque toutes les erreurs de signe.'))

# ============================================================ 3. Triangle déséquilibré
Zab, Zbc, Zca = complex(20, 0), complex(10, 10), complex(0, -20)
B.append(head_sec(3, 's3', 'Charge en triangle déséquilibrée', 'calculer les courants de branche et de ligne d\'un triangle déséquilibré, et le convertir en étoile.',
                  'trouver les courants de ligne par différence et utiliser la transformation de ' + KEN + '.', 3))
B.append(mcq('Une charge en triangle déséquilibrée est alimentée par un réseau aux tensions de ligne équilibrées. Chaque impédance voit…', ['sa propre tension de ligne, connue', 'une tension qui dépend des autres impédances', 'la tension de phase', 'une tension nulle'], 0,
             'Chaque branche est directement entre deux lignes : sa tension est imposée. C\'est le cas facile : chaque courant de branche se calcule seul, comme pour l\'étoile avec neutre.', first=True))
B.append(formule('ĪAB = V̄AB/ZAB     ĪBC = V̄BC/ZBC     ĪCA = V̄CA/ZCA\nĪA = ĪAB − ĪCA     ĪB = ĪBC − ĪAB     ĪC = ĪCA − ĪBC     (ĪA + ĪB + ĪC = 0)'))
B.append('<p>Plus de √3 ni de 30° fixes : chaque courant de ligne se calcule par différence. Si la ligne a une impédance, les tensions aux bornes du triangle ne sont plus connues : on convertit le triangle en étoile par Kennelly (valable même déséquilibré) puis on applique Millman.</p>')
B.append(formule('ZA = ZAB ZCA / (ZAB + ZBC + ZCA)     ZB = ZAB ZBC / Σ     ZC = ZBC ZCA / Σ\n(équilibré : ZY = ZΔ/3)'))
Vab, Vbc, Vca = Pz(208, 30), Pz(208, -90), Pz(208, 150)
Iab, Ica = Vab / Zab, Vca / Zca
IA = Iab - Ica
s_ = Zab + Zbc + Zca
ZA = Zab * Zca / s_
B.append(fillq('Réseau 208 V (V̄<sub>AB</sub> = 208∠30°), triangle : Z<sub>AB</sub> = 20 Ω, Z<sub>BC</sub> = 10 + j10 Ω, Z<sub>CA</sub> = −j20 Ω.', [
    ('|Ī<sub>AB</sub>| (A)', ans(abs(Iab), 2), 0.01), ('|Ī<sub>CA</sub>| (A)', ans(abs(Ica), 2), 0.01), ('|Ī<sub>A</sub>| (A)', ans(abs(IA), 2), 0.01), ('|Z<sub>A</sub>| de l\'étoile équivalente (Ω)', ans(abs(ZA), 3), 0.01)],
    'Ī<sub>AB</sub> = 208∠30°/20 = 10.4∠30° ; Ī<sub>CA</sub> = 208∠150°/20∠−90° = 10.4∠240° ; Ī<sub>A</sub> = Ī<sub>AB</sub> − Ī<sub>CA</sub> = %s A. Kennelly : Σ = 30 − j10, Z<sub>A</sub> = 20 × (−j20)/(30 − j10) = %s Ω.' % (pc(IA), pc(ZA, 3))))
B.append(mcq('Avec Kennelly, quand les trois impédances du triangle sont égales, Z<sub>A</sub> vaut…', ['Z<sub>Δ</sub>/3', '3Z<sub>Δ</sub>', 'Z<sub>Δ</sub>', 'Z<sub>Δ</sub>/√3'], 0, 'Z<sub>A</sub> = Z²/(3Z) = Z/3 : on retrouve la formule du chapitre 4.'))

# ============================================================ 4. Puissances
B.append(head_sec(4, 's4', 'Puissances en déséquilibré', 'calculer la puissance d\'une charge déséquilibrée et savoir ce que mesurent deux wattmètres.',
                  'calculer P, Q, S phase par phase et dire quelle formule des wattmètres reste valable.', 2))
B.append(mcq('Peut-on encore écrire P = √3 V<sub>L</sub> I<sub>L</sub> cos φ pour une charge déséquilibrée ?', ['Oui, avec le courant moyen', 'Non : il n\'y a plus un seul courant ni un seul angle', 'Oui, si le neutre est présent', 'Oui, avec le plus grand courant'], 1,
             'La formule suppose trois phases identiques. En déséquilibré, on calcule chaque phase et on additionne (Boucherot).', first=True))
B.append(formule('S̄ = V̄an Īa* + V̄bn Īb* + V̄cn Īc*       (Ī* = conjugué)\nP = Σ R I²     Q = Σ X I²     S = √(P² + Q²)    FP global = P/S\nDeux wattmètres (3 fils) :  P = P1 + P2  reste vrai ;  Q = √3(P1 − P2)  devient faux'))
B.append(box('trap', 'Piège', 'S n\'est pas la somme des trois |S| de phase. Et le « FP global » P/S n\'est le FP d\'aucune phase en particulier.'))
B.append(fillq('Charge en étoile avec neutre, 120 V par phase : Z<sub>a</sub> = 12 Ω, Z<sub>b</sub> = 9 + j12 Ω, Z<sub>c</sub> = 8 − j6 Ω.', [
    ('P totale (W)', ans(12 * 100 + 9 * 64 + 8 * 144, 0), 0.01), ('Q totale (var)', ans(12 * 64 - 6 * 144, 0), 0.01), ('S totale (VA)', ans(math.hypot(12 * 100 + 9 * 64 + 8 * 144, 12 * 64 - 6 * 144), 0), 0.01)],
    'I<sub>a</sub> = 10 A, I<sub>b</sub> = 120/15 = 8 A, I<sub>c</sub> = 120/10 = 12 A. P = 12 × 100 + 9 × 64 + 8 × 144 = 2928 W ; Q = 12 × 64 − 6 × 144 = −96 var (légèrement capacitif) ; S = 2930 VA.'))
B.append(grid('Montage d\'Aron sur une charge déséquilibrée à 3 fils : la formule est-elle valable ?', ['Valable', 'Non valable'], [('P = P₁ + P₂', 0), ('Q = √3 (P₁ − P₂)', 1), ('FP = cos(arctan(√3(P₁ − P₂)/(P₁ + P₂)))', 1)],
              'La somme découle seulement de Ī<sub>A</sub> + Ī<sub>B</sub> + Ī<sub>C</sub> = 0. Les formules de Q et du FP utilisent les 30° de l\'équilibre.'))

# ============================================================ 5. Composantes symétriques
Ia, Ib, Ic = Pz(10, 0), Pz(10, -150), Pz(5, 120)
I0 = (Ia + Ib + Ic) / 3
I1 = (Ia + a * Ib + a * a * Ic) / 3
I2 = (Ia + a * a * Ib + a * Ic) / 3
B.append(head_sec(5, 's5', 'Les composantes symétriques', 'décomposer un système déséquilibré et interpréter chaque composante.',
                  'calculer Ī₀, Ī₁, Ī₂ à partir de trois courants, puis Ī<sub>N</sub> = 3Ī₀ et le taux de déséquilibre.', 4))
B.append(mcq('Un moteur triphasé alimenté par des tensions déséquilibrées chauffe anormalement. Quelle composante en est la cause principale ?', ['la composante directe', 'la composante inverse', 'la composante homopolaire', 'aucune'], 1,
             'La composante inverse crée un champ qui tourne à l\'envers : le rotor glisse d\'environ 2 par rapport à lui, ce qui induit de forts courants rotoriques et un couple de freinage. Un faible déséquilibre de tension donne un fort échauffement.', first=True))
B.append('<p>Le théorème de Fortescue : tout système triphasé de trois phaseurs est la somme de trois systèmes équilibrés, les ' + FORT + '. Direct (indice 1, séquence A-B-C), inverse (indice 2, séquence A-C-B) et homopolaire (indice 0, trois phaseurs identiques).</p>')
B.append(formule('V̄a = V̄0 + V̄1 + V̄2     V̄b = V̄0 + a²V̄1 + aV̄2     V̄c = V̄0 + aV̄1 + a²V̄2\nV̄0 = (V̄a + V̄b + V̄c)/3\nV̄1 = (V̄a + aV̄b + a²V̄c)/3\nV̄2 = (V̄a + a²V̄b + aV̄c)/3        (mêmes formules pour les courants)\nĪN = 3 Ī0      k2 = V2/V1 (taux inverse)     k0 = V0/V1 (taux homopolaire)'))
B.append(duo('<b>Lecture physique</b><br>Direct : ce qu\'on veut (fait tourner les moteurs dans le bon sens). Inverse : échauffe les moteurs. Homopolaire : ne circule que par le neutre ou la terre ; sur 3 fils, Ī₀ = 0.',
             '<b>Indice ' + NEMA + '</b><br>Déséquilibre de tension (%) = 100 × (plus grand écart d\'une tension de ligne à la moyenne) / moyenne. Les moteurs sont déclassés au-delà de 1 %.'))
B.append(examen('Calcule a × Ī en ajoutant 120° à l\'angle, a² × Ī en ajoutant 240° (ou en retranchant 120°). Passe ensuite en cartésien pour additionner. Garde 4 chiffres significatifs : les composantes inverse et homopolaire sont souvent petites, et les erreurs d\'arrondi les faussent vite.'))
B.append(fillq('Courants de ligne : Ī<sub>a</sub> = 10∠0°, Ī<sub>b</sub> = 10∠−150°, Ī<sub>c</sub> = 5∠120° A.', [
    ('|Ī₀| (A)', ans(abs(I0), 3), 0.01), ('|Ī₁| (A)', ans(abs(I1), 3), 0.01), ('|Ī₂| (A)', ans(abs(I2), 3), 0.01), ('|Ī<sub>N</sub>| (A)', ans(3 * abs(I0), 3), 0.01)],
    'Ī₀ = (Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub>)/3 = %s ; Ī₁ = (Ī<sub>a</sub> + 10∠−30° + 5∠0°)/3 = %s ; Ī₂ = (Ī<sub>a</sub> + 10∠90° + 5∠240°)/3 = %s ; Ī<sub>N</sub> = 3Ī₀ = %s A.'
    % (pc(I0, 3), pc(I1, 3), pc(I2, 3), pc(3 * I0, 3))))
VLs = [600, 585, 612]
moy = sum(VLs) / 3
B.append(fillq('Tensions de ligne mesurées : 600 V, 585 V, 612 V.', [('moyenne (V)', ans(moy, 1), 0.001), ('indice de déséquilibre NEMA (%)', ans(100 * max(abs(v - moy) for v in VLs) / moy, 2), 0.01)],
               'Moyenne 599 V ; écarts 1, 14 et 13 V ; le plus grand vaut 14 V : 100 × 14/599 = 2.34 %. Au-delà de 1 %, un moteur doit être déclassé.'))
B.append(match('Relie chaque composante à sa propriété.', [('directe', 'séquence A-B-C, même sens que le réseau'), ('inverse', 'séquence A-C-B, champ qui tourne à l\'envers'), ('homopolaire', 'trois phaseurs identiques, passe par le neutre')],
               'Seule la composante homopolaire a besoin d\'un chemin de retour (neutre, terre) : Ī<sub>N</sub> = 3Ī₀.'))

# ============================================================ 6. Défaut monophasé
B.append(head_sec(6, 's6', 'Réseaux de séquence et défaut monophasé', 'connaître l\'usage des composantes symétriques pour les défauts.',
                  'calculer le courant d\'un défaut phase-terre avec les impédances de séquence.', 3))
B.append(mcq('Pourquoi les composantes symétriques simplifient-elles le calcul des défauts ?', ['Parce que, dans un réseau équilibré, chaque composante circule dans son propre circuit, sans couplage avec les autres', 'Parce qu\'elles suppriment les courants', 'Parce que le défaut devient équilibré', 'Parce qu\'il n\'y a plus de neutre'], 0,
             'Un réseau aux impédances équilibrées réagit à chaque composante séparément : trois circuits indépendants (réseaux de séquence directe, inverse, homopolaire), d\'impédances Z₁, Z₂, Z₀. Seul le défaut couple ces réseaux.', first=True))
B.append('<p>Chaque élément du réseau a trois impédances : Z₁ (directe), Z₂ (inverse) et Z₀ (homopolaire, en général la plus grande car elle dépend du chemin de retour). Pour un défaut entre la phase a et la terre, à travers Z<sub>f</sub>, les trois réseaux se branchent <b>en série</b> :</p>')
B.append(formule('Ī0 = Ī1 = Ī2 = V̄ / (Z1 + Z2 + Z0 + 3Zf)\nĪdéfaut = 3 Ī0 = 3V̄ / (Z1 + Z2 + Z0 + 3Zf)          (V̄ = tension de phase avant le défaut)'))
If = 3 * 7200 / abs(complex(0, 2 + 2 + 6))
B.append(fillq('Réseau 12.47 kV (7200 V phase-neutre). Au point de défaut : Z₁ = Z₂ = j2 Ω, Z₀ = j6 Ω. Défaut franc (Z<sub>f</sub> = 0) phase-terre.', [('courant de défaut (A)', ans(If, 0), 0.01), ('courant d\'un défaut triphasé franc V/Z₁ (A)', '3600', 0.01)],
               'I<sub>défaut</sub> = 3 × 7200/10 = 2160 A. Un défaut triphasé ne fait intervenir que Z₁ : 7200/2 = 3600 A. Le défaut phase-terre est plus faible ici parce que Z₀ &gt; Z₁.'))
B.append(grid('Vrai ou faux ?', ['Vrai', 'Faux'], [('Une impédance de défaut Z<sub>f</sub> compte trois fois dans la formule.', 0), ('Un défaut triphasé équilibré ne fait apparaître que la composante directe.', 0), ('Le courant homopolaire peut circuler dans un réseau à trois fils sans terre.', 1)],
              'Z<sub>f</sub> est traversée par 3Ī₀. Un défaut symétrique garde le système équilibré. Sans chemin de retour, Ī₀ = 0.'))

# ============================================================ 7. Exercices format examen
Za, Zb, Zc = complex(12, 0), complex(6, 8), complex(16, -12)
Va, Vb, Vc = Pz(120, 0), Pz(120, -120), Pz(120, 120)
ia, ib, ic = Va / Za, Vb / Zb, Vc / Zc
iN = ia + ib + ic
i0, i1, i2 = iN / 3, (ia + a * ib + a * a * ic) / 3, (ia + a * a * ib + a * ic) / 3
Ya, Yb, Yc = 1 / Za, 1 / Zb, 1 / Zc
vN = (Ya * Va + Yb * Vb + Yc * Vc) / (Ya + Yb + Yc)
van, vbn, vcn = Va - vN, Vb - vN, Vc - vN
ja, jb, jc = van / Za, vbn / Zb, vcn / Zc
P1 = 12 * abs(ia) ** 2 + 6 * abs(ib) ** 2 + 16 * abs(ic) ** 2
Q1 = 8 * abs(ib) ** 2 - 12 * abs(ic) ** 2
P2 = 12 * abs(ja) ** 2 + 6 * abs(jb) ** 2 + 16 * abs(jc) ** 2
B.append(head_sec(7, 's7', 'Exercices au format de l\'examen', 't\'entraîner dans les conditions de l\'examen.', 'faire la partie B en 25 minutes.', 4))
B.append('<h3>Partie A : choix multiples (style Moodle)</h3>')
B.append(mcq('Une charge déséquilibrée en étoile est alimentée par 3 fils (pas de neutre). La composante homopolaire des courants de ligne vaut…', ['0', 'Ī<sub>N</sub>/3', 'Ī₁', 'on ne peut pas savoir'], 0, 'Sans neutre, Ī<sub>a</sub> + Ī<sub>b</sub> + Ī<sub>c</sub> = 0, donc Ī₀ = 0.', label='A1'))
B.append(mcq('Si Ī₂ = 0 et Ī₀ = 0, le système de courants est…', ['équilibré direct', 'équilibré inverse', 'déséquilibré', 'nul'], 0, 'Il ne reste que la composante directe : trois courants égaux à 120° en séquence A-B-C.', label='A2'))
B.append(mcq('Neutre coupé : le point n de la charge se rapproche…', ['de la phase la plus chargée (plus petite impédance)', 'de la phase la moins chargée', 'du centre du triangle, toujours', 'de la phase A, toujours'], 0, 'V̄<sub>nN</sub> est une moyenne des tensions pondérée par les admittances : la plus grande admittance attire n.', label='A3'))
B.append(mcq('Un défaut phase-terre a Z₁ = Z₂ = j1 Ω et Z₀ = j3 Ω, V = 7200 V. Le courant de défaut franc vaut…', ['4320 A', '1440 A', '7200 A', '2400 A'], 0, '3 × 7200/5 = 4320 A.', label='A4'))
B.append('<h3>Partie B : problème (20 points, maximum 25 minutes)</h3>')
B.append('<div class="q"><h4>Énoncé</h4><div class="timer" data-min="25"></div><div class="data">'
         '<p>Une source 120/208 V, séquence directe (V̄<sub>AN</sub> = 120∠0° V), alimente par 4 fils une charge en étoile :</p>'
         '<p>Z<sub>a</sub> = 12 Ω, Z<sub>b</sub> = 6 + j8 Ω, Z<sub>c</sub> = 16 − j12 Ω.</p></div></div>')
B.append(partie('a', 5, '<p>Calcule les trois courants de ligne et le courant de neutre (module et angle).</p>',
                eq('Īa = 120∠0°/12 = %s A\nĪb = 120∠−120°/10∠53.13° = %s A\nĪc = 120∠120°/20∠−36.87° = %s A\nĪN = Īa + Īb + Īc = %s A' % (pc(ia), pc(ib), pc(ic), pc(iN, 3))),
                [('|Ī<sub>b</sub>| (A)', ans(abs(ib), 2), 0.01), ('angle Ī<sub>b</sub> (°)', ans(ang(ib), 2), 0.01), ('|Ī<sub>c</sub>| (A)', ans(abs(ic), 2), 0.01), ('angle Ī<sub>c</sub> (°)', ans(ang(ic), 2), 0.01),
                 ('|Ī<sub>N</sub>| (A)', ans(abs(iN), 3), 0.01), ('angle Ī<sub>N</sub> (°)', ans(ang(iN), 1), 0.01)],
                'Avec le neutre, chaque phase est indépendante. Pour Ī<sub>N</sub>, passe en cartésien : %s.' % ' + '.join('(%s %s j%s)' % (fx(z.real, 3), '+' if z.imag >= 0 else '−', fx(abs(z.imag), 3)) for z in (ia, ib, ic))))
B.append(partie('b', 5, '<p>Calcule les composantes symétriques Ī₀, Ī₁, Ī₂ des courants de ligne et vérifie Ī<sub>N</sub> = 3Ī₀.</p>',
                eq('Ī0 = ĪN/3 = %s A\nĪ1 = (Īa + aĪb + a²Īc)/3 = %s A\nĪ2 = (Īa + a²Īb + aĪc)/3 = %s A' % (pc(i0, 3), pc(i1, 3), pc(i2, 3))),
                [('|Ī₀| (A)', ans(abs(i0), 3), 0.01), ('|Ī₁| (A)', ans(abs(i1), 3), 0.01), ('|Ī₂| (A)', ans(abs(i2), 3), 0.01)],
                'aĪ<sub>b</sub> ajoute 120° à l\'angle de Ī<sub>b</sub>, a²Ī<sub>c</sub> ajoute 240°. La composante directe domine : le système reste « presque » direct.', 'a = 1∠120° : multiplier par a ajoute 120° à l\'angle.'))
B.append(partie('c', 4, '<p>Calcule les puissances active et réactive totales absorbées (neutre présent).</p>',
                eq('P = 12 × %s² + 6 × %s² + 16 × %s² = %s W\nQ = 8 × %s² − 12 × %s² = %s var' % (fx(abs(ia), 0), fx(abs(ib), 0), fx(abs(ic), 0), fx(P1, 0), fx(abs(ib), 0), fx(abs(ic), 0), fx(Q1, 0))),
                [('P (W)', ans(P1, 0), 0.01), ('Q (var)', ans(Q1, 0), 0.01)], 'Phase par phase : chaque R consomme RI², chaque X échange XI² avec son signe.'))
B.append(partie('d', 6, '<p>Le neutre se rompt. Calcule V̄<sub>nN</sub> (Millman), puis la nouvelle tension aux bornes de chaque charge, et la nouvelle puissance active totale.</p>',
                eq('Ya = %s S   Yb = %s S   Yc = %s S\nV̄nN = ΣYV̄/ΣY = %s V\nV̄an = %s V   V̄bn = %s V   V̄cn = %s V\nP = Σ R |V̄/Z|² = %s W'
                   % (pc(Ya, 4), pc(Yb, 4), pc(Yc, 4), pc(vN, 2), pc(van, 1), pc(vbn, 1), pc(vcn, 1), fx(P2, 0))),
                [('|V̄<sub>nN</sub>| (V)', ans(abs(vN), 2), 0.01), ('angle V̄<sub>nN</sub> (°)', ans(ang(vN), 1), 0.01), ('|V̄<sub>an</sub>| (V)', ans(abs(van), 1), 0.01), ('|V̄<sub>bn</sub>| (V)', ans(abs(vbn), 1), 0.01),
                 ('|V̄<sub>cn</sub>| (V)', ans(abs(vcn), 1), 0.01), ('P (W)', ans(P2, 0), 0.01)],
                'La phase b, la plus chargée (plus grande admittance), attire n : sa tension baisse. Vérifie que les nouveaux courants ont une somme nulle.', 'Commence par les trois admittances en polaire.'))
B.append('<p>Ensuite, fais le problème 2 de <a href="%s#p2">l\'examen formatif corrigé</a>.</p>' % EXAM)

# ============================================================ 8-10
B.append(head_sec(8, 's8', 'Questions à réponse courte (2 ou 3 phrases)', 'expliquer avec tes mots.', 'justifier sans tes notes.', 3))
B.append(write('Pourquoi ne protège-t-on jamais le neutre d\'une installation résidentielle par un fusible ?',
               'Si le neutre s\'ouvrait, les charges monophasées ne seraient plus sous 120 V : le point commun se déplacerait (Millman) et les phases les moins chargées monteraient vers 208 V, ce qui détruirait des appareils. Le neutre doit rester continu en tout temps.', 'C1'))
B.append(write('Pourquoi un faible déséquilibre de tension est-il dangereux pour un moteur asynchrone ?',
               'Le déséquilibre crée une composante inverse de tension, qui produit un champ tournant à l\'envers. Le rotor a un glissement d\'environ 2 par rapport à ce champ : l\'impédance est faible et les courants inverses sont grands, d\'où un échauffement important et un couple de freinage.', 'C2'))
B.append(head_sec(9, 's9', 'Pour ta feuille de notes', 'les formules à recopier.', 'savoir quand utiliser chacune.', 1))
B.append(feuille(['Neutre présent : Īk = V̄kN/Zk   ĪN = Īa + Īb + Īc',
                  'Millman : V̄nN = Σ Yk V̄kN / Σ Yk    V̄kn = V̄kN − V̄nN',
                  'Δ : ĪAB = V̄AB/ZAB …   ĪA = ĪAB − ĪCA   ĪB = ĪBC − ĪAB   ĪC = ĪCA − ĪBC',
                  'Kennelly : ZA = ZAB ZCA/Σ   ZB = ZAB ZBC/Σ   ZC = ZBC ZCA/Σ',
                  'S̄ = Σ V̄ Ī*   P = Σ R I²   Q = Σ X I²   (2 wattmètres : P = P1 + P2 seulement)',
                  'Ī0 = (Īa+Īb+Īc)/3   Ī1 = (Īa+aĪb+a²Īc)/3   Ī2 = (Īa+a²Īb+aĪc)/3   ĪN = 3Ī0',
                  'k2 = V2/V1   k0 = V0/V1   NEMA : 100 × écart max / moyenne',
                  'défaut phase-terre : Īf = 3V̄/(Z1 + Z2 + Z0 + 3Zf)']))
B.append(head_sec(10, 's10', 'Liste de contrôle', 'faire le bilan.', 'cocher honnêtement.', 1))
B.append(checklist('c5_', ['Je calcule les courants d\'une étoile à 4 fils et le courant de neutre.', 'J\'applique Millman quand le neutre est coupé et je trouve la phase en surtension.',
                           'Je calcule les courants de branche et de ligne d\'un triangle déséquilibré.', 'J\'utilise Kennelly pour convertir un triangle déséquilibré.',
                           'Je calcule P et Q phase par phase et je sais ce que mesurent deux wattmètres.', 'Je calcule Ī₀, Ī₁, Ī₂ et je vérifie Ī<sub>N</sub> = 3Ī₀.',
                           'J\'interprète la composante inverse et l\'indice NEMA.', 'Je calcule le courant d\'un défaut phase-terre.']))
B.append(lexique([('a', 'opérateur 1∠120°'), ('Ī₀, Ī₁, Ī₂', 'composantes homopolaire, directe, inverse'), ('Ī<sub>N</sub>', 'courant du neutre = 3Ī₀'), ('k₂, k₀', 'taux de déséquilibre inverse et homopolaire'),
                  ('n, N', 'neutre de la charge, de la source'), ('NEMA', 'National Electrical Manufacturers Association'), ('S̄', 'puissance complexe P + jQ'),
                  ('V̄<sub>nN</sub>', 'tension de déplacement du neutre'), ('Y', 'admittance 1/Z (S)'), ('Z₀, Z₁, Z₂', 'impédances homopolaire, directe, inverse'), ('Z<sub>f</sub>', 'impédance de défaut')],
                 [('composantes symétriques', 'décomposition de Fortescue en systèmes direct, inverse et homopolaire'), ('Kennelly', 'transformation triangle-étoile générale'),
                  ('théorème de Millman', 'tension d\'un nœud : ΣYV/ΣY'), ('défaut franc', 'court-circuit sans impédance (Z<sub>f</sub> = 0)'), ('réseau de séquence', 'circuit équivalent d\'un réseau pour une seule composante')]))

build(5, '\n'.join(B), 'ele3400-notes5')
