#!/usr/bin/env python3
"""Diaporama court d'introduction visuelle : chapitre 3, circuits magnétiques et transformateur monophasé.
Contenu tiré uniquement des notes de cours du professeur (Chapitre 3.pdf)."""
import os
import sys
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diapo_intro import *  # noqa

CH = 'Chapitre 3 · Transformateur monophasé'
S = []

# ------------------------------------------------------------------ 1. Accueil
plan = [(2, 'Du courant au flux, du flux à la tension'), (3, 'Le transformateur idéal'), (4, 'Du schéma en T au schéma de Kapp'),
        (5, 'Deux essais, quatre paramètres'), (6, 'Régulation et rendement'), (7, 'Lexique')]
cards = (NAV_CARD
         + exam_card(['rapport m et courants nominaux I<sub>1n</sub>, I<sub>2n</sub>',
                      'essai à vide : R<sub>fe</sub>, X<sub>m</sub>, puis ramenés au primaire (× m²)',
                      'essai en court-circuit : Z<sub>éq</sub>, R<sub>éq</sub>, X<sub>éq</sub>, u<sub>cc</sub>',
                      'tension primaire V̄<sub>1</sub> et régulation (exacte et approchée)',
                      'rendement en charge et rendement maximal'])
         + next_card('notes_ch3_transformateur_monophase.html', 'essais pas à pas, simulateur de régulation et de rendement, exercices type examen.'))
S.append(accueil(1, TH, CH, 'Le transformateur : un flux commun, deux enroulements',
                 'voir comment un flux relie deux enroulements, puis comment deux essais suffisent à prévoir la tension et le rendement en charge.',
                 plan, cards, '<b>HT</b> = haute tension · <b>BT</b> = basse tension'))

# ------------------------------------------------------------------ 2. Du courant au flux
g = '<rect x="150" y="50" width="380" height="300" rx="10" fill="none" stroke="#3a4250" stroke-width="30"/>'
g += T(340, 205, 'noyau de fer feuilleté', 14, 'middle', 'q')
g += winding(150, 130, 10, COL['c'])
g += poly([(126, 130), (60, 130), (60, 177)], COL['c']) + poly([(60, 213), (60, 262), (126, 262)], COL['c'])
g += source(60, 195, 'v₁', COL['c']) + T(182, 250, 'N₁ spires', 13, 'start', fill=COL['c'])
g += grp('1-', arrow(70, 116, 118, 116, 'c', 2.5) + T(94, 106, 'i₁', 15, 'middle', fill=COL['c'])
         + T(150, 395, 'f.m.m. ℱ = N₁ i₁ = ℛ Φ', 16, 'middle', 'mono', '#cfe3f7'))
g += grp('2-', '<path class="flow" d="M150,50 H530 V350 H150 Z" stroke-width="4"/>' + T(340, 26, 'Φ : le flux reste dans le fer (μr de quelques milliers)', 14, 'middle', fill='#f6e3a8'))
g += grp('3-', winding(530, 150, 6, COL['g']) + poly([(554, 150), (620, 150)], COL['g']) + poly([(554, 216), (620, 216)], COL['g'])
         + term(620, 150, COL['g']) + term(620, 216, COL['g']) + T(640, 190, 'v₂', 16, 'start', fill=COL['g'])
         + T(498, 250, 'N₂ spires', 13, 'end', fill=COL['g'])
         + T(500, 395, 'Faraday : V = 4.44 f N Φmax', 16, 'middle', 'mono', '#d4f5dc'))
