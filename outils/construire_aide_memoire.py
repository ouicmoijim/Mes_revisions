#!/usr/bin/env python3
"""Construit « recapitulatif/aide_memoire.html » : l'aide-mémoire du prof (7 pages), recopié le plus fidèlement possible.

Mise en page reprise de l'original (pages lettre, Calibri/Cambria remplacés par Carlito/Caladea, rouge, encadrés,
renvois gris). Chaque variable est cliquable : un encadré temporaire donne le contexte (section, sous-section,
relation), la définition dans ce contexte, ce qu'elle représente et ses unités.
Exception voulue par l'étudiant : ce document ne suit pas ses préférences habituelles (fond clair, comme l'original).
Lancer avec : python -X utf8 outils/construire_aide_memoire.py
"""
import json
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'recapitulatif', 'aide_memoire.html')


# ======================================================================= définitions des variables
def fmt(t):
    """Petite syntaxe pour les définitions : X_{eq} → indice, X^{2} → exposant, ~V → V̄."""
    t = re.sub(r'_\{([^}]*)\}', r'<sub>\1</sub>', t)
    t = re.sub(r'\^\{([^}]*)\}', r'<sup>\1</sup>', t)
    t = re.sub(r'~(\w)', '\\1\u0304', t)
    return t


DEF = {}


def D(sec, name, d, r, u):
    DEF['%s:%s' % (sec, name)] = {'d': fmt(d), 'r': fmt(r), 'u': fmt(u)}


# ---------------------------------------------------------------- section 1 (chapitre 4)
S = '4'
D(S, 'a', 'Opérateur de rotation a = 1∠120° = −1/2 + j√3/2 : multiplier un phaseur par a le fait tourner de +120° sans changer son module ; a^{2} le fait tourner de −120°.',
  'Le décalage de 120° entre les phases d\'un système triphasé : ~V_{BN} = a^{2} ~V_{AN}, ~V_{CN} = a ~V_{AN}.', 'Sans unité (nombre complexe de module 1).')
D(S, 'j', 'Unité imaginaire, j^{2} = −1 (on écrit j pour ne pas confondre avec un courant i).', 'Une rotation de +90° dans le plan complexe ; jX est une réactance, partie imaginaire d\'une impédance.', 'Sans unité.')
D(S, '~V_AN', 'Tension simple de la phase A : phaseur de la tension entre la borne A et le neutre N. Sert de référence pour les deux autres phases.',
  'La tension entre une ligne et le neutre ; son module vaut V_{L}/√3.', 'V (valeur efficace et angle).')
D(S, '~V_BN', 'Tension simple de la phase B : ~V_{BN} = a^{2} ~V_{AN} en séquence directe (même module, 120° de retard sur A).', 'La tension entre la ligne B et le neutre.', 'V (valeur efficace et angle).')
D(S, '~V_CN', 'Tension simple de la phase C : ~V_{CN} = a ~V_{AN} en séquence directe (même module, 120° d\'avance sur A).', 'La tension entre la ligne C et le neutre.', 'V (valeur efficace et angle).')
D(S, '~V_AB', 'Tension de ligne (composée) entre les bornes A et B : ~V_{AB} = ~V_{AN} − ~V_{BN} = √3 (1∠30°) ~V_{AN}.',
  'La tension mesurée entre deux conducteurs de ligne : √3 fois la tension simple et 30° d\'avance en séquence directe.', 'V (valeur efficace et angle).')
D(S, 'V_L', 'Module de la tension de ligne, entre deux conducteurs de ligne.', 'La tension « du réseau » donnée sur une plaque (par exemple 600 V) ; la même pour toutes les charges branchées sur la barre.', 'V (valeur efficace).')
D(S, 'V_ph', 'Module de la tension aux bornes d\'une phase de la charge (une impédance) : V_{L}/√3 en étoile, V_{L} en triangle.', 'La tension que voit réellement chaque impédance ; elle fixe le courant de phase.', 'V (valeur efficace).')
D(S, '~V_ph', 'Phaseur de la tension aux bornes d\'une phase de la charge.', 'Module V_{ph}, angle de la tension de cette phase ; sert à la puissance complexe ~S = 3 ~V_{ph} ~I_{ph}*.', 'V (valeur efficace et angle).')
D(S, '~I_A', 'Courant de ligne A (phaseur), dans le conducteur de ligne A. Pour une charge en triangle : ~I_{A} = √3 (1∠−30°) ~I_{AB}.', 'Le courant qui sort de la source par la ligne A.', 'A (valeur efficace et angle).')
D(S, '~I_AB', 'Courant de phase dans la branche AB d\'une charge en triangle (branche entre les lignes A et B).', 'Le courant qui traverse une impédance du triangle : √3 fois plus petit que le courant de ligne.', 'A (valeur efficace et angle).')
D(S, 'I_L', 'Module du courant de ligne, dans un conducteur de ligne.', 'Le courant fourni dans chaque conducteur : I_{ph} en étoile, √3 I_{ph} en triangle ; il fixe la section des câbles et les pertes de la ligne.', 'A (valeur efficace).')
D(S, 'I_ph', 'Module du courant dans une phase de la charge : I_{ph} = V_{ph}/|~Z|.', 'Le courant qui traverse chaque impédance ; il sert à P = 3 V_{ph} I_{ph} cos φ.', 'A (valeur efficace).')
D(S, '~I_ph', 'Phaseur du courant d\'une phase de la charge ; l\'astérisque * désigne son conjugué (même module, angle opposé).', 'Le courant d\'une phase ; son conjugué sert à calculer la puissance complexe.', 'A (valeur efficace et angle).')
D(S, '~Z_Y', 'Impédance d\'une phase d\'une charge équilibrée couplée en étoile (entre une ligne et le point commun de la charge).', 'R + jX d\'une branche de l\'étoile : son module fixe I_{ph}, son angle est φ.', 'Ω.')
D(S, '~Z_Δ', 'Impédance d\'une branche d\'une charge équilibrée couplée en triangle (entre deux lignes).', 'R + jX de chaque côté du triangle ; elle voit la tension de ligne. Son étoile équivalente vaut ~Z_{Δ}/3.', 'Ω.')
D(S, '~I_N', 'Courant dans le conducteur de neutre : somme des trois courants de ligne.', 'Le courant de retour par le neutre ; nul pour une charge en étoile équilibrée (4.12).', 'A (valeur efficace et angle).')
for k, x in [('A', 'A'), ('B', 'B'), ('C', 'C')]:
    D(S, '~Z_' + k, 'Impédance de la branche %s de l\'étoile équivalente (entre la borne %s et le point commun), calculée à partir du triangle par (4.17) et permutation circulaire.' % (x, x),
      'La branche d\'une étoile qui se comporte, vue des bornes A, B, C, exactement comme le triangle.', 'Ω.')
for k in ['AB', 'BC', 'CA']:
    D(S, '~Z_' + k, 'Impédance du triangle branchée entre les bornes %s et %s ; calculée à partir de l\'étoile par (4.18).' % (k[0], k[1]),
      'Un côté du triangle équivalent à l\'étoile ~Z_{A}, ~Z_{B}, ~Z_{C}.', 'Ω.')
D(S, 'P', 'Puissance active totale absorbée par la charge triphasée : 3 V_{ph} I_{ph} cos φ = √3 V_{L} I_{L} cos φ.', 'La puissance réellement convertie (chaleur, travail) ; celle que mesure le compteur d\'énergie.', 'W.')
D(S, 'Q', 'Puissance réactive totale absorbée : 3 V_{ph} I_{ph} sin φ ; positive pour une charge inductive (AR), négative pour une charge capacitive (AV).',
  'La puissance échangée avec les inductances et les condensateurs sans être consommée ; elle augmente le courant.', 'var.')
D(S, '~S', 'Puissance complexe totale : ~S = P + jQ = 3 ~V_{ph} ~I_{ph}* (avec le conjugué du courant).', 'Regroupe P (partie réelle) et Q (partie imaginaire) ; son module est S et son angle φ.', 'VA.')
D(S, 'S', 'Puissance apparente totale : S = √3 V_{L} I_{L} = √(P^{2} + Q^{2}), module de ~S.', 'Ce que la source et les câbles doivent pouvoir fournir ; elle fixe le courant, donc le dimensionnement (kVA).', 'VA.')
D(S, 'φ', 'Angle de l\'impédance d\'une phase de la charge : déphasage entre V_{ph} et I_{ph} de cette phase (et non entre une tension de ligne et un courant de ligne).',
  'Le retard du courant sur la tension (φ &gt; 0, inductif, AR) ou son avance (φ &lt; 0, capacitif, AV).', 'Degrés (ou radians).')
D(S, 'FP', 'Facteur de puissance de la charge : FP = cos φ = P/S, accompagné de AR (inductif) ou AV (capacitif).', 'La fraction de la puissance apparente qui est vraiment active ; 1 est l\'idéal.', 'Sans unité (de 0 à 1).')
D(S, '~Z_ℓ', 'Impédance d\'un conducteur de la ligne (par phase) : ~Z_{ℓ} = R_{ℓ} + jX_{ℓ}.', 'Les câbles entre la source et la charge : ils causent des pertes et une chute de tension.', 'Ω.')
D(S, 'R_ℓ', 'Résistance d\'un conducteur de la ligne (partie réelle de ~Z_{ℓ}).', 'Les pertes Joule de la ligne : 3 R_{ℓ} I_{L}^{2} pour les trois conducteurs.', 'Ω.')
D(S, 'X_ℓ', 'Réactance d\'un conducteur de la ligne (partie imaginaire de ~Z_{ℓ}).', 'La puissance réactive absorbée par la ligne : 3 X_{ℓ} I_{L}^{2}.', 'Ω.')
D(S, 'Q_C,nom', 'Puissance réactive nominale totale du banc de condensateurs triphasé qui fait passer l\'angle de φ_{1} à φ_{2}, à P constant.',
  'Le réactif produit sur place par les condensateurs au lieu d\'être fourni par le réseau.', 'var.')
D(S, 'P#comp', 'Puissance active de la charge à compenser ; elle ne change pas quand on ajoute les condensateurs.', 'La puissance réellement consommée par l\'installation.', 'W.')
D(S, 'φ_1', 'Angle de la charge avant compensation : φ_{1} = arccos(FP initial).', 'Le déphasage d\'origine, trop grand.', 'Degrés.')
D(S, 'φ_2', 'Angle visé après compensation : φ_{2} = arccos(FP désiré).', 'Le déphasage qu\'on veut obtenir.', 'Degrés.')
D(S, 'C_Y', 'Capacité de chaque condensateur d\'un banc couplé en étoile (chacun sous V_{L}/√3) : C_{Y} = Q_{C,nom}/(ω V_{L}^{2}).', 'La taille des condensateurs à installer en étoile.', 'F (en pratique µF).')
D(S, 'C_Δ', 'Capacité de chaque condensateur d\'un banc couplé en triangle (chacun sous V_{L}) : C_{Δ} = C_{Y}/3.', 'La taille des condensateurs à installer en triangle : trois fois plus petits qu\'en étoile.', 'F (en pratique µF).')
D(S, 'ω', 'Pulsation du réseau : ω = 2πf, environ 377 rad/s à 60 Hz.', 'La vitesse de rotation des phaseurs ; elle relie la capacité à sa réactance X_{C} = 1/(ωC).', 'rad/s.')
D(S, 'P_1', 'Lecture du wattmètre 1 dans la méthode des deux wattmètres (charge équilibrée) : V_{L} I_{L} cos(30° − φ).', 'Une partie de la puissance totale ; seule la somme P_{1} + P_{2} est la puissance P.', 'W.')
D(S, 'P_2', 'Lecture du wattmètre 2 : V_{L} I_{L} cos(30° + φ) ; elle devient négative si φ &gt; 60°.', 'L\'autre partie de la puissance ; la différence P_{1} − P_{2} donne Q.', 'W.')
D(S, 'V_base', 'Tension de base, choisie comme tension de ligne (souvent la tension nominale).', 'La référence qui rend les tensions réduites : v = V/V_{base}.', 'V.')
D(S, 'V_ph,base', 'Tension de base d\'une phase de l\'étoile équivalente : V_{base}/√3.', 'La référence des tensions simples.', 'V.')
D(S, 'S_base', 'Puissance de base triphasée (souvent la puissance nominale).', 'La référence des puissances réduites : s = S/S_{base}.', 'VA.')
D(S, 'I_base', 'Courant de base : S_{base}/(√3 V_{base}).', 'La référence des courants de ligne réduits : i = I/I_{base}.', 'A.')
D(S, 'Z_base', 'Impédance de base : V_{base}^{2}/S_{base}, par phase de l\'étoile équivalente.', 'La référence des impédances réduites : z = Z/Z_{base}.', 'Ω.')
D(S, 'p', 'Puissance active réduite : P/S_{base}.', 'La puissance active exprimée en fraction de la puissance de base.', 'pu (sans unité).')
D(S, 'q', 'Puissance réactive réduite : Q/S_{base}.', 'La puissance réactive en fraction de la puissance de base.', 'pu (sans unité).')
D(S, 's', 'Puissance apparente réduite : S/S_{base}.', 'La puissance apparente en fraction de la puissance de base.', 'pu (sans unité).')
D(S, 'v', 'Tension réduite : V/V_{base}.', 'La tension en fraction de la tension de base (1 pu = tension nominale).', 'pu (sans unité).')
D(S, 'i', 'Courant réduit : I/I_{base}.', 'Le courant en fraction du courant de base.', 'pu (sans unité).')
D(S, '~z_s', 'Impédance réduite d\'une source (réseau) : module S_{base}/S_{cc}, angle arctan(X/R).', 'La « mollesse » du réseau : plus S_{cc} est grande, plus z_{s} est petite et la tension tient sous la charge.', 'pu (sans unité).')
D(S, 'S_cc', 'Puissance de court-circuit de la source : puissance apparente qu\'elle débiterait dans un court-circuit triphasé franc à ses bornes.', 'La force du réseau au point considéré.', 'VA (en pratique MVA).')
D(S, 'X', 'Réactance de la source (partie imaginaire de son impédance).', 'Avec R, elle fixe l\'angle de ~z_{s} par le rapport X/R.', 'Ω (le rapport X/R est sans unité).')
D(S, 'R', 'Résistance de la source (partie réelle de son impédance).', 'Avec X, elle fixe l\'angle de ~z_{s} par le rapport X/R.', 'Ω (le rapport X/R est sans unité).')
D(S, 'z_nouv', 'Impédance réduite exprimée dans la nouvelle base.', 'La même impédance physique, lue avec d\'autres valeurs de base.', 'pu (sans unité).')
D(S, 'z_anc', 'Impédance réduite exprimée dans l\'ancienne base (par exemple celle de la plaque).', 'La valeur de départ du changement de base.', 'pu (sans unité).')
D(S, 'S_base,nouv', 'Puissance de base triphasée de la nouvelle base.', 'La base commune choisie pour tout le réseau.', 'VA.')
D(S, 'S_base,anc', 'Puissance de base triphasée de l\'ancienne base (souvent la puissance nominale de l\'appareil).', 'La base dans laquelle l\'impédance réduite est donnée.', 'VA.')
D(S, 'V_base,anc', 'Tension de base (de ligne) de l\'ancienne base.', 'La base dans laquelle l\'impédance réduite est donnée.', 'V.')
D(S, 'V_base,nouv', 'Tension de base (de ligne) de la nouvelle base.', 'La base commune choisie pour tout le réseau.', 'V.')
D(S, '~z', 'Impédance réduite d\'une charge en triangle : ~z = ~Z_{Δ}/(3 Z_{base}) (on passe par l\'étoile équivalente ~Z_{Δ}/3).', 'La charge exprimée en pu, par phase de l\'étoile équivalente.', 'pu (sans unité).')

