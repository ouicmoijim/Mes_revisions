"""Contenu du cahier d'examen formatif : énoncé et corrigé du prof (recopiés), commentaires ajoutés (lignes « // »)."""


def contenu(g):
    N, PH, ANG, TXT, CH, JU = (g[k] for k in ('N', 'PH', 'ANG', 'TXT', 'CH', 'JU'))
    P, Q = g['probleme'], g['question']
    o = ''
    # ================================================================= P1
    o += P(1, 'Atelier alimenté par une ligne et un banc de transformateurs', 'Ch. 4 et 8 · Circuits triphasés et transformateurs triphasés', 25, 35, [
        "Un atelier est alimenté par le réseau à travers une ligne triphasée, puis par un banc de trois transformateurs monophasés identiques (Figure P1). Les enroulements HT du banc sont couplés en triangle et les enroulements BT en étoile (banc Dy). Le banc est supposé idéal pour le passage des tensions, des courants et des puissances ; ses pertes ne servent qu’au calcul de son rendement (P1.e).",
        "L’atelier comprend trois charges triphasées équilibrées raccordées à la barre BT. La tension de ligne de cette barre est maintenue à sa valeur assignée."],
        'alimentation de l’atelier (schéma unifilaire).', [
        r"Chaque unité : 2 400 V/347 V, 25 kVA, 60 Hz ; pertes par unité : $P_0$ = 120 W à vide et $P_\r{cc}$ = 420 W en charge au courant assigné",
        r"Ligne d’alimentation HT : $\b{Z}_\ell = 4 + j5$ Ω par phase",
        r"Charge en étoile : $\b{Z}_Y = 16 + j12$ Ω par phase ; charge en triangle : $\b{Z}_\Delta = 30 - j40$ Ω par phase",
        "Moteur : 25 kVA absorbés, FP = 0.80 AR"], [
        ("Tensions HT et BT, rapports $m$ et $m_g$, puissance du banc.", 4), ("Puissances $P$ et $Q$ de chacune des trois charges.", 5),
        ("Bilan de l’atelier, FP et taux de charge du banc.", 4), ("Courants de ligne BT et HT, courants d’enroulement.", 4),
        ("Pertes et rendement du banc.", 3), ("Ligne et tension de la source (méthode de Boucherot).", 5)])
    o += Q('P1.a', 4, "Déterminer les tensions de ligne assignées du banc côté HT et côté BT et la tension aux bornes d’un enroulement de chaque côté. Calculer le rapport de transformation par colonne $m$, le rapport global $m_g$ et la puissance assignée $S_n$ du banc.",
           [N('$V_{L1}$', 2400, 'V', .5), N('$V_{L2}$', 601.022, 'V', .75), N('$V_1$', 2400, 'V', .5), N('$V_2$', 347, 'V', .5), N('$m$', 6.916, '', .5), N('$m_g$', 3.993, '', .75), N('$S_n$', 75, 'kVA', .5)],
           "section 4, « Transformateurs triphasés » : (8.1) à (8.3) et tableau des couplages.", [
        ["Côté HT, le triangle place chaque enroulement entre deux lignes : il supporte la tension de ligne. Côté BT, l’étoile place chaque enroulement entre une ligne et le neutre.",
         r"$$V_{L1} = V_1 = 2400\u{V}", r"$$V_2 = 347\u{V} \quad V_{L2} = \sqrt{3}V_2 = \sqrt{3}\times 347 = 601.022\u{V}",
         r"//La plaque « 2 400 V/347 V » donne les tensions des **enroulements**, pas celles des lignes. C’est le couplage qui fait le lien : triangle, $V_L = V$ ; étoile, $V_L = \sqrt{3}V$."],
        [r"$$m = \frac{V_1}{V_2} = \frac{2400}{347} = 6.916", r"$$m_g = \frac{V_{L1}}{V_{L2}} = \frac{2400}{601.022} = 3.993 = \frac{m}{\sqrt{3}}",
         r"Le rapport par colonne est le rapport des spires d’une unité ; le rapport global est celui des tensions de ligne. Pour un couplage Dy, $m_g = \frac{m}{\sqrt{3}}$.",
         "//Ne confonds pas les deux par la suite : $m$ s’applique entre deux enroulements d’une même colonne, $m_g$ entre deux grandeurs de ligne."],
        [r"$$S_n = 3\times 25 = 75\u{kVA}", "//Les 25 kVA sont par unité. Le couplage ne change rien à la puissance du banc : c’est toujours trois fois celle d’une unité."]],
        "$V_{L1}$ = 2400 V ; $V_{L2}$ = 601.022 V ; $V_1$ = 2400 V ; $V_2$ = 347 V ; $m$ = 6.916 ; $m_g$ = 3.993 ; $S_n$ = 75 kVA.")
    o += Q('P1.b', 5, "Calculer les puissances active et réactive absorbées par chacune des trois charges de l’atelier, en respectant le signe de la puissance réactive.",
           [N('$P_Y$', 14.449, 'kW', .75), N('$Q_Y$', 10.837, 'kvar', .75), N(r'$P_\Delta$', 13.004, 'kW', 1), N(r'$Q_\Delta$', -17.339, 'kvar', 1), N('$P_m$', 20, 'kW', .75), N('$Q_m$', 15, 'kvar', .75)],
           "section 1, « Tensions et courants de ligne et de phase » (4.12), (4.15) et « Puissances » (4.23).", [
        ["**Charge en étoile.** Chaque impédance est sous la tension de phase BT.",
         r"$$|\b{Z}_Y| = \sqrt{16^2+12^2} = 20\u{Ω} \quad I_Y = \frac{347}{20} = 17.350\u{A}",
         r"$$P_Y = 3R_YI_Y^2 = 3\times 16\times 17.350^2 = 14.449\u{kW} \quad Q_Y = 3X_YI_Y^2 = 10.837\u{kvar}",
         r"//Avec $P = 3RI^2$ et $Q = 3XI^2$, le courant est celui qui traverse **l’impédance** (courant de phase). La partie réelle de $\b{Z}$ donne $P$, la partie imaginaire donne $Q$."],
        ["**Charge en triangle.** Chaque impédance est sous la tension de ligne BT.",
         r"$$|\b{Z}_\Delta| = \sqrt{30^2+40^2} = 50\u{Ω} \quad I_\r{ph} = \frac{601.022}{50} = 12.020\u{A}",
         r"$$P_\Delta = 3\times 30\times 12.020^2 = 13.004\u{kW} \quad Q_\Delta = 3\times(-40)\times 12.020^2 = -17.339\u{kvar}",
         "//Deux erreurs classiques ici : mettre 347 V sur une impédance en triangle (les puissances sortent trois fois trop petites) et perdre le signe moins de $-j40$."],
        ["**Moteur.** Le facteur de puissance arrière donne une puissance réactive positive.",
         r"$$P_m = 25\times 0.80 = 20.000\u{kW} \quad Q_m = \sqrt{25^2-20^2} = +15.000\u{kvar}",
         "La charge en triangle est capacitive : sa puissance réactive est négative.",
         r"//La racine donne toujours une valeur positive : c’est à toi de choisir le signe. AR : $Q \gt 0$ ; AV : $Q \lt 0$."]],
        r"$P_Y$ = 14.449 kW, $Q_Y$ = 10.837 kvar ; $P_\Delta$ = 13.004 kW, $Q_\Delta$ = −17.339 kvar ; $P_m$ = 20.000 kW, $Q_m$ = 15.000 kvar.")
    o += Q('P1.c', 4, r"Établir le bilan de l’atelier : $P$, $Q$, $S$ et facteur de puissance (préciser AR ou AV). Calculer le taux de charge $\beta$ du banc. Le banc est-il suffisant ? Justifier.",
           [N('$P$', 47.453, 'kW', .5), N('$Q$', 8.498, 'kvar', .5), N('$S$', 48.208, 'kVA', .5), N('FP', .984, '', .75, .0015), CH('Sens', ['AR', 'AV'], 'AR', .25),
            N(r'$\beta$', .643, '', .75, .0035), CH('Banc suffisant', ['oui', 'non'], 'oui', .25), JU('Justification donnée', .5)],
           "section 1, « Puissances » (4.24) et (4.25) ; section 4, taux de charge (8.7).", [
        [r"$$P = 14.449 + 13.004 + 20.000 = 47.453\u{kW}", r"$$Q = 10.837 - 17.339 + 15.000 = 8.498\u{kvar}",
         "//C’est la méthode de Boucherot : on additionne les $P$ entre elles et les $Q$ entre elles, avec leur signe. On n’additionne **jamais** les $S$."],
        [r"$$S = \sqrt{P^2+Q^2} = 48.208\u{kVA} \quad \r{FP} = \frac{P}{S} = 0.984\u{AR}", r"$$\beta = \frac{S}{S_n} = \frac{48.208}{75} = 0.643",
         r"//$\beta$ se calcule avec $S$, pas avec $P$ : c’est le courant, donc la puissance apparente, qui échauffe les enroulements."],
        [r"$Q \gt 0$ : l’atelier est globalement inductif, d’où un facteur de puissance arrière. Le banc travaille à 64.3 % de sa puissance assignée ($\beta \lt 1$) : il est suffisant.",
         r"//« Justifier » demande une phrase. « $\beta = 0.643 \lt 1$, donc le banc est suffisant » suffit."]],
        r"$P$ = 47.453 kW ; $Q$ = 8.498 kvar ; $S$ = 48.208 kVA ; FP = 0.984 AR ; $\beta$ = 0.643, banc suffisant.")
    o += Q('P1.d', 4, "Calculer le courant de ligne côté BT $I_{L2}$ et le courant de ligne côté HT $I_{L1}$, puis le courant qui parcourt un enroulement HT et un enroulement BT du banc.",
           [N('$I_{L2}$', 46.309, 'A', 1), N('$I_{L1}$', 11.597, 'A', 1), N('Enroulement HT, $I_1$', 6.696, 'A', 1), N('Enroulement BT, $I_2$', 46.309, 'A', 1)],
           "section 4 : (8.3), (8.6) et règle des courants d’enroulement.", [
        [r"$$I_{L2} = \frac{S}{\sqrt{3}V_{L2}} = \frac{48208.149}{\sqrt{3}\times 601.022} = 46.309\u{A}", r"$$I_{L1} = \frac{I_{L2}}{m_g} = \frac{46.309}{3.993} = 11.597\u{A}",
         "//Le courant est le plus petit du côté où la tension est la plus grande : $I_{L1}$ doit être inférieur à $I_{L2}$. On prend le $S$ réel de l’atelier (48.208 kVA), pas $S_n$ = 75 kVA."],
        [r"Un enroulement en étoile porte le courant de ligne ; un enroulement en triangle porte le courant de ligne divisé par $\sqrt{3}$.",
         r"$$I_2 = I_{L2} = 46.309\u{A} \quad I_1 = \frac{I_{L1}}{\sqrt{3}} = 6.696\u{A}",
         r"//C’est la règle des tensions à l’envers : en triangle, la tension passe telle quelle et le courant est divisé par $\sqrt{3}$ ; en étoile, c’est le contraire."],
        [r"Vérification par les ampères-tours d’une colonne : $m I_1 = 6.916 \times 6.696$ = 46.309 A = $I_2$.", r"Autre contrôle : $I_1 = \frac{S}{3V_1} = \frac{48208.149}{7200}$ = 6.696 A.",
         r"//Ce contrôle prend dix secondes et détecte un $\sqrt{3}$ oublié ou en trop."]],
        "$I_{L2}$ = 46.309 A ; $I_{L1}$ = 11.597 A ; enroulement BT : 46.309 A ; enroulement HT : 6.696 A.")
    o += Q('P1.e', 3, r"Calculer les pertes $p_t$ du banc et son rendement $\eta$ dans ces conditions.",
           [N('$p_t$', 880.582, 'W', 1.5), N(r'$\eta$', 98.178, '%', 1.5, .03)],
           "section 4, « Le transformateur dans une installation » : (8.7).", [
        [r"$$P_0 = 3\times 120 = 360\u{W} \quad P_\r{cc} = 3\times 420 = 1260\u{W}", "//Les pertes sont données **par unité** : il faut multiplier par 3."],
        [r"$$p_t = P_0 + \beta^2P_\r{cc} = 360 + 0.643^2\times 1260 = 880.582\u{W}",
         r"Les pertes en charge varient comme le carré du courant, donc comme $\beta^2$ ; les pertes à vide restent presque constantes sous tension assignée.",
         r"//Le carré porte sur $\beta$ seulement, et seules les pertes en charge sont pondérées. Avec 0.643 arrondi, tu obtiens 880.946 W : l’écart avec 880.582 W vient uniquement de l’arrondi."],
        [r"$$\eta = \frac{P}{P+p_t} = \frac{47453.252}{47453.252+880.582} = 98.178%",
         "//Le rendement compare des puissances **actives** : $P$, jamais $S$. Attention aux unités : tout en watts."]],
        r"$p_t$ = 880.582 W ; $\eta$ = 98.178 %.")
    o += Q('P1.f', 5, r"Calculer les puissances active et réactive absorbées par la ligne, puis la tension de ligne $V_\r{Ls}$ que doit fournir le réseau pour maintenir la tension assignée à la barre de l’atelier. Le banc est supposé idéal pour ce calcul.",
           [N(r'$P_\ell$', 1613.907, 'W', 1), N(r'$Q_\ell$', 2017.383, 'var', 1), N('$P_s$', 49.067, 'kW', .5), N('$Q_s$', 10.515, 'kvar', .5), N(r'$V_\r{Ls}$', 2498.229, 'V', 2)],
           r"section 4 : (8.8) et (8.9) ; section 1, pertes de ligne $3R_\ell I_L^2$.", [
        ["La ligne est côté HT : elle est parcourue par $I_{L1}$, et non par $I_{L2}$.",
         r"$$P_\ell = 3R_\ell I_{L1}^2 = 3\times 4\times 11.597^2 = 1613.907\u{W} \quad Q_\ell = 3X_\ell I_{L1}^2 = 2017.383\u{var}",
         "//Avant de calculer, repère sur le schéma unifilaire où se trouve la ligne : avant le banc, donc côté HT."],
        [r"$$P_s = P + P_\ell = 47.453 + 1.614 = 49.067\u{kW}", r"$$Q_s = Q + Q_\ell = 8.498 + 2.017 = 10.515\u{kvar}", r"$$S_s = \sqrt{P_s^2+Q_s^2} = 50.181\u{kVA}",
         "//Le banc est supposé idéal : ses 880 W de pertes (P1.e) ne s’ajoutent **pas** ici. C’est écrit dans l’énoncé."],
        [r"$$V_\r{Ls} = \frac{S_s}{\sqrt{3}I_{L1}} = \frac{50181.247}{\sqrt{3}\times 11.597} = 2498.229\u{V}",
         r"La source doit fournir 4.09 % de plus que la tension assignée HT. Le même résultat s’obtient par les phaseurs de l’étoile équivalente HT : $\b{V}_s = \b{V}_\r{ph} + \b{Z}_\ell\b{I}_{L1}$. Piège : utiliser $I_{L2}$ dans la ligne HT multiplierait les pertes de ligne par $m_g^2 \approx 15.9$.",
         "//Le courant est le même aux deux bouts de la ligne ; c’est pour cela qu’on divise $S_s$ par le même $I_{L1}$. Contrôle rapide : la source doit être un peu au-dessus de 2400 V."]],
        r"$P_\ell$ = 1613.907 W ; $Q_\ell$ = 2017.383 var ; $P_s$ = 49.067 kW ; $Q_s$ = 10.515 kvar ; $V_\r{Ls}$ = 2498.229 V.")

    # ================================================================= P2
    o += P(2, 'Charge déséquilibrée et rupture du neutre', 'Ch. 5 · Circuits triphasés déséquilibrés', 20, 25, [
        "Une source triphasée équilibrée, couplée en étoile et de séquence directe, alimente une charge déséquilibrée couplée en étoile (Figure P2). Le neutre n de la charge est relié au neutre N de la source par un conducteur de neutre d’impédance négligeable, muni d’un interrupteur K. Les impédances des lignes sont négligeables."],
        'charge en étoile à quatre fils ; K ouvert simule la rupture du neutre.', [
        r"Tensions de phase de la source : $\b{V}_a = 120\angle 0°$ V, $\b{V}_b = 120\angle -120°$ V, $\b{V}_c = 120\angle 120°$ V",
        r"Charge : $\b{Z}_a = 10$ Ω, $\b{Z}_b = 8 + j6$ Ω, $\b{Z}_c = 6 - j8$ Ω ; opérateur $a = 1\angle 120°$"], [
        ("K fermé : courants de ligne et courant de neutre.", 5), ("K fermé : composantes symétriques des courants.", 5),
        ("K ouvert : déplacement du neutre (Millman) et tensions de la charge.", 6), ("Puissances dans les deux cas et commentaire.", 4)])
    o += Q('P2.a', 5, r"L’interrupteur K est fermé. Déterminer les courants de ligne $\b{I}_a$, $\b{I}_b$, $\b{I}_c$ et le courant de neutre $\b{I}_N$, sous forme polaire.",
           [PH(r'$\b{I}_a$', 12, 0, 'A', 1), PH(r'$\b{I}_b$', 12, -156.870, 'A', 1), PH(r'$\b{I}_c$', 12, 173.130, 'A', 1), PH(r'$\b{I}_N$', 11.430, -163.331, 'A', 2)],
           "section 2, « Charge en étoile » : (5.3) et (5.4).", [
        ["Avec le neutre raccordé, chaque phase de la charge reçoit la tension de phase de la source.", r"$$\b{I}_a = \frac{120\angle 0°}{10\angle 0°} = 12.000\angle 0.000°\u{A}",
         r"//K fermé relie n à N : $\b{V}_\r{nN} = 0$, donc chaque phase se calcule séparément, comme un circuit monophasé."],
        [r"$$\b{I}_b = \frac{120\angle -120°}{10\angle 36.870°} = 12.000\angle -156.870°\u{A}", r"$$\b{I}_c = \frac{120\angle 120°}{10\angle -53.130°} = 12.000\angle 173.130°\u{A}",
         r"//Diviser des phaseurs : on divise les modules et on **soustrait** les angles. Pour $\b{I}_c$ : 120 − (−53.130) = 173.130°."],
        [r"$$\b{I}_N = \b{I}_a + \b{I}_b + \b{I}_c = 12.000 + (-11.035 - j4.714) + (-11.914 + j1.435)", r"$$\b{I}_N = -10.949 - j3.278 = 11.430\angle -163.331°\u{A}",
         "Les trois courants ont le même module (les trois impédances valent 10 Ω en module), mais leurs angles diffèrent : le courant de neutre n’est pas nul.",
         "//L’addition se fait en forme rectangulaire. Au retour en polaire, les deux parties sont négatives (3e quadrant) : la touche arctan seule donne 16.669°, il faut retrancher 180°."]],
        r"$\b{I}_a$ = 12.000∠0° A ; $\b{I}_b$ = 12.000∠−156.870° A ; $\b{I}_c$ = 12.000∠173.130° A ; $\b{I}_N$ = 11.430∠−163.331° A.")
    o += Q('P2.b', 5, r"K fermé. Calculer les composantes symétriques $\b{I}_0$, $\b{I}_1$ et $\b{I}_2$ des courants de ligne. Vérifier que $\b{I}_N = 3\b{I}_0$.",
           [PH(r'$\b{I}_0$', 3.810, -163.331, 'A', 1), PH(r'$\b{I}_1$', 9.633, 4.764, 'A', 1.5), PH(r'$\b{I}_2$', 6.057, 2.771, 'A', 1.5), JU(r'Vérification $\b{I}_N = 3\b{I}_0$ faite', 1)],
           r"section 2, « Composantes symétriques » et $\b{I}_N = 3\b{I}_0$ (5.26).", [
        [r"$$\b{I}_0 = \frac{\b{I}_a+\b{I}_b+\b{I}_c}{3} = \frac{\b{I}_N}{3} = 3.810\angle -163.331°\u{A}", r"//La somme est déjà faite en P2.a : divise simplement $\b{I}_N$ par 3, l’angle ne change pas."],
        [r"Pour $\b{I}_1$, on tourne $\b{I}_b$ de +120° et $\b{I}_c$ de +240° :", r"$$a\b{I}_b = 12\angle -36.870° = 9.600 - j7.200 \quad a^2\b{I}_c = 12\angle 53.130° = 7.200 + j9.600",
         r"$$\b{I}_1 = \frac{12+(9.600-j7.200)+(7.200+j9.600)}{3} = 9.600 + j0.800 = 9.633\angle 4.764°\u{A}",
         "//Multiplier par $a$ ajoute 120° à l’angle ; multiplier par $a^2$ ajoute 240° (ou retranche 120°). Le module ne bouge pas."],
        [r"$$a^2\b{I}_b = 12\angle 83.130° = 1.435 + j11.914 \quad a\b{I}_c = 12\angle -66.870° = 4.714 - j11.035",
         r"$$\b{I}_2 = \frac{12+(1.435+j11.914)+(4.714-j11.035)}{3} = 6.050 + j0.293 = 6.057\angle 2.771°\u{A}",
         "//Moyen de ne pas inverser : directe (1) = $a$ sur b, $a^2$ sur c ; inverse (2) = l’ordre contraire."],
        [r"$$3\b{I}_0 = 11.430\angle -163.331°\u{A} = \b{I}_N", r"Contrôle : $\b{I}_0 + \b{I}_1 + \b{I}_2$ = 12.000 + j0.000 A = $\b{I}_a$.",
         r"//La vérification est demandée dans l’énoncé : écris-la, même en une ligne. Le contrôle avec $\b{I}_a$ valide les trois composantes d’un coup."]],
        r"$\b{I}_0$ = 3.810∠−163.331° A ; $\b{I}_1$ = 9.633∠4.764° A ; $\b{I}_2$ = 6.057∠2.771° A ; $3\b{I}_0 = \b{I}_N$ vérifié.")
    o += Q('P2.c', 6, r"Le conducteur de neutre se rompt (K ouvert). Calculer la tension $\b{V}_\r{nN}$ du point neutre de la charge par le théorème de Millman, puis les tensions $\b{V}_\r{an}$, $\b{V}_\r{bn}$ et $\b{V}_\r{cn}$ aux bornes des trois phases de la charge.",
           [PH(r'$\b{V}_\r{nN}$', 47.458, -168.095, 'V', 3), PH(r'$\b{V}_\r{an}$', 166.725, 3.366, 'V', 1), PH(r'$\b{V}_\r{bn}$', 95.105, -98.199, 'V', 1), PH(r'$\b{V}_\r{cn}$', 114.519, 96.801, 'V', 1)],
           "section 2, « Charge en étoile » : (5.6) et (5.7).", [
        [r"$$\b{Y}_a = 0.100\u{S} \quad \b{Y}_b = \frac{1}{8+j6} = 0.080 - j0.060\u{S} \quad \b{Y}_c = \frac{1}{6-j8} = 0.060 + j0.080\u{S}",
         "//L’inverse d’une impédance inductive a une partie imaginaire négative, et inversement. Vérifie que le signe a bien changé."],
        [r"$$\b{V}_a\b{Y}_a + \b{V}_b\b{Y}_b + \b{V}_c\b{Y}_c = -10.949 - j3.278 = 11.430\angle -163.331°\u{A}", r"$$\b{Y}_a + \b{Y}_b + \b{Y}_c = 0.240 + j0.020 = 0.2408\angle 4.764°\u{S}",
         r"$$\b{V}_\r{nN} = \frac{11.430\angle -163.331°}{0.2408\angle 4.764°} = 47.458\angle -168.095°\u{V} = -46.438 - j9.790\u{V}",
         r"//Raccourci : le numérateur est $\b{I}_N$ de P2.a, inutile de le recalculer. Le conducteur de neutre est coupé, il n’y a donc pas de $\b{Y}_N$ au dénominateur."],
        [r"$$\b{V}_\r{an} = \b{V}_a - \b{V}_\r{nN} = 166.438 + j9.790 = 166.725\angle 3.366°\u{V}", r"$$\b{V}_\r{bn} = \b{V}_b - \b{V}_\r{nN} = -13.562 - j94.133 = 95.105\angle -98.199°\u{V}",
         r"$$\b{V}_\r{cn} = \b{V}_c - \b{V}_\r{nN} = -13.562 + j113.713 = 114.519\angle 96.801°\u{V}",
         r"//On **soustrait** $\b{V}_\r{nN}$. Comme sa partie réelle est négative, la phase a voit sa tension augmenter : 120 + 46.438."],
        [r"Remarque : le numérateur de Millman est égal au courant de neutre de P2.a. Contrôle : les courants $\frac{\b{V}_\r{kn}}{\b{Z}_k}$ ont une somme nulle, comme l’exige un montage à trois fils."]],
        r"$\b{V}_\r{nN}$ = 47.458∠−168.095° V ; $\b{V}_\r{an}$ = 166.725∠3.366° V ; $\b{V}_\r{bn}$ = 95.105∠−98.199° V ; $\b{V}_\r{cn}$ = 114.519∠96.801° V.")
    o += Q('P2.d', 4, "Calculer les puissances active $P$ et réactive $Q$ absorbées par la charge, K fermé puis K ouvert. Quelle phase est la plus exposée lorsque le neutre est rompu ? Justifier.",
           [N('K fermé : $P$', 3456, 'W', .75), N('$Q$', -288, 'var', .75), N('K ouvert : $P$', 4290.207, 'W', .75), N('$Q$', -506.483, 'var', .75), CH('Phase la plus exposée', ['a', 'b', 'c'], 'a', .5), JU('Justification donnée', .5)],
           "section 2, « Puissances et mesure » : relations de puissance et (5.13).", [
        ["**K fermé** (courants de P2.a, 12 A dans chaque phase) :", r"$$P = 10\times 12^2 + 8\times 12^2 + 6\times 12^2 = 1440 + 1152 + 864 = 3456.000\u{W}",
         r"$$Q = 0 + 6\times 12^2 - 8\times 12^2 = 864 - 1152 = -288.000\u{var}", r"//Charge déséquilibrée : pas de formule en $3VI$ ni en $\sqrt{3}V_LI_L$. On additionne $RI^2$ et $XI^2$ phase par phase."],
        [r"**K ouvert** : $I_a = \frac{V_\r{an}}{10}$ = 16.673 A, $I_b = \frac{V_\r{bn}}{10}$ = 9.510 A, $I_c = \frac{V_\r{cn}}{10}$ = 11.452 A.",
         r"$$P = 10\times 16.673^2 + 8\times 9.510^2 + 6\times 11.452^2 = 2779.734 + 723.591 + 786.882 = 4290.207\u{W}",
         r"$$Q = 6\times 9.510^2 - 8\times 11.452^2 = 542.693 - 1049.176 = -506.483\u{var}",
         "//On divise par 10 parce que les trois impédances ont un module de 10 Ω. Ici, seuls les modules comptent : les angles de P2.c ne servent pas."],
        [r"La phase a est la plus exposée : sa tension passe de 120 V à 166.7 V (+39 %) et sa puissance de 1440 W à 2780 W. Les phases b et c sont sous-alimentées (95.1 V et 114.5 V). Dans cet exemple, la rupture du neutre est dangereuse pour les appareils de la phase a. C’est le calcul de $\b{V}_\r{nN}$, qui dépend des trois admittances, qui le montre, et non une règle fondée sur la seule résistance.",
         "//Pour la justification, donne le chiffre : « 166.7 V au lieu de 120 V, soit +39 % ». Compare toujours à la tension normale de 120 V."]],
        "K fermé : $P$ = 3456.000 W, $Q$ = −288.000 var ; K ouvert : $P$ = 4290.207 W, $Q$ = −506.483 var ; phase a en surtension.")

    # ================================================================= P3
    o += P(3, 'Transformateur monophasé d’un poste de distribution', 'Ch. 3 · Transformateur monophasé', 20, 25, [
        "Un transformateur monophasé alimente un petit bâtiment commercial. Pour le caractériser, on a réalisé l’essai à vide côté basse tension et l’essai en court-circuit côté haute tension. On utilise ensuite le schéma équivalent simplifié de Kapp de la Figure P3, dont les paramètres sont ramenés au primaire (HT)."],
        'schéma équivalent simplifié (Kapp) ramené au primaire.', [
        "Plaque : 50 kVA, 7 200 V/240 V, 60 Hz", "Essai à vide (côté BT, HT ouvert) : $V_0$ = 240 V, $I_0$ = 4.1 A, $P_0$ = 310 W",
        r"Essai en court-circuit (côté HT, BT en court-circuit) : $V_\r{cc}$ = 252 V, $I_\r{cc}$ = 6.944 A, $P_\r{cc}$ = 720 W", "Charge du bâtiment : 40 kVA, FP = 0.80 AR, sous $V_2$ = 240 V"], [
        ("Rapport $m$ et courants nominaux.", 3), (r"Essai à vide : $R_\r{fe}$ et $X_m$, côté BT puis ramenés au primaire.", 5),
        (r"Essai en court-circuit : $Z_\r{éq}$, $R_\r{éq}$, $X_\r{éq}$ et $u_\r{cc}$.", 4), ("Tension primaire et régulation en charge.", 4), ("Rendement en charge et rendement maximal.", 4)])
    o += Q('P3.a', 3, "Calculer le rapport de transformation $m$ et les courants nominaux $I_{1n}$ et $I_{2n}$. L’essai en court-circuit a-t-il été réalisé au courant nominal ?",
           [N('$m$', 30, '', .75), N('$I_{1n}$', 6.944, 'A', .75), N('$I_{2n}$', 208.333, 'A', .75), CH('Essai au courant nominal', ['oui', 'non'], 'oui', .75)],
           "section 5, « Transformateur idéal et ramènement » : (3.18) et (3.19).", [
        [r"$$m = \frac{V_{1n}}{V_{2n}} = \frac{7200}{240} = 30.000", r"$$I_{1n} = \frac{S_n}{V_{1n}} = \frac{50~000}{7200} = 6.944\u{A} \quad I_{2n} = \frac{S_n}{V_{2n}} = \frac{50~000}{240} = 208.333\u{A}",
         r"//Transformateur **monophasé** : pas de $\sqrt{3}$ dans $S = VI$."],
        [r"$I_\r{cc}$ = 6.944 A = $I_{1n}$ : l’essai en court-circuit a bien été réalisé au courant nominal, côté HT. Contrôle : $I_{2n} = m I_{1n} = 30 \times 6.944$ = 208.333 A.",
         r"//On compare à $I_{1n}$, parce que l’essai est fait côté HT. Conséquence utile pour P3.e : $P_\r{cc}$ = 720 W représente les pertes cuivre à pleine charge."]],
        "$m$ = 30.000 ; $I_{1n}$ = 6.944 A ; $I_{2n}$ = 208.333 A ; essai au courant nominal.")
    o += Q('P3.b', 5, r"À partir de l’essai à vide, calculer le facteur de puissance à vide, les courants $I_\r{fe}$ et $I_m$, puis $R_\r{fe}$ et $X_m$ vus du côté BT. Ramener ces deux paramètres au primaire.",
           [N(r'$\cos\varphi_0$', .315, '', .5), N(r'$I_\r{fe}$', 1.292, 'A', .75), N('$I_m$', 3.891, 'A', .75), N(r'$R_\r{fe,BT}$', 185.806, 'Ω', .75), N(r'$X_\r{m,BT}$', 61.677, 'Ω', .75), N(r'$R_\r{fe}$', 167.226, 'kΩ', .75), N('$X_m$', 55.510, 'kΩ', .75)],
           "section 5, « Essais à vide et en court-circuit » : (3.23) et (3.24) ; ramènement (3.20).", [
        [r"$$\cos\varphi_0 = \frac{P_0}{V_0I_0} = \frac{310}{240\times 4.1} = 0.315 \quad \varphi_0 = 71.637°", "//Un facteur de puissance faible est normal à vide : le courant sert surtout à magnétiser le noyau."],
        [r"$$I_\r{fe} = I_0\cos\varphi_0 = 1.292\u{A} \quad I_m = I_0\sin\varphi_0 = 3.891\u{A}", r"$$R_\r{fe,BT} = \frac{V_0^2}{P_0} = \frac{240^2}{310} = 185.806\u{Ω} \quad X_\r{m,BT} = \frac{V_0}{I_m} = \frac{240}{3.891} = 61.677\u{Ω}",
         r"//$R_\r{fe}$ et $X_m$ sont en **parallèle** : même tension $V_0$, et les courants s’additionnent en quadrature. Contrôle : $\sqrt{1.292^2+3.891^2}$ = 4.1 A."],
        [r"$$R_\r{fe} = m^2R_\r{fe,BT} = 900\times 185.806 = 167.226\u{kΩ} \quad X_m = m^2X_\r{m,BT} = 55.510\u{kΩ}",
         "L’essai à vide est fait côté BT : les paramètres obtenus sont vus de ce côté. On les multiplie par $m^2$ = 900 pour les placer dans le schéma de la Figure P3, ramené au primaire.",
         "//Sens du ramènement : une impédance est toujours plus grande vue du côté haute tension. Vers la HT, on multiplie par $m^2$ ; vers la BT, on divise."]],
        r"$\cos\varphi_0$ = 0.315 ; côté BT : $R_\r{fe}$ = 185.806 Ω, $X_m$ = 61.677 Ω ; au primaire : $R_\r{fe}$ = 167.226 kΩ, $X_m$ = 55.510 kΩ.")
    o += Q('P3.c', 4, r"À partir de l’essai en court-circuit, calculer $Z_\r{éq}$, $R_\r{éq}$ et $X_\r{éq}$ ramenés au primaire, ainsi que la tension de court-circuit relative $u_\r{cc}$ en %.",
           [N(r'$Z_\r{éq}$', 36.288, 'Ω', 1), N(r'$R_\r{éq}$', 14.930, 'Ω', 1), N(r'$X_\r{éq}$', 33.074, 'Ω', 1), N(r'$u_\r{cc}$', 3.5, '%', 1)],
           "section 5, « Essais à vide et en court-circuit » : (3.25) et (3.26).", [
        [r"$$Z_\r{éq} = \frac{V_\r{cc}}{I_\r{cc}} = \frac{252}{6.944} = 36.288\u{Ω} \quad R_\r{éq} = \frac{P_\r{cc}}{I_\r{cc}^2} = \frac{720}{6.944^2} = 14.930\u{Ω}", r"$$X_\r{éq} = \sqrt{Z_\r{éq}^2-R_\r{éq}^2} = 33.074\u{Ω}",
         r"//Cette fois les éléments sont en **série** : même courant, d’où $R = \frac{P}{I^2}$. À vide, ils étaient en parallèle, d’où $R = \frac{V^2}{P}$. C’est la différence à retenir entre les deux essais."],
        [r"$$u_\r{cc} = \frac{V_\r{cc}}{V_{1n}}\times 100 = \frac{252}{7200}\times 100 = 3.500%",
         "L’essai est fait côté HT : ces paramètres sont directement ceux du schéma ramené au primaire. Ordre de grandeur habituel pour un transformateur de distribution (3 à 6 %).",
         "//Pas de $m^2$ ici : l’essai a été fait côté HT, donc déjà au primaire. Divise par 7200 V (côté de l’essai), pas par 240 V."]],
        r"$Z_\r{éq}$ = 36.288 Ω ; $R_\r{éq}$ = 14.930 Ω ; $X_\r{éq}$ = 33.074 Ω ; $u_\r{cc}$ = 3.500 %.")
    o += Q('P3.d', 4, r"Le transformateur alimente la charge du bâtiment (40 kVA, FP = 0.80 AR, $V_2$ = 240 V). À l’aide du schéma de la Figure P3, calculer le courant $I_2'$ ramené au primaire, la tension $\b{V}_1$ à appliquer au primaire (module et angle) et la régulation $\eps$ en %. Comparer avec la formule approchée.",
           [N("$I_2'$", 5.556, 'A', .75), PH(r'$\b{V}_1$', 7377.244, .755, 'V', 1.5, .02), N(r'$\eps$', 2.462, '%', 1, .02), N(r'$\eps$ approchée', 2.453, '%', .75, .02)],
           "section 5, « Régulation et rendement » : (3.27) et (3.28).", [
        [r"$$I_2 = \frac{40~000}{240} = 166.667\u{A} \quad I_2' = \frac{I_2}{m} = 5.556\u{A}", "//Prends les 40 kVA de la charge, pas les 50 kVA de la plaque. Vers la HT, le courant se divise par $m$."],
        [r"On prend la tension secondaire ramenée comme référence : $\b{V}_2' = m\b{V}_2 = 7200\angle 0°$ V ; la charge est inductive, donc le courant est en retard de $\varphi$ = 36.870°.",
         r"$$\b{V}_1 = \b{V}_2' + (R_\r{éq}+jX_\r{éq})\b{I}_2' = 7200 + (14.930+j33.074)\times 5.556\angle -36.870°", r"$$\b{V}_1 = 7200 + (176.603+j97.231) = 7377.244\angle 0.755°\u{V}",
         "//AR impose un angle de courant **négatif** : −36.870°. Avec le mauvais signe, tu trouverais environ 7159 V, moins que les 7200 V ramenés, ce qui est impossible pour une charge inductive."],
        [r"$$V_\r{2,vide} = \frac{V_1}{m} = 245.908\u{V} \quad \eps = \frac{V_\r{2,vide}-V_\r{2,charge}}{V_\r{2,charge}} = \frac{245.908-240}{240} = 2.462%",
         "//La régulation se calcule avec les **modules** seulement, et on divise par la tension en charge."],
        [r"$$\eps \approx \frac{(R_\r{éq}\cos\varphi+X_\r{éq}\sin\varphi)I_2'}{V_{1n}} = \frac{(14.930\times 0.8+33.074\times 0.6)\times 5.556}{7200} = 2.453%",
         "La formule approchée (3.28) donne pratiquement le même résultat : l’écart vient de la composante en quadrature de la chute, négligée par la projection.",
         "//« Comparer » attend une phrase : donne les deux valeurs et dis qu’elles diffèrent d’environ 0.01 point. Pour une charge AV, le terme en sinus change de signe."]],
        r"$I_2'$ = 5.556 A ; $\b{V}_1$ = 7377.244∠0.755° V ; $\eps$ = 2.462 % (approchée : 2.453 %).")
    o += Q('P3.e', 4, r"Calculer le rendement à cette charge. Déterminer ensuite le taux de charge $x_\r{opt}$ qui donne le rendement maximal, la puissance apparente correspondante et la valeur de ce rendement maximal pour le même facteur de puissance.",
           [N(r'$\eta$', 97.648, '%', 1, .02), N(r'$x_\r{opt}$', .656, '', 1), N(r'$S_\r{opt}$', 32.808, 'kVA', 1), N(r'$\eta_\r{max}$', 97.692, '%', 1, .02)],
           "section 5, « Régulation et rendement » : (3.29) et (3.30).", [
        [r"$$x = \frac{S}{S_n} = \frac{40}{50} = 0.800 \quad p_\r{cu} = x^2P_\r{cc} = 0.64\times 720 = 460.800\u{W}", r"$$\eta = \frac{P}{P+p_\r{fer}+p_\r{cu}} = \frac{32~000}{32~000+310+460.800} = 97.648%",
         r"//$P = S\cos\varphi = 40 \times 0.8$ = 32 kW : n’oublie pas le facteur de puissance. Les pertes fer viennent de l’essai à vide ($p_\r{fer} = P_0$), les pertes cuivre de l’essai en court-circuit."],
        [r"$$x_\r{opt} = \sqrt{\frac{p_\r{fer}}{P_\r{cc}}} = \sqrt{\frac{310}{720}} = 0.656 \quad S_\r{opt} = x_\r{opt}S_n = 32.808\u{kVA}",
         r"//Les pertes fer sont au numérateur. Contrôle : $0.656^2 \times 720 \approx 310$ W, les deux pertes sont bien égales."],
        [r"$$\eta_\r{max} = \frac{P_\r{opt}}{P_\r{opt}+2p_\r{fer}} = \frac{26246.693}{26246.693+620} = 97.692%",
         r"Le rendement est maximal lorsque les pertes cuivre égalent les pertes fer. La charge de 40 kVA (x = 0.8) est au-delà de l’optimum, mais le rendement reste très proche du maximum : la courbe est plate autour de $x_\r{opt}$.",
         r"//$P_\r{opt} = S_\r{opt} \times 0.8$, pas $S_\r{opt}$ directement. Le rendement maximal doit être légèrement supérieur à celui de la charge réelle ; sinon, il y a une erreur."]],
        r"$\eta$ = 97.648 % ; $x_\r{opt}$ = 0.656 ; $S_\r{opt}$ = 32.808 kVA ; $\eta_\r{max}$ = 97.692 %.")

    # ================================================================= P4
    vf = r'$\frac{V}{f}$'
    o += P(4, 'Moteur asynchrone d’une pompe', 'Ch. 7 · Machine asynchrone', 25, 35, [
        "Un moteur asynchrone triphasé à cage entraîne une pompe. Les mesures au point nominal et les essais donnent les valeurs ci-dessous. Le schéma équivalent par phase du moteur (étoile équivalente, modèle en L) est celui de la Figure P4."],
        'schéma équivalent par phase en L (étoile équivalente).', [
        "Plaque : 600 V, 60 Hz, 6 pôles ($p$ = 6), couplage étoile", "Point nominal : $I_L$ = 28 A, FP = 0.85 AR, $n$ = 1176 tr/min",
        r"Résistance mesurée entre deux bornes du stator : $R_\r{LL}$ = 0.50 Ω ; pertes fer $p_\r{fer}$ = 420 W ; pertes mécaniques $p_\r{mec}$ = 300 W",
        r"Schéma équivalent par phase : $R_1$ = 0.25 Ω, $R_2'$ = 0.28 Ω, $X_\r{eq}$ = 2.4 Ω, $X_m$ = 40 Ω"], [
        ("Vitesse de synchronisme, glissement, fréquence rotorique.", 3), ("Puissance absorbée, pertes Joule au stator, puissance transmise.", 5),
        (r"Fin du bilan : $p_\r{jr}$, $P_\r{em}$, $P_u$, $\eta$ et $T_u$.", 6), ("Démarrage direct : modèle simplifié, courant et couple.", 6), ("Variateur à %s constant." % vf, 5)])
    o += Q('P4.a', 3, "Calculer la vitesse de synchronisme $n_s$, le glissement nominal $s$ et la fréquence $f_r$ des courants rotoriques.",
           [N('$n_s$', 1200, 'tr/min', 1, 0.5), N('$s$', .020, '', 1, .0002), N('$f_r$', 1.2, 'Hz', 1)],
           "section 3 : (7.1) à (7.3), $p$ = nombre total de pôles.", [
        [r"$$n_s = \frac{120f}{p} = \frac{120\times 60}{6} = 1200\u{tr/min}", r"//$p$ est ici le nombre **total** de pôles (6). Avec 3 paires, la formule serait $\frac{60f}{3}$ : même résultat. Contrôle : $n_s$ est juste au-dessus de $n$."],
        [r"$$s = \frac{n_s-n}{n_s} = \frac{1200-1176}{1200} = 0.020 \quad f_r = sf = 0.020\times 60 = 1.200\u{Hz}", "//On divise par $n_s$, pas par $n$. Un glissement nominal de quelques pour cent est normal."]],
        "$n_s$ = 1200 tr/min ; $s$ = 0.020 (2 %) ; $f_r$ = 1.200 Hz.")
    o += Q('P4.b', 5, r"Calculer la puissance absorbée $P_a$, les pertes Joule au stator $p_\r{js}$ et la puissance transmise au rotor $P_\r{tr}$ au point nominal.",
           [N('$P_a$', 24733.686, 'W', 1.5), N(r'$p_\r{js}$', 588, 'W', 1.5), N(r'$P_\r{tr}$', 23725.686, 'W', 2)],
           "section 3, « Bilan de puissance » : (7.5) et (7.6).", [
        [r"$$P_a = \sqrt{3}V_LI_L\cos\varphi = \sqrt{3}\times 600\times 28\times 0.85 = 24733.686\u{W}",
         "//600 V est une tension de ligne et 28 A un courant de ligne : la formule en $\\sqrt{3}$ s’applique directement, peu importe le couplage."],
        [r"$$p_\r{js} = 1.5R_\r{LL}I_L^2 = 1.5\times 0.50\times 28^2 = 588.000\u{W}", r"En étoile, $R_1 = \frac{R_\r{LL}}{2}$ = 0.25 Ω et $3R_1I_L^2$ = 588 W : on retrouve $p_\r{js}$.",
         r"//$R_\r{LL}$ est mesurée entre deux bornes, donc elle n’est pas la résistance d’une phase. Écrire $3R_\r{LL}I_L^2$ doublerait les pertes."],
        [r"$$P_\r{tr} = P_a - p_\r{js} - p_\r{fer} = 24733.686 - 588 - 420 = 23725.686\u{W}",
         "//Ordre du bilan : absorbée, moins Joule stator et fer, égale transmise. Les pertes mécaniques n’arrivent qu’à la toute fin (P4.c)."]],
        r"$P_a$ = 24733.686 W ; $p_\r{js}$ = 588.000 W ; $P_\r{tr}$ = 23725.686 W.")
    o += Q('P4.c', 6, r"Poursuivre le bilan nominal : pertes Joule au rotor $p_\r{jr}$, puissance électromagnétique $P_\r{em}$, puissance utile $P_u$, rendement $\eta$ et couple utile $T_u$.",
           [N(r'$p_\r{jr}$', 474.514, 'W', 1), N(r'$P_\r{em}$', 23251.172, 'W', 1), N('$P_u$', 22951.172, 'W', 1), N(r'$\eta$', 92.793, '%', 1.5, .06), N('$T_u$', 186.367, 'N·m', 1.5)],
           "section 3, « Bilan de puissance » : (7.6) à (7.8).", [
        [r"$$p_\r{jr} = sP_\r{tr} = 0.020\times 23725.686 = 474.514\u{W}", r"$$P_\r{em} = P_\r{tr} - p_\r{jr} = 23251.172\u{W} \quad P_u = P_\r{em} - p_\r{mec} = 22951.172\u{W}",
         r"//Le glissement multiplie $P_\r{tr}$, ni $P_a$ ni $P_u$. Raccourci : $P_\r{em} = (1-s)P_\r{tr}$."],
        [r"$$\eta = \frac{P_u}{P_a} = \frac{22951.172}{24733.686} = 92.793%",
         r"$$\omega = \frac{2\pi\times 1176}{60} = 123.150\u{rad/s} \quad T_u = \frac{P_u}{\omega} = 186.367\u{N.m}",
         r"Le couple électromagnétique vaut $T_\r{em} = \frac{P_\r{tr}}{\omega_s}$ = 188.803 N·m ; l’écart avec $T_u$ correspond aux pertes mécaniques.",
         r"//Associe toujours la bonne vitesse : $P_u$ avec la vitesse réelle $\omega$, $P_\r{tr}$ avec $\omega_s$. Et convertis les tr/min en rad/s."]],
        r"$p_\r{jr}$ = 474.514 W ; $P_\r{em}$ = 23251.172 W ; $P_u$ = 22951.172 W ; $\eta$ = 92.793 % ; $T_u$ = 186.367 N·m.")
    o += Q('P4.d', 6, "Démarrage direct sous 600 V ($s$ = 1). Comparer l’impédance de la branche de magnétisation à celle de la branche série au démarrage. En déduire un schéma équivalent simplifié pour le démarrage et justifier la simplification : quelles grandeurs change-t-elle, et de combien ? Avec ce schéma, calculer le courant de démarrage, son rapport au courant nominal et le couple de démarrage $T_d$. Le moteur pourrait-il démarrer s’il devait fournir dès l’arrêt son couple utile nominal ? Justifier.",
           [JU('Comparaison et simplification justifiées', 1.5), N('$I_d$', 140.942, 'A', 1.5), N('$I_d/I_L$', 5.034, '', .5, .035), N('$T_d$', 132.785, 'N·m', 1.5), CH('Démarrage au couple nominal', ['possible', 'impossible'], 'impossible', .5), JU('Justification donnée', .5)],
           "section 3, « Schéma équivalent par phase et essais » : (7.9) et (7.10).", [
        [r"$$V = \frac{V_L}{\sqrt{3}} = \frac{600}{\sqrt{3}} = 346.410\u{V}", "//Le schéma est **par phase**, en étoile équivalente : c’est la tension simple qu’on y applique, pas 600 V."],
        [r"**Modèle au démarrage.** À $s$ = 1, la branche série vaut $R_1 + R_2' + jX_\r{eq}$ = 0.53 + j2.4 Ω, soit 2.458 Ω en module, alors que la branche de magnétisation vaut $X_m$ = 40 Ω, environ 16 fois plus. Le courant magnétisant reste celui de la marche normale, alors que le courant de la branche série devient prépondérant au démarrage. La branche de magnétisation est branchée aux bornes : elle ne change ni $\b{I}_2'$ ni le couple. On la retire donc, et le schéma au démarrage se réduit à la branche série.",
         "Remarque : le bilan nominal (P4.b et P4.c) utilise les mesures, et le démarrage utilise le schéma approché ; ce modèle ne reproduit pas exactement le point nominal mesuré.",
         "//Version courte pour la copie : « 40 Ω contre 2.458 Ω, soit 16 fois plus ; la branche est en parallèle aux bornes, donc la retirer ne change ni $I_2'$ ni $T_d$, seulement un peu le courant de ligne »."],
        [r"$$I_m = \frac{V}{X_m} = \frac{346.410}{40} = 8.660\u{A}", r"$$\b{I}_L = \b{I}_2' + \b{I}_m = 140.942\angle -77.547° + 8.660\angle -90° \Rightarrow I_L = 149.410\u{A}",
         r"Ce que change la simplification : le courant de ligne est sous-estimé de 5.7 % par rapport au modèle complet (149.410 A) ($\b{I}_2'$ et $\b{I}_m$ sont presque en phase, tous deux fortement en retard). Le couple $T_d$ est exact.",
         "//C’est la réponse au « de combien ? » : 5.7 % sur le courant de ligne, 0 % sur le couple. Ne saute pas cette partie, elle est explicitement demandée."],
        [r"$$Z_d = \sqrt{(R_1+R_2')^2+X_\r{eq}^2} = \sqrt{0.53^2+2.4^2} = 2.458\u{Ω}", r"$$I_d = \frac{V}{Z_d} = \frac{346.410}{2.458} = 140.942\u{A} \quad \frac{I_d}{I_L} = \frac{140.942}{28} = 5.034",
         "//Ordre de grandeur réaliste : un démarrage direct tire en général de 5 à 8 fois le courant nominal."],
        [r"$$P_\r{tr,d} = \frac{3R_2'I_d^2}{s} = 3\times 0.28\times 140.942^2 = 16686.255\u{W}", r"$$T_d = \frac{P_\r{tr,d}}{\omega_s} = \frac{16686.255}{125.664} = 132.785\u{N.m}",
         r"//À l’arrêt, $\omega = 0$ : impossible de diviser par la vitesse réelle. On passe par $P_\r{tr}$ et $\omega_s = \frac{2\pi\times 1200}{60}$ = 125.664 rad/s."],
        ["$T_d$ = 132.785 N·m &lt; $T_{u,n}$ = 186.367 N·m (71.2 %) : le moteur ne pourrait pas démarrer une charge qui exigerait dès l’arrêt son couple nominal. Pour une charge dont le couple demandé est faible à l’arrêt, le démarrage peut être possible ; il faut comparer les courbes de couple pour conclure.",
         "//La justification est la comparaison des deux couples, avec les chiffres. Une pompe centrifuge, par exemple, demande peu de couple à l’arrêt."]],
        r"Branche de magnétisation négligée ($X_m$ = 40 Ω ≫ 2.458 Ω) ; $I_d$ = 140.942 A (5.034 fois $I_n$ ; 149.410 A avec la branche) ; $T_d$ = 132.785 N·m ; démarrage à couple nominal impossible.")
    o += Q('P4.e', 5, "Le moteur est alimenté par un variateur à %s constant pour réduire le débit. À 45 Hz et au même couple (même vitesse de glissement), calculer la tension de ligne appliquée, la nouvelle vitesse de synchronisme et la vitesse du moteur." % vf,
           [N('$V_L$', 450, 'V', 1.5), N("$n_s'$", 900, 'tr/min', 1.5, .5), N("$n'$", 876, 'tr/min', 2, .5)],
           "section 3, « Démarrage et variation de vitesse » : (7.11).", [
        [r"$$V_L = 600\times\frac{45}{60} = 450\u{V} \quad n_s' = \frac{120\times 45}{6} = 900\u{tr/min}", "//La tension et la vitesse de synchronisme baissent dans le même rapport que la fréquence : 45/60 = 0.75."],
        [r"$$n_\r{gl} = n_s - n = 1200 - 1176 = 24\u{tr/min} \quad n' = n_s' - n_\r{gl} = 900 - 24 = 876\u{tr/min}",
         "À %s constant, le flux reste constant et la caractéristique couple-vitesse se translate : au même couple, la vitesse de glissement est conservée." % vf,
         r"//Ce sont les **24 tr/min** qui se conservent, pas les 2 %. Calculer $900 \times (1-0.02)$ = 882 tr/min est l’erreur typique ; le nouveau glissement vaut 24/900 = 2.67 %."]],
        "$V_L$ = 450 V ; $n_s'$ = 900 tr/min ; $n'$ = 876 tr/min.")

    # ================================================================= P5
    o += P(5, 'Couplage et indice horaire de deux transformateurs triphasés', 'Ch. 8 · Transformateurs triphasés', 10, 15, [
        "Déterminer la dénomination complète des deux transformateurs triphasés de la Figure P5. Le système est triphasé, équilibré, en séquence directe.",
        "Sur chaque schéma, A, B et C sont les bornes de ligne HT et a, b, c les bornes de ligne BT. Les deux enroulements d’une même rangée sont bobinés sur la même colonne du noyau : leurs tensions, comptées de la borne marquée (•) vers l’autre borne, sont en phase. Aucun neutre n’est sorti.",
        "**Des détails de votre analyse sur la détermination de l’indice horaire doivent être fournis.**"],
        'raccordement des enroulements des deux transformateurs.', ["Système triphasé équilibré, séquence directe"],
        [("1er cas : dénomination complète.", 5), ("2e cas : dénomination complète.", 5)])

    def ch(ht, bt, ab, d):
        return [ANG('Rangée du haut : angle HT', ht, 1), ANG('angle BT', bt, 1), ANG(r'$\theta_\r{ab}$', ab, 1), TXT('Dénomination', d, 2)]
    rep = "section 4, « Désignation et indice horaire » : (8.4), (8.5) et encadré des quatre étapes."
    o += Q('P5.a', 5, r"Donner la dénomination complète du transformateur du 1er cas (lettres et indice horaire). Justifier l’indice par la lecture d’une colonne : angle de la tension de l’enroulement HT, angle de la tension de l’enroulement BT de la même colonne, angle de $\b{V}_\r{ab}$, puis calcul de $h$.",
           ch(-30, -30, -150, 'Yd5'), rep, [
        ["**Lettres.** Côté HT, chaque enroulement va d’une borne de ligne (A, B ou C) à un point commun non sorti : étoile, **Y**. Côté BT, les trois enroulements forment une boucle fermée, chaque jonction étant une borne de ligne : triangle, **d**.",
         "//Majuscule pour la HT, minuscule pour la BT. Aucun neutre n’est sorti : pas de N ni de n dans la dénomination."],
        [r"**Étape 1.** On prend $\b{V}_\r{AB}$ à 0° comme référence, donc $\b{V}_\r{AN}$ à −30° (HT en étoile).", r"**Étape 2.** Rangée du haut : l’enroulement HT va de A (borne marquée) au point commun. Sa tension est $\b{V}_\r{AN}$, à −30°.",
         "//En séquence directe, la tension simple est en retard de 30° sur la tension composée correspondante."],
        [r"**Étape 3.** L’enroulement BT de la même rangée va de sa borne marquée, reliée à **c**, vers son autre borne, reliée à **a** (borne de la rangée du milieu). Sa tension est $\b{V}_\r{ca}$, en phase avec $\b{V}_\r{AN}$ : $\theta_\r{ca}$ = −30°. En séquence directe, $\b{V}_\r{ab}$ est en retard de 120° sur $\b{V}_\r{ca}$ : $\theta_\r{ab}$ = −150°.",
         "//L’ordre des bornes BT sur la figure est c, a, b, et non a, b, c. C’est là que se joue l’indice : suis chaque fil jusqu’à sa borne avant de nommer la tension."],
        [r"$$h = \frac{\theta_\r{AB}-\theta_\r{ab}}{30°} = \frac{0-(-150)}{30} = 5",
         r"**Étape 4.** Indice impair, comme attendu pour un couplage Yd. La BT est en retard de 150° sur la HT. Contrôle sur une autre rangée : rangée du milieu, $\b{V}_\r{BN}$ à −150° et l’enroulement BT va de a vers b, donc $\theta_\r{ab}$ = −150°.",
         "//Contrôle de parité : Yd et Dy donnent toujours un indice impair ; Yy et Dd, un indice pair."]],
        r"**Yd5** ($\theta_\r{ab}$ = −150°, BT en retard de 150°).")
    o += Q('P5.b', 5, "Même question pour le transformateur du 2e cas.", ch(-60, -60, 30, 'Dy11'), rep, [
        ["**Lettres.** Côté HT, chaque enroulement relie deux bornes de ligne : triangle, **D**. Côté BT, les bornes marquées des trois enroulements sont réunies en un point commun non sorti et les bornes a, b, c sont aux autres extrémités : étoile, **y**.",
         "//Pour reconnaître une étoile, cherche le fil qui réunit trois extrémités d’enroulement sans aller à une borne. Ici, c’est le trait vertical à gauche des enroulements BT."],
        [r"**Étape 1.** On prend $\b{V}_\r{AB}$ à 0° comme référence ; en séquence directe, $\b{V}_\r{CA}$ est à 120°, donc $\b{V}_\r{AC}$ à −60°.",
         r"**Étape 2.** Rangée du haut : l’enroulement HT va de A (borne marquée) vers C (borne de la rangée du bas). Sa tension est $\b{V}_\r{AC}$, à −60°.",
         r"//Inverser les indices tourne le phaseur de 180° : $\b{V}_\r{AC} = -\b{V}_\r{CA}$, d’où 120° − 180° = −60°."],
        [r"**Étape 3.** L’enroulement BT de la même rangée va de sa borne marquée (point commun n) vers **c**. Sa tension est $\b{V}_\r{nc} = -\b{V}_\r{cn}$, en phase avec $\b{V}_\r{AC}$ : $\b{V}_\r{cn}$ est donc à −60° + 180° = 120°. En séquence directe, $\b{V}_\r{an} = \b{V}_\r{cn}$ décalée de −120° : 0°. Enfin $\b{V}_\r{ab}$ est en avance de 30° sur $\b{V}_\r{an}$ : $\theta_\r{ab}$ = 30°.",
         r"//Les points (•) sont du côté du neutre. La tension qui part du point est donc $\b{V}_\r{nc}$ et non $\b{V}_\r{cn}$ : c’est le piège principal de ce cas."],
        [r"$$h = \frac{0-30}{30} = -1 \quad \Rightarrow \quad h = -1 + 12 = 11",
         "**Étape 4.** Indice impair, comme attendu pour un couplage Dy. La BT est en avance de 30° sur la HT. Piège : la borne c est reliée à l’extrémité **non marquée** de l’enroulement ; oublier ce changement de signe donnerait 5 au lieu de 11.",
         "//Un indice négatif n’existe pas : on ajoute 12, comme sur une horloge."]],
        r"**Dy11** ($\theta_\r{ab}$ = 30°, BT en avance de 30°).")
    return o
