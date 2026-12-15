#!/usr/bin/env python3
"""Notes de cours interactives, chapitre 4 : circuits triphasés équilibrés (d'après Chapitre 4.pdf du professeur)."""
import os
import sys
import math
import cmath
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes_commun import *  # noqa

R3 = math.sqrt(3)
B = []
FP = vt('FP', 'facteur de puissance cos φ = P/S ; AR = arrière (charge inductive, Q > 0), AV = avant (capacitive, Q < 0)')
VLv = vt('V<sub>L</sub>', 'tension de ligne : entre deux conducteurs de ligne (ex. 600 V)', label='VL')
VPH = vt('V<sub>ph</sub>', 'tension de phase : aux bornes d\'une branche de la source ou de la charge', label='Vph')
SEQ = vt('séquence directe', 'ordre A, B, C dans lequel les tensions passent par leur maximum ; B est en retard de 120° sur A', True)
EQM = vt('équivalent monophasé', 'circuit de la seule phase A, entre une ligne et le neutre, qui suffit à résoudre un circuit triphasé équilibré', True)
BOU = vt('méthode de Boucherot', 'bilan de puissance : on additionne séparément les puissances actives P et les puissances réactives Q', True)
PU = vt('p.u.', 'per unit : valeur divisée par la valeur de base', label='p.u.')

B.append(entete(4, 'Triphasé équilibré', '≈ 2 h',
    'Presque toute l\'énergie électrique est produite, transportée et consommée en triphasé : trois tensions décalées de 120° qui donnent une puissance instantanée constante et un champ tournant pour les moteurs. Ce chapitre apprend à analyser une installation triphasée équilibrée et à faire son bilan de puissance.',
    'Il s\'appuie sur les phaseurs et les puissances complexes (ch. 1-2). Tout le reste du cours en dépend : déséquilibré (ch. 5), machine asynchrone (ch. 7) et transformateurs triphasés (ch. 8), où l\'on refait exactement le même bilan de Boucherot.',
    'Dans l\'examen formatif, le problème 1 (25 points) est une installation : charges en étoile et en triangle, un moteur donné en kVA et FP, une ligne d\'impédance connue. Il faut les courants, les puissances P et Q de chaque charge, le total (Boucherot), puis les pertes de ligne et la tension à la source. Les deux wattmètres et la compensation du FP peuvent aussi sortir.',
    [('s1', 'Le système triphasé'), ('s2', 'Étoile et triangle'), ('s3', 'L\'équivalent monophasé'), ('s4', 'Puissances et méthode de Boucherot'),
     ('s5', 'Corriger le facteur de puissance'), ('s6', 'La méthode des deux wattmètres'), ('s7', 'Le per-unit en triphasé'),
     ('s8', 'Exercices au format de l\'examen'), ('s9', 'Questions à réponse courte'), ('s10', 'Pour ta feuille de notes'), ('s11', 'Liste de contrôle'), ('lexique', 'Lexique')]))

# ============================================================ 1. Système triphasé
B.append(head_sec(1, 's1', 'Le système triphasé', 'décrire un système équilibré direct et utiliser l\'opérateur a.',
                  'écrire les trois tensions d\'une source à partir de l\'une d\'elles et vérifier que leur somme est nulle.', 1))
B.append(mcq('Une source triphasée équilibrée a V̄<sub>AN</sub> = 347∠0° V, en ' + SEQ + '. Que vaut V̄<sub>CN</sub> ?', ['347∠−120° V', '347∠+120° V', '600∠30° V', '347∠180° V'], 1,
             'En séquence directe, B est en retard de 120° et C en retard de 240°, ce qui revient à une avance de 120° : V̄<sub>CN</sub> = 347∠+120° V.', first=True))
B.append('<p>Un alternateur triphasé produit trois tensions de même valeur efficace, décalées de 120°. On prend souvent V̄<sub>AN</sub> comme référence. Le système est <b>équilibré</b> si les trois modules sont égaux et les décalages valent exactement 120°.</p>')
B.append(formule('V̄AN = Vph∠0°     V̄BN = Vph∠−120°     V̄CN = Vph∠+120°\na = 1∠120°     a² = 1∠240° = 1∠−120°     1 + a + a² = 0\nsystème direct : V̄, a²V̄, aV̄      →   V̄AN + V̄BN + V̄CN = 0'))
B.append(duo('<b>Pourquoi le triphasé ?</b><br>La puissance instantanée totale est constante (pas de pulsation), la ligne demande moins de cuivre à puissance égale, et trois enroulements décalés créent un champ tournant.',
             '<b>Deux tensions disponibles</b><br>Avec le neutre : ' + VPH + ' (347 V). Entre deux lignes : ' + VLv + ' (600 V). Au Québec, réseaux 120/208 V, 347/600 V, et en distribution 14.4/25 kV.'))
B.append(fillq('Calcule avec a = 1∠120° (réponds en module et angle).', [('angle de a² (degrés, entre −180 et 180)', '-120', 0.001), ('module de 1 + a', '1', 0.01), ('angle de 1 + a (degrés)', '60', 0.01)],
               'a² = 1∠240° = 1∠−120°. 1 + a = 1 + (−0.5 + j0.866) = 0.5 + j0.866 = 1∠60° : c\'est −a², ce qui découle de 1 + a + a² = 0.'))
