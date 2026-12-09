# ELE3312 – Microcontrôleurs et applications (Polytechnique Montréal, automne 2026)

## Contexte de l'étudiant (à lire en premier)

- **Examen final : jeudi 10 décembre 2026 en après-midi.** Ce dossier a été préparé le 8 décembre 2026.
- L'étudiant n'a **pas assisté aux cours après l'intra** (cours 6 à 12) et part presque de zéro sur cette matière. Il faut donc **enseigner vite et efficacement**, puis le **faire pratiquer avec des examens pratiques**.
- À l'intra, il a surtout appris l'assembleur ARM Thumb-2, le C, et la traduction C ⇄ assembleur. Ces bases sont acquises, mais elles reviennent au final (voir « Classes et assembleur » plus bas).
- Langue : **français**. Répondre en français.
- Approche recommandée par le professeur (cours 12) : l'IA doit expliquer les concepts, **proposer des exercices sans donner la solution tout de suite**, donner des indices quand il bloque, puis corriger. Respecter ce mode pour les exercices pratiques.
- Format de l'examen : questions à choix multiples de type Moodle (« Toutes ces réponses », « Aucune de ces réponses », etc.) et questions développées notées en points avec un temps maximal (ex. « Question no 5 (4 points, maximum 10 minutes) »). Les examens pratiques doivent reproduire ce format.

## Préférences de l'étudiant (à respecter toujours)