# ---------------------------------------------------------------- section 2 (chapitre 5)
S = '5'
for k in 'abc':
    D(S, '~I_' + k, 'Courant de ligne de la phase %s (phaseur) ; dans une charge en étoile, c\'est aussi le courant dans ~Z_{%s} : ~I_{%s} = ~V_{%sn}/~Z_{%s}.' % (k, k, k, k, k),
      'Le courant de la phase %s ; les trois courants ne sont plus décalés de 120° quand la charge est déséquilibrée.' % k, 'A (valeur efficace et angle).')
    D(S, '~V_%sn' % k, 'Tension aux bornes de la phase %s de la charge, entre la borne %s et le neutre n de la charge : ~V_{%s} − ~V_{nN}.' % (k, k, k),
      'Ce que reçoit vraiment l\'appareil de la phase %s : ~V_{%s} si le neutre est raccordé, autre chose s\'il est rompu.' % (k, k), 'V (valeur efficace et angle).')
    D(S, '~Z_' + k, 'Impédance de la phase %s de la charge en étoile ; les trois impédances sont différentes (charge déséquilibrée).' % k, 'R + jX de l\'appareil branché sur la phase %s.' % k, 'Ω.')
    D(S, '~V_' + k, 'Tension de phase de la source, entre la borne %s et le neutre N de la source.' % k, 'Les tensions imposées par le réseau, équilibrées en séquence directe.', 'V (valeur efficace et angle).')
    D(S, '~Y_' + k, 'Admittance de la phase %s de la charge : ~Y_{%s} = 1/~Z_{%s}.' % (k, k, k), 'La facilité avec laquelle la phase laisse passer le courant ; c\'est le « poids » de ~V_{%s} dans Millman.' % k, 'S (siemens).')
D(S, '~Y_k', 'Admittance de la phase k (k = a, b ou c) : inverse de son impédance.', 'Plus elle est grande, plus la phase attire le point neutre n vers sa tension.', 'S (siemens).')
D(S, '~Z_k', 'Impédance de la phase k (k = a, b ou c) de la charge.', 'L\'appareil branché sur la phase k.', 'Ω.')
D(S, '~I_N', 'Courant de neutre : ~I_{a} + ~I_{b} + ~I_{c} ; non nul pour une charge déséquilibrée, il vaut aussi 3 ~I_{0}.', 'Le courant qui revient à la source par le conducteur de neutre.', 'A (valeur efficace et angle).')
D(S, '~V_nN', 'Tension du point neutre n de la charge par rapport au neutre N de la source (déplacement du neutre), donnée par Millman (5.6).',
  'Nulle avec un neutre raccordé ; sans neutre, elle mesure de combien le point n a glissé, ce qui met certaines phases en surtension.', 'V (valeur efficace et angle).')
for k in ['ab', 'bc', 'ca']:
    D(S, '~I_' + k, 'Courant dans la branche %s du triangle, de %s vers %s : ~I_{%s} = ~V_{%s}/~Z_{%s}.' % (k, k[0], k[1], k, k, k), 'Le courant qui traverse l\'impédance branchée entre les lignes %s et %s.' % (k[0], k[1]), 'A (valeur efficace et angle).')
D(S, '~Z_ab', 'Impédance de la branche ab du triangle déséquilibré (entre les lignes a et b) ; les trois branches sont différentes.', 'L\'appareil branché entre les lignes a et b.', 'Ω.')
D(S, '~V_ab', 'Tension de ligne entre les bornes a et b, appliquée à la branche ~Z_{ab} du triangle.', 'La tension que voit l\'impédance branchée entre a et b.', 'V (valeur efficace et angle).')
for k, a, b in [('A', 'ab', 'ca'), ('B', 'bc', 'ab'), ('C', 'ca', 'bc')]:
    D(S, '~I_' + k, 'Courant de ligne %s : différence des deux courants de branche qui touchent la borne %s : ~I_{%s} − ~I_{%s}.' % (k, k.lower(), a, b),
      'Le courant dans le conducteur de ligne %s (loi des nœuds au sommet %s du triangle).' % (k, k.lower()), 'A (valeur efficace et angle).')
D(S, '~S', 'Puissance complexe totale de la charge déséquilibrée : somme des puissances complexes des trois phases.', 'P (partie réelle) et Q (partie imaginaire) de toute la charge.', 'VA.')
D(S, 'P', 'Puissance active totale : somme des puissances actives des trois phases (ou W_{1} + W_{2} avec deux wattmètres).', 'La puissance réellement consommée par toute la charge.', 'W.')
D(S, 'Q', 'Puissance réactive totale : somme des puissances réactives des trois phases, avec leur signe.', 'Le réactif de toute la charge (positif si globalement inductive).', 'var.')
D(S, 'V_k', 'Module de la tension aux bornes de la phase k (k = a, b, c).', 'La tension de chaque phase, différente d\'une phase à l\'autre si le neutre est rompu.', 'V (valeur efficace).')
D(S, 'I_k', 'Module du courant de la phase k.', 'Le courant de chaque phase, différent d\'une phase à l\'autre.', 'A (valeur efficace).')
D(S, 'φ_k', 'Angle de l\'impédance de la phase k : déphasage entre V_{k} et I_{k}.', 'Inductif (φ_{k} &gt; 0) ou capacitif (φ_{k} &lt; 0) selon la phase.', 'Degrés.')
D(S, 'S', 'Puissance apparente totale : module de la puissance complexe totale, √(P^{2} + Q^{2}).', 'Elle est plus petite ou égale à la somme des puissances apparentes des phases : les S ne s\'additionnent pas.', 'VA.')
for k in 'abc':
    D(S, 'S_' + k, 'Puissance apparente de la phase %s seule : V_{%sn} I_{%s}.' % (k, k, k), 'Ce que porte la phase %s ; la somme des trois dépasse S si les angles diffèrent (5.13).' % k, 'VA.')
D(S, 'W_1', 'Lecture du wattmètre 1 : Re{~V_{AC} ~I_{A}*} ; bobine de courant dans la ligne A, bobine de tension entre A et C.', 'Une partie de la puissance ; W_{1} + W_{2} = P pour toute charge à trois fils.', 'W.')
D(S, 'W_2', 'Lecture du wattmètre 2 : Re{~V_{BC} ~I_{B}*} ; bobine de courant dans la ligne B, bobine de tension entre B et C.', 'L\'autre partie de la puissance ; elle peut être négative.', 'W.')
D(S, '~V_AC', 'Tension de ligne entre A et C, appliquée à la bobine de tension du wattmètre 1.', 'La tension « vue » par le wattmètre 1 (C est la ligne commune aux deux wattmètres).', 'V (valeur efficace et angle).')
D(S, '~V_BC', 'Tension de ligne entre B et C, appliquée à la bobine de tension du wattmètre 2.', 'La tension « vue » par le wattmètre 2.', 'V (valeur efficace et angle).')
D(S, 'Q_C,nom,k', 'Puissance réactive à fournir par le condensateur de la phase k pour amener cette phase de φ_{k} à φ_{cible}.', 'La compensation phase par phase d\'une charge déséquilibrée.', 'var.')
D(S, 'P_k', 'Puissance active de la phase k.', 'Elle ne change pas quand on ajoute le condensateur.', 'W.')
D(S, 'φ_cible', 'Angle visé pour chaque phase après compensation : arccos(FP cible).', 'Le déphasage qu\'on veut obtenir.', 'Degrés.')
D(S, 'C_k', 'Capacité du condensateur placé en parallèle sur la phase k, sous la tension V_{k}.', 'La taille du condensateur de la phase k.', 'F (en pratique µF).')
D(S, 'ω', 'Pulsation du réseau : ω = 2πf, environ 377 rad/s à 60 Hz.', 'Elle relie la capacité au réactif fourni : Q = ω C V^{2}.', 'rad/s.')
D(S, 'a', 'Opérateur de rotation a = 1∠120° ; a^{2} = 1∠−120°.', 'Il fait tourner un phaseur de +120° (a) ou de −120° (a^{2}) pour séparer les séquences.', 'Sans unité (nombre complexe de module 1).')
D(S, '~V_0', 'Composante homopolaire des tensions : (~V_{a} + ~V_{b} + ~V_{c})/3.', 'La partie commune aux trois phases (même module, même angle) ; seule elle fait circuler un courant de neutre.', 'V (valeur efficace et angle).')
D(S, '~V_1', 'Composante directe des tensions : (~V_{a} + a~V_{b} + a^{2}~V_{c})/3.', 'Le système équilibré qui tourne dans le sens normal (abc) ; en régime sain, c\'est toute la tension.', 'V (valeur efficace et angle).')
D(S, '~V_2', 'Composante inverse des tensions : (~V_{a} + a^{2}~V_{b} + a~V_{c})/3.', 'Le système équilibré qui tourne à l\'envers (acb) ; il crée un couple de freinage et chauffe les moteurs.', 'V (valeur efficace et angle).')
D(S, '~I_0', 'Composante homopolaire des courants : (~I_{a} + ~I_{b} + ~I_{c})/3.', 'La partie commune aux trois courants ; le courant de neutre vaut 3 ~I_{0}.', 'A (valeur efficace et angle).')
D(S, '~I_1', 'Composante directe des courants (séquence abc).', 'Dans un défaut phase-terre, les trois composantes sont égales (5.28).', 'A (valeur efficace et angle).')
D(S, '~I_2', 'Composante inverse des courants (séquence acb).', 'La partie des courants qui tourne à l\'envers.', 'A (valeur efficace et angle).')
D(S, 'k_2', 'Taux de déséquilibre inverse : |~V_{2}|/|~V_{1}| × 100 %.', 'La mesure du déséquilibre d\'un réseau ; un taux élevé est nocif pour les moteurs.', '%.')
D(S, 'k_0', 'Taux de déséquilibre homopolaire : |~V_{0}|/|~V_{1}| × 100 %.', 'La part commune aux trois phases, par rapport à la composante directe.', '%.')
D(S, 'k_NEMA', 'Indice de déséquilibre NEMA : écart maximal des modules des trois tensions entre lignes à leur moyenne, divisé par la moyenne.', 'Une mesure simple du déséquilibre, sans complexes.', '%.')
D(S, '~Z_0', 'Impédance de séquence homopolaire du réseau vu du point de défaut.', 'Ce que le réseau oppose au courant homopolaire (dépend des mises à la terre).', 'Ω (ou pu).')
D(S, '~Z_1', 'Impédance de séquence directe du réseau vu du point de défaut.', 'L\'impédance « normale » du réseau en régime équilibré.', 'Ω (ou pu).')
D(S, '~Z_2', 'Impédance de séquence inverse du réseau vu du point de défaut.', 'Ce que le réseau oppose au courant inverse (souvent proche de ~Z_{1}).', 'Ω (ou pu).')
D(S, '~V_pré', 'Tension de phase au point de défaut juste avant le défaut (tension « pré-défaut »).', 'La tension qui « pousse » le courant de défaut.', 'V (ou pu).')
D(S, '~Z_f', 'Impédance du défaut entre la phase et la terre (0 pour un défaut franc).', 'L\'arc ou la résistance de contact du défaut.', 'Ω (ou pu).')
D(S, '~I_défaut', 'Courant de défaut entre une phase et la terre : 3 ~I_{0}.', 'Le courant qui circule dans le défaut et que les protections doivent couper.', 'A (ou pu).')

# ---------------------------------------------------------------- section 3 (chapitre 7)
S = '7'
D(S, 'p', 'Nombre total de pôles du stator (et non le nombre de paires de pôles).', 'Plus il y a de pôles, plus le champ tourne lentement : n_{s} = 120 f/p.', 'Sans unité (nombre pair : 2, 4, 6…).')
D(S, 'P_a', 'Puissance active absorbée par le moteur au réseau : √3 V_{L} I_{L} cos φ.', 'Le point de départ du bilan : tout ce qui entre au stator.', 'W.')
D(S, 'P_tr', 'Puissance transmise du stator au rotor à travers l\'entrefer : P_{a} − p_{js} − p_{fer} (aussi 3 R_{2}′ (I_{2}′)^{2}/s).',
  'La puissance du champ tournant ; elle se partage en pertes rotor s P_{tr} et puissance électromécanique (1 − s) P_{tr}.', 'W.')