right = (card('Quatre grandeurs', '<p class="small"><b>Φ</b> (Wb) : flux à travers la section. <b>B = Φ/S</b> (T) : induction, l\'effet. '
              '<b>H</b> (A/m) : excitation, la cause. <b>B = μ<sub>0</sub>μ<sub>r</sub>H</b> : le fer multiplie l\'effet par μ<sub>r</sub>.</p>', 'b')
         + zone(330,
                card('Loi d\'Hopkinson : une loi d\'Ohm magnétique', '<div class="formula sm">ℱ = N I = ℛ Φ &nbsp; ℛ = ℓ/(μ<sub>0</sub>μ<sub>r</sub>S)</div>'
                     '<p class="small">Réluctances en série : elles s\'additionnent. Un entrefer de 1 mm peut porter plus de 90 % de la f.m.m.</p>', 'v', s='1-2'),
                card('Faraday et formule de Boucherot', '<div class="formula sm">V = 4.44 f N Φ<sub>max</sub> = 4.44 f N B<sub>max</sub> S</div>'
                     '<p class="small">La <b>tension impose le flux</b>, pas la charge. B<sub>max</sub> est fixé par V/f : c\'est une limite physique (saturation).</p>', 'g', s='3-3'),
                mcq('Un transformateur prévu pour 60 Hz est branché sur 50 Hz, à la même tension. Que devient B<sub>max</sub> ?',
                    ['il augmente de 20 % : risque de saturation', 'il diminue de 17 %', 'il ne change pas', 'il double'], 0,
                    'B<sub>max</sub> ∝ V/f : 60/50 = 1.2, donc +20 %. Le fer sature, le courant magnétisant et les pertes fer explosent. Il faudrait réduire V à 83 %.', 4)))
S.append(slide(4, 'Du courant au flux',
    head(CH, 'Du courant au flux, du flux à la tension',
         'voir les deux lois qui suffisent à décrire le transformateur : Ampère (le courant crée le flux) et Faraday (le flux variable crée la tension).')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Une bobine de N₁ spires est enroulée sur un noyau de fer et alimentée par une tension alternative v₁.',
            'Le courant i₁ crée une force magnétomotrice N₁ i₁ (en ampères-tours). Elle « pousse » le flux à travers la réluctance du noyau.',
            'Le fer canalise le flux Φ : presque tout le flux suit le noyau, comme un courant suit un fil.',
            'Le flux variable traverse une deuxième bobine et y induit v₂ (Faraday). Avec N₂ spires : V₁/V₂ = N₁/N₂. Le transformateur est né.',
            'À toi : la formule de Boucherot.'])
    + sig('<b>f.m.m.</b> = force magnétomotrice (A·t) · <b>ℛ</b> = réluctance (A·t/Wb) · <b>μ<sub>r</sub></b> = perméabilité relative')))

# ------------------------------------------------------------------ 3. Transformateur idéal


def bumps(x, y0, n, sweep, col, w=3):
    d = 'M%d,%d' % (x, y0) + ''.join(' a11,11 0 0,%d 0,22' % sweep for _ in range(n))
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (d, col, w)


g = bumps(300, 70, 4, 0, COL['c']) + bumps(380, 70, 4, 1, COL['g'])
g += line(335, 62, 335, 166, '#9aa4b2', 3) + line(345, 62, 345, 166, '#9aa4b2', 3)
g += poly([(300, 70), (200, 70)], COL['c']) + poly([(300, 158), (200, 158)], COL['c']) + term(200, 70, COL['c']) + term(200, 158, COL['c'])
g += poly([(380, 70), (520, 70), (520, 84)], COL['g']) + poly([(380, 158), (520, 158), (520, 144)], COL['g']) + zv(520, 114, 'Z₂', COL['g'])
g += node(287, 64, '#f6e3a8') + node(393, 64, '#f6e3a8')
g += T(185, 120, 'V̄₁', 17, 'end', fill=COL['c']) + T(450, 120, 'V̄₂', 17, 'middle', fill=COL['g'])
g += arrow(215, 58, 260, 58, 'c', 2.5) + T(238, 48, 'Ī₁', 14, 'middle', fill=COL['c']) + arrow(420, 58, 465, 58, 'g', 2.5) + T(443, 48, 'Ī₂', 14, 'middle', fill=COL['g'])
g += T(290, 192, 'N₁', 14, 'middle', fill=COL['c']) + T(390, 192, 'N₂', 14, 'middle', fill=COL['g'])
g += grp('1-', T(340, 232, 'V₁ / V₂ = N₁ / N₂ = m', 19, 'middle', 'mono', '#f6e3a8'))
g += grp('2-', T(340, 262, 'I₁ / I₂ = 1/m   →   V₁I₁ = V₂I₂ (S conservée)', 16, 'middle', 'mono', '#e3e6eb'))
lower = (poly([(200, 320), (360, 320), (360, 340)], COL['c']) + poly([(200, 420), (360, 420), (360, 400)], COL['c']) + term(200, 320, COL['c']) + term(200, 420, COL['c'])
         + zv(360, 370, 'Z₂′ = m² Z₂', COL['o']) + T(185, 375, 'V̄₁', 17, 'end', fill=COL['c'])
         + '<path d="M520,150 C580,250 560,320 470,330" fill="none" stroke="#ffa657" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#aho)"/>'
         + T(560, 300, 'ramener au primaire', 13, 'middle', fill='#ffa657'))