B.append(grid('Vrai ou faux (système équilibré) ?', ['Vrai', 'Faux'], [
    ('La somme des trois tensions de phase est nulle à chaque instant.', 0),
    ('Permuter deux fils change la séquence et le sens de rotation d\'un moteur.', 0),
    ('La puissance instantanée totale d\'une charge équilibrée pulse à 120 Hz.', 1),
    ('Le courant dans le neutre d\'une charge équilibrée en étoile est nul.', 0)],
    'Des courants équilibrés ont aussi une somme nulle : le neutre ne porte rien. Contrairement au monophasé, la puissance instantanée totale est constante.'))

# ============================================================ 2. Étoile et triangle
B.append(head_sec(2, 's2', 'Étoile et triangle', 'savoir quelle tension voit chaque impédance et relier les grandeurs de ligne et de phase.',
                  'passer des grandeurs de ligne aux grandeurs de phase dans les deux couplages, angles compris, et convertir un triangle en étoile.', 2))
B.append(mcq('Trois résistances identiques sont branchées en triangle sur un réseau 600 V, puis rebranchées en étoile sur le même réseau. La puissance totale en étoile est…', ['la même', '√3 fois plus petite', '3 fois plus petite', '3 fois plus grande'], 2,
             'En étoile, chaque résistance voit 600/√3 V au lieu de 600 V : sa puissance V²/R est divisée par 3. C\'est le principe du démarrage étoile-triangle des moteurs.', first=True))
B.append('<p>En <b>étoile</b> (Y), chaque impédance est entre une ligne et le point neutre : elle voit la tension de phase et elle est traversée par le courant de ligne. En <b>triangle</b> (Δ), chaque impédance est entre deux lignes : elle voit la tension de ligne, et chaque courant de ligne est la différence de deux courants de branche.</p>')
B.append(duo('<b>Étoile</b>' + eq('VL = √3 Vph     IL = Iph\nV̄AB = √3 V̄AN ∠+30°'),
             '<b>Triangle</b>' + eq('VL = Vph     IL = √3 Iph\nĪA = √3 ĪAB ∠−30°')))
B.append('<p>Les angles valent pour la séquence directe : la tension de ligne est en avance de 30° sur la tension de phase de même premier indice ; le courant de ligne est en retard de 30° sur le courant de branche. Une charge en triangle équilibrée est équivalente, vue des lignes, à une étoile d\'impédance trois fois plus petite :</p>')
B.append(formule('ZY = ZΔ / 3          (et ZΔ = 3 ZY)'))
B.append(sim('yd', 'charge en étoile ou en triangle', 'Choisis la tension de ligne, l\'impédance par branche Z = R + jX et le couplage.',
             [select('vl', 'V<sub>L</sub> (V)', ['208', '480', '600', '4160'], '600'), slider('r', 'R (Ω)', 1, 50, 0.5, 8), slider('x', 'X (Ω)', -40, 40, 0.5, 6), select('cp', 'couplage', ['Y', 'Δ'], 'Y')],
             a_faire='avec R = 8 et X = 6 sur 600 V, compare Y et Δ : c\'est l\'exemple 4.2 / 4.3 du cours (28.8 kW contre 86.4 kW). Puis mets X négatif : le FP passe en avance.'))
B.append(match('Relie chaque situation à la tension vue par une impédance (réseau 347/600 V).', [('impédance en étoile', '347 V'), ('impédance en triangle', '600 V'), ('enroulement d\'un moteur couplé en étoile', 'V<sub>L</sub>/√3'), ('condensateur branché entre deux lignes', 'V<sub>L</sub>')],
               'Il suffit de regarder entre quels points est branchée l\'impédance : ligne-neutre (étoile) ou ligne-ligne (triangle).'))
B.append(fillq('Une charge en triangle Z<sub>Δ</sub> = 24 + j18 Ω est alimentée sous 480 V.', [('courant de branche I<sub>ph</sub> (A)', '16', 0.01), ('courant de ligne I<sub>L</sub> (A)', ans(16 * R3, 2), 0.01), ('impédance étoile équivalente : module (Ω)', '10', 0.01)],
               '|Z<sub>Δ</sub>| = 30 Ω, I<sub>ph</sub> = 480/30 = 16 A, I<sub>L</sub> = √3 × 16 = 27.71 A. Z<sub>Y</sub> = Z<sub>Δ</sub>/3 = 8 + j6 = 10 Ω : on retrouve I<sub>L</sub> = 277.1/10 = 27.71 A.'))

# ============================================================ 3. Équivalent monophasé
Vs = 600 / R3
Zl, Zy = complex(0.5, 1.0), complex(10, 7)
Il = Vs / (Zl + Zy)
Vy = Il * Zy
B.append(head_sec(3, 's3', 'L\'équivalent monophasé', 'réduire un circuit triphasé équilibré à une seule phase.',
                  'appliquer les étapes de la méthode à un circuit avec ligne et plusieurs charges.', 3))