D(S, 'P_em', 'Puissance électromécanique : (1 − s) P_{tr}, convertie en puissance mécanique.', 'Ce que le rotor fournit avant de retirer les frottements.', 'W.')
D(S, 'P_u', 'Puissance utile mécanique sur l\'arbre : P_{em} − p_{mec}.', 'Ce qui entraîne la charge (pompe, ventilateur) ; c\'est la puissance de plaque (HP ou kW).', 'W.')
D(S, 'p_js', 'Pertes Joule au stator : 1.5 R_{LL} I_{L}^{2} (= 3 R_{1} I_{L}^{2}).', 'L\'échauffement du cuivre du stator.', 'W.')
D(S, 'p_fer', 'Pertes fer (hystérésis et courants de Foucault) dans le circuit magnétique, comptées au stator.', 'L\'échauffement du fer ; presque constantes à tension et fréquence constantes.', 'W.')
D(S, 'p_jr', 'Pertes Joule au rotor : s P_{tr}.', 'L\'échauffement des barres du rotor ; elles égalent P_{tr} au démarrage (s = 1).', 'W.')
D(S, 'p_mec', 'Pertes mécaniques : frottements des paliers et ventilation.', 'Ce qui sépare P_{em} de P_{u}.', 'W.')
D(S, 'p_c', 'Pertes constantes : p_{fer} + p_{mec}, presque indépendantes de la charge ; obtenues par l\'essai à vide.', 'Les pertes « fixes » du moteur.', 'W.')
D(S, 'V', 'Tension par phase de l\'étoile équivalente : V = V_{L}/√3, quel que soit le couplage réel du moteur.', 'La tension appliquée au schéma équivalent par phase.', 'V (valeur efficace).')
D(S, 'V_L', 'Tension de ligne d\'alimentation du moteur.', 'La tension du réseau, donnée sur la plaque.', 'V (valeur efficace).')
D(S, 'n_s', 'Vitesse de synchronisme : vitesse de rotation du champ tournant, 120 f/p.', 'La vitesse que le rotor n\'atteint jamais en moteur (il glisse un peu derrière).', 'tr/min.')
D(S, 'f', 'Fréquence des tensions d\'alimentation du stator.', '60 Hz sur le réseau ; variable avec un variateur.', 'Hz.')
D(S, 'ω_s', 'Vitesse angulaire de synchronisme : 2π n_{s}/60.', 'La vitesse du champ en rad/s ; elle sert à T_{em} = P_{tr}/ω_{s}.', 'rad/s.')
D(S, 's', 'Glissement : (n_{s} − n)/n_{s}, retard relatif du rotor sur le champ.', 'Presque 0 à vide, quelques % en charge, 1 à l\'arrêt (démarrage).', 'Sans unité (souvent en %).')
D(S, 'n', 'Vitesse de rotation réelle du rotor : (1 − s) n_{s}.', 'La vitesse de l\'arbre, celle qu\'on mesure au tachymètre.', 'tr/min.')
D(S, 'n_gl', 'Vitesse de glissement : n_{s} − n.', 'De combien le rotor est en retard sur le champ ; à V/f constant et à couple égal, elle ne change pas.', 'tr/min.')
D(S, 'f_r', 'Fréquence des courants induits dans le rotor : s f.', 'Quelques hertz en charge, f au démarrage.', 'Hz.')
D(S, 'T', 'Couple développé par le moteur ; près de n_{s}, il est à peu près proportionnel au glissement (T ≈ k s) ; en général T = P/ω.', 'L\'effort de rotation sur l\'arbre.', 'N·m.')
D(S, 'k', 'Constante de proportionnalité entre couple et glissement près de n_{s} : k = T_{n}/s_{n}.', 'La pente de la partie droite de la courbe couple-vitesse.', 'N·m (par unité de glissement).')
D(S, 'T_n', 'Couple nominal (au point de fonctionnement de la plaque).', 'Le couple que le moteur peut fournir en permanence.', 'N·m.')
D(S, 's_n', 'Glissement nominal (au point de la plaque).', 'Le glissement à pleine charge.', 'Sans unité.')
D(S, 'P#T', 'Puissance mécanique associée au couple T à la vitesse ω.', 'P = T ω : avec n en tr/min, T ≈ 9.55 P/n.', 'W.')
D(S, 'ω', 'Vitesse angulaire réelle du rotor : 2π n/60.', 'La vitesse de l\'arbre en rad/s ; elle sert à T_{u} = P_{u}/ω et T_{em} = P_{em}/ω.', 'rad/s.')
D(S, 'n#T', 'Vitesse de rotation du rotor, en tr/min dans la formule pratique T ≈ 9.55 P/n.', '9.55 = 60/(2π) convertit les tr/min en rad/s.', 'tr/min.')
D(S, 'I_L', 'Courant de ligne absorbé par le moteur.', 'Le courant lu à l\'ampèremètre sur une ligne.', 'A (valeur efficace).')
D(S, 'φ', 'Déphasage entre la tension simple et le courant de ligne du moteur ; cos φ est le facteur de puissance du moteur.', 'Le moteur est toujours inductif (AR).', 'Degrés.')
D(S, 'R_LL', 'Résistance mesurée entre deux bornes du stator (à l\'ohmmètre, en continu).', 'Elle vaut 2 R_{1} dans l\'étoile équivalente, quel que soit le couplage réel.', 'Ω.')
D(S, 'T_em', 'Couple électromagnétique : P_{tr}/ω_{s} = P_{em}/ω.', 'Le couple exercé par le champ sur le rotor, avant les pertes mécaniques.', 'N·m.')
D(S, 'η', 'Rendement du moteur : P_{u}/P_{a}.', 'La fraction de la puissance électrique qui arrive sur l\'arbre.', 'Sans unité (souvent en %).')
D(S, "R_2'", 'Résistance d\'une phase du rotor ramenée au stator (étoile équivalente).', 'Les pertes Joule du rotor ; R_{2}′/s représente à la fois ces pertes et la puissance mécanique.', 'Ω.')
D(S, "I_2'", 'Courant du rotor ramené au stator : courant de la branche série du schéma en L.', 'Le courant qui produit le couple ; il grandit beaucoup quand s grandit.', 'A (valeur efficace).')
D(S, 'R_1', 'Résistance d\'une phase du stator dans l\'étoile équivalente : R_{LL}/2.', 'Les pertes Joule du stator : 3 R_{1} I^{2}.', 'Ω.')
D(S, 'X_eq', 'Réactance de fuite totale par phase : X_{1} + X_{2}′ (stator et rotor ramené).', 'Elle limite le courant, surtout au démarrage.', 'Ω.')
D(S, 'I_m', 'Courant magnétisant par phase : courant dans X_{m}.', 'Le courant qui crée le champ tournant ; il ne dépend pas de la charge.', 'A (valeur efficace).')
D(S, 'X_m', 'Réactance magnétisante par phase (branche parallèle du schéma en L).', 'Le circuit magnétique ; elle absorbe le réactif qui crée le champ.', 'Ω.')
D(S, 'S_0', 'Puissance apparente absorbée à l\'essai à vide : √3 V_{L} I_{0}.', 'Presque toute réactive : à vide, le moteur ne fait que magnétiser.', 'VA.')
D(S, 'I_0', 'Courant de ligne mesuré à l\'essai à vide (moteur sans charge).', 'Presque tout magnétisant.', 'A (valeur efficace).')
D(S, 'Q_0', 'Puissance réactive absorbée à vide : √(S_{0}^{2} − P_{0}^{2}).', 'Le réactif de la magnétisation ; il donne X_{m} ≈ 3V^{2}/Q_{0}.', 'var.')
D(S, 'P_0', 'Puissance active absorbée à l\'essai à vide : 3 R_{1} I_{0}^{2} + p_{fer} + p_{mec}.', 'Les pertes du moteur qui tourne sans charge.', 'W.')
D(S, 'Z', 'Impédance par phase de l\'étoile équivalente à rotor bloqué : V_{cc}/(√3 I_{cc}).', 'La branche série (R_{1} + R_{2}′ + jX_{eq}) vue à s = 1.', 'Ω.')
D(S, 'V_cc', 'Tension de ligne appliquée à l\'essai à rotor bloqué (réduite, pour faire passer environ le courant nominal).', 'La tension qui pousse le courant dans la branche série à s = 1.', 'V.')
D(S, 'I_cc', 'Courant de ligne pendant l\'essai à rotor bloqué.', 'Le courant de l\'essai, proche du nominal.', 'A.')
D(S, 'P_cc', 'Puissance active absorbée à rotor bloqué.', 'Presque toute en pertes Joule du stator et du rotor (le fer est peu magnétisé).', 'W.')
D(S, 'R_eq', 'Résistance série totale par phase à rotor bloqué : P_{cc}/(3 I_{cc}^{2}) = R_{1} + R_{2}′.', 'Les pertes Joule du stator et du rotor ensemble.', 'Ω.')
D(S, 'X_1', 'Réactance de fuite du stator par phase.', 'La part de X_{eq} due au stator ; la classe de conception donne X_{1}/X_{eq}.', 'Ω (le rapport est sans unité).')
D(S, "X_2'", 'Réactance de fuite du rotor ramenée au stator, par phase.', 'La part de X_{eq} due au rotor ; elle dépend de la forme des barres (classe de conception).', 'Ω (le rapport est sans unité).')
D(S, 'V_L,n', 'Tension de ligne nominale du moteur.', 'Le point de référence du rapport V/f constant.', 'V.')
D(S, 'f_n', 'Fréquence nominale du moteur (60 Hz).', 'Le point de référence du rapport V/f constant.', 'Hz.')
D(S, 'E_0', 'Force électromotrice induite par phase dans la machine synchrone à vide, pour un courant d\'excitation donné.', 'Proportionnelle à la vitesse et au flux d\'excitation.', 'V (valeur efficace).')
D(S, 'E_0n', 'Force électromotrice à vide à la vitesse nominale n_{n}, même excitation.', 'La valeur de référence de E_{0}.', 'V (valeur efficace).')
D(S, 'n#syn', 'Vitesse de rotation de la machine synchrone.', 'Elle fixe E_{0} (et la fréquence produite).', 'tr/min.')
D(S, 'n_n', 'Vitesse nominale de la machine synchrone.', 'La vitesse à laquelle E_{0} = E_{0n}.', 'tr/min.')
D(S, '~E_0', 'Phaseur de la force électromotrice à vide par phase.', 'La « source interne » de la machine, en avance de δ sur ~V en générateur.', 'V (valeur efficace et angle).')
D(S, '~V#syn', 'Phaseur de la tension par phase aux bornes de la machine synchrone.', 'La tension du réseau sur lequel la machine débite.', 'V (valeur efficace et angle).')
D(S, 'V#syn', 'Module de la tension par phase aux bornes de la machine synchrone.', 'La tension du réseau, par phase.', 'V (valeur efficace).')
D(S, 'j', 'Unité imaginaire, j^{2} = −1.', 'jX_{s} est une réactance : la chute dans X_{s} est à 90° du courant.', 'Sans unité.')
D(S, 'X_s', 'Réactance synchrone par phase.', 'Elle regroupe la réaction d\'induit et les fuites du stator ; elle relie ~E_{0} à ~V.', 'Ω.')
D(S, '~I#syn', 'Courant d\'induit (stator) par phase, en convention générateur (courant sortant).', 'Le courant que la machine fournit au réseau.', 'A (valeur efficace et angle).')
D(S, 'P#syn', 'Puissance active fournie au réseau par la machine synchrone (pertes négligées) : 3 V E_{0} sin δ/X_{s}.', 'Elle croît avec l\'angle δ jusqu\'à δ = 90° (limite de stabilité).', 'W.')
D(S, 'δ', 'Angle de charge (angle interne) : déphasage entre ~E_{0} et ~V.', 'Plus la machine fournit de puissance, plus δ est grand.', 'Degrés.')