g += grp('3-', lower)
right = (card('Le modèle idéal : quatre perfections', '<p class="small">Noyau de perméabilité infinie (aucun courant magnétisant), aucun flux de fuite, '
              'enroulements sans résistance, aucune perte fer. Rendement 100 %. Il échange de la tension contre du courant.</p>', 'b')
         + zone(300,
                card('Les points de polarité', '<p class="small">Les bornes marquées (•) ont des tensions en phase. Le transformateur est réversible : on parle de côté <b>HT</b> et côté <b>BT</b> plutôt que de primaire et secondaire.</p>', 'v', s='0-2'),
                card('Règle du ramènement', '<div class="formula sm">Z₂′ = m² Z₂ &nbsp;&nbsp; (÷ m² dans l\'autre sens)</div>'
                     '<p class="small">On remplace la charge par une impédance vue du primaire : c\'est une opération de calcul, la charge ne change pas.</p>', 'y', s='3-3'),
                fill('Transformateur idéal 14 400 V/240 V ; la charge vaut Z₂ = 0.8 Ω. Calcule |Z₂′| vue du primaire (Ω).', '2880',
                     'm = 60, m² = 3600, Z₂′ = 2 880 Ω', 'm = 14 400/240 = 60 ; on multiplie par m² = 3 600 : 0.8 × 3 600 = 2 880 Ω. Vue du côté HT, la charge paraît énorme car la tension y est 60 fois plus grande et le courant 60 fois plus petit.', 4)))
S.append(slide(4, 'Le transformateur idéal',
    head(CH, 'Le transformateur idéal : un rapport m, et c\'est tout',
         'retenir les trois relations du modèle idéal et savoir ramener une impédance d\'un côté à l\'autre.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Le symbole : deux enroulements sur un même noyau (les deux traits). Les points marquent les bornes dont les tensions sont en phase.',
            'Le même flux traverse les deux enroulements : la tension par spire est la même, donc V₁/V₂ = N₁/N₂ = m.',
            'Sans pertes, la puissance apparente est conservée : le courant varie à l\'envers de la tension.',
            'On peut « ramener » la charge au primaire : vue du primaire, elle vaut m² Z₂.',
            'À toi : un petit calcul.'])
    + sig('<b>m</b> = rapport de transformation N₁/N₂ · <b>Z₂′</b> = impédance du secondaire ramenée au primaire (le prime = ramené)')))

# ------------------------------------------------------------------ 4. T vers Kapp
g = line(40, 110, 640, 110, GRIS, 3) + line(40, 330, 640, 330, GRIS, 3) + term(40, 110) + term(40, 330) + term(640, 110) + term(640, 330)
g += T(28, 226, 'V̄₁', 17, 'end') + T(652, 226, 'V̄₂′', 17, 'start')
g += T(340, 380, 'tout est ramené au primaire', 13, 'middle', 'q')
g += grp('1-3', '<rect x="88" y="98" width="64" height="24" rx="4" fill="#171a21" stroke="#ffa657" stroke-width="2"/>' + T(120, 90, 'R₁', 14, 'middle', fill='#ffa657'))
g += grp('2-3', '<rect x="178" y="98" width="64" height="24" rx="4" fill="#171a21" stroke="#6cb6ff" stroke-width="2"/>' + T(210, 90, 'jX₁', 14, 'middle', fill='#6cb6ff'))
g += grp('1-', '<rect x="418" y="98" width="64" height="24" rx="4" fill="#171a21" stroke="#ffa657" stroke-width="2"/>' + dyn(450, 90, "0=R₂′|4=Réq = R₁ + R₂′", 14, 'middle', '#ffa657', ''))
g += grp('2-', '<rect x="508" y="98" width="64" height="24" rx="4" fill="#171a21" stroke="#6cb6ff" stroke-width="2"/>' + dyn(560, 90, "0=jX₂′|4=jXéq = j(X₁ + X₂′)", 14, 'middle', '#6cb6ff', ''))
sh = (line(330, 110, 330, 150, COL['g']) + line(305, 150, 355, 150, COL['g']) + line(305, 150, 305, 190, COL['g']) + line(355, 150, 355, 190, COL['g'])
      + '<rect x="293" y="190" width="24" height="60" rx="4" fill="#171a21" stroke="#7ee787" stroke-width="2"/>'
      + '<rect x="343" y="190" width="24" height="60" rx="4" fill="#171a21" stroke="#7ee787" stroke-width="2"/>'
      + line(305, 250, 305, 290, COL['g']) + line(355, 250, 355, 290, COL['g']) + line(305, 290, 355, 290, COL['g']) + line(330, 290, 330, 330, COL['g'])
      + node(330, 110, COL['g']) + node(330, 330, COL['g']) + T(287, 225, 'Rfe', 14, 'end', fill=COL['g']) + T(373, 225, 'jXm', 14, 'start', fill=COL['g']))