B.append(mcq('Dans un circuit triphasé équilibré, une source en étoile alimente une charge en étoile sans fil de neutre. Quelle est la tension entre les deux points neutres ?', ['0 V', 'V<sub>ph</sub>', 'V<sub>L</sub>', 'On ne peut pas savoir sans le fil'], 0,
             'Par symétrie (ou par Millman), V̄<sub>nN</sub> = (V̄<sub>AN</sub> + V̄<sub>BN</sub> + V̄<sub>CN</sub>)/3 = 0. On peut donc relier les neutres par un fil fictif sans rien changer : c\'est ce qui permet l\'équivalent monophasé.', first=True))
B.append('<p>La méthode de l\'' + EQM + ' du cours :</p>')
B.append(order('Remets les étapes de la méthode dans l\'ordre.', [
    'transformer toutes les charges et sources en triangle en étoiles équivalentes (Z<sub>Y</sub> = Z<sub>Δ</sub>/3)',
    'relier tous les neutres par un fil idéal (ils sont au même potentiel)',
    'isoler la phase A : source V̄<sub>AN</sub> = V<sub>L</sub>/√3∠0°, ligne Zℓ, charges en parallèle vers le neutre',
    'résoudre ce circuit monophasé (courant de ligne, tension aux charges)',
    'déduire les phases B et C par rotation de −120° et +120°',
    'revenir aux grandeurs réelles : courants dans les triangles (I<sub>L</sub>/√3), puissances × 3'],
    'Seule la première étape modifie le circuit ; tout le reste découle du fait que les trois phases sont des copies décalées de 120°.', ['multiplier les impédances de ligne par 3']))
B.append(stepper('Exemples 4.2 et 4.3 du cours : Z = 8 + j6 Ω par branche sur un réseau 600 V.', [
    ('Charge en étoile', 'V<sub>ph</sub> = 600/√3 = 346.4 V ; I<sub>L</sub> = 346.4/10 = 34.64 A ; P = 3 × 8 × 34.64² = 28.8 kW, Q = 21.6 kvar.'),
    ('Les mêmes impédances en triangle', 'Chaque branche voit 600 V : I<sub>ph</sub> = 60 A, I<sub>L</sub> = 103.9 A ; P = 3 × 8 × 60² = 86.4 kW, trois fois plus.'),
    ('Par l\'équivalent monophasé', 'Z<sub>Y</sub> = (8 + j6)/3 = 3.333 Ω ∠36.87° : I<sub>L</sub> = 346.4/3.333 = 103.9 A. Même résultat, sans jamais toucher un triangle.')]))
B.append(examen('Avec une ligne d\'impédance Zℓ, la charge ne reçoit plus la tension de la source. Ne mélange pas : V<sub>L</sub> aux bornes de la charge (souvent donnée) et V<sub>L</sub> à la source (souvent demandée). Le courant de ligne est le même dans la ligne et dans la charge en étoile.'))
B.append(fillq('Source 600 V, ligne Zℓ = 0.5 + j1 Ω par conducteur, charge en étoile Z<sub>Y</sub> = 10 + j7 Ω.', [
    ('courant de ligne I<sub>L</sub> (A)', ans(abs(Il), 2), 0.01), ('tension de ligne aux bornes de la charge (V)', ans(abs(Vy) * R3, 1), 0.01), ('pertes dans la ligne (W)', ans(3 * 0.5 * abs(Il) ** 2, 0), 0.01)],
    'Phase A : I<sub>L</sub> = 346.4/|10.5 + j8| = 346.4/%s = %s A. Tension de phase à la charge : %s × |10 + j7| = %s V, soit %s V entre lignes. Pertes : 3 × 0.5 × I<sub>L</sub>² = %s W.'
    % (fx(abs(Zl + Zy), 3), fx(abs(Il), 2), fx(abs(Il), 2), fx(abs(Vy), 1), fx(abs(Vy) * R3, 1), fx(3 * 0.5 * abs(Il) ** 2, 0))))
B.append(mcq('Dans l\'équivalent monophasé, une charge en triangle de 30 Ω par branche apparaît comme…', ['30 Ω', '10 Ω', '90 Ω', '17.3 Ω'], 1, 'Z<sub>Y</sub> = Z<sub>Δ</sub>/3 = 10 Ω.'))

# ============================================================ 4. Puissances et Boucherot
B.append(head_sec(4, 's4', 'Puissances et méthode de Boucherot', 'faire le bilan de puissance d\'une installation à plusieurs charges.',
                  'calculer P, Q, S et le FP global d\'une installation, puis le courant de ligne.', 3))
B.append(mcq('Une installation comprend un moteur de 30 kVA et une charge de 20 kVA. La puissance apparente totale vaut…', ['toujours 50 kVA', 'au plus 50 kVA, selon les FP', 'toujours plus de 50 kVA', '25 kVA'], 1,
             'Les puissances apparentes ne s\'additionnent pas (sauf si les FP sont égaux) : on additionne les P et les Q, puis S = √(P² + Q²) ≤ 30 + 20.', first=True))