# ---------------------------------------------------------------- section 4 (chapitre 8)
S = '8'
D(S, 'S_n', 'Puissance apparente assignée triphasée du transformateur (pour un banc : trois fois celle d\'une unité).', 'La puissance maximale permanente sans échauffement excessif.', 'VA (en pratique kVA).')
D(S, 'm', 'Rapport par colonne (rapport des spires) : N_{1}/N_{2} = V_{1}/V_{2} = I_{2}/I_{1} entre les deux enroulements d\'une même colonne.', 'Le rapport « interne » du transformateur, celui de la plaque d\'une unité.', 'Sans unité.')
D(S, 'm_g', 'Rapport global des tensions de ligne : V_{L1}/V_{L2} = I_{L2}/I_{L1} ; il dépend du couplage (tableau).', 'Le rapport « vu de l\'extérieur », entre les réseaux HT et BT.', 'Sans unité.')
D(S, 'N_1', 'Nombre de spires d\'un enroulement HT (une colonne).', 'Le côté qui a le plus de spires.', 'Spires (sans unité).')
D(S, 'N_2', 'Nombre de spires d\'un enroulement BT (une colonne).', 'Le côté qui a le moins de spires.', 'Spires (sans unité).')
D(S, 'V_1', 'Tension aux bornes d\'un enroulement HT : V_{L1}/√3 en étoile, V_{L1} en triangle.', 'La tension d\'une colonne côté HT (celle de la plaque d\'une unité d\'un banc).', 'V (valeur efficace).')
D(S, 'V_2', 'Tension aux bornes d\'un enroulement BT : V_{L2}/√3 en étoile, V_{L2} en triangle.', 'La tension d\'une colonne côté BT.', 'V (valeur efficace).')
D(S, 'I_1', 'Courant dans un enroulement HT : I_{L1} en étoile, I_{L1}/√3 en triangle.', 'Le courant d\'une colonne côté HT.', 'A (valeur efficace).')
D(S, 'I_2', 'Courant dans un enroulement BT : I_{L2} en étoile, I_{L2}/√3 en triangle.', 'Le courant d\'une colonne côté BT.', 'A (valeur efficace).')
D(S, 'V_L1', 'Tension de ligne côté HT (assignée ou en service).', 'La tension du réseau haute tension.', 'V (valeur efficace).')
D(S, 'V_L2', 'Tension de ligne côté BT.', 'La tension de la barre basse tension (charge).', 'V (valeur efficace).')
D(S, 'I_L1', 'Courant de ligne côté HT : I_{L2}/m_{g}.', 'Le courant dans les conducteurs HT ; c\'est aussi celui de la ligne d\'alimentation HT (8.8).', 'A (valeur efficace).')
D(S, 'I_L2', 'Courant de ligne côté BT.', 'Le courant dans les conducteurs BT, vers la charge.', 'A (valeur efficace).')
D(S, 'h', 'Indice horaire : retard de la tension BT ~V_{ab} sur la tension HT homologue ~V_{AB}, compté en heures de 30°, de 0 à 11.', 'Le déphasage introduit par le couplage ; deux transformateurs en parallèle doivent avoir le même.', 'Sans unité (1 heure = 30°).')
D(S, '~V_ab', 'Tension de ligne BT entre les bornes a et b (phaseur) : ~V_{AB}/m_{g} ∠(−h × 30°).', 'La tension BT homologue de ~V_{AB} ; son angle donne l\'indice horaire.', 'V (valeur efficace et angle).')
D(S, '~V_AB', 'Tension de ligne HT entre les bornes A et B (phaseur), prise à 0° comme référence.', 'La référence d\'angle pour lire l\'indice horaire.', 'V (valeur efficace et angle).')
D(S, 'θ_AB', 'Angle de ~V_{AB} (0° par convention).', 'La position de la « grande aiguille » à midi sur l\'horloge.', 'Degrés.')
D(S, 'θ_ab', 'Angle de ~V_{ab}, trouvé par la lecture d\'une colonne.', 'La position de la « petite aiguille » : h = (θ_{AB} − θ_{ab})/30°.', 'Degrés.')
D(S, '~V_BC', 'Tension de ligne HT entre B et C : à −120° quand ~V_{AB} est à 0°.', 'Une autre tension de ligne HT, utile si l\'enroulement de la colonne 1 est entre B et C.', 'V (valeur efficace et angle).')
D(S, '~V_CA', 'Tension de ligne HT entre C et A : à +120° quand ~V_{AB} est à 0°.', 'Une autre tension de ligne HT.', 'V (valeur efficace et angle).')
D(S, '~V_AN', 'Tension simple HT (enroulement en étoile, entre A et le neutre) : à −30° quand ~V_{AB} est à 0°.', 'La tension de l\'enroulement HT de la colonne A si la HT est en étoile.', 'V (valeur efficace et angle).')
D(S, '~V_BA', 'Tension de ligne HT de B vers A : −~V_{AB}, donc à 180°.', 'Exemple de tension d\'enroulement lue de la borne marquée vers l\'autre borne.', 'V (valeur efficace et angle).')
D(S, '~V_an', 'Tension simple BT (enroulement en étoile, entre a et le neutre n) ; ~V_{ab} est en avance de 30° sur elle.', 'La tension de l\'enroulement BT de la colonne a si la BT est en étoile.', 'V (valeur efficace et angle).')
D(S, 'P_1', 'Puissance active côté HT (entrée).', 'Égale à P_{2} : le transformateur est supposé idéal pour la traversée.', 'W.')
D(S, 'P_2', 'Puissance active côté BT (sortie, vers la charge).', 'Ce que reçoit la charge.', 'W.')
D(S, 'Q_1', 'Puissance réactive côté HT.', 'Égale à Q_{2} pour le transformateur idéal.', 'var.')
D(S, 'Q_2', 'Puissance réactive côté BT.', 'Le réactif demandé par la charge.', 'var.')
D(S, 'β', 'Taux de charge du transformateur triphasé : S/S_{n}.', 'Quelle fraction de sa puissance assignée il fournit ; les pertes cuivre varient comme β^{2}.', 'Sans unité.')
D(S, 'S', 'Puissance apparente fournie à la charge.', 'Ce qui fixe le courant et l\'échauffement du transformateur.', 'VA.')
D(S, 'p_t', 'Pertes totales du transformateur : P_{0} + β^{2} P_{cc}.', 'Pertes fer (constantes) plus pertes cuivre (selon la charge).', 'W.')
D(S, 'P_0', 'Pertes à vide (pertes fer) du transformateur triphasé complet.', 'Elles existent dès que le transformateur est sous tension, même sans charge.', 'W.')
D(S, 'P_cc', 'Pertes en charge (pertes cuivre) au courant assigné, transformateur complet.', 'Les pertes cuivre à pleine charge ; à la charge β, elles valent β^{2} P_{cc}.', 'W.')
D(S, 'η', 'Rendement du transformateur : P/(P + p_{t}).', 'La fraction de la puissance absorbée qui arrive à la charge.', 'Sans unité (souvent en %).')
D(S, 'P', 'Puissance active fournie à la charge.', 'La puissance utile du transformateur.', 'W.')
D(S, 'P_ℓ', 'Pertes actives des trois conducteurs de la ligne HT : 3 R_{ℓ} I_{L1}^{2}.', 'La chaleur perdue dans la ligne d\'alimentation.', 'W.')
D(S, 'Q_ℓ', 'Puissance réactive absorbée par les trois conducteurs de la ligne HT : 3 X_{ℓ} I_{L1}^{2}.', 'Le réactif consommé par l\'inductance de la ligne.', 'var.')
D(S, 'R_ℓ', 'Résistance d\'un conducteur de la ligne HT, parcouru par I_{L1}.', 'Les pertes de la ligne.', 'Ω.')
D(S, 'X_ℓ', 'Réactance d\'un conducteur de la ligne HT, parcouru par I_{L1}.', 'Le réactif absorbé par la ligne.', 'Ω.')
D(S, 'P_s', 'Puissance active fournie par la source : P + P_{ℓ} (Boucherot).', 'Ce que le réseau doit produire, pertes de la ligne comprises.', 'W.')
D(S, 'Q_s', 'Puissance réactive fournie par la source : Q + Q_{ℓ}.', 'Le réactif total demandé au réseau.', 'var.')
D(S, 'Q', 'Puissance réactive absorbée par la charge.', 'Le réactif de la charge, transmis tel quel par le transformateur idéal.', 'var.')
D(S, 'V_Ls', 'Tension de ligne que doit fournir la source pour maintenir la tension de la charge.', 'Elle est plus grande que m_{g} V_{L2} à cause de la chute dans la ligne.', 'V (valeur efficace).')

# ---------------------------------------------------------------- section 5 (chapitre 3)
S = '3'
D(S, 'R_fe', 'Résistance de la branche magnétisante, ramenée au primaire dans le schéma de Kapp.', 'Les pertes fer : elle consomme P_{0} sous la tension nominale.', 'Ω.')
D(S, 'X_m', 'Réactance magnétisante : en parallèle avec R_{fe} aux bornes du primaire.', 'Le circuit magnétique : le courant qu\'elle absorbe crée le flux.', 'Ω.')
D(S, 'j', 'Unité imaginaire, j^{2} = −1.', 'jX est une réactance (partie imaginaire d\'une impédance).', 'Sans unité.')
D(S, '~Z_éq', 'Impédance série équivalente des deux enroulements, ramenée au primaire : R_{éq} + jX_{éq}.', 'Le cuivre et les fuites des deux enroulements réunis ; elle cause la chute de tension en charge.', 'Ω.')
D(S, 'Z_éq', 'Module de l\'impédance série équivalente, mesuré par l\'essai en court-circuit : V_{cc}/I_{cc}.', 'L\'hypoténuse du triangle R_{éq}, X_{éq}.', 'Ω.')
D(S, 'R_éq', 'Résistance équivalente des deux enroulements, vue du côté de l\'essai en court-circuit : P_{cc}/I_{cc}^{2}.', 'Les pertes cuivre : p_{cu} = R_{éq} I^{2}.', 'Ω.')
D(S, 'X_éq', 'Réactance de fuite équivalente : √(Z_{éq}^{2} − R_{éq}^{2}).', 'Les fuites de flux ; la plus grande part de la chute de tension.', 'Ω.')
D(S, 'm', 'Rapport de transformation : N_{1}/N_{2} = V_{1}/V_{2} = I_{2}/I_{1}.', 'Le facteur qui sert à ramener une grandeur d\'un côté à l\'autre (m^{2} pour une impédance).', 'Sans unité.')
D(S, 'x', 'Taux de charge du transformateur monophasé : I/I_{n} = S/S_{n}.', 'La fraction de la charge nominale ; les pertes cuivre valent x^{2} P_{cc}.', 'Sans unité.')
D(S, 'p_cu', 'Pertes cuivre (Joule) à la charge considérée : x^{2} P_{cc}.', 'L\'échauffement des enroulements ; elles varient comme le carré du courant.', 'W.')
D(S, 'β', 'Notation de la section 4 pour le taux de charge du transformateur triphasé (ici noté x).', 'Même idée que x : S/S_{n}.', 'Sans unité.')
D(S, 'p_t', 'Notation de la section 4 pour les pertes totales du transformateur triphasé.', 'P_{0} + β^{2} P_{cc}.', 'W.')
D(S, 'N_1', 'Nombre de spires du primaire.', 'Le côté qui reçoit l\'énergie.', 'Spires (sans unité).')
D(S, 'N_2', 'Nombre de spires du secondaire.', 'Le côté qui alimente la charge.', 'Spires (sans unité).')
D(S, 'V_1', 'Tension primaire (module).', 'La tension appliquée au primaire ; à vide, V_{2} = V_{1}/m.', 'V (valeur efficace).')
D(S, 'V_2', 'Tension secondaire (module).', 'La tension aux bornes de la charge.', 'V (valeur efficace).')
D(S, 'I_1', 'Courant primaire (module).', 'Le courant tiré du réseau ; I_{1} = I_{2}/m pour le transformateur idéal.', 'A (valeur efficace).')
D(S, 'I_2', 'Courant secondaire (module).', 'Le courant fourni à la charge.', 'A (valeur efficace).')
D(S, 'S_n', 'Puissance apparente nominale du transformateur monophasé : V_{1n} I_{1n} = V_{2n} I_{2n}.', 'La même des deux côtés.', 'VA.')
D(S, 'V_1n', 'Tension nominale du primaire.', 'Valeur de plaque côté primaire.', 'V.')
D(S, 'I_1n', 'Courant nominal du primaire : S_{n}/V_{1n}.', 'Le courant à pleine charge côté primaire.', 'A.')
D(S, 'V_2n', 'Tension nominale du secondaire.', 'Valeur de plaque côté secondaire.', 'V.')
D(S, 'I_2n', 'Courant nominal du secondaire : S_{n}/V_{2n}.', 'Le courant à pleine charge côté secondaire.', 'A.')
D(S, "~Z_2'", 'Impédance du secondaire (ou de la charge) ramenée au primaire : m^{2} ~Z_{2}.', 'Ce que « voit » le primaire à travers le transformateur.', 'Ω.')
D(S, '~Z_2', 'Impédance branchée du côté secondaire.', 'La charge (ou un paramètre) avant d\'être ramenée.', 'Ω.')
D(S, "~V_2'", 'Tension secondaire ramenée au primaire : m ~V_{2}.', 'La tension de la charge, exprimée du côté primaire ; souvent prise comme référence (0°).', 'V (valeur efficace et angle).')
D(S, '~V_2', 'Tension secondaire (phaseur), aux bornes de la charge.', 'La tension réelle côté secondaire.', 'V (valeur efficace et angle).')
D(S, "~I_2'", 'Courant secondaire ramené au primaire : ~I_{2}/m.', 'Le courant de charge vu du primaire ; c\'est lui qui traverse ~Z_{éq}.', 'A (valeur efficace et angle).')
D(S, '~I_2', 'Courant secondaire (phaseur), fourni à la charge.', 'Le courant réel côté secondaire.', 'A (valeur efficace et angle).')
D(S, "I_2'", 'Module du courant secondaire ramené au primaire.', 'Il sert à la formule approchée de la régulation (3.28).', 'A (valeur efficace).')
D(S, 'φ_0', 'Angle de déphasage à vide entre V_{0} et I_{0}.', 'Proche de 90° : à vide, le courant est surtout magnétisant.', 'Degrés.')
D(S, 'P_0', 'Puissance active mesurée à l\'essai à vide ≈ pertes fer.', 'Ce que coûte le transformateur sous tension, même sans charge.', 'W.')
D(S, 'V_0', 'Tension appliquée à l\'essai à vide (tension nominale du côté de l\'essai, souvent la BT).', 'Les paramètres trouvés sont vus de ce côté.', 'V.')
D(S, 'I_0', 'Courant absorbé à l\'essai à vide.', 'Quelques % du courant nominal ; il se sépare en I_{fe} et I_{m}.', 'A.')
D(S, 'I_fe', 'Composante active du courant à vide (en phase avec V_{0}) : I_{0} cos φ_{0}.', 'Le courant qui traverse R_{fe} et porte les pertes fer.', 'A.')
D(S, 'I_m', 'Composante magnétisante du courant à vide (90° en retard sur V_{0}) : I_{0} sin φ_{0}.', 'Le courant qui traverse X_{m} et crée le flux.', 'A.')
D(S, 'p_fer', 'Pertes fer (hystérésis et courants de Foucault) ≈ P_{0}.', 'Constantes tant que la tension ne change pas.', 'W.')
D(S, 'V_cc', 'Tension appliquée à l\'essai en court-circuit (secondaire court-circuité) pour faire passer I_{cc}.', 'Quelques % de la tension nominale seulement.', 'V.')
D(S, 'I_cc', 'Courant de l\'essai en court-circuit (en général le courant nominal du côté de l\'essai).', 'Le courant qui fait les pertes cuivre mesurées.', 'A.')
D(S, 'P_cc', 'Puissance mesurée à l\'essai en court-circuit = pertes cuivre au courant nominal.', 'Les pertes cuivre à pleine charge.', 'W.')
D(S, 'u_cc', 'Tension de court-circuit relative : V_{cc}/V_{n} × 100 = Z_{éq}/Z_{n} × 100.', 'La « raideur » du transformateur : petite u_{cc}, petite chute de tension mais grand courant de court-circuit.', '%.')
D(S, 'V_n', 'Tension nominale du côté considéré (celui de l\'essai).', 'La référence de u_{cc}.', 'V.')
D(S, 'I_n', 'Courant nominal du côté considéré.', 'La référence du taux de charge x = I/I_{n}.', 'A.')
D(S, 'Z_n', 'Impédance nominale (de base) du côté considéré : V_{n}/I_{n}.', 'L\'impédance qui ferait passer le courant nominal sous la tension nominale.', 'Ω.')
D(S, '~V_1', 'Tension primaire (phaseur) à appliquer pour obtenir ~V_{2} en charge : ~V_{2}′ + ~Z_{éq} ~I_{2}′.', 'La tension du réseau côté primaire, un peu plus grande que m V_{2}.', 'V (valeur efficace et angle).')
D(S, 'ε', 'Régulation de tension : (V_{2,vide} − V_{2,charge})/V_{2,charge}.', 'De combien la tension secondaire remonte quand on enlève la charge.', 'Sans unité (en %).')
D(S, 'V_2,vide', 'Tension secondaire à vide : V_{1}/m (charge retirée, même tension primaire).', 'La tension sans chute interne.', 'V.')
D(S, 'V_2,charge', 'Tension secondaire en charge, aux bornes de la charge.', 'La tension qu\'on veut garder (souvent la nominale).', 'V.')
D(S, 'φ', 'Angle de la charge : déphasage du courant I_{2} sur la tension V_{2} ; sin φ &gt; 0 en AR, &lt; 0 en AV.', 'Il dit si la charge est inductive ou capacitive, ce qui change le signe de la chute.', 'Degrés.')
D(S, 'η', 'Rendement du transformateur : P/(P + p_{fer} + p_{cu}).', 'La fraction de la puissance absorbée qui arrive à la charge.', 'Sans unité (souvent en %).')
D(S, 'P', 'Puissance active fournie à la charge : S cos φ.', 'La puissance utile.', 'W.')
D(S, 'I', 'Courant de la charge considérée (du même côté que I_{n}).', 'Il fixe le taux de charge x.', 'A.')
D(S, 'S', 'Puissance apparente de la charge considérée.', 'Il fixe le taux de charge x = S/S_{n}.', 'VA.')
D(S, 'x_opt', 'Taux de charge qui donne le rendement maximal : √(p_{fer}/P_{cc}).', 'La charge pour laquelle pertes cuivre et pertes fer sont égales.', 'Sans unité.')