- **Mettre à jour cette section** chaque fois que l'étudiant exprime une préférence ou demande que quelque chose soit toujours fait d'une certaine façon.
- **Documents en fichiers `.html`** enregistrés dans le dossier `ELE3312/` (HTML autonome, CSS intégré, aucune dépendance externe, lisible hors ligne). Ne pas utiliser les documents claude.ai (Claude Docs / artifacts) : il n'y est pas habitué et veut garder les fichiers sur son ordinateur.
- **Aucun emoji, aucun dessin ASCII ni émoticône** (`(o)`, `:)`, `[##---]`…) dans les documents : il n'aime ni l'un ni l'autre (dit le 8 déc. 2026). Titres d'encadrés en texte simple.
- **Couleurs** : il aime la couleur, mais elle doit rester proche de l'environnement sombre (fonds sombres teintés, bordure plus vive, texte pastel atténué). Éviter les aplats clairs et vifs (ex. le mauve `--violet` en fond était trop clair).
- **Toujours en dark mode** (fond sombre, texte clair), pour tous les documents, sans exception.
- **Documents autonomes** : l'étudiant ne doit **jamais** avoir besoin d'ouvrir les diapos, le guide de révision ou un autre document du prof. Recopier dans le document les tableaux, schémas (HTML/SVG), énoncés et solutions. Ne jamais écrire « voir diapo N » comme renvoi obligatoire.
- Exercices : solution cachée dans un `<details>` (indice d'abord, puis solution), pour respecter le mode « essayer avant de voir la réponse ».
- Après chaque encadré « But », un encadré vert `<div class="task">` « Tu dois être capable de : » (exemple concret de tâche, avec des chiffres si possible), puis un mini-encadré rouge `<div class="diff">` « Difficulté : 3/5 · moyenne » (1 très facile … 5 très difficile). CSS `.task` / `.diff` dans chaque document (demandé le 8 déc. 2026).
- Chaque question « Vérifie-toi » a, après sa solution, un encadré dépliable `<details class="why">` « Explication de la démarche » (mauve sombre, même style que les autres encadrés) (3-4 phrases qui expliquent le *pourquoi* de chaque étape, pas seulement le résultat ; CSS `details.why` / `.whybody` dans chaque document). À ajouter aussi aux nouvelles questions (demandé le 8 déc. 2026).
- Chaque document de révision contient aussi une section de **1 ou 2 questions à réponse courte (2 ou 3 phrases)** avec une solution type cachée (demandé le 8 déc. 2026).
- Documents déjà créés (dans `1_mes_documents/`) : `0_plan_etude.html`, `0_resumes_cours.html`, `revision_1_interruptions.html`, `revision_2_decimaux.html`, `revision_3_cpp_asm.html`, `revision_4_timers.html`, `revision_5_convertisseurs.html`, `revision_6_communication.html`, `revision_7_labos.html`. Les 7 thèmes sont couverts. Tous partagent le même CSS sombre (copier le bloc `<style>` de `revision_4_timers.html`, qui contient aussi les classes `.reperes`, `.goal`, `.crumb`, `.map`, `.big`).
- L'étudiant a eu **beaucoup de difficultés avec le code Pac-Man** (dit le 8 déc. 2026) : l'expliquer pas à pas, en partant du chemin d'exécution (reset → main → cpp_main → Game::run) et en reliant chaque pilote à un thème du cours.
- **Il apprend en agissant, pas par cœur** (dit le 8 déc. 2026) : il a du mal à retenir l'information et préfère comprendre les logiques. `revision_1_interruptions.html` a été refait en **version interactive** (modèle à suivre) : chaque section commence par une question « Devine d'abord » sur ce qu'il ne connaît pas encore, puis l'explication, puis des questions sur la logique ; **au moins 3 interactions par section**. Types (balisage déclaratif `.ix`, moteur JS en bas du fichier) : `mcq` (un ou plusieurs choix, puis « Vérifier » : seule la bonne réponse passe en vert, sans rouge), `order` (glisser-déposer dans des cases, animation qui replace les blocs si c'est faux, distracteurs possibles), `sort` (classer dans des colonnes), `match` (relier des points), `fill` (calculs, hexadécimal ou décimal acceptés), `grid` (un choix par ligne), `explorer` (simulateurs), `stepper` (pas à pas), `write` (réponse rédigée + réponse type), chrono `.timer`. Chaque interaction a « Recommencer » et une « Explication de la démarche » qui apparaît après la vérification. Les documents 2 à 7 ont été convertis au même format le 8 déc. 2026 (même moteur JS copié dans chaque fichier, plus des simulateurs propres à chaque thème : bits en virgule fixe, IEEE 754, name mangling, PWM, DAC, SAR, trame UART, buffer circulaire). Après « Vérifier », seuls les éléments que l'étudiant avait bien placés passent en vert ; ceux qui ont été replacés par la correction restent en gris pointillé, pour qu'il voie ses erreurs (demandé le 8 déc. 2026).
- **Sigles et abréviations toujours introduits** (demandé le 9 déc. 2026) : il a beaucoup de difficultés avec les abréviations. Dans chaque document, chaque sigle (FPU, NVIC, PSC, DMA…) est expliqué à sa **première apparition** par un `<span class="sigle">(<i>nom anglais complet</i> : explication très courte)</span>`, et un tableau « Lexique des sigles de ce document » (`table.lexique`, `id="lexique"`) est placé en fin de document. Fait pour les 10 fichiers le 9 déc. 2026 avec `outils/ajouter_sigles.py` (dictionnaire de ~170 sigles ; à relancer sur tout nouveau document, en complétant le dictionnaire si besoin ; le script refuse un fichier déjà traité). Les mnémoniques d'instructions (LDR, SMLALD…) ne sont pas traités.
- Les documents doivent être un **apprentissage** plus qu'une révision (il part de zéro) : expliquer chaque notion avant les exercices.
- **Il se perd facilement : toujours donner du contexte** (demandé le 8 déc. 2026). Chaque document commence par un encadré « Repères » (carte des 7 thèmes avec le thème courant en surbrillance, vue d'ensemble CPU / interruptions / périphériques / Pac-Man, à quoi sert le thème, où on se situe, ce que l'examen demande), une barre du haut fixe (Accueil › Thème N/7 › section courante, mise à jour en JS) et un « But : » au début de chaque section. Tous les documents 1 à 7 les ont (le 1 ajouté ensuite à sa demande, avec une explication intuitive de la table des vecteurs).
- **Questions rapides** : la commande `r` (script `~/.local/bin/r`) lance `claude -p --model haiku` sans outils, sans MCP et sans historique, avec une consigne de réponse en 2 à 4 phrases simples. `r "question"` ou `r` seul pour un mode en boucle. Si l'étudiant écrit dans cette conversation un message commençant par `-r`, répondre en 2 à 4 phrases simples, sans outils ni document.
- **Diaporamas de synthèse** (demandé le 9 déc. 2026) : `diaporama_1_interruptions.html` (13 diapos : 10 de visualisation du « cœur » du thème 1, au plus 2 de révision — Q5 et feuille de notes —, puis le lexique ; complément visuel des documents de révision, pas un résumé). Format choisi par l'étudiant : HTML plein écran (scène 1280×780 mise à l'échelle), une ou deux diapos par section, schémas SVG **animés pas à pas** (→ / Espace = étape suivante ; attributs `data-s`/`data-e` visibilité, `data-hl` surbrillance, `data-txt` valeur changeante, `data-pos` déplacement), légende par étape, quelques QCM / calculs, ligne « Sigles introduits ici » sur chaque diapo et lexique final. Généré par `outils/construire_diaporama_1.py` (modifier le script puis le relancer). **Diaporamas 2 à 7** ajoutés le 9 déc. 2026 (`diaporama_2_decimaux.html` 12 diapos, `diaporama_3_cpp_asm.html` 11, `diaporama_4_timers.html` 11 ; puis `diaporama_5_convertisseurs.html` 12, `diaporama_6_communication.html` 11, `diaporama_7_labos.html` 11 : les 7 thèmes ont leur diaporama), même format. **Ajoutés ensuite** (9 déc. 2026, à sa demande) : `diaporama_0_bases_intra.html` (10 diapos : ce qu'il était censé savoir de l'intra : registres et flags, little-endian et modes d'adressage, décalages et masques, if/else et conditions, BL/LR/pile, traduction d'une boucle et optimisation) et `diaporama_8_synthese_stm32.html` (15 diapos : grande synthèse de ce qui se passe dans le STM32 : schéma de la puce, arbre d'horloge, cycle du CPU et memory-mapped I/O, démarrage, interruption UART5 de bout en bout avec la pile, priorités (toutes à 0 dans Pac-Man : pas de préemption, tail-chaining), chronogramme de 20 ms de Pac-Man, chemins d'entrée et de sortie, nombres, programme C++ en mémoire), générés par `outils/construire_diaporama_N.py`. Le moteur commun (CSS, JS, `slide`, `caps`, `sig`, `lexique`, `ecrire`, `T`, `codebox`, `CSS2`) est dans `outils/diapo_commun.py` : le corriger là pour tous les diaporamas. Adresse `#5.3` = diapo 5, étape 3 (pratique pour les captures avec `firefox --headless --screenshot`).
- Étape suivante prévue : les examens pratiques chronométrés au format Moodle (`examen_pratique_N.html`).

## Conditions de l'examen final (cours 12, diapo « Conditions de l'examen final »)

- Se fait sur **Moodle Examen**. Permis : **une feuille de notes manuscrite, format lettre, recto-verso**. Pas de livre, **pas de calculatrice**.
- Disponible dans Moodle Examen : la calculatrice Windows `calc.exe` (mode programmeur pour les conversions déc/bin/hex), les acétates du cours (chapitres du livre de Zhu), une archive zip du **projet Pac-Man** (sans les outils STM32), la documentation des laboratoires (**pas les énoncés**), l'archive INF1005C et les datasheets ARM (**pas le résumé du jeu d'instructions**).
- Matière : **tout le cours, laboratoires compris.**
  - Semaines 1 à 6 : jeu d'instructions, liens entre l'assembleur et le C/C++, traduction de l'un vers l'autre avec optimisation.
  - Semaines 7 à 12 : interruptions ; périphériques (timers avec capture/compare, USART, ADC/DAC, DMA) ; calculs en virgule fixe ou flottante en C/assembleur, avec instructions DSP ou CMSIS.
  - Laboratoires : **compréhension du code Pac-Man** et des techniques utilisées dans le **projet Snake**.