B.append(formule('P = √3 VL IL cos φ = 3 Vph Iph cos φ = 3 R Iph²\nQ = √3 VL IL sin φ = 3 X Iph²         (Q > 0 inductif, Q < 0 capacitif)\nS = √3 VL IL = √(P² + Q²)            FP = P/S\nφ = angle de l\'impédance par phase (jamais l\'angle entre V̄L et ĪL)'))
B.append('<p>La ' + BOU + ' : pour chaque charge, on calcule P et Q (avec leur signe) ; on additionne toutes les P, puis toutes les Q ; on en tire S, le ' + FP + ' et le courant de ligne I<sub>L</sub> = S/(√3 V<sub>L</sub>). Une ligne ou un transformateur s\'ajoute au bilan comme une charge de plus (P = 3RI<sub>L</sub>², Q = 3XI<sub>L</sub>²).</p>')
B.append(box('tip', 'Image mentale', 'Chaque charge est une flèche (P, Q). On les met bout à bout : la flèche totale va de l\'origine au dernier point. C\'est la seule façon correcte d\'additionner des puissances apparentes.'))
P1, Q1 = 40e3, 40e3 * math.tan(math.acos(0.8))
P2, Q2 = 3 * 9 * (600 / R3 / 15) ** 2, 3 * 12 * (600 / R3 / 15) ** 2
P3, Q3 = 15e3, 0
Pt, Qt = P1 + P2 + P3, Q1 + Q2 + Q3
St = math.hypot(Pt, Qt)
B.append(fillq('Réseau 600 V : moteur 40 kW à FP 0.8 AR ; charge en étoile Z<sub>Y</sub> = 9 + j12 Ω ; chauffage résistif de 15 kW.', [
    ('P totale (kW)', ans(Pt / 1e3, 2), 0.01), ('Q totale (kvar)', ans(Qt / 1e3, 2), 0.01), ('FP global', ans(Pt / St, 3), 0.01), ('courant de ligne (A)', ans(St / (R3 * 600), 1), 0.01)],
    'Moteur : Q = 40 tan(36.87°) = 30 kvar. Étoile : I = 346.4/15 = 23.09 A, P = 3 × 9 × 23.09² = %s kW, Q = %s kvar. Chauffage : 15 kW, 0 kvar. Total : P = %s kW, Q = %s kvar, S = %s kVA, FP = %s AR, I<sub>L</sub> = %s A.'
    % (fx(P2 / 1e3, 2), fx(Q2 / 1e3, 2), fx(Pt / 1e3, 2), fx(Qt / 1e3, 2), fx(St / 1e3, 2), fx(Pt / St, 3), fx(St / (R3 * 600), 1))))
B.append(sort('Signe de la puissance réactive absorbée ?', ['Q > 0', 'Q = 0', 'Q < 0'], [('moteur asynchrone', 0), ('banc de condensateurs', 2), ('radiateur électrique', 1), ('charge Z = 20 − j15 Ω', 2), ('réactance de ligne', 0)],
              'Inductif = absorbe des var (Q &gt; 0, FP AR). Capacitif = fournit des var (Q &lt; 0, FP AV). Une résistance pure ne consomme que des watts.'))

# ============================================================ 5. Compensation
P, f1, f2 = 120e3, 0.75, 0.95
Qc = P * (math.tan(math.acos(f1)) - math.tan(math.acos(f2)))
Cy = Qc / (2 * math.pi * 60 * 600 ** 2)
B.append(head_sec(5, 's5', 'Corriger le facteur de puissance', 'dimensionner un banc de condensateurs.',
                  'calculer Q<sub>C</sub> pour passer d\'un FP à un autre, puis la capacité par branche en étoile ou en triangle.', 3))
B.append(mcq('On ajoute des condensateurs en parallèle avec une usine (FP 0.75 AR). Qu\'est-ce qui ne change PAS ?', ['la puissance active P de l\'usine', 'le courant de ligne', 'les pertes dans la ligne', 'le FP vu du réseau'], 0,
             'Les condensateurs ne consomment (presque) pas de puissance active : P reste la même. Ils fournissent localement la réactive : Q, S, le courant et les pertes de ligne diminuent.', first=True))
B.append(formule('Qc = P (tan φ1 − tan φ2)                (φ1 avant, φ2 après)\nen étoile :    CY = Qc / (ω VL²)         (chaque C voit VL/√3)\nen triangle :  CΔ = Qc / (3 ω VL²) = CY / 3'))
B.append(box('trap', 'Piège', 'Le triangle demande trois fois <b>moins</b> de capacité que l\'étoile (chaque condensateur voit √3 fois plus de tension, donc fournit 3 fois plus de var). Et Q<sub>C</sub> est la puissance <b>totale</b> des trois condensateurs.'))
B.append(fillq('Usine : 120 kW à FP 0.75 AR, réseau 600 V, 60 Hz. On veut FP 0.95 AR.', [
    ('Q<sub>C</sub> (kvar)', ans(Qc / 1e3, 2), 0.01), ('C par branche en étoile (μF)', ans(Cy * 1e6, 1), 0.01), ('C par branche en triangle (μF)', ans(Cy / 3 * 1e6, 1), 0.01)],
    'tan φ₁ = 0.8819, tan φ₂ = 0.3287 : Q<sub>C</sub> = 120 × 0.5532 = %s kvar. C<sub>Y</sub> = %s/(377 × 600²) = %s μF ; C<sub>Δ</sub> = %s μF.'
    % (fx(Qc / 1e3, 2), fx(Qc, 0), fx(Cy * 1e6, 1), fx(Cy / 3 * 1e6, 1))))