g += '<g data-s="3" data-pos="3=0,0|4=-215,0">' + sh + '</g>'
right = (card('Le transformateur réel : quatre imperfections', '<p class="small">Chaque imperfection devient un élément du schéma. Les éléments du secondaire sont ramenés au primaire : R₂′ = m²R₂, X₂′ = m²X₂.</p>', 'b')
         + zone(320,
                card('Départ', '<p class="small">Une fois tout ramené, le transformateur idéal n\'est plus qu\'un fil. On ajoute les imperfections une à une.</p>', '', s='0-0'),
                card('Résistance des enroulements', '<p class="small">R₁ et R₂′ en série : elles produisent les <b>pertes cuivre</b> p<sub>cu</sub> = R I², qui varient avec le carré du courant.</p>', 'o', s='1-1'),
                card('Flux de fuite', '<p class="small">Une partie du flux ne traverse qu\'un seul enroulement : réactances de fuite X₁ et X₂′ en série. Elles causent la chute de tension en charge.</p>', 'b', s='2-2'),
                card('Branche magnétisante (le noyau)', '<p class="small"><b>Xm</b> : courant magnétisant I<sub>m</sub> qui crée le flux (μ fini). <b>Rfe</b> : pertes fer (hystérésis et Foucault), constantes. Ī₀ = Ī<sub>fe</sub> + Ī<sub>m</sub> : somme vectorielle.</p>', 'g', s='3-3'),
                card('Approximation de Kapp', '<p class="small">La série vaut quelques % de Z<sub>n</sub> ; la branche magnétisante est 20 à 200 fois plus grande. On la déplace aux bornes d\'entrée et on regroupe :</p>'
                     '<div class="formula sm">Réq = R₁ + R₂′ &nbsp; Xéq = X₁ + X₂′</div>', 'y', s='4-4'),
                mcq('Pourquoi a-t-on le droit de déplacer la branche magnétisante aux bornes d\'entrée ?',
                    ['le courant d\'excitation est faible : sa chute dans R₁ et X₁ est négligeable', 'parce que Rfe est nulle', 'parce que le transformateur est idéal', 'parce que la charge est résistive'], 0,
                    'Le courant à vide ne vaut que quelques % du courant nominal : la chute qu\'il crée dans l\'impédance série primaire est négligeable. C\'est toute l\'idée de Kapp.', 5)))
S.append(slide(5, 'Schéma en T et Kapp',
    head(CH, 'Du schéma en T au schéma simplifié de Kapp',
         'construire le modèle du transformateur réel élément par élément, puis le simplifier.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['On part du transformateur idéal ramené au primaire : un simple fil entre V̄₁ et V̄₂′.',
            'Les fils ont une résistance : R₁ au primaire, R₂′ au secondaire ramené. Ce sont les pertes cuivre.',
            'Les flux de fuite donnent les réactances X₁ et X₂′, aussi en série.',
            'Le noyau demande un courant magnétisant (Xm) et dissipe les pertes fer (Rfe) : branche en parallèle. C\'est le schéma en T.',
            'Kapp : la branche magnétisante glisse aux bornes d\'entrée, et la série se regroupe en Réq et Xéq.',
            'À toi.'])
    + sig('<b>Rfe</b> = résistance des pertes fer · <b>Xm</b> = réactance magnétisante · <b>Réq, Xéq</b> = résistance et réactance série équivalentes · <b>Z<sub>n</sub></b> = impédance nominale')))

# ------------------------------------------------------------------ 5. Essais