- Une suggestion utile pour la feuille de notes : y mettre les formules de la section « Aide-mémoire » ci-dessous.

## Structure du dossier

Réorganisé le 8 déc. 2026 (demande de l'étudiant) : `00_COMMENCER_ICI.html` (page d'accueil : ordre d'étude, carte du dossier, commande `r`) ; `1_mes_documents/` (tous les documents préparés pour lui) ; `2_documents_du_prof/` (originaux) ; `3_projet_pacman/` (code). Garder cette structure ; tout nouveau document va dans `1_mes_documents/` et doit être ajouté à la page d'accueil.

**Git** (mis en place le 8 déc. 2026) : ce dossier est un dépôt git sur la branche `ELE3312-microcontroleur` du dépôt privé `github.com/ouicmoijim/Mes_revisions` (une branche par cours ; `main` = index des cours dans son README). Le `.git` d'origine du projet Pac-Man (dépôt de Massil) a été déplacé dans `3_projet_pacman/.ELE3312PacMan_git_origine/` (ignoré). **Branche `commun-methode`** (créée le 9 déc. 2026, dossier local `~/Documents/COMMUN`, worktree de ce dépôt) : ce qui est réutilisable pour les autres cours : `PREFERENCES_ET_METHODE.md` (toutes les préférences et la méthode d'apprentissage), `CLAUDE_modele.md`, `gabarits/template_document.html`, `gabarits/template_diaporama.html`, `outils/` (ajouter_sigles.py, r). Toute nouvelle préférence générale doit aussi y être reportée. Faire un commit et un push après chaque nouveau document ou modification importante, seulement si l'étudiant le demande. **Le dépôt devient public** (8 déc. 2026) : `2_documents_du_prof/` et `3_projet_pacman/` sont dans le `.gitignore` et ont été effacés de l'historique de la branche. Ils restent seulement en local. Ne jamais les rajouter au dépôt.

| Dossier / fichier | Contenu |
|---|---|
| `2_documents_du_prof/guide_de_revision.pdf` | **Le document le plus important.** Séance de révision de Massil (4 déc. 2026), 79 diapos, contenant des questions d'anciens examens avec solutions. Beaucoup de diapos sont des images : il faut les lire avec `Read` et `pages` (pdftotext ne les voit pas). |
| `2_documents_du_prof/diapos_cours/ELE3312_coursN.pdf` | Diapos des cours 6 à 12 (prof Jean-Pierre David, inspirées du livre de Yifeng Zhu). Il y a beaucoup de diapos d'animation dupliquées ; pdftotext suivi d'un dédoublonnage des lignes (`awk '!seen[$0]++'`) donne un texte lisible. |
| `2_documents_du_prof/enonces_labos/` | Énoncés des labos 3 (GPIO, clavier, SysTick), 4 (I2C/MPU-6050, DAC, DMA, double buffer) et 5 (UART, ADC, PWM, input capture/ultrason). Chaque labo explore Pac-Man puis ajoute des fonctions au jeu Snake. |
| `2_documents_du_prof/activites_pedagogiques/ELE3312_*_Exemple/` | Projets STM32CubeIDE d'exemple avec un `README.md` (questions de réflexion à la fin). AccesMemoire, ArithmEntiere, Branchements, ConventionsAppelCpp : assembleur et C, matière de l'intra. **InterruptionsTimers** (EXTI, HardFault, output compare, PWM) et **Analogique** (ADC/DAC manuels et avec DMA en double buffer) : matière du final. |
| `2_documents_du_prof/demos_en_classe/coursN/` | Projets de démo faits en classe (code dans `Core/Src/main.c`, sections USER CODE). cours6 : `DemoTab.cpp` (classe C++ → assembleur). cours7 : horloge avec `HAL_SYSTICK_Callback`. cours8 : TIM2 et machine à états SOS. cours9 : DAC + DMA + LUT de sinus. cours10 : UART5 en interruption (ping-pong). cours11 : démos de débordement float/int8 et racine de 2 en UQ1.31. Les `jpd_cours*.s` sont des coquilles vides. Les `putty.log` sont des sorties de console sans intérêt. |
| `outils/construire_diaporama_N.py` + `outils/diapo_commun.py` | Scripts qui génèrent `1_mes_documents/diaporama_N_*.html` (N = 0 à 8) ; module commun du moteur. |
| `outils/ajouter_sigles.py` | Script qui insère la signification des sigles à leur première apparition et le lexique de fin de document. |
| `3_projet_pacman/ELE3312PacMan/` | **Projet Pac-Man complet** (ajouté le 8 déc. 2026). Code à lire : `Core/Src/main.c` (sections USER CODE), `cpp_main.cpp`, `Game/Game.cpp` (boucle principale), `drivers/*.cpp` (keypad, sound, distance, uart, adc, rgb_led, motion), `Inc/drivers/ring_buffer.h`, `Inc/Game/protocol.h`, `Game/Sections/*.cpp`. À ignorer : `Graphics/`, `assets.h`, `drivers/vendor/`, `Drivers/` (HAL). |