B.append(grid('Après la compensation, la grandeur…', ['augmente', 'diminue', 'ne change pas'], [('courant de ligne', 1), ('puissance active de l\'usine', 2), ('pertes dans la ligne', 1), ('FP vu du réseau', 0), ('puissance réactive fournie par le réseau', 1)],
              'Moins de Q à transporter : moins de S, donc moins de courant et moins de pertes (∝ I²). P est inchangée et le FP monte.'))

# ============================================================ 6. Deux wattmètres
phi = math.degrees(math.atan(1 / R3 * 0 + 0.75))
B.append(head_sec(6, 's6', 'La méthode des deux wattmètres', 'mesurer P et Q sur une ligne à trois fils.',
                  'calculer P et Q à partir de deux lectures, et prévoir les lectures pour une charge connue.', 3))
B.append(mcq('Deux wattmètres en montage d\'Aron indiquent 10 kW et 10 kW. La charge est…', ['purement résistive', 'inductive', 'capacitive', 'déséquilibrée'], 0,
             'Q = √3(P₁ − P₂) = 0 : FP unitaire. Les deux lectures ne sont égales que pour φ = 0.', first=True))
B.append('<p>Le wattmètre W₁ mesure le courant de la ligne A et la tension V<sub>AC</sub> ; W₂ mesure le courant de B et la tension V<sub>BC</sub>. En séquence directe et en équilibré :</p>')
B.append(formule('P1 = VL IL cos(30° − φ)        P2 = VL IL cos(30° + φ)\nP = P1 + P2          (toujours vrai sur 3 fils, même déséquilibré)\nQ = √3 (P1 − P2)     (équilibré seulement)      tan φ = √3 (P1 − P2)/(P1 + P2)'))
B.append(box('trap', 'Piège', 'Si FP &lt; 0.5 (φ &gt; 60°), une des lectures devient <b>négative</b> : il faut la compter avec son signe. Et l\'attribution P₁/P₂ dépend du câblage et de la séquence : vérifie toujours avec le signe de Q attendu (inductif = Q &gt; 0).'))
VL, IL, fp = 480.0, 30.0, 0.8
ph = math.acos(fp)
W1, W2 = VL * IL * math.cos(math.radians(30) - ph), VL * IL * math.cos(math.radians(30) + ph)
B.append(fillq('Charge équilibrée 480 V, 30 A, FP 0.8 AR.', [('P₁ (kW)', ans(W1 / 1e3, 3), 0.01), ('P₂ (kW)', ans(W2 / 1e3, 3), 0.01), ('√3(P₁ − P₂) (kvar)', ans(R3 * (W1 - W2) / 1e3, 2), 0.01)],
               'φ = 36.87° : P₁ = 14 400 cos(−6.87°) = %s W, P₂ = 14 400 cos(66.87°) = %s W. Somme : 19.95 kW = √3 × 480 × 30 × 0.8. Q = √3 (P₁ − P₂) = 14.96 kvar = √3 × 480 × 30 × 0.6.' % (fx(W1, 0), fx(W2, 0))))
B.append(mcq('Exemple 4.8 du cours : W₁ lit une valeur positive et W₂ une valeur négative, |P₂| &lt; P₁. On en conclut que…', ['P = P₁ + P₂ &gt; 0 et le FP est inférieur à 0.5', 'P = P₁ − |P₂| est faux : il faut additionner les valeurs absolues', 'le FP vaut exactement 0.5', 'la charge est capacitive'], 0,
             'Une lecture négative signifie φ &gt; 60°. La puissance totale est la somme algébrique : on soustrait la valeur absolue de la lecture négative.'))

# ============================================================ 7. Per-unit
Sb, Vb = 10e6, 25e3
Zb = Vb ** 2 / Sb
B.append(head_sec(7, 's7', 'Le per-unit en triphasé', 'exprimer une impédance de réseau en p.u. et utiliser la puissance de court-circuit.',
                  'calculer Z<sub>b</sub>, une impédance en ' + PU + ' et l\'impédance d\'un réseau à partir de sa puissance de court-circuit.', 2))
B.append(mcq('En triphasé, l\'impédance de base se calcule avec…', ['la tension de ligne et la puissance triphasée', 'la tension de phase et la puissance triphasée', 'la tension de ligne et la puissance d\'une phase', 'le courant de ligne seulement'], 0,
             'Z<sub>b</sub> = V<sub>L,b</sub>²/S<sub>3φ,b</sub> = (V<sub>ph,b</sub>²)/(S<sub>1φ,b</sub>) : les facteurs 3 se simplifient. On utilise la paire (V<sub>L</sub>, S<sub>3φ</sub>).', first=True))