# ---------------------------------------------------------------- section 6 (repères)
S = 'R'
D(S, 'f', 'Fréquence du réseau nord-américain.', 'Le nombre de cycles par seconde des tensions et courants.', 'Hz.')
D(S, 'ω', 'Pulsation du réseau : 2π × 60 ≈ 377 rad/s.', 'La vitesse de rotation des phaseurs ; X_{L} = ωL, X_{C} = 1/(ωC).', 'rad/s.')
D(S, 'a', 'Opérateur de rotation : 1∠120° ≈ −0.5 + j0.866.', 'Une rotation de +120° (le décalage entre phases).', 'Sans unité.')
D(S, 'j', 'Unité imaginaire, j^{2} = −1.', 'Une rotation de +90°.', 'Sans unité.')


# ======================================================================= rendu mathématique
SEC = None
USED = set()
GREEKS = set('φωηεβδθΔℓ')


def sym(name):
    n = name.split('#')[0]
    bar = n.startswith('~')
    n = n.lstrip('~')
    prime = n.endswith("'")
    n = n.rstrip("'")
    base, _, sub = n.partition('_')
    bi = len(base) == 1
    b = '<span class="%s%s">%s</span>' % ('i' if bi else 'u', ' ov' if bar else '', base)
    si = len(sub) == 1 and (sub.isalpha() or sub in GREEKS)
    sb = '<span class="%s">%s</span>' % ('i' if si else 'u', sub) if sub else ''
    return b, sb, prime


def v(name, sup=None):
    key = '%s:%s' % (SEC, name)
    assert key in DEF, 'variable sans définition : ' + key
    USED.add(key)
    b, sb, prime = sym(name)
    top = ('′' if prime else '') + (sup or '')
    if sb and top:
        tail = '<span class="ss"><span class="sp">%s</span><span class="sb">%s</span></span>' % (top, sb)
    elif sb:
        tail = '<sub>%s</sub>' % sb
    elif top:
        tail = '<sup>%s</sup>' % top
    else:
        tail = ''
    return '<span class="v" tabindex="0" data-k="%s">%s%s</span>' % (key, b, tail)


def fr(n, d):
    return '<span class="fr"><span class="nu">%s</span><span class="de">%s</span></span>' % (n, d)


def sq(x, big=False):
    return '<span class="sq%s"><span class="rd">√</span><span class="ra">%s</span></span>' % (' big' if big else '', x)


def bp(x, big=True):
    return '<span class="bp%s">(</span>%s<span class="bp%s">)</span>' % (' big' if big else '', x, ' big' if big else '')


def sm(lim):
    return '<span class="sum"><span>∑</span><span class="lim">%s</span></span>' % lim


G = '<span class="g"></span>'
R3 = '√3'


def eq(body, num, note=None):
    return ('<div class="eq"><div class="ec"><div class="el">%s</div>%s</div><div class="en">%s</div></div>'
            % (body, ('<div class="enote">%s</div>' % note) if note else '', num))


def eqm(lines, num, note=None):
    return ('<div class="eq"><div class="ec">%s%s</div><div class="en">%s</div></div>'
            % (''.join('<div class="el">%s</div>' % l for l in lines), ('<div class="enote">%s</div>' % note) if note else '', num))


def sub(sec_title, sub_title, inner, show=True):
    h = '<h3>%s</h3>' % sub_title if (show and sub_title) else ''
    return '<div class="sub" data-sec="%s" data-sub="%s">%s%s</div>' % (sec_title, re.sub('<[^>]+>', '', sub_title), h, inner)


def p(t, cls=''):
    return '<p%s>%s</p>' % (' class="%s"' % cls if cls else '', t)


def box(label, t, cls='note'):
    return '<div class="%s"><b class="lab">%s</b> %s</div>' % (cls, label, t)


def table(head, rows, cls=''):
    return ('<table class="t %s"><tr>%s</tr>%s</table>' % (cls, ''.join('<th>%s</th>' % h for h in head),
            ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)))


def page(n, inner):
    return ('<div class="page"><div class="run">ELE3400 · Automne 2026 · aide-mémoire fourni avec le cahier d’examen</div>%s<div class="pno">%d</div></div>'
            % (inner, n))


def m(t):
    return '<span class="m">%s</span>' % t


# ======================================================================= contenu
PAGES = []

# ---------- page 1 : couverture
PAGES.append(page(1, '''
<div class="cover">
<div class="inst">POLYTECHNIQUE MONTRÉAL &nbsp;·&nbsp; DÉPARTEMENT DE GÉNIE ÉLECTRIQUE</div>
<div class="crs">ELE3400, Électrotechnique &nbsp;·&nbsp; Automne 2026</div>
<h1>Aide-mémoire</h1>
<div class="exam">Examen final, samedi 19 décembre 2026, 13 h 30 à 16 h 00</div>
<div class="pink">
<p>Ce document est joint au cahier d’examen. Vous pouvez y ajouter <b>une feuille de notes personnelles, utilisée recto verso</b>, à condition qu’elle ne contienne aucun exemple chiffré résolu : les démarches de résolution sont permises, les exemples résolus du manuel, des cahiers de solutions, des devoirs ou d’anciens examens ne le sont pas. Le manuel de cours et les anciens examens sont interdits.</p>
<p>Il rassemble les relations du transformateur monophasé (chapitre 3) et des chapitres 4, 5, 7 et 8 qu’il serait déraisonnable d’exiger par cœur ; le renvoi en gris rappelle leur numérotation dans le manuel. Il ne contient <b>aucun</b> exemple résolu, aucune valeur de composant et une seule méthode, la lecture de l’indice horaire (section 4) : savoir quand et pourquoi appliquer une relation reste évalué.</p>
<p>Les grandeurs complexes (phaseurs, impédances, admittances) portent une barre, comme dans le manuel ; les modules et les grandeurs réelles n’en portent pas. Sauf mention contraire, les tensions et courants alternatifs sont des valeurs efficaces, la séquence est directe et la fréquence vaut 60 Hz.</p>
</div>
<p class="matiere">Matière couverte : le transformateur monophasé (chapitre 3, section 5) et les chapitres 4, 5, 7 et 8 du manuel, soit les circuits triphasés équilibrés et déséquilibrés, la machine asynchrone et les transformateurs triphasés. Les autres notions des chapitres 1 à 3 (circuits CA monophasés, puissances, circuits magnétiques) restent supposées connues.</p>
</div>'''))

# ---------- page 2 : section 1
SEC = '4'
T1 = '1. Circuits triphasés équilibrés (chapitre 4)'
c = '<h2>1.&nbsp; Circuits triphasés équilibrés (chapitre 4)</h2>'
c += sub(T1, 'Système triphasé et opérateur a',
         eq(m(v('a') + ' = 1∠120° = −' + fr('1', '2') + ' + ' + v('j') + ' ' + fr(R3, '2') + G + v('a', '2') + ' = 1∠ − 120°' + G + v('a', '3') + ' = 1' + G
              + '1 + ' + v('a') + ' + ' + v('a', '2') + ' = 0'), '(4.4)')
         + p('En séquence directe, ' + m(v('~V_BN') + ' = ' + v('a', '2') + ' ' + v('~V_AN')) + ' et ' + m(v('~V_CN') + ' = ' + v('a') + ' ' + v('~V_AN'))
             + ' : la phase B est en retard de 120° sur A, la phase C en avance de 120°.'))
c += sub(T1, 'Tensions et courants de ligne et de phase',
         eq(m(v('~V_AB') + ' = √3 (1∠30°) ' + v('~V_AN') + G + v('V_L') + ' = √3 ' + v('V_ph')), '(4.8)')
         + eq(m(v('~I_A') + ' = √3 (1∠ − 30°) ' + v('~I_AB') + G + v('I_L') + ' = √3 ' + v('I_ph')) + '&nbsp; en triangle', '(4.15)')
         + table(['Charge', 'Tension d’une phase', 'Courant d’une phase', 'Courant de ligne'],
                 [['Étoile ' + m(v('~Z_Y')), m(v('V_ph') + ' = ' + fr(v('V_L'), R3)), m(v('I_ph') + ' = ' + fr(v('V_ph'), '|' + v('~Z_Y') + '|')),
                   m(v('I_L') + ' = ' + v('I_ph') + ' ; ' + v('~I_N') + ' = 0') + ' (4.12)'],
                  ['Triangle ' + m(v('~Z_Δ')), m(v('V_ph') + ' = ' + v('V_L')), m(v('I_ph') + ' = ' + fr(v('V_L'), '|' + v('~Z_Δ') + '|')),
                   m(v('I_L') + ' = √3 ' + v('I_ph')) + ' (4.15)']], 'tc'))
c += sub(T1, 'Transformation triangle étoile',
         eq(m(v('~Z_A') + ' = ' + fr(v('~Z_AB') + ' ' + v('~Z_CA'), v('~Z_AB') + ' + ' + v('~Z_BC') + ' + ' + v('~Z_CA')) + G
              + v('~Z_AB') + ' = ' + fr(v('~Z_A') + v('~Z_B') + ' + ' + v('~Z_B') + v('~Z_C') + ' + ' + v('~Z_C') + v('~Z_A'), v('~Z_C'))), '(4.17, 4.18)')
         + eq(m(v('~Z_Y') + ' = ' + fr(v('~Z_Δ'), '3')), '(4.19)')
         + p('Les autres impédances s’obtiennent par permutation circulaire des indices.'))
c += sub(T1, 'Puissances',
         eq(m(v('P') + ' = 3 ' + v('V_ph') + v('I_ph') + ' cos ' + v('φ') + G + v('Q') + ' = 3 ' + v('V_ph') + v('I_ph') + ' sin ' + v('φ') + G
              + v('~S') + ' = ' + v('P') + ' + ' + v('j') + v('Q') + ' = 3 ' + v('~V_ph') + ' ' + v('~I_ph', '*')), '(4.23)')
         + eq(m(v('P') + ' = √3 ' + v('V_L') + v('I_L') + ' cos ' + v('φ') + G + v('Q') + ' = √3 ' + v('V_L') + v('I_L') + ' sin ' + v('φ') + G
                + v('S') + ' = √3 ' + v('V_L') + v('I_L') + ' = ' + sq(v('P', '2') + ' + ' + v('Q', '2'))), '(4.24)')
         + eq(m(v('FP') + ' = cos ' + v('φ') + ' = ' + fr(v('P'), v('S'))), '(4.25)')
         + p(m(v('φ')) + ' est l’angle de l’impédance d’une phase de la charge, et non l’angle entre une tension de ligne et un courant de ligne. Dans une ligne d’impédance '
             + m(v('~Z_ℓ')) + ' par phase, les pertes valent ' + m('3' + v('R_ℓ') + v('I_L', '2')) + ' et la puissance réactive absorbée ' + m('3' + v('X_ℓ') + v('I_L', '2')) + '.'))
c += sub(T1, 'Compensation du facteur de puissance',
         eq(m(v('Q_C,nom') + ' = ' + v('P#comp') + ' (tan ' + v('φ_1') + ' − tan ' + v('φ_2') + ')'), '(4.26)')
         + eq(m(v('C_Y') + ' = ' + fr(v('Q_C,nom'), v('ω') + v('V_L', '2')) + G + v('C_Δ') + ' = ' + fr(v('Q_C,nom'), '3 ' + v('ω') + v('V_L', '2')) + ' = ' + fr(v('C_Y'), '3')), '(4.27, 4.28)'))