Faits vérifiés dans le code Pac-Man : horloge 84 MHz (HSI 16 MHz, PLL M16 N336 P4 ; APB1 /2 avec timers ×2) ; SysTick 1 ms, `GAME_DELAY_COUNT` 20 (50 images/s), `KEYPAD_DELAY_COUNT` 2 ; écran de victoire 5000 ms via `victory_screen_delay` ; TIM1 PSC 0 ARR 65535 PWM1 CH2-4 (LED) ; TIM2 PSC 83 ARR 199999, CH1 capture both edges, CH2 PWM CCR 10 ; TIM4 PSC 83 ARR 24 TRGO update (40 kHz) ; DAC → DMA1 Stream 5 Channel 7, circulaire, Word ; `LUT_SIZE` 256, `HALF_SIZE` 256, `BUFFER_SIZE` 512 ; ADC1 IN8 12 bits, PCLK2/4, 3 cycles, polling ; I2C3 100 kHz, MPU adresse 0xD0 (0x68<<1) ; SPI1 prescaler 2 (42 Mbit/s) ; UART5 115200 8N1, émission **bloquante** `HAL_UART_Transmit`, réception IT 1 octet (DMA configuré mais inutilisé) ; clavier lignes PC4/5/6/8 OD, colonnes PC0-3 pull-up. Les callbacks HAL passent par `extern "C"` + pointeur statique `activeX = this`. Toutes les IRQ sont à la priorité NVIC 0 (`TICK_INT_PRIORITY` 0, groupement 0) : aucune préemption entre ISR. UART5_IRQn = 53 (vecteur 0x114), DMA1_Stream5_IRQn = 16, TIM2_IRQn = 28. L'écran (pilote ILI9341) utilise `HAL_SPI_Transmit_DMA` pour les grands blocs. Distance = 0,034 × echoDuration(µs) / 2 en cm ; MPU `acc_lsb` = 16384 (± 2 g) ; phase du son en float.

## Priorités d'étude selon le guide de révision

Plan de la séance de révision, avec le temps que Massil a consacré à chaque thème (indicateur du poids probable) :

1. **Interruptions (30 min)** – priorité haute
2. **Timers (15 min)**
3. **Communication : UART, I2C, SPI (20 min)**
4. **Convertisseurs DAC/ADC (20 min)**
5. **Nombres décimaux : virgule fixe et flottante (30 min)** – priorité haute
6. **Classes C++ et assembleur (30 min)** – priorité haute (+ bonus DSP)

Le DMA est transversal : il revient avec le DAC, l'UART et l'ADC.