def kapp_mini(y0, lit_shunt, out_short, s_lit, titre, src_lab):
    """Petit schéma de Kapp entre y0 (fil du haut) et y0+130 (fil du bas)."""
    yb = y0 + 130
    base = (line(60, y0, 520, y0, GRIS, 2.5) + line(60, yb, 520, yb, GRIS, 2.5) + source(60, y0 + 65, src_lab, '#e3e6eb')
            + line(60, y0, 60, y0 + 47, GRIS, 2.5) + line(60, y0 + 83, 60, yb, GRIS, 2.5)
            + line(160, y0, 160, y0 + 30, GRIS) + line(140, y0 + 30, 180, y0 + 30, GRIS) + line(140, y0 + 100, 180, y0 + 100, GRIS)
            + line(160, y0 + 100, 160, yb, GRIS)
            + zv(140, y0 + 65, '', GRIS, h=50) + zv(180, y0 + 65, '', GRIS, h=50)
            + zh(310, y0, '', GRIS) + zh(420, y0, '', GRIS)
            + T(122, y0 + 70, 'Rfe', 13, 'end', 'q') + T(198, y0 + 70, 'jXm', 13, 'start', 'q') + T(310, y0 - 18, 'Réq', 13, 'middle', 'q') + T(420, y0 - 18, 'jXéq', 13, 'middle', 'q')
            + T(300, y0 - 34, titre, 15, 'middle', fill='#cfe3f7'))
    if out_short:
        base += line(520, y0, 520, yb, GRIS, 2.5)
    else:
        base += term(520, y0) + term(520, yb) + T(540, y0 + 70, 'ouvert', 13, 'start', 'q')
    if lit_shunt:
        lit = (line(160, y0, 160, y0 + 30, COL['g'], 3) + line(140, y0 + 30, 180, y0 + 30, COL['g'], 3) + line(140, y0 + 100, 180, y0 + 100, COL['g'], 3)
               + line(160, y0 + 100, 160, yb, COL['g'], 3) + zv(140, y0 + 65, '', COL['g'], h=50) + zv(180, y0 + 65, '', COL['g'], h=50)
               + '<path class="flowg" d="M60,%d H160 V%d M160,%d V%d H60"/>' % (y0, y0 + 30, y0 + 100, yb)
               + T(245, y0 + 75, 'le courant ne voit que la branche magnétisante', 13, 'start', fill='#d4f5dc'))
    else:
        lit = (line(520, y0, 520, yb, COL['o'], 3) + zh(310, y0, '', COL['o']) + zh(420, y0, '', COL['o'])
               + '<path class="flow" d="M60,%d H520 V%d H60"/>' % (y0, yb)
               + T(245, y0 + 75, 'le courant ne voit que la branche série', 13, 'start', fill='#ffd8b0'))
    return base + grp(s_lit, lit)


g = kapp_mini(50, True, False, '1-', 'Essai à vide : tension nominale, sortie ouverte', 'V₀')
g += kapp_mini(290, False, True, '2-', 'Essai en court-circuit : courant nominal, sortie en court-circuit', 'Vcc')
right = zone(460,
             card('Deux essais, deux moitiés du schéma', '<p class="small">Les paramètres ne se lisent pas sur la plaque. Chaque essai rend une partie du schéma négligeable et mesure l\'autre avec un voltmètre, un ampèremètre et un wattmètre.</p>', 'b', s='0-0'),
             card('Essai à vide (souvent côté BT, sous V<sub>n</sub>)', '<p class="small">Courant faible : chute série et pertes cuivre négligeables. P₀ = pertes fer.</p>'
                  '<div class="calc sm">cos φ₀ = P₀/(V₀I₀)<br>I<sub>fe</sub> = I₀ cos φ₀ &nbsp; I<sub>m</sub> = I₀ sin φ₀<br><b>Rfe = V₀/I<sub>fe</sub> = V₀²/P₀ &nbsp; Xm = V₀/I<sub>m</sub></b></div>'
                  '<p class="small">Valeurs vues du côté de l\'essai : × m² pour les ramener au primaire si l\'essai est fait côté BT.</p>', 'g', s='1-1'),
             card('Essai en court-circuit (souvent côté HT, I = I<sub>n</sub>)', '<p class="small">Tension réduite (quelques %) : flux faible, pertes fer négligeables. P<sub>cc</sub> = pertes cuivre nominales.</p>'
                  '<div class="calc sm"><b>Zéq = Vcc/Icc &nbsp; Réq = Pcc/Icc²</b><br><b>Xéq = √(Zéq² − Réq²)</b><br>u<sub>cc</sub> = Vcc/V<sub>n</sub> (3 à 6 % en distribution)</div>', 'o', s='2-2'),
             fill('Essai en court-circuit côté HT : Vcc = 660 V, Icc = 5 A, Pcc = 900 W. Calcule Zéq (Ω).', '132',
                  'Zéq = 660/5 = 132 Ω', 'Zéq = Vcc/Icc = 132 Ω. Ensuite Réq = 900/5² = 36 Ω et Xéq = √(132² − 36²) = 127.0 Ω. Vérifie aussi que Icc = I<sub>n</sub> : sinon P<sub>cc</sub> n\'est pas la perte cuivre nominale.', 3))