B.append(formule('Zb = VL,b² / S3φ,b       Ib = S3φ,b / (√3 VL,b)\nréseau amont de puissance de court-circuit Scc :  |zs| (p.u.) = Sb / Scc'))
B.append(fillq('Base 10 MVA, 25 kV.', [('Z<sub>b</sub> (Ω)', ans(Zb, 1), 0.01), ('ligne de 3 + j5 Ω : module en p.u.', ans(abs(complex(3, 5)) / Zb, 4), 0.01), ('réseau amont de 250 MVA de court-circuit : |z<sub>s</sub>| (p.u.)', '0.04', 0.01)],
               'Z<sub>b</sub> = 25 000²/10⁷ = 62.5 Ω ; |3 + j5| = 5.831 Ω, soit 0.0933 p.u. ; |z<sub>s</sub>| = 10/250 = 0.04 p.u.'))
B.append(grid('Vrai ou faux ?', ['Vrai', 'Faux'], [('Une impédance en p.u. est la même vue des deux côtés d\'un transformateur (bases cohérentes).', 0), ('Plus la puissance de court-circuit du réseau est grande, plus son impédance est grande.', 1)],
              '|z<sub>s</sub>| = S<sub>b</sub>/S<sub>cc</sub> : un réseau « fort » (grande S<sub>cc</sub>) a une petite impédance.'))

# ============================================================ 8. Exercices format examen
VL = 600.0
Vp = VL / R3
Zy = complex(12, 9)
Iy = Vp / abs(Zy)
Py, Qy = 3 * Zy.real * Iy ** 2, 3 * Zy.imag * Iy ** 2
Zd = complex(60, -45)
Id_ = VL / abs(Zd)
ILd = Id_ * R3
Pd, Qd = 3 * Zd.real * Id_ ** 2, 3 * Zd.imag * Id_ ** 2
Pm, fpm = 30e3, 0.85
Qm = Pm * math.tan(math.acos(fpm))
Sm = Pm / fpm
Pt, Qt = Py + Pd + Pm, Qy + Qd + Qm
St = math.hypot(Pt, Qt)
IL = St / (R3 * VL)
Rl, Xl = 0.15, 0.3
Pl, Ql = 3 * Rl * IL ** 2, 3 * Xl * IL ** 2
Ss = math.hypot(Pt + Pl, Qt + Ql)
VLs = Ss / (R3 * IL)
Qc = Pt * (Qt / Pt - math.tan(math.acos(0.98)))
Cd = Qc / (3 * 2 * math.pi * 60 * VL ** 2)
B.append(head_sec(8, 's8', 'Exercices au format de l\'examen', 't\'entraîner dans les conditions de l\'examen.', 'faire la partie B en 30 minutes, sans ouvrir les indices.', 4))
B.append('<h3>Partie A : choix multiples (style Moodle)</h3>')
B.append(mcq('Une charge équilibrée en étoile absorbe 30 A sous 600 V. Si on la rebranche en triangle sur le même réseau, le courant de ligne devient…', ['30 A', '52 A', '90 A', '10 A'], 2, 'Chaque impédance voit √3 fois plus de tension (I<sub>ph</sub> × √3) et I<sub>L</sub> = √3 I<sub>ph</sub> : au total × 3, soit 90 A.', label='A1'))
B.append(mcq('V̄<sub>AN</sub> = 120∠0° V, séquence directe. V̄<sub>BC</sub> vaut…', ['208∠−90° V', '208∠30° V', '208∠150° V', '120∠−120° V'], 0, 'V̄<sub>AB</sub> = 208∠30°, et V̄<sub>BC</sub> est en retard de 120° : 208∠−90°.', label='A2'))
B.append(mcq('Le FP d\'une charge équilibrée vaut 0.5 AR. Les lectures des deux wattmètres sont…', ['P₁ = P et P₂ = 0', 'P₁ = P₂', 'P₁ = 0 et P₂ = P', 'P₁ = −P₂'], 0, 'φ = 60° : P₂ = V<sub>L</sub>I<sub>L</sub> cos 90° = 0. Tout passe par W₁.', label='A3'))
B.append(mcq('Pour un même Q<sub>C</sub>, des condensateurs en triangle ont une capacité, par rapport à l\'étoile…', ['3 fois plus petite', '3 fois plus grande', '√3 fois plus petite', 'égale'], 0, 'C<sub>Δ</sub> = C<sub>Y</sub>/3, car chaque condensateur voit V<sub>L</sub> au lieu de V<sub>L</sub>/√3.', label='A4'))
B.append('<h3>Partie B : problème (25 points, maximum 30 minutes)</h3>')
B.append('<div class="q"><h4>Énoncé</h4><div class="timer" data-min="30"></div><div class="data">'
         '<p>Un réseau triphasé alimente, sous une tension de ligne de <b>600 V</b> aux bornes des charges (60 Hz) :</p>'
         '<p>1. une charge équilibrée en étoile de Z<sub>Y</sub> = 12 + j9 Ω par phase ;</p><p>2. une charge équilibrée en triangle de Z<sub>Δ</sub> = 60 − j45 Ω par branche ;</p>'
         '<p>3. un moteur de 30 kW à FP 0.85 AR.</p><p>La ligne d\'alimentation a une impédance de 0.15 + j0.3 Ω par conducteur.</p></div></div>')