### 1. Interruptions (cours 7) – à maîtriser parfaitement
- Le NVIC garde 4 états par IRQ : **Enable, Pending, Active, Priority**.
- **Table des vecteurs** à l'adresse 0 : `0x0` = valeur initiale du SP, `0x4` = Reset_Handler, puis les exceptions. Adresse du vecteur = `4 × (16 + IRQn)`. SysTick : IRQn = −1, vecteur à `0x3C`. Les IRQ des périphériques commencent à IRQn 0, à l'adresse `0x40`. Numéro dans l'IPSR = 16 + IRQn (CMSIS). Le linker résout les noms `XXX_IRQHandler` déclarés dans `startup_stm32f446retx.s`.
- **Empilement automatique (auto-stacking)** de 8 registres, soit 32 octets : xPSR, PC, LR, R12, R3, R2, R1, R0. Après l'empilement, R0 est à SP+0, R1 à +4, R2 à +8, R3 à +12, R12 à +16, LR à +20, PC à +24 et xPSR à +28. La pile est *full descending*.
- R4 à R11 doivent être préservés par l'ISR (AAPCS). En C, le compilateur s'en charge.
- Modes **Thread / Handler**. Pointeurs de pile **MSP / PSP**. En mode Handler, c'est toujours le MSP. En Thread, le MSP ou le PSP selon `CONTROL.SPSEL` (bit 1). `CONTROL.FPCA` (bit 2) indique si la FPU est active. `nPRIV` est le bit 0. L'empilement se fait sur la pile en cours d'utilisation.
- **EXC_RETURN dans LR** (sans FPU) : `0xFFFFFFF1` = retour en Handler/MSP, `0xFFFFFFF9` = Thread/MSP, `0xFFFFFFFD` = Thread/PSP. Avec FPU : `…E1`, `…E9`, `…ED`. Un `BX LR` avec une de ces valeurs déclenche le dépilement automatique au lieu d'un branchement normal. Le bit 2 de LR indique la pile utilisée (`TST LR,#4`).
- Piège classique : une ISR en assembleur qui fait `BL` écrase LR, donc EXC_RETURN est perdu. Solutions : `PUSH {LR}`…`POP {PC}`, ou recharger `0xFFFFFFF9` (déconseillé).
- Activation : il faut 2 étapes, (1) autoriser l'interruption dans le périphérique (ex. `TIMx->DIER`), (2) l'activer dans le NVIC (`NVIC->ISER[IRQn>>5] = 1<<(IRQn&0x1F)`, ou `ICER` pour désactiver).
- Priorités : **valeur plus petite = plus urgent**. Reset = −3, NMI = −2, HardFault = −1 (fixes). Champs preempt et sub-priority (`NVIC_SetPriorityGrouping`). Masquage : `PRIMASK` (tout sauf NMI et HardFault), `FAULTMASK` (bloque aussi HardFault), `BASEPRI` (masque les priorités ≥ un seuil).
- **SysTick** : décompteur 24 bits, `LOAD`, `VAL`, `CTRL` (ENABLE bit 0, TICKINT bit 1, CLKSOURCE bit 2, COUNTFLAG bit 16). Période = (RELOAD+1) × T_clk. Toujours écrire `VAL = 0` avant d'activer.
- Bonnes pratiques d'une ISR (labo 3, cours 8) : faire court, **lever un flag dans l'ISR et faire le traitement dans le main**, déclarer **`volatile`** les variables partagées, **effacer le flag de la source** (ex. `TIM->SR &= ~UIF`) pour ne pas être ré-interrompu. Dans HAL : `SysTick_Handler` → `HAL_IncTick()` + `HAL_SYSTICK_Callback()`.
- **Exercice type du guide** (Q5 d'un ancien examen) : Thread, SPSEL=1, FPCA=0, MSP=0x20000434, PSP=0x20000678, interruption SysTick. Réponses : vecteur à 0x3C ; PSP = 0x20000658 ; MSP inchangé ; LR = 0xFFFFFFFD ; ancien PC à PSP+24 = **0x20000670**, ancien LR à PSP+20 = **0x2000066C**.
  - ⚠️ **Erratum du guide** : le texte des diapos 18-19 contient des fautes de frappe (« 0x200000678 », « 0x200000690 », « 0x2000006CC »). Le tableau de la diapo 19 est correct : PC à 0x20000670, LR à 0x2000066C.

### 2. Timers (cours 8, labo 5)
- f_CNT = f_clk / (PSC+1). Période de débordement = (ARR+1)(PSC+1) / f_clk. Sur la carte, l'horloge des timers est à **84 MHz** (ex. PSC=83 → 1 MHz ; TIM4 PSC=83, ARR=24 → 40 kHz pour le DAC ; TIM2 PSC=83, ARR=199999 → 200 ms pour l'ultrason).
- UIF (dans `TIMx_SR`) ET UIE (dans `TIMx_DIER`) → interruption. Les flags sont mis par le matériel et **effacés par le logiciel**.
- **Output compare** (registre CCR) : modes OCM 000 frozen, 001 high, 010 low, **011 toggle**, 100 forcé bas, 101 forcé haut. En toggle, n'importe quelle valeur de CCR dans [0, ARR] donne un rapport cyclique de 50 % (période de sortie = 2 × période du timer). QCM du guide : réponse « toutes ces réponses ».
- **PWM** : mode 1 → actif si CNT < CCR (rapport cyclique = CCR/(ARR+1)) ; mode 2 → actif si CNT ≥ CCR (rapport = 1 − CCR/(ARR+1)). Alignement à gauche, à droite ou centré (période centrée = 2×ARR). Polarité via CCxP. ARPE pour la mise à jour synchronisée de ARR. QCM du guide : en PWM1 avec CCR 100 et 200, la puissance de la sortie 1 est la moitié de celle de la sortie 2. En PWM2, les rapports sont 900/1000 et 800/1000, donc « aucune de ces réponses ».
- **Input capture** : sur un front, CNT est copié dans CCR (+ interruption CCxIF). Durée = (CCR_new − CCR_old)/f_CNT. Si le compteur a débordé : (ARR+1 − start) + end. Filtre et prescaler d'entrée. Polarité « both edges » pour mesurer une largeur d'impulsion.
- Ultrason HC-SR04 : TRIG ≥ 10 µs (généré par PWM, CCR=10 à 1 µs/tick) ; distance = v_son × Δt / 2. Dans Pac-Man : `HAL_TIM_IC_Start_IT`, `HAL_TIM_IC_CaptureCallback`, `HAL_TIM_ReadCapturedValue`, classe `Distance::onCapture`.
- Types de timers : advanced (TIM1, TIM8), general purpose (TIM2 à 5), basic (TIM6, 7 : pas de broches, servent au déclenchement du DAC), TIM9 à 14 réduits. LED RGB = TIM1 CH2-4 en PWM.