S.append(slide(3, 'Les deux essais',
    head(CH, 'Deux essais, quatre paramètres', 'savoir quel essai donne quels paramètres, et pourquoi chaque essai néglige une moitié du schéma.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['Le schéma de Kapp a quatre paramètres : Rfe et Xm (branche magnétisante), Réq et Xéq (branche série).',
            'À vide, sous tension nominale, la sortie est ouverte : le courant ne traverse que la branche magnétisante. On obtient Rfe et Xm.',
            'En court-circuit, sous tension réduite réglée pour avoir le courant nominal : le flux est faible, seule la série compte. On obtient Réq et Xéq.',
            'À toi : un calcul de court-circuit.'])
    + sig('<b>P₀, I₀, V₀</b> = mesures à vide · <b>Pcc, Icc, Vcc</b> = mesures en court-circuit · <b>u<sub>cc</sub></b> = tension de court-circuit relative')))

# ------------------------------------------------------------------ 6. Régulation et rendement
O = (50, 150)
B1 = (390, 150)
A = (B1[0] + 60 * 0.8, B1[1] + 60 * 0.6)
B = (A[0] + 120 * 0.6, A[1] - 120 * 0.8)
g = T(20, 20, 'Diagramme de Kapp (charge inductive, φ = 36.87°)', 14, 'start', fill='#cfe3f7')
g += arrow(O[0], O[1], B1[0], B1[1], 'c', 3) + T(250, 172, 'V̄₂′', 16, 'middle', fill=COL['c'])
x, y = pol(O[0], O[1], 150, -36.87)
g += arrow(O[0], O[1], x, y, 'o', 2.5) + T(x + 10, y + 16, 'Ī₂′', 15, 'start', fill=COL['o'])
g += grp('1-', arrow(B1[0], B1[1], A[0], A[1], 'o', 3) + T(A[0] - 50, A[1] + 14, 'Réq Ī₂′', 13, 'middle', fill=COL['o']))
g += grp('2-', arrow(A[0], A[1], B[0], B[1], 'v', 3) + T(B[0] + 12, B[1] + 50, 'jXéq Ī₂′', 13, 'start', fill=COL['v']))
g += grp('3-', arrow(O[0], O[1], B[0], B[1], 'g', 3.5) + T(270, 102, 'V̄₁', 17, 'middle', fill=COL['g']))
g += grp('4-', line(B[0], B[1], B[0], 150, '#f2cc60', 1.5, ' stroke-dasharray="5 4"') + line(B1[0], 168, B[0], 168, '#f2cc60', 2)
         + T(470, 222, 'ΔV ≈ (Réq cos φ + Xéq sin φ) I₂′', 13, 'middle', 'mono', '#f6e3a8'))