c += sub(T1, 'Méthode des deux wattmètres (charge équilibrée)',
         eq(m(v('P_1') + ' = ' + v('V_L') + v('I_L') + ' cos(30° − ' + v('φ') + ')' + G + v('P_2') + ' = ' + v('V_L') + v('I_L') + ' cos(30° + ' + v('φ') + ')'), '(4.30, 4.31)')
         + eq(m(v('P') + ' = ' + v('P_1') + ' + ' + v('P_2') + G + v('Q') + ' = √3 (' + v('P_1') + ' − ' + v('P_2') + ')' + G
                + 'tan ' + v('φ') + ' = √3 ' + fr(v('P_1') + ' − ' + v('P_2'), v('P_1') + ' + ' + v('P_2'))), '(4.33)'))
VR = 'Valeurs réduites en triphasé'
c += sub(T1, VR,
         eq(m(v('V_ph,base') + ' = ' + fr(v('V_base'), R3) + G + v('I_base') + ' = ' + fr(v('S_base'), '√3 ' + v('V_base')) + G + v('Z_base') + ' = ' + fr(v('V_base', '2'), v('S_base'))), '(4.34)')
         + eq(m(v('p') + ' = ' + v('v') + ' ' + v('i') + ' cos ' + v('φ') + G + v('q') + ' = ' + v('v') + ' ' + v('i') + ' sin ' + v('φ') + G + v('s') + ' = ' + v('v') + ' ' + v('i')), '(4.35)')
         + eq(m('|' + v('~z_s') + '| = ' + fr(v('S_base'), v('S_cc')) + G + v('~z_s') + ' = |' + v('~z_s') + '|∠ arctan' + bp(fr(v('X'), v('R')))), '(4.36)'))
PAGES.append(page(2, c))

# ---------- page 3 : fin de la section 1, section 2
c = sub(T1, VR,
        eq(m(v('z_nouv') + ' = ' + v('z_anc') + ' ' + fr(v('S_base,nouv'), v('S_base,anc')) + bp(fr(v('V_base,anc'), v('V_base,nouv'))) + '<sup class="bsup">2</sup>'), '(3.31)')
        + p(m(v('V_base')) + ' est une tension de ligne et ' + m(v('S_base')) + ' une puissance triphasée. Une charge en triangle se réduit par '
            + m(v('~z') + ' = ' + '<span class="frs">' + fr(v('~Z_Δ'), '3' + v('Z_base')) + '</span>') + '.'), show=False)
SEC = '5'
T2 = '2. Circuits triphasés déséquilibrés (chapitre 5)'
c += '<h2>2.&nbsp; Circuits triphasés déséquilibrés (chapitre 5)</h2>'
c += sub(T2, 'Charge en étoile',
         eq(m(v('~I_a') + ' = ' + fr(v('~V_an'), v('~Z_a')) + ', ' + v('~I_b') + ' = ' + fr(v('~V_bn'), v('~Z_b')) + ', ' + v('~I_c') + ' = ' + fr(v('~V_cn'), v('~Z_c')) + G
              + v('~I_N') + ' = ' + v('~I_a') + ' + ' + v('~I_b') + ' + ' + v('~I_c')), '(5.3, 5.4)')
         + p('Avec un neutre raccordé d’impédance nulle, ' + m(v('~V_nN') + ' = 0') + ' et chaque phase de la charge reçoit la tension de phase de la source. Sans neutre, le point neutre de la charge se déplace (théorème de Millman) :')
         + eq(m(v('~V_nN') + ' = ' + fr(v('~V_a') + v('~Y_a') + ' + ' + v('~V_b') + v('~Y_b') + ' + ' + v('~V_c') + v('~Y_c'), v('~Y_a') + ' + ' + v('~Y_b') + ' + ' + v('~Y_c')) + G
                + v('~Y_k') + ' = ' + fr('1', v('~Z_k'))), '(5.6)')
         + eq(m(v('~V_an') + ' = ' + v('~V_a') + ' − ' + v('~V_nN') + ', ' + v('~V_bn') + ' = ' + v('~V_b') + ' − ' + v('~V_nN') + ', ' + v('~V_cn') + ' = ' + v('~V_c') + ' − ' + v('~V_nN')), '(5.7)'))
c += sub(T2, 'Charge en triangle',
         eq(m(v('~I_ab') + ' = ' + fr(v('~V_ab'), v('~Z_ab')) + G + v('~I_A') + ' = ' + v('~I_ab') + ' − ' + v('~I_ca') + ', ' + v('~I_B') + ' = ' + v('~I_bc') + ' − ' + v('~I_ab') + ', '
              + v('~I_C') + ' = ' + v('~I_ca') + ' − ' + v('~I_bc')), '(5.8, 5.9)')
         + p('L’étoile équivalente d’un triangle déséquilibré se calcule par (5.10), identique à (4.17).'))
c += sub(T2, 'Puissances et mesure',
         eq(m(v('~S') + ' = ' + v('~V_an') + v('~I_a', '*') + ' + ' + v('~V_bn') + v('~I_b', '*') + ' + ' + v('~V_cn') + v('~I_c', '*') + G
              + v('P') + ' = ' + sm('<i>k</i>') + v('V_k') + v('I_k') + ' cos ' + v('φ_k') + G + v('Q') + ' = ' + sm('<i>k</i>') + v('V_k') + v('I_k') + ' sin ' + v('φ_k')), '(5.11, 5.12)')
         + eq(m(v('S') + ' = |' + v('~S') + '| = ' + sq(v('P', '2') + ' + ' + v('Q', '2')) + ' ≤ ' + v('S_a') + ' + ' + v('S_b') + ' + ' + v('S_c')), '(5.13)')
         + eq(m(v('W_1') + ' = Re{' + v('~V_AC') + ' ' + v('~I_A', '*') + '}' + G + v('W_2') + ' = Re{' + v('~V_BC') + ' ' + v('~I_B', '*') + '}' + G + v('P') + ' = ' + v('W_1') + ' + ' + v('W_2')), '(5.14, 5.15)')
         + box('Attention.', m(v('P') + ' = ' + v('W_1') + ' + ' + v('W_2')) + ' vaut pour toute charge à trois fils, équilibrée ou non. La relation '
               + m(v('Q') + ' = √3 (' + v('W_1') + ' − ' + v('W_2') + ')') + ' (4.33) suppose un régime équilibré et le câblage du chapitre 4.')
         + eq(m(v('Q_C,nom,k') + ' = ' + v('P_k') + ' (tan ' + v('φ_k') + ' − tan ' + v('φ_cible') + ')' + G + v('C_k') + ' = ' + fr(v('Q_C,nom,k'), v('ω') + v('V_k', '2'))), '(5.30)'))
c += sub(T2, 'Composantes symétriques',
         eq(m(v('~V_0') + ' = ' + fr('1', '3') + bp(v('~V_a') + ' + ' + v('~V_b') + ' + ' + v('~V_c'), False) + G
              + v('~V_1') + ' = ' + fr('1', '3') + bp(v('~V_a') + ' + ' + v('a') + v('~V_b') + ' + ' + v('a', '2') + v('~V_c'), False) + G
              + v('~V_2') + ' = ' + fr('1', '3') + bp(v('~V_a') + ' + ' + v('a', '2') + v('~V_b') + ' + ' + v('a') + v('~V_c'), False)), '(5.20 à 5.22)')
         + eq(m(v('~V_a') + ' = ' + v('~V_0') + ' + ' + v('~V_1') + ' + ' + v('~V_2') + G + v('~V_b') + ' = ' + v('~V_0') + ' + ' + v('a', '2') + v('~V_1') + ' + ' + v('a') + v('~V_2') + G
                + v('~V_c') + ' = ' + v('~V_0') + ' + ' + v('a') + v('~V_1') + ' + ' + v('a', '2') + v('~V_2')), '(5.18)')
         + p('Les mêmes relations s’appliquent aux courants. Le courant de neutre vaut ' + m(v('~I_N') + ' = 3 ' + v('~I_0')) + ' (5.26).')
         + eqm([m(v('k_2') + ' = ' + fr('|' + v('~V_2') + '|', '|' + v('~V_1') + '|') + ' × 100 %' + G + v('k_0') + ' = ' + fr('|' + v('~V_0') + '|', '|' + v('~V_1') + '|') + ' × 100 %'),
                m(v('k_NEMA') + ' = ' + fr('<span class="tx">écart maximal à la moyenne</span>', '<span class="tx">moyenne des trois modules</span>') + ' × 100 %')],
               '(5.23 à 5.25)', 'Pour l’indice NEMA, prendre les modules des trois tensions entre lignes.')
         + eq(m(v('~V_0') + ' = ' + v('~Z_0') + v('~I_0') + G + v('~V_1') + ' = ' + v('~Z_1') + v('~I_1') + G + v('~V_2') + ' = ' + v('~Z_2') + v('~I_2')), '(5.27)')
         + eq(m(v('~I_1') + ' = ' + v('~I_2') + ' = ' + v('~I_0') + ' = ' + fr(v('~V_pré'), v('~Z_1') + ' + ' + v('~Z_2') + ' + ' + v('~Z_0') + ' + 3' + v('~Z_f')) + G
                + v('~I_défaut') + ' = 3 ' + v('~I_0')), '(5.28)')
         + p('(5.28) donne le courant d’un défaut entre une phase et la terre, d’impédance ' + m(v('~Z_f')) + '. L’impédance réduite d’une source se tire de sa puissance de court-circuit par (5.29), identique à (4.36).'))
PAGES.append(page(3, c))

# ---------- page 4 : section 3
SEC = '7'
T3 = '3. Machine asynchrone (chapitre 7)'
c = '<h2>3.&nbsp; Machine asynchrone (chapitre 7)</h2>'
c += sub(T3, 'Notation, vitesses, glissement et couple',
         box('Notation.', 'Dans ce chapitre, ' + m(v('p')) + ' est le <b>nombre total de pôles</b>. Les puissances s’écrivent avec un ' + m('<i>P</i>') + ' majuscule ('
             + m(v('P_a') + ', ' + v('P_tr') + ', ' + v('P_em') + ', ' + v('P_u')) + ') et les pertes avec un ' + m('<i>p</i>') + ' minuscule ('
             + m(v('p_js') + ', ' + v('p_fer') + ', ' + v('p_jr') + ', ' + v('p_mec') + ', ' + v('p_c')) + '). Les grandeurs du schéma sont par phase de l’étoile équivalente, '
             + m(v('V') + ' = ' + '<span class="frs">' + fr(v('V_L'), R3) + '</span>') + '.')
         + eq(m(v('n_s') + ' = ' + fr('120 ' + v('f'), v('p')) + G + v('ω_s') + ' = ' + fr('2π' + v('n_s'), '60')), '(7.1)')
         + eq(m(v('s') + ' = ' + fr(v('n_s') + ' − ' + v('n'), v('n_s')) + ' = ' + fr(v('n_gl'), v('n_s')) + G + v('n') + ' = (1 − ' + v('s') + ') ' + v('n_s') + G + v('f_r') + ' = ' + v('s') + ' ' + v('f')), '(7.2, 7.3)')
         + eq(m(v('T') + ' ≈ ' + v('k') + ' ' + v('s') + G + v('k') + ' = ' + fr(v('T_n'), v('s_n')) + G + v('T') + ' = ' + fr(v('P#T'), v('ω')) + ' ≈ 9.55 ' + fr(v('P#T'), v('n#T'))
                + ' (' + v('n#T') + ' en tr/min)'), '(7.4)', 'Couple proportionnel au glissement au voisinage de la vitesse de synchronisme.'), show=False)
c += sub(T3, 'Bilan de puissance',
         eq(m(v('P_a') + ' = √3 ' + v('V_L') + v('I_L') + ' cos ' + v('φ') + G + v('p_js') + ' = 1.5 ' + v('R_LL') + v('I_L', '2') + G + v('P_tr') + ' = ' + v('P_a') + ' − ' + v('p_js') + ' − ' + v('p_fer')), '(7.5, 7.6)')
         + eq(m(v('p_jr') + ' = ' + v('s') + ' ' + v('P_tr') + G + v('P_em') + ' = (1 − ' + v('s') + ') ' + v('P_tr') + G + v('T_em') + ' = ' + fr(v('P_tr'), v('ω_s')) + ' = ' + fr(v('P_em'), v('ω'))), '(7.6, 7.7)')
         + eq(m(v('P_u') + ' = ' + v('P_em') + ' − ' + v('p_mec') + G + v('η') + ' = ' + fr(v('P_u'), v('P_a')) + ' = '
                + fr(v('P_u'), v('P_u') + ' + ' + v('p_js') + ' + ' + v('p_fer') + ' + ' + v('p_jr') + ' + ' + v('p_mec'))), '(7.8)'))
c += sub(T3, 'Schéma équivalent par phase et essais',
         eq(m(fr(v("R_2'"), v('s')) + ' = ' + v("R_2'") + ' + ' + v("R_2'") + ' ' + fr('1 − ' + v('s'), v('s'))), '(7.9)')
         + eq(m(v("I_2'") + ' = ' + fr(v('V'), sq(bp(v('R_1') + ' + ' + fr(v("R_2'"), v('s'))) + '<sup class="bsup">2</sup> + ' + v('X_eq', '2'), True)) + G
                + v('I_m') + ' = ' + fr(v('V'), v('X_m')) + G + v('P_tr') + ' = ' + fr('3 ' + v("R_2'") + ' (' + v("I_2'") + ')<sup>2</sup>', v('s'))), '(7.10)')
         + p('Résistance du stator : ' + m(v('R_1') + ' = <span class="frs">' + fr(v('R_LL'), '2') + '</span>') + ', quel que soit le couplage. Essai à vide : '
             + m(v('S_0') + ' = √3 ' + v('V_L') + v('I_0')) + ', ' + m(v('Q_0') + ' = ' + sq(v('S_0', '2') + ' − ' + v('P_0', '2'))) + ', '
             + m(v('X_m') + ' ≈ <span class="frs">' + fr('3' + v('V', '2'), v('Q_0')) + '</span>') + ' et '
             + m(v('p_c') + ' = ' + v('p_fer') + ' + ' + v('p_mec') + ' = ' + v('P_0') + ' − 3' + v('R_1') + v('I_0', '2')) + '. Essai à rotor bloqué : '
             + m(v('Z') + ' = <span class="frs">' + fr(v('V_cc'), '√3 ' + v('I_cc')) + '</span>') + ', ' + m(v('R_eq') + ' = <span class="frs">' + fr(v('P_cc'), '3' + v('I_cc', '2')) + '</span>') + ', '
             + m(v('X_eq') + ' = ' + sq(v('Z', '2') + ' − ' + v('R_eq', '2'))) + ' et ' + m(v("R_2'") + ' = ' + v('R_eq') + ' − ' + v('R_1')) + '.')
         + table(['Classe de conception', 'A', 'B', 'C', 'D', 'Rotor bobiné'],
                 [[m(fr(v('X_1'), v('X_eq'))), '0.5', '0.4', '0.3', '0.5', '0.5'], [m(fr(v("X_2'"), v('X_eq'))), '0.5', '0.6', '0.7', '0.5', '0.5']], 'tc tn'))