### 3. Communication (cours 10, labos 4-5)
- **UART** : asynchrone, sans horloge partagée, TX↔RX croisés + GND commun. Trame : 1 bit de start (bas), 7/8/9 bits de données **LSB en premier**, parité optionnelle, 1 ou 2 bits de stop (haut). Repos = haut. Tolère environ 10 % d'écart d'horloge et échantillonne au milieu de chaque bit.
  - Débit utile = baud / (bits par trame). Ex. 19200 bauds, 8 bits + parité → 1+8+1+1 = 11 bits → 19200/11 octets/s.
  - Baud = f_PCLK / (8 × (2 − OVER8) × USARTDIV). USARTDIV vaut mantisse + fraction/16 (si OVER8=0).
  - QCM du guide : émetteur à 9600, récepteur à 19200, envoi de 255 → **reçoit 254**. Le bit de start dure 2 bits côté récepteur, donc b0 est lu à 0.
  - Erreur de trame (framing error) si le stop est absent. Parité paire/impaire.
  - **Bloquant vs interruption vs DMA** : `HAL_UART_Transmit` / `_IT` / `_DMA`. Le baudrate est le même dans les trois modes ; seule change la charge sur le CPU. Les modes IT et DMA partagent les callbacks `HAL_UART_TxCpltCallback` et `RxCpltCallback`.
  - Pac-Man : UART5, 115200 bauds, 8N1. Réception d'**un octet à la fois** (`HAL_UART_Receive_IT(handle,&rxByte,1)` relancé dans le callback) vers un **buffer circulaire** (`RingBuffer`). Message = `0xAA` (synchro) + type + payload de taille fixe `MSG_PAYLOAD_SIZE` + checksum (**type + somme du payload** modulo 256 ; trame de 11 octets, `MSG_PAYLOAD_SIZE` = 8). Sérialisation de structs avec `memcpy`. Un 0xAA dans le payload est sans danger si on est synchronisé ; sinon le checksum rejette le message. USART2 sert à `printf` vers le PC.
  - Défi du cours 10 : paquet `27-1-LP-B0-B1-B2-B3-CS` avec octet de bourrage (0 inséré après chaque 27).
- **I2C** : 2 lignes **open-drain** (SDA, SCL) avec résistances de pull-up, multi-maître et multi-esclave, adresses de 7 bits + bit R/W (0 = écriture), **MSB en premier**, ACK = SDA tiré à 0 au 9e coup d'horloge. START = SDA 1→0 pendant que SCL=1 ; STOP = SDA 0→1 pendant que SCL=1 ; Repeated START. Arbitrage en « wired-AND ». Vitesses de 100 k, 400 k et 3,4 M.
  - Lecture d'un registre : START, adr+W, ACK, n° de registre, ACK, Repeated START, adr+R, ACK, données (ACK du maître entre les octets), **NACK** au dernier, STOP (diapo 44 du guide, labo 4).
  - 3 sortes de « registres » à ne pas confondre : registres du CPU (R0-R15, sans adresse), registres des périphériques (memory-mapped), registres internes d'un capteur (adresses locales au capteur).
  - Pac-Man : I2C3, MPU-6050. `HAL_I2C_Mem_Read(hi2c, addr<<1, reg, 1, buff, 14, timeout)` à partir de `ACCEL_XOUT_H` (0x3B) : 14 octets = accéléro (0-5), température (6-7), gyro (8-13). Valeur = `(int16_t)(buff[0]<<8 | buff[1])` ; g = raw / acc_lsb. Registre `WHO_AM_I`.
- **SPI** : synchrone, full-duplex, 1 maître et plusieurs esclaves, SCLK/MOSI/MISO/SS̄ (actif bas, une ligne SS par esclave), pas d'ACK, plus rapide que l'I2C, 4 modes (CPOL, CPHA). **L'écran du projet est en SPI** (`hspi1`).
- RS-232 / RS-422 / RS-485 (tableau des distances et vitesses du cours 10) : matière secondaire.

### 4. DAC / ADC / DMA (cours 9, labos 4-5)
- **DAC** : V = Vref × D / (2^N − 1). 1 LSB = Vref/(2^N−1). Erreur maximale de ½ LSB si on arrondit, 1 LSB si on tronque. DAC à résistances pondérées : V = Vref·(Rref/R)·Σ Di·2^i. Effet de charge → buffer de sortie. 12 bits sur la carte (4096 niveaux, environ 0,806 mV/LSB à 3,3 V).
- **Chaîne audio du labo 4 / Pac-Man** : `TIM4 (TRGO sur update event) → DAC ← DMA (circulaire, Word) ← buffer en RAM`. Double buffer de taille 2K (dans Pac-Man, K = 256, soit 6,4 ms par moitié à 40 kHz) : callbacks `HAL_DAC_ConvHalfCpltCallbackCh1` (remplir la 1re moitié) et `HAL_DAC_ConvCpltCallbackCh1` (remplir la 2e). Démarrage avec `HAL_DAC_Start_DMA(..., DAC_ALIGN_12B_R)` + `HAL_TIM_Base_Start`.
  - **LUT et continuité de phase** : p[n+1] = p[n] + N·f/fe ; x = LUT[⌊p⌋ mod N]. On ne remet jamais la phase à zéro, donc pas de discontinuité au changement de note. Nyquist : fe ≥ 2f. Note MIDI : f = 440·2^((p−69)/12) ; un demi-ton = ×2^(1/12).