f = mapper(70, 270, 560, 140, 0, 1.3, 0.8, 1.0)
eff = axes(70, 270, 560, 140, 'x = S/Sn', 'η', [(0.5, '0.5'), (1.0, '1')], [(0.8, '0.80'), (0.9, '0.90'), (1.0, '1.00')], f)
eff += curve(f, lambda xx: 100 * xx / (100 * xx + 1 + 3.2 * xx * xx), 0.05, 1.3, color='g')
xo = math.sqrt(1 / 3.2)
px, py = f(xo, 100 * xo / (100 * xo + 2))
eff += line(px, py, px, 410, '#f2cc60', 1.5, ' stroke-dasharray="5 4"') + node(px, py, '#f2cc60', 5) + T(px + 8, py - 10, 'maximum : p_cu = p_fer', 13, 'start', fill='#f6e3a8')
g += grp('5-', eff)
right = zone(460,
             card('V̄₁ = V̄₂′ + (Réq + jXéq) Ī₂′', '<p class="small">On part de ce qu\'on connaît au secondaire (tension et charge), on ramène au primaire, puis on remonte le schéma : chute résistive <b>en phase</b> avec le courant, chute réactive <b>en quadrature</b>.</p>', 'b', s='0-3'),
             card('Régulation', '<div class="calc sm">ε = (V₂,vide − V₂,charge)/V₂,charge<br><b>ε ≈ (Réq cos φ + Xéq sin φ) I₂′ / V₁n</b></div>'
                  '<p class="small">sin φ &gt; 0 pour une charge AR (inductive), &lt; 0 pour AV (capacitive) : ε peut devenir négative, la tension remonte.</p>', 'y', s='4-4'),
             card('Rendement', '<div class="calc sm">η = P / (P + p<sub>fer</sub> + x² P<sub>cc</sub>)<br><b>x<sub>opt</sub> = √(p<sub>fer</sub>/P<sub>cc</sub>)</b></div>'
                  '<p class="small">Pertes fer constantes, pertes cuivre en x². Le maximum est atteint quand elles sont égales, souvent bien avant la charge nominale. La courbe est très plate.</p>', 'g', s='5-5'),
             mcq('Pertes fer 400 W, pertes cuivre nominales 1 600 W. À quel taux de charge le rendement est-il maximal ?',
                 ['50 %', '25 %', '100 %', '80 %'], 0, 'x<sub>opt</sub> = √(400/1 600) = 0.5 : à 50 % de la charge, p<sub>cu</sub> = 0.25 × 1 600 = 400 W = p<sub>fer</sub>.', 6))
S.append(slide(6, 'Régulation et rendement',
    head(CH, 'En charge : régulation de tension et rendement', 'construire le diagramme de Kapp et situer le rendement maximal.')
    + '<div class="content">' + split(svg(680, 460, g), right) + '</div>'
    + caps(['On place la tension secondaire ramenée V̄₂′ (référence) et le courant Ī₂′, en retard de φ (charge inductive).',
            'On ajoute la chute résistive Réq Ī₂′, parallèle au courant.',
            'Puis la chute réactive jXéq Ī₂′, en avance de 90° sur le courant.',
            'La somme donne V̄₁ : il faut plus de tension au primaire pour tenir V₂ en charge.',
            'La projection des deux chutes sur V̄₂′ donne la formule approchée de la régulation.',
            'Le rendement en fonction du taux de charge : maximal là où les pertes cuivre égalent les pertes fer.',
            'À toi.'])
    + sig('<b>ε</b> = régulation de tension · <b>AR / AV</b> = facteur de puissance arrière (inductif) / avant (capacitif) · <b>x</b> = taux de charge S/S<sub>n</sub> · <b>η</b> = rendement')))

# ------------------------------------------------------------------ 7. Lexique
S.append(lexique([('AR, AV', 'arrière (inductif, Q &gt; 0), avant (capacitif, Q &lt; 0)'), ('B, H', 'induction (T), excitation (A/m)'),
                  ('ε', 'régulation de tension'), ('f.m.m.', 'force magnétomotrice ℱ = N I'), ('HT, BT', 'haute tension, basse tension'),
                  ('m', 'rapport de transformation N₁/N₂'), ('μ<sub>r</sub>', 'perméabilité relative'), ('p<sub>cu</sub>, p<sub>fer</sub>', 'pertes cuivre, pertes fer'),
                  ('ℛ', 'réluctance ℓ/(μ<sub>0</sub>μ<sub>r</sub>S)'), ('Rfe, Xm', 'résistance des pertes fer, réactance magnétisante'),
                  ('Réq, Xéq, Zéq', 'impédance série équivalente (Kapp)'), ('u<sub>cc</sub>', 'tension de court-circuit relative Vcc/V<sub>n</sub>'),
                  ('x', 'taux de charge S/S<sub>n</sub>'), ('Z<sub>n</sub>', 'impédance nominale V<sub>n</sub>²/S<sub>n</sub>')]))

deck('diaporama_ch3_transformateur_monophase.html', 'ELE3400 – Diaporama ch. 3 : transformateur monophasé', CH, S)