c += sub(T3, 'Démarrage et variation de vitesse',
         p('Démarrage étoile-triangle d’un moteur prévu en triangle : à même tension de ligne, le courant de ligne et le couple de démarrage sont divisés par 3 par rapport au démarrage en triangle.')
         + eq(m(fr(v('V_L'), v('f')) + ' = ' + fr(v('V_L,n'), v('f_n')) + ' = constante' + G + v('n') + ' = ' + fr('120 ' + v('f'), v('p')) + ' − ' + v('n_gl')), '(7.11)'))
c += sub(T3, 'Machine synchrone en convention générateur',
         eq(m(v('E_0') + ' = ' + v('E_0n') + ' ' + fr(v('n#syn'), v('n_n')) + G + v('~E_0') + ' = ' + v('~V#syn') + ' + ' + v('j') + v('X_s') + ' ' + v('~I#syn') + G
              + v('P#syn') + ' = ' + fr('3 ' + v('V#syn') + v('E_0'), v('X_s')) + ' sin ' + v('δ')), '(7.12 à 7.14)'))
PAGES.append(page(4, c))

# ---------- page 5 : section 4
SEC = '8'
T4 = '4. Transformateurs triphasés (chapitre 8)'
c = '<h2>4.&nbsp; Transformateurs triphasés (chapitre 8)</h2>'
c += sub(T4, 'Rapports et couplages',
         p('Les tensions assignées sont des tensions de ligne et ' + m(v('S_n')) + ' est la puissance triphasée. ' + m(v('m')) + ' est le rapport par colonne (rapport des spires) et '
           + m(v('m_g')) + ' le rapport global (rapport des tensions de ligne).')
         + eq(m(v('m') + ' = ' + fr(v('N_1'), v('N_2')) + ' = ' + fr(v('V_1'), v('V_2')) + ' = ' + fr(v('I_2'), v('I_1')) + G + v('m_g') + ' = ' + fr(v('V_L1'), v('V_L2')) + ' = ' + fr(v('I_L2'), v('I_L1')) + G
                + v('S_n') + ' = √3 ' + v('V_L1') + v('I_L1') + ' = √3 ' + v('V_L2') + v('I_L2')), '(8.1 à 8.3)')
         + table(['Couplage', 'Enroulement HT', 'Enroulement BT', 'Rapport global'],
                 [['Yy', m(v('V_1') + ' = ' + fr(v('V_L1'), R3)), m(v('V_2') + ' = ' + fr(v('V_L2'), R3)), m(v('m_g') + ' = ' + v('m'))],
                  ['Dd', m(v('V_1') + ' = ' + v('V_L1')), m(v('V_2') + ' = ' + v('V_L2')), m(v('m_g') + ' = ' + v('m'))],
                  ['Yd', m(v('V_1') + ' = ' + fr(v('V_L1'), R3)), m(v('V_2') + ' = ' + v('V_L2')), m(v('m_g') + ' = √3 ' + v('m'))],
                  ['Dy', m(v('V_1') + ' = ' + v('V_L1')), m(v('V_2') + ' = ' + fr(v('V_L2'), R3)), m(v('m_g') + ' = ' + fr(v('m'), R3))]], 'tc tl')
         + p('Un enroulement en étoile porte le courant de ligne ; un enroulement en triangle porte le courant de ligne divisé par ' + m('√3') + '.'), show=False)
c += sub(T4, 'Désignation et indice horaire',
         p('Lettre majuscule pour la HT, minuscule pour la BT : Y ou y étoile, D ou d triangle, Z ou z zigzag ; N ou n signale un neutre sorti. L’indice horaire '
           + m(v('h')) + ' compte, en heures de 30°, le <b>retard</b> de la tension BT sur la tension HT homologue (norme CEI 60076-1) :')
         + eq(m(v('~V_ab') + ' = ' + fr(v('~V_AB'), v('m_g')) + ' ∠(−' + v('h') + ' × 30°)'), '(8.4)')
         + eq(m(v('h') + ' = ' + fr(v('θ_AB') + ' − ' + v('θ_ab'), '30°')), '(8.5)', 'On ajoute ou on retranche 12 pour obtenir un indice de 0 à 11 : impair pour un Dy ou un Yd, pair pour un Yy ou un Dd.')
         + '<div class="note method"><p><b class="lab">Lire l’indice sur un schéma d’enroulements.</b> Les deux enroulements d’une même colonne ont des tensions en phase, chacune comptée de la borne marquée vers l’autre borne.</p>'
         + '<p class="st"><b>Étape 1.</b> Prendre ' + m(v('~V_AB')) + ' à 0° comme référence, d’où ' + m(v('~V_BC')) + ' à −120° et ' + m(v('~V_CA')) + ' à +120° ; si la HT est en étoile, ' + m(v('~V_AN')) + ' est à −30°.</p>'
         + '<p class="st"><b>Étape 2.</b> Sur la colonne 1, écrire la tension de l’enroulement HT, de la borne marquée vers l’autre borne (par exemple ' + m(v('~V_BA') + ' = −' + v('~V_AB')) + ', à 180°).</p>'
         + '<p class="st"><b>Étape 3.</b> L’enroulement BT de la même colonne a le même angle ; en déduire ' + m(v('θ_ab')) + '. En étoile, ' + m(v('~V_ab')) + ' est en avance de 30° sur '
         + m(v('~V_an')) + ' ; en triangle, on passe d’une tension de ligne BT à une autre par ±120°.</p>'
         + '<p class="st"><b>Étape 4.</b> Calculer ' + m(v('h')) + ' par (8.5) et vérifier sa parité.</p></div>')
INST = 'Le transformateur dans une installation'
c += sub(T4, INST,
         p('Pour la traversée, le transformateur est supposé idéal : sa chute de tension interne est négligée et ses pertes n’interviennent que dans le rendement. L’indice horaire ne change aucun module.')
         + eq(m(v('V_L1') + ' = ' + v('m_g') + ' ' + v('V_L2') + G + v('I_L1') + ' = ' + fr(v('I_L2'), v('m_g')) + G + v('P_1') + ' = ' + v('P_2') + G + v('Q_1') + ' = ' + v('Q_2')), '(8.6)')
         + eq(m(v('β') + ' = ' + fr(v('S'), v('S_n')) + G + v('p_t') + ' = ' + v('P_0') + ' + ' + v('β', '2') + v('P_cc') + G + v('η') + ' = ' + fr(v('P'), v('P') + ' + ' + v('p_t'))), '(8.7)',
              m(v('P_0')) + ' : pertes à vide ; ' + m(v('P_cc')) + ' : pertes en charge au courant assigné ; ' + m(v('P')) + ' : puissance active fournie à la charge.'))
PAGES.append(page(5, c))

# ---------- page 6 : fin de la section 4, section 5
c = sub(T4, INST,
        eq(m(v('P_ℓ') + ' = 3 ' + v('R_ℓ') + ' ' + v('I_L1', '2') + G + v('Q_ℓ') + ' = 3 ' + v('X_ℓ') + ' ' + v('I_L1', '2')), '(8.8)',
           m(v('R_ℓ')) + ' et ' + m(v('X_ℓ')) + ' : résistance et réactance d’un conducteur de la ligne, parcouru par ' + m(v('I_L1')) + '.')
        + eq(m(v('P_s') + ' = ' + v('P') + ' + ' + v('P_ℓ') + G + v('Q_s') + ' = ' + v('Q') + ' + ' + v('Q_ℓ') + G + v('V_Ls') + ' = ' + fr(sq(v('P_s', '2') + ' + ' + v('Q_s', '2')), '√3 ' + v('I_L1'))), '(8.9)'),
        show=False)
SEC = '3'
T5 = '5. Transformateur monophasé (chapitre 3)'
c += '<h2 class="dk">5.&nbsp; Transformateur monophasé (chapitre 3)</h2>'
c += sub(T5, 'Schéma équivalent de Kapp',
         p('Schéma équivalent simplifié de Kapp, paramètres ramenés au primaire : la branche magnétisante ' + m(v('R_fe')) + ' en parallèle avec ' + m(v('j') + v('X_m'))
           + ' aux bornes du primaire, puis l’impédance série ' + m(v('~Z_éq') + ' = ' + v('R_éq') + ' + ' + v('j') + v('X_éq')) + ', puis un transformateur idéal de rapport ' + m(v('m'))
           + '. Les grandeurs primées sont ramenées au primaire.')
         + box('Notation.', 'Dans cette section, le taux de charge est noté ' + m(v('x')) + ' et les pertes cuivre ' + m(v('p_cu')) + ', comme au chapitre 3 ; la section 4 les note '
               + m(v('β')) + ' et ' + m(v('p_t')) + ' pour le transformateur triphasé.'), show=False)
c += sub(T5, 'Transformateur idéal et ramènement',
         eq(m(v('m') + ' = ' + fr(v('N_1'), v('N_2')) + ' = ' + fr(v('V_1'), v('V_2')) + ' = ' + fr(v('I_2'), v('I_1')) + G + v('S_n') + ' = ' + v('V_1n') + v('I_1n') + ' = ' + v('V_2n') + v('I_2n')), '(3.18 et 3.19)')
         + eq(m(v("~Z_2'") + ' = ' + v('m', '2') + ' ' + v('~Z_2') + G + v("~V_2'") + ' = ' + v('m') + ' ' + v('~V_2') + G + v("~I_2'") + ' = ' + fr(v('~I_2'), v('m'))), '(3.20)'))
c += sub(T5, 'Essais à vide et en court-circuit',
         eq(m('cos ' + v('φ_0') + ' = ' + fr(v('P_0'), v('V_0') + v('I_0')) + G + v('I_fe') + ' = ' + v('I_0') + ' cos ' + v('φ_0') + G + v('I_m') + ' = ' + v('I_0') + ' sin ' + v('φ_0')), '(3.23)',
            'Essai à vide sous tension nominale : pertes cuivre négligées, ' + m(v('P_0') + ' ≈ ' + v('p_fer')) + ' ; paramètres vus du côté où l’essai est fait.')
         + eq(m(v('R_fe') + ' = ' + fr(v('V_0', '2'), v('P_0')) + G + v('X_m') + ' = ' + fr(v('V_0'), v('I_m'))), '(3.24)')
         + eq(m(v('Z_éq') + ' = ' + fr(v('V_cc'), v('I_cc')) + G + v('R_éq') + ' = ' + fr(v('P_cc'), v('I_cc', '2')) + G + v('X_éq') + ' = ' + sq(v('Z_éq', '2') + ' − ' + v('R_éq', '2'))), '(3.25)',
              'Essai en court-circuit au courant nominal : pertes fer négligées ; paramètres vus du côté où l’essai est fait.')
         + eq(m(v('u_cc') + ' = ' + fr(v('V_cc'), v('V_n')) + ' × 100 = ' + fr(v('Z_éq'), v('Z_n')) + ' × 100' + G + v('Z_n') + ' = ' + fr(v('V_n'), v('I_n'))), '(3.26)'))
c += sub(T5, 'Régulation et rendement',
         eq(m(v('~V_1') + ' = ' + v("~V_2'") + ' + ' + bp(v('R_éq') + ' + ' + v('j') + v('X_éq'), False) + ' ' + v("~I_2'") + G
              + v('ε') + ' = ' + fr(v('V_2,vide') + ' − ' + v('V_2,charge'), v('V_2,charge'))), '(3.27)',
            m(v('V_2,vide') + ' = <span class="frs">' + fr(v('V_1'), v('m')) + '</span>') + ' : tension secondaire lorsque la charge est retirée, la tension primaire restant la même.')
         + eq(m(v('ε') + ' ≈ ' + fr(bp(v('R_éq') + ' cos ' + v('φ') + ' + ' + v('X_éq') + ' sin ' + v('φ'), False) + ' ' + v("I_2'"), v('V_1n'))), '(3.28)',
              m('sin ' + v('φ') + ' &gt; 0') + ' pour une charge inductive (AR), ' + m('sin ' + v('φ') + ' &lt; 0') + ' pour une charge capacitive (AV).')
         + eq(m(v('η') + ' = ' + fr(v('P'), v('P') + ' + ' + v('p_fer') + ' + ' + v('p_cu')) + G + v('p_cu') + ' = ' + v('x', '2') + v('P_cc') + G + v('x') + ' = ' + fr(v('I'), v('I_n')) + ' = ' + fr(v('S'), v('S_n'))), '(3.29)',
              m(v('P')) + ' : puissance active fournie à la charge ; ' + m(v('p_fer') + ' ≈ ' + v('P_0')) + ' (essai à vide) ; ' + m(v('P_cc')) + ' : pertes cuivre au courant nominal.')
         + eq(m(v('p_cu') + ' = ' + v('p_fer') + ' &nbsp;⇒&nbsp; ' + v('x_opt') + ' = ' + sq(fr(v('p_fer'), v('P_cc')), True)), '(3.30)',
              'Le rendement est maximal lorsque les pertes cuivre égalent les pertes fer.'))
PAGES.append(page(6, c))