- **ADC à approximations successives (SAR)** : échantillonneur-bloqueur (RC : Vc = Vin(1−e^(−t/RC)), le temps d'échantillonnage doit permettre d'arriver à ½ LSB près) + comparateur + DAC interne + recherche binaire, **N cycles pour N bits**.
  - **T_ADC = T_échantillonnage + T_conversion.** QCM du guide : HSI 16 MHz, /4, échantillonnage de 9 cycles, 10 bits → 16 MHz/4/(9+10) = **0,21 MHz**.
  - Sortie = round((2^N−1)·Vin/Vref) (convention du cours) ; erreur ±½ LSB. Attention à la convention avec 2^N plages (Q6 du guide : 5 bits, Vref = 4 V, LSB = 4/32 ; les 5 étapes de la recherche binaire sont demandées).
  - Modes : canal unique ou balayage (scan), conversion unique ou continue, regular vs injected, déclenchement par timer, DMA, analog watchdog, alignement.
  - Pac-Man : ADC1 canal IN8 (potentiomètre → volume), 12 bits, `HAL_ADC_Start` / `PollForConversion` / `GetValue`.
- **DMA** : transferts sans le CPU. Registres CPAR (adresse périphérique), CMAR (adresse mémoire), CNDTR (nombre de données), CCR (configuration). Modes incrémental et **circulaire**. Interruptions half-transfer, transfer complete et error. Taille byte/halfword/word. Priorités. Chaque périphérique est relié à un canal ou stream précis.