B.append(partie('a', 4, '<p>Charge en étoile : courant de ligne, P et Q.</p>',
                eq('Vph = 600/√3 = 346.4 V    |ZY| = 15 Ω\nIL = 346.4/15 = %s A\nP = 3 × 12 × %s² = %s kW    Q = 3 × 9 × %s² = %s kvar' % (fx(Iy, 3), fx(Iy, 3), fx(Py / 1e3, 3), fx(Iy, 3), fx(Qy / 1e3, 3))),
                [('I<sub>L</sub> (A)', ans(Iy, 3), 0.01), ('P (kW)', ans(Py / 1e3, 3), 0.01), ('Q (kvar)', ans(Qy / 1e3, 3), 0.01)],
                'En étoile, l\'impédance voit la tension de phase. Vérification : S = √3 × 600 × 23.09 = 24 kVA = √(19.2² + 14.4²).'))
B.append(partie('b', 5, '<p>Charge en triangle : courant dans une branche, courant de ligne, P et Q.</p>',
                eq('|ZΔ| = 75 Ω    Iph = 600/75 = %s A\nIL = √3 × %s = %s A\nP = 3 × 60 × %s² = %s kW    Q = 3 × (−45) × %s² = %s kvar' % (fx(Id_, 3), fx(Id_, 3), fx(ILd, 3), fx(Id_, 3), fx(Pd / 1e3, 3), fx(Id_, 3), fx(Qd / 1e3, 3))),
                [('I<sub>ph</sub> (A)', ans(Id_, 3), 0.01), ('I<sub>L</sub> (A)', ans(ILd, 3), 0.01), ('P (kW)', ans(Pd / 1e3, 3), 0.01), ('Q (kvar)', ans(Qd / 1e3, 3), 0.01)],
                'La réactance est négative : la charge est capacitive et <b>fournit</b> de la puissance réactive (Q &lt; 0).', 'En triangle, chaque branche voit la tension de ligne.'))
B.append(partie('c', 4, '<p>Bilan de l\'installation (méthode de Boucherot) : P, Q, S totales, FP global et courant de ligne.</p>',
                eq('moteur : Q = 30 × tan(arccos 0.85) = %s kvar\nP = %s + %s + 30 = %s kW\nQ = %s − %s + %s = %s kvar\nS = %s kVA    FP = %s AR\nIL = S/(√3 × 600) = %s A'
                   % (fx(Qm / 1e3, 3), fx(Py / 1e3, 2), fx(Pd / 1e3, 2), fx(Pt / 1e3, 2), fx(Qy / 1e3, 2), fx(-Qd / 1e3, 2), fx(Qm / 1e3, 2), fx(Qt / 1e3, 2), fx(St / 1e3, 2), fx(Pt / St, 4), fx(IL, 2))),
                [('P totale (kW)', ans(Pt / 1e3, 2), 0.005), ('Q totale (kvar)', ans(Qt / 1e3, 2), 0.01), ('FP global', ans(Pt / St, 3), 0.005), ('I<sub>L</sub> (A)', ans(IL, 2), 0.01)],
                'On additionne les P entre eux, les Q entre eux avec leur signe : la charge capacitive compense une partie de la réactive du moteur et de l\'étoile.'))
B.append(partie('d', 6, '<p>Pertes dans la ligne, puis tension de ligne nécessaire à la source.</p>',
                eq('Pℓ = 3 × 0.15 × %s² = %s W     Qℓ = 3 × 0.3 × %s² = %s var\nSs = √((%s + %s)² + (%s + %s)²) = %s kVA\nVLs = Ss/(√3 IL) = %s V'
                   % (fx(IL, 2), fx(Pl, 0), fx(IL, 2), fx(Ql, 0), fx(Pt / 1e3, 2), fx(Pl / 1e3, 3), fx(Qt / 1e3, 2), fx(Ql / 1e3, 3), fx(Ss / 1e3, 2), fx(VLs, 1))),
                [('Pℓ (W)', ans(Pl, 0), 0.01), ('Qℓ (var)', ans(Ql, 0), 0.01), ('V<sub>Ls</sub> (V)', ans(VLs, 1), 0.003)],
                'La ligne est une charge de plus dans le bilan de Boucherot, traversée par le courant de ligne. La source fournit P et Q totales (charges + ligne) avec le même courant : V<sub>Ls</sub> = S<sub>s</sub>/(√3 I<sub>L</sub>).', 'Ajoute la ligne au bilan, puis utilise S = √3 V I à la source.'))
B.append(partie('e', 6, '<p>On veut relever le FP global (charges seules) à 0.98 AR avec un banc de condensateurs en triangle. Calcule Q<sub>C</sub> et la capacité par branche.</p>',
                eq('Q visé = %s × tan(arccos 0.98) = %s kvar\nQc = %s − %s = %s kvar\nCΔ = Qc/(3 ω VL²) = %s/(3 × 377 × 600²) = %s μF'
                   % (fx(Pt / 1e3, 2), fx(Pt * math.tan(math.acos(0.98)) / 1e3, 2), fx(Qt / 1e3, 2), fx(Pt * math.tan(math.acos(0.98)) / 1e3, 2), fx(Qc / 1e3, 2), fx(Qc, 0), fx(Cd * 1e6, 2))),
                [('Q<sub>C</sub> (kvar)', ans(Qc / 1e3, 2), 0.01), ('C<sub>Δ</sub> (μF)', ans(Cd * 1e6, 2), 0.01)],
                'Le banc ne change pas P : on calcule la réactive visée avec tan φ₂, la différence est fournie par les condensateurs.'))