# ---------- page 7 : section 6
SEC = 'R'
T6 = '6. Repères numériques'
c = '<h2>6.&nbsp; Repères numériques</h2>'
c += sub(T6, 'Repères numériques',
         table(['Grandeur', 'Valeur'],
               [['Fréquence du réseau nord-américain', m(v('f') + ' = 60 Hz, ' + v('ω') + ' ≈ 377 rad/s')],
                ['Opérateur de rotation', m(v('a') + ' = 1∠120° ≈ −0.5 + ' + v('j') + '0.866')],
                ['Puissance mécanique', m('1 HP = 746 W')],
                ['Constante de température du cuivre', m('235 °C')]], 'tr6')
         + p('Vérifiez toujours l’ordre de grandeur et l’unité de votre résultat, et précisez le sens AR ou AV lorsque la grandeur en dépend.'), show=False)
PAGES.append(page(7, c))

unused = sorted(set(DEF) - USED)
assert not unused, 'définitions jamais utilisées : %s' % unused

# ======================================================================= gabarit
CSS = r'''
:root { --red: #c0182f; --ink: #1d1d1f; --grey: #8b939e; --rule: #cfd6df; }
* { box-sizing: border-box; }
html { background: #e6e8eb; }
body { margin: 0; padding: 28px 0 60px; font-family: Caladea, Cambria, 'Times New Roman', serif; color: var(--ink); }
.hint { width: 8.5in; margin: 0 auto 14px; font: 13px/1.4 Carlito, Calibri, sans-serif; color: #4b5563; }
.hint b { color: var(--red); }
.page { position: relative; width: 8.5in; min-height: 11in; margin: 0 auto 26px; background: #fff; box-shadow: 0 2px 12px rgba(0,0,0,.18);
        padding: 0.42in 0.74in 0.6in; font-size: 10.6pt; line-height: 1.33; }
.run { font: 8pt Carlito, Calibri, sans-serif; color: #6b7280; text-align: right; border-bottom: 1px solid #d7dbe1; padding-bottom: 5px; margin-bottom: 10px; }
.pno { position: absolute; right: 0.74in; bottom: 0.38in; font: 8pt Carlito, Calibri, sans-serif; color: #6b7280; }
p { margin: 2px 0 3px; text-align: justify; }
h2 { font: 700 13.5pt Carlito, Calibri, sans-serif; color: var(--red); border-bottom: 1px solid var(--red); padding-bottom: 3px; margin: 12px 0 10px; }
h2.dk { border-bottom-color: #3a3a3a; }
.page > h2:first-of-type, .run + h2 { margin-top: 4px; }
h3 { font: 700 10.5pt Carlito, Calibri, sans-serif; color: #1f2937; margin: 7px 0 2px; }
/* couverture */
.cover { padding-top: 0.45in; }
.cover .inst { font: 700 8.5pt Carlito, Calibri, sans-serif; color: #4b5563; letter-spacing: .02em; }
.cover .crs { font: 10pt Carlito, Calibri, sans-serif; color: #4b5563; margin-top: 8px; }
.cover h1 { font: 700 25pt Carlito, Calibri, sans-serif; color: #1f2633; margin: 14px 0 6px; padding-bottom: 8px; border-bottom: 2.5px solid #c8102e; }
.cover .exam { font: 13pt Caladea, Cambria, serif; color: #b0182c; margin: 10px 0 6px; }
.pink { background: #f7e1e6; border: 1px solid #c8102e; padding: 6px 10px; font: 10.5pt/1.5 Carlito, Calibri, sans-serif; }
.pink p { margin: 2px 0 5px; }
.matiere { font-weight: 700; margin-top: 18px; }
/* équations */
.eq { display: grid; grid-template-columns: 1fr 7em; align-items: center; margin: 1px 0; }
.ec { padding-left: 7em; text-align: center; }
.el { margin: 1px 0; }
.enote { font-size: 9.5pt; margin-top: 1px; }
.en { text-align: right; color: var(--grey); font-size: 9pt; white-space: nowrap; }
.m { font-family: 'Cambria Math', Caladea, Cambria, serif; white-space: nowrap; }
.m .tx { font-family: Caladea, Cambria, serif; font-style: normal; }
.i { font-style: italic; }
.u { font-style: normal; }
.ov { text-decoration: overline; text-decoration-thickness: 1px; text-underline-offset: 0; }
sub, sup { font-size: .72em; line-height: 0; }
sub { vertical-align: -0.28em; }
sup { vertical-align: 0.5em; }
.ss { display: inline-flex; flex-direction: column; vertical-align: .62em; font-size: .72em; line-height: 1.0; margin-left: .04em; text-align: left; }
.ss .sp { margin-bottom: -.05em; }
.g { display: inline-block; width: 1.6em; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; margin: 0 .12em; }
.fr > span { display: block; padding: 0 .18em; line-height: 1.18; }
.fr > .de { border-top: 1px solid currentColor; }
.frs .fr { font-size: .8em; }
.sq { display: inline-flex; align-items: stretch; vertical-align: middle; }
.sq .rd { padding-right: .02em; }
.sq .ra { border-top: 1px solid currentColor; padding: 0 .12em; margin-top: .18em; }
.sq.big .rd { font-size: 2em; line-height: 1; transform: scaleX(.7); transform-origin: right; }
.sq.big .ra { margin-top: .12em; }
.bp.big { font-size: 1.9em; vertical-align: middle; font-weight: 300; line-height: 1; }
.bsup { vertical-align: 1.4em; }
.sum { display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; margin: 0 .15em; }
.sum > span:first-child { font-size: 1.4em; line-height: 1; }
.sum .lim { font-size: .7em; line-height: 1; }
/* encadrés */
.note { background: #f6f8fb; border: 1px solid #d5dce6; border-left: 3px solid #a3b3c8; margin: 6px 0.3in 8px; padding: 5px 10px; font: 10pt/1.42 Carlito, Calibri, sans-serif; }
.note .lab { color: var(--red); }
.note p { margin: 1px 0 2px; }
.note .st { padding-left: 16px; }
/* tableaux */
table.t { border-collapse: collapse; margin: 6px auto 8px; width: 93%; font-size: 10.5pt; }
table.t th { font: 700 8pt Carlito, Calibri, sans-serif; color: #4b5563; background: #f4f6f9; border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule); padding: 4px 8px; text-align: left; }
table.t td { padding: 4px 8px; border-bottom: 1px solid #e5e8ec; }
table.t tr:last-child td { border-bottom: 1px solid var(--rule); }
table.tc th:not(:first-child), table.tc td:not(:first-child) { text-align: center; }
table.tn td:first-child { text-align: center; }
table.tr6 th:last-child, table.tr6 td:last-child { text-align: center; }
/* variables cliquables */
.v { cursor: pointer; border-radius: 3px; padding: 0 .03em; transition: background .15s; }
.v:hover, .v:focus { background: #e3edfb; outline: none; }
.v.on { background: #fde3e7; box-shadow: 0 0 0 1px #e8a1ad; }
#pop { position: absolute; z-index: 50; width: 340px; background: #fff; border: 1px solid #d5dce6; border-top: 3px solid var(--red); border-radius: 7px;
       box-shadow: 0 6px 22px rgba(15,23,42,.18), 0 1px 3px rgba(15,23,42,.08); padding: 7px 11px 9px; font: 9.5pt/1.38 Carlito, Calibri, sans-serif; color: #1f2937;
       opacity: 0; transform: translateY(3px); transition: opacity .15s, transform .15s; pointer-events: none; }
#pop.show { opacity: 1; transform: none; pointer-events: auto; }
#pop::before { content: ''; position: absolute; left: var(--ax, 50%); top: -9px; width: 10px; height: 10px; margin-left: -6px; background: var(--red);
       transform: rotate(45deg); border-radius: 2px 0 0 0; }
#pop.up { border-top: 1px solid #d5dce6; border-bottom: 3px solid var(--red); }
#pop.up::before { top: auto; bottom: -9px; border-radius: 0 0 2px 0; }
#pop .hd { display: flex; align-items: baseline; gap: 9px; padding-right: 16px; }
#pop .sy { font: 14pt 'Cambria Math', Caladea, serif; line-height: 1.15; white-space: nowrap; }
#pop .sy .v { cursor: default; background: none; box-shadow: none; }
#pop .un { margin-left: auto; font-size: 8.5pt; line-height: 1.25; color: #7f1d2d; background: #fdf0f2; border: 1px solid #f3c6ce; border-radius: 6px;
       padding: 1px 7px; max-width: 66%; }
#pop .un i { font-style: normal; color: #9f5b67; }
#pop .cx { font-size: 8.3pt; color: #6b7280; margin: 2px 0 5px; padding-bottom: 5px; border-bottom: 1px solid #eef0f3; }
#pop .df { margin: 0; }
#pop .rp { margin: 5px 0 0; padding-left: 8px; border-left: 2px solid #f3c6ce; color: #374151; }
#pop .rp b { color: var(--red); font-weight: 700; }
#pop .bar { position: absolute; left: 0; bottom: 0; height: 2px; background: var(--red); opacity: .4; border-radius: 0 0 0 7px; }
#pop.up .bar { bottom: auto; top: 0; }
#pop .x { position: absolute; top: 4px; right: 7px; cursor: pointer; color: #9ca3af; font-size: 15px; line-height: 1; }
#pop .x:hover { color: #374151; }
@media print {
  html, body { background: #fff; padding: 0; }
  .hint, #pop { display: none !important; }
  .page { margin: 0; box-shadow: none; page-break-after: always; break-after: page; }
  .v:hover, .v.on { background: none; box-shadow: none; }
  @page { size: letter; margin: 0; }
}
'''

JS = r'''
(function () {
  const DEF = __DEF__;
  const pop = document.getElementById('pop');
  const DUREE = 9000;
  let timer = null, cur = null, t0 = 0, reste = DUREE;
  function contexte(el) {
    const s = el.closest('[data-sub]');
    let c = s ? s.dataset.sec.replace(/\s*\((chapitre|ch\.)[^)]*\)/i, '') : '';
    if (s && s.dataset.sub && s.dataset.sub !== s.dataset.sec.replace(/^\d+\.\s*/, '')) c += ' › ' + s.dataset.sub;
    const e = el.closest('.eq');
    if (e) c += ' · éq. ' + e.querySelector('.en').textContent.replace(/[()]/g, '');
    else if (el.closest('table')) c += ' · tableau';
    else if (el.closest('.note')) c += ' · encadré';
    else c += ' · texte';
    return c;
  }
  function cacher() {
    clearTimeout(timer); timer = null;
    pop.classList.remove('show');
    if (cur) cur.classList.remove('on');
    cur = null;
  }
  function lancer(ms) {
    clearTimeout(timer); reste = ms; t0 = Date.now();
    const bar = pop.querySelector('.bar');
    bar.style.transition = 'none'; bar.style.width = (100 * ms / DUREE) + '%';
    void bar.offsetWidth;
    bar.style.transition = 'width ' + ms + 'ms linear'; bar.style.width = '0%';
    timer = setTimeout(cacher, ms);
  }
  function montrer(el) {
    const d = DEF[el.dataset.k];
    if (!d) return;
    if (cur) cur.classList.remove('on');
    cur = el; el.classList.add('on');
    pop.innerHTML = '<span class="x" title="Fermer">×</span>'
      + '<div class="hd"><span class="sy">' + el.innerHTML + '</span><span class="un">' + d.u.replace(/\.$/, '').replace(/ (\(.*\))$/, ' <i>$1</i>') + '</span></div>'
      + '<div class="cx">' + contexte(el) + '</div>'
      + '<p class="df">' + d.d + '</p>'
      + '<p class="rp"><b>Représente :</b> ' + d.r + '</p><div class="bar"></div>';
    pop.classList.remove('up');
    const r = el.getBoundingClientRect();
    const w = pop.offsetWidth || 340;
    const cx = r.left + window.scrollX + r.width / 2;
    let x = cx - w / 2;
    x = Math.max(window.scrollX + 8, Math.min(x, window.scrollX + document.documentElement.clientWidth - w - 8));
    pop.style.left = x + 'px';
    pop.style.setProperty('--ax', Math.max(14, Math.min(w - 14, cx - x)) + 'px');
    pop.style.top = (r.bottom + window.scrollY + 9) + 'px';
    pop.classList.add('show');
    const pr = pop.getBoundingClientRect();
    if (pr.bottom > window.innerHeight - 6) { pop.classList.add('up'); pop.style.top = (r.top + window.scrollY - pr.height - 9) + 'px'; }
    lancer(DUREE);
  }
  document.addEventListener('click', function (e) {
    if (e.target.closest('#pop')) { if (e.target.classList.contains('x')) cacher(); return; }
    const el = e.target.closest('.v');
    if (el) { if (el === cur && pop.classList.contains('show')) cacher(); else montrer(el); }
    else cacher();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') cacher();
    if ((e.key === 'Enter' || e.key === ' ') && document.activeElement.classList.contains('v')) { e.preventDefault(); montrer(document.activeElement); }
  });
  pop.addEventListener('mouseenter', function () {
    if (!timer) return;
    clearTimeout(timer); timer = null; reste = Math.max(0, reste - (Date.now() - t0));
    const bar = pop.querySelector('.bar'); bar.style.transition = 'none'; bar.style.width = (100 * reste / DUREE) + '%';
  });
  pop.addEventListener('mouseleave', function () { if (pop.classList.contains('show')) lancer(Math.max(reste, 2500)); });
  window.addEventListener('resize', cacher);
})();
'''

HTML = ('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>Aide-mémoire · Examen final ELE3400 A2026</title>\n<style>' + CSS + '</style>\n</head>\n<body>\n'
        '<div class="hint">Recopie de l’aide-mémoire du professeur. <b>Clique sur une variable</b> (n’importe quelle lettre d’une formule ou du texte) : un encadré affiche quelques secondes '
        'son contexte, sa définition dans ce contexte, ce qu’elle représente et ses unités. Échap ou un clic ailleurs le ferme ; la souris sur l’encadré le garde ouvert.</div>\n'
        + '\n'.join(PAGES) + '\n<div id="pop" role="dialog" aria-live="polite"></div>\n<script>' + JS.replace('__DEF__', json.dumps(DEF, ensure_ascii=False)) + '</script>\n</body>\n</html>\n')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(HTML)
print('écrit :', OUT, len(HTML), 'caractères ;', len(DEF), 'variables définies ;', HTML.count('class="v"'), 'occurrences cliquables')