### 5. Nombres décimaux (cours 11) – à maîtriser parfaitement
- **UQm.n** (m+n bits) et **Qm.n** (signé : m+n+1 bits, le bit de signe vaut −2^m). Valeur = entier / 2^n. Conversion vers le format : round(f × 2^n). Exemples du guide : UQ5.3 `10101.101` = 173/8 = 21,625 ; Q4.3 de même motif = −83/8 = −10,375.
- Addition : il faut le **même format**, sinon aligner avec des décalages (ASR pour un signé) et accepter de perdre des bits de poids faible pour éviter le débordement. Ex. Q3.28 + Q4.27 → Q5.26 : `ASR a,#2 ; ASR b,#1 ; ADD` (Q4 d'un ancien examen).
- Multiplication : Qa.b × Qc.d → Q(a+c+1).(b+d) en signé (UQ : (a+c).(b+d)). UQ16.16 × UQ16.16 : `UMULL` puis on garde les bits [47:16]. `SMULL` en signé. Division : on décale le dividende de n vers la gauche sur 64 bits avant de diviser.
- **IEEE 754** : (−1)^S × (1 + fraction) × 2^(E − biais). Biais de 127 en simple précision (1/8/23), 1023 en double (1/11/52). Exemples : 0xC1FF0000 = −31,875 ; 14,5 = 0x41680000. Valeurs spéciales : E=0 et F=0 → ±0 ; E=255 et F=0 → ±∞ ; E=255 et F≠0 → NaN. E=0 et F≠0 → **sous-normal** = F × 2^−126. Plus petit normal 2^−126, plus petit sous-normal 2^−149, plus grand ≈ 3,4·10^38.
- Arrondis : au plus proche (pair en cas d'égalité, avec bits guard/round/sticky), vers 0, vers +∞, vers −∞ (FPSCR[23:22]).
- **Formats « jouets »** fréquents à l'examen (Q3 d'un ancien examen : 8 bits = 1 signe + 4 exp + 3 mantisse, biais 7, pas de sous-normaux) : plus grand / plus petit positif, encodage en hex, addition avec troncature, nombre de représentations de 0, erreur maximale.
- FPU du Cortex-M4 : **simple précision seulement**, registres s0-s31 (d0-d15). Arguments et retour float dans s0, s1… `VLDR/VSTR/VMOV/VADD/VMUL/VDIV/VMLA/VCMP` + `VMRS APSR_nzcv, FPSCR`, `VCVT` (y compris fixe ⇄ float avec `#n`). Activer avec `SCB->CPACR |= 0xF<<20`. Sans FPU : `__aeabi_fmul` en logiciel. Empilement FPU paresseux (lazy stacking).

### 6. Classes C++ ⇄ assembleur (cours 6, cours 12, guide p. 64-78) – à maîtriser parfaitement
- Une méthode est une fonction dont le **1er argument caché est `this` dans R0**. Les arguments suivants vont dans R1 à R3 ; le retour dans R0 (R1:R0 sur 64 bits).
- Les attributs sont rangés **dans l'ordre de déclaration** (indépendamment de private/protected/public), avec **alignement naturel et padding**. La taille totale est arrondie à l'alignement maximal. Ex. du guide : `uint8_t enabled; int32_t value; int16_t step; int32_t limit;` → offsets 0, 4, 8, 12 et sizeof = 16. Les `__packed` struct n'ont pas de padding.
- **Name mangling** : `_ZN<len><Classe><len><méthode>E<types>` avec v=void, i=int, j=unsigned int, l=long, P=pointeur… Ex. `_ZN7Counter6updateEji`, `_ZN5Point4moveEii`, `_ZN5MyFIR3FIREPl`. `extern "C"` supprime le mangling (utilisé pour les callbacks HAL appelés depuis du C++).
- Charger un attribut avec le bon type : `LDRB` / `LDRSB` / `LDRH` / **`LDRSH`** (int16 signé) / `LDR`. Une comparaison signée se fait avec BLE/BGT, non signée avec BLO/BHS.
- Recette de traduction (cours 6, « Les étapes de la transformation ») : sauvegarder LR si la fonction en appelle une autre ; copier les arguments dans R4-R11 s'ils servent après un appel ; boucles = test + goto ; adresse d'un élément de tableau = base + offset × taille ; PUSH/POP des registres R4-R11 utilisés.
- **Bonus DSP** (guide p. 75-78, cours 12) : produit scalaire int16 → int64. Version simple : `LDRSH` + `MUL` + `ASR #31` + `ADDS/ADC`. Version optimisée : `LDR` (deux int16 à la fois) + **`SMLALD RdLo,RdHi,Rn,Rm`**, avec i += 2.
- Instructions DSP/SIMD à connaître : `SADD16/UADD16/QADD16/SHADD16`, `QSUB16`, `SMULBB/BT/TB/TT`, `SMULWB`, `SMMUL`, `SMLAD`, `SMLALD/SMLSLD(X)`, `SMLAL`, `SSAT/USAT`, `SEL` + flags GE, flag Q (saturation persistante). Exemples du cours 12 : vector_negate (QSUB16), vector_mean (SMLAD avec 0x00010001), vector_abs (SSUB16 + SEL). CMSIS-DSP : formats Q7, Q15, Q31.

## Théorie des laboratoires (comptent au final)

- **Labo 3 (GPIO, clavier, SysTick)** : périphériques en **memory-mapped I/O** avec décodage d'adresses (SRAM 0x20000000-0x2001FFFF, GPIO 0x40020000…). Registres `MODER`, `OTYPER`, `PUPDR`, `IDR`, `ODR`, `BSRR`. Clavier matriciel 4×4 sur 8 broches : **lignes en sortie open-drain, colonnes en entrée avec pull-up** ; on met une ligne à 0 à la fois et une colonne lue à 0 signale une touche enfoncée. Cela évite les courts-circuits ; il reste des risques de touches fantômes (ghosting). Pac-Man : `Keypad::update()`, `selectRow()`, `getFirstKeyPressed()`, port GPIOC. Le SysTick à 1 ms cadence deux compteurs séparés (clavier et rafraîchissement du jeu, FPS) qui lèvent des flags `volatile`. Un `printf` trop long dans le callback SysTick ralentit le jeu.
  - Snake : buffer circulaire `head/tail` avec `% maxLength`. Enum Direction {Right=0, Down=1, Left=2, Up=3}, direction opposée = (dir+2)%4. Touches 2/4/6/8. Classes `Game` et `Snake`, `cpp_main`.
- **Labo 4** : I2C et MPU-6050 (adresse fixée par la broche AD0) ; DAC + TIM4 + DMA + double buffer + LUT + continuité de phase (voir plus haut). Changer la forme d'onde (carrée, triangle) revient à modifier la LUT. Snake : contrôle par accéléromètre et mélodie d'au moins 20 notes.
- **Labo 5** : UART et protocole de messages, ADC (potentiomètre), PWM (LED RGB sur TIM1), input capture (ultrason sur TIM2 CH1, TRIG en PWM sur TIM2 CH2). Snake multijoueur par UART.

## Aide-mémoire des formules (bon candidat pour la feuille de notes)

```
Timer       : f_cnt = f_clk/(PSC+1) ; T_update = (PSC+1)(ARR+1)/f_clk
PWM1        : duty = CCR/(ARR+1)   PWM2 : duty = 1 − CCR/(ARR+1)
SysTick     : T = (LOAD+1)/f_clk
Capture     : Δt = (CCR2 − CCR1)/f_cnt ; distance = v_son·Δt/2
UART        : octets/s = baud/(1 + data + parité + stop)
              baud = f_PCLK/(8(2−OVER8)·USARTDIV)
DAC         : V = Vref·D/(2^N−1)   ADC : D = round((2^N−1)·Vin/Vref)
ADC         : T = T_sampling + N cycles ; f_max = f_ADC/(cycles_sample + N)
Vecteur IRQ : adresse = 4·(16 + IRQn) ; SysTick = 0x3C
Stacking    : 8 mots (32 o), R0 @SP … R12 @+16, LR @+20, PC @+24, xPSR @+28
EXC_RETURN  : F1 Handler/MSP, F9 Thread/MSP, FD Thread/PSP (E1/E9/ED avec FPU)
Q format    : val = entier/2^n ; Qa.b × Qc.d → Q(a+c+1).(b+d)
IEEE754 sp  : (−1)^S(1+F)2^(E−127) ; sous-normal F·2^−126
```

## Notes pour les prochaines sessions

- Ordre suggéré pour un étudiant qui part de zéro avec 2 jours : interruptions → virgule fixe/flottante → C++/assembleur → timers → ADC/DAC/DMA → communications → théorie des labos. Puis examens pratiques chronométrés au format Moodle.
- Pour créer des exercices, s'inspirer en priorité des exercices du guide de révision (diapos 16-20, 25-31, 37-40, 52-54, 60, 63, 70-78) et des « Exercices vivement suggérés » à la fin de chaque cours.
- Le défi de chaque cours (diapo « Le défi du jour ») fait aussi un bon exercice : `set_systick_period_us` en assembleur (cours 7), machine à états PWM (cours 8), ping-pong UART (cours 10), racine de 2 en entiers (cours 11), FIR en Q15 (cours 12).