B.append('<p>Ensuite, fais le problème 1 de <a href="%s#p1">l\'examen formatif corrigé</a> (qui ajoute un transformateur, voir le ch. 8).</p>' % EXAM)

# ============================================================ 9-11
B.append(head_sec(9, 's9', 'Questions à réponse courte (2 ou 3 phrases)', 'expliquer avec tes mots.', 'justifier sans tes notes.', 3))
B.append(write('Pourquoi peut-on résoudre un circuit triphasé équilibré sur une seule phase ?',
               'Les trois phases sont identiques et décalées de 120° : les tensions entre neutres sont nulles, on peut donc les relier par un fil sans courant. Chaque phase forme alors un circuit indépendant ; les deux autres s\'obtiennent par rotation de ±120°.', 'C1'))
B.append(write('Pourquoi ne peut-on pas additionner les puissances apparentes de plusieurs charges ?',
               'S est le module d\'une somme vectorielle P + jQ. Deux charges de FP différents ont des puissances complexes d\'angles différents : leurs modules ne s\'additionnent pas. Il faut additionner séparément P et Q (Boucherot), puis recalculer S.', 'C2'))
B.append(head_sec(10, 's10', 'Pour ta feuille de notes', 'les formules à recopier.', 'savoir quand utiliser chacune.', 1))
B.append(feuille(['a = 1∠120°   1 + a + a² = 0   direct : V̄AN∠0, V̄BN∠−120, V̄CN∠+120',
                  'Y : VL = √3 Vph (+30°), IL = Iph       Δ : VL = Vph, IL = √3 Iph (−30°)       ZY = ZΔ/3',
                  'P = √3 VL IL cos φ = 3 R Iph²     Q = √3 VL IL sin φ = 3 X Iph²     S = √3 VL IL',
                  'Boucherot : ΣP, ΣQ → S = √(P²+Q²), FP = P/S, IL = S/(√3 VL)',
                  'Ligne : Pℓ = 3 Rℓ IL²   Qℓ = 3 Xℓ IL²   VLs = Ss/(√3 IL)',
                  'Qc = P (tan φ1 − tan φ2)   CY = Qc/(ω VL²)   CΔ = CY/3',
                  'P1 = VL IL cos(30 − φ)   P2 = VL IL cos(30 + φ)   P = P1 + P2   Q = √3 (P1 − P2)',
                  'Zb = VL²/S3φ   |zs| = Sb/Scc']))
B.append(head_sec(11, 's11', 'Liste de contrôle', 'faire le bilan.', 'cocher honnêtement.', 1))
B.append(checklist('c4_', ['J\'écris les trois tensions d\'un système direct et j\'utilise a.', 'Je relie grandeurs de ligne et de phase en étoile et en triangle, angles compris.',
                           'Je convertis un triangle en étoile (Z<sub>Δ</sub>/3).', 'J\'applique l\'équivalent monophasé avec une impédance de ligne.',
                           'Je fais un bilan de Boucherot avec des charges inductives et capacitives.', 'Je calcule les pertes de ligne et la tension à la source.',
                           'Je dimensionne un banc de condensateurs en étoile ou en triangle.', 'J\'exploite les lectures de deux wattmètres, même négatives.', 'Je calcule Z<sub>b</sub> et une impédance en p.u.']))
B.append(lexique([('a', 'opérateur 1∠120°'), ('AR, AV', 'FP arrière (inductif), avant (capacitif)'), ('C<sub>Y</sub>, C<sub>Δ</sub>', 'capacité par branche en étoile, en triangle'), ('FP', 'facteur de puissance P/S'),
                  ('I<sub>L</sub>, I<sub>ph</sub>', 'courant de ligne, courant de phase (dans une branche)'), ('p.u.', 'per unit'), ('P, Q, S', 'puissances active (W), réactive (var), apparente (VA)'),
                  ('Q<sub>C</sub>', 'puissance réactive totale fournie par les condensateurs'), ('S<sub>cc</sub>', 'puissance de court-circuit du réseau'), ('V<sub>L</sub>, V<sub>ph</sub>', 'tension de ligne, tension de phase'),
                  ('V<sub>Ls</sub>', 'tension de ligne à la source'), ('W₁, W₂', 'wattmètres du montage d\'Aron'), ('Y, Δ', 'étoile, triangle'), ('Z<sub>b</sub>', 'impédance de base'), ('Zℓ', 'impédance de ligne par conducteur')],
                 [('équivalent monophasé', 'circuit de la phase A seule, avec charges en étoile équivalente'), ('méthode de Boucherot', 'bilan par addition séparée des P et des Q'),
                  ('montage d\'Aron', 'mesure de la puissance triphasée sur 3 fils avec deux wattmètres'), ('séquence directe', 'ordre A-B-C des maximums ; B en retard de 120° sur A'),
                  ('compensation', 'ajout de condensateurs pour relever le FP')]))

build(4, '\n'.join(B), 'ele3400-notes4')
