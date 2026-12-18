# Mes préférences et ma méthode d'apprentissage (consignes pour Claude)

Ce document regroupe **toutes** les consignes que j'ai données pendant la préparation de l'examen final d'ELE3312 (décembre 2026).
Il sert à démarrer n'importe quel autre cours sans tout réexpliquer.
**À lire en entier avant de créer le premier document d'un nouveau cours.**
Les gabarits sont dans `gabarits/` : `template_document.html` (document d'apprentissage) et `template_diaporama.html` (diaporama animé).

Quand je donne une nouvelle préférence dans un cours, l'ajouter dans le `CLAUDE.md` du cours **et** ici (branche `commun-methode`), pour qu'elle serve aux cours suivants.

---

## 1. Qui je suis et comment j'apprends

- Étudiant en génie à Polytechnique Montréal. **Langue : français**, toujours.
- **J'apprends en agissant, pas par cœur.** J'ai du mal à retenir une information isolée ; je retiens quand je comprends la **logique**. Il faut donc expliquer le *pourquoi* de chaque règle, et me faire retrouver les règles plutôt que de me les faire apprendre.
- **Je me questionne constamment.** Le document doit me poser des questions tout le temps : avant l'explication (pour m'intriguer), pendant (pour vérifier), après (pour appliquer). Lire passivement ne marche pas pour moi.
- **Je dois être super interactif** : choix de réponses, glisser-déposer, relier, calculer, simulateurs, pas à pas. **Au moins 3 interactions par section.**
- **Peu de texte dans les synthèses** : je trouve vite qu'il y a « trop de texte ». Pour les résumés et la feuille de notes : **mots clés et formules**, **cartes mentales / schémas**, recettes en **chaînes de flèches** (ex. « mode → pile → SP − 0x20 → offsets »), pas de phrases.
- **Je me perds facilement** : il faut toujours me dire où je suis, à quoi sert ce que j'apprends et où ça mène (voir « Repères »).
- **J'ai beaucoup de difficultés avec les abréviations et le vocabulaire technique** : chaque sigle et chaque mot technique difficile est **surligné**, et une **infobulle** apparaît au-dessus quand je passe la souris dessus (voir section 4).
- Je pars souvent **de zéro** (cours manqués) : un document est un **apprentissage**, pas une simple révision. Chaque notion est expliquée avant les exercices.
- Quand j'ai eu du mal avec quelque chose (ex. le code d'un projet de labo), il faut l'expliquer **pas à pas, en partant du chemin d'exécution**, et relier chaque morceau à un thème du cours.

## 2. Méthode du tuteur (dans la conversation et dans les documents)

- Expliquer les concepts, puis **proposer des exercices sans donner la solution tout de suite**.
- Donner **un indice** quand je bloque, puis la solution, puis **corriger** ma réponse.
- Dans les documents : indice d'abord, solution cachée ensuite (`<details>`), et une **explication de la démarche** (3-4 phrases sur le *pourquoi* de chaque étape, pas seulement le résultat).
- **Questions rapides** : si j'écris un message qui commence par `-r`, répondre en **2 à 4 phrases simples**, sans outils ni document. La commande terminal `r` (voir `outils/r`) fait la même chose hors de la conversation.
- Dans les réponses en conversation aussi : développer un sigle la première fois qu'il apparaît.

## 3. Format des documents

- **Fichiers `.html` autonomes** enregistrés sur mon ordinateur (CSS et JS intégrés, aucune dépendance externe, lisibles hors ligne).
  **Pas** de documents claude.ai (Claude Docs / artifacts) : je n'y suis pas habitué et je veux garder mes fichiers.
- **Toujours en dark mode** (fond sombre, texte clair), sans exception, pour tout document visuel.
- **Couleurs** : j'aime la couleur, mais elle reste proche de l'environnement sombre : **fonds sombres teintés, bordure plus vive, texte pastel atténué**. Jamais d'aplats clairs et vifs (un fond mauve clair, c'était trop).
- **Aucun emoji, aucun dessin ASCII, aucune émoticône** (`(o)`, `:)`, `[##---]`…). Titres d'encadrés en texte simple. Les flèches typographiques (→, ⇄) sont correctes.
- **Documents autonomes** : je ne dois **jamais** avoir besoin d'ouvrir les diapos, le guide ou un document du professeur. Recopier les tableaux, schémas (HTML/SVG), énoncés et solutions. Jamais de « voir diapo N » comme renvoi obligatoire.
- Après chaque nouveau document : l'ajouter à la page d'accueil du cours (`00_COMMENCER_ICI.html`).

## 4. Structure d'un document d'apprentissage (voir `gabarits/template_document.html`)

Dans cet ordre :

1. **Barre du haut fixe** : boutons (recommencer toutes les questions, ouvrir/fermer les solutions) + fil d'Ariane `Accueil › Thème N/total · Nom › section courante` (mis à jour en JS).
2. **Encadré « Repères »** : carte de tous les thèmes avec le thème courant en surbrillance, vue d'ensemble du cours (le cadre jaune = là où je suis), à quoi sert le thème, où on se situe, **ce que l'examen demande**.
3. Encadré « Comment utiliser ce document (≈ durée) » et sommaire.
4. **Chaque section** :
   - un encadré bleu **« But : »** ;
   - un encadré vert **« Tu dois être capable de : »** avec une tâche concrète, chiffrée si possible ;
   - un mini-encadré rouge **« Difficulté : 3/5 · moyenne »** (1 très facile … 5 très difficile) ;
   - une question **« Devine d'abord »** sur ce que je ne connais pas encore ;
   - l'explication (logique, schéma, image mentale, piège) ;
   - **au moins 3 interactions** sur la logique.
5. **Exercices au format de l'examen** : choix multiples style Moodle (« Toutes ces réponses », « Aucune de ces réponses »…), puis questions développées notées en points avec un temps maximal et un chrono (« Question no 5 (4 points, maximum 10 minutes) »), indice puis solution cachés.
6. **1 ou 2 questions à réponse courte** (2 ou 3 phrases) avec une réponse type cachée.
7. **Pour ta feuille de notes** (formules à recopier à la main) et **liste de contrôle** à cocher (sauvegardée dans le navigateur).
8. **Lexique des sigles et du vocabulaire** du document (deux tableaux alphabétiques).

**Sigles et vocabulaire : infobulles** (adopté le 10 déc. 2026, remplace les parenthèses) :
- le mot est **surligné** dans le texte (soulignement pointillé + fond teinté léger) : **violet = sigle**, **turquoise = mot de vocabulaire** ;
- quand je passe la souris dessus (**sans cliquer**), un petit encadré sombre apparaît **au-dessus** du mot : le mot en gras, puis une description rapide (pour un sigle : `<i>nom anglais complet</i> : explication très courte`) ; s'il n'y a pas de place au-dessus, il apparaît en dessous ;
- balisage : `<span class="vt" tabindex="0" data-t="FPU">FPU<span class="vtip">…</span></span>` (ajouter `voc` pour le vocabulaire) ; CSS `.vt`, `.vtip`, `#vtbox` et petit script en bas du document ;
- chaque mot est surligné à sa **première apparition dans chaque section ou question** (on peut arriver n'importe où) ;
- **rester léger** : seulement les sigles et les mots **techniques qu'on ne devine pas** (ex. préemption, rapport cyclique, sous-normal, padding, open-drain, name mangling). **Jamais les mots courants du cours** (timer, front, interruption, pile, flag, priorité, canal, méthode, bus…) : trop de surlignage, c'était trop lourd ;
- une ligne sous le titre explique les deux couleurs ; le texte caché des infobulles ne doit pas être recopié par les boutons d'export.
Méthode : écrire le document avec les sigles en clair, passer `outils/ajouter_sigles.py` (sigles), puis `outils/ajouter_infobulles.py` (transforme les parenthèses en infobulles et ajoute le vocabulaire ; les dictionnaires `E` et `VOCAB` sont à compléter pour chaque cours ; le script ne touche pas aux blocs de code, aux titres, aux liens ni aux éléments à glisser-déposer).

## 5. Les interactions (moteur JS commun, balisage déclaratif `.ix`)

Le moteur est en bas de `template_document.html`. On n'écrit que du HTML :

| Type | Balisage | Usage |
|---|---|---|
| `mcq` | `.opts > button.opt` (+ `data-ok` sur la ou les bonnes ; `data-multi` si plusieurs) | choix de réponses |
| `mcq first` | même chose, classe `first` | question « Devine d'abord » |
| `order` | `ul.src > li` dans le bon ordre, `ul.extra` = distracteurs, `data-mono` pour du code | glisser-déposer dans des cases |
| `sort` | `data-buckets="A\|B"`, `li data-b="0"` | classer dans des colonnes |
| `match` | `li > span + span` (paires correctes) | relier des points |
| `grid` | `data-opts="Vrai\|Faux"`, `li data-a="0"` | un choix par ligne |
| `fill` | `input.blank data-ans="0x58\|88"` | calculs ; hexadécimal et décimal acceptés |
| `stepper` | `.step > h4` | film pas à pas |
| `explorer` | `.lab data-w="nom"` + widget JS | simulateur où je change des valeurs |
| `write` | `.fb` = réponse type | réponse rédigée |
| chrono | `<div class="timer" data-min="10">` | questions d'examen |

Chaque interaction a **« Recommencer »** et une **« Explication de la démarche »** (le `.fb`) qui apparaît après « Vérifier ».

**Règles de correction (importantes)** :
- Après « Vérifier », **seule la bonne réponse passe en vert, jamais de rouge**.
- Pour les glisser-déposer et les liaisons : **seuls les éléments que j'avais bien placés passent en vert** ; ceux qui ont été replacés par la correction (avec une animation) restent **en gris pointillé**, pour que je voie mes erreurs.

## 6. Diaporamas animés (voir `gabarits/template_diaporama.html`)

- Format : **HTML plein écran**, une diapo à la fois, flèche droite / Espace = étape suivante, flèche gauche = revenir, `R` = recommencer, barre de progression, points pour sauter. Adresse `#5.3` = diapo 5, étape 3.
- **Le but est de visualiser la matière** (processus, mémoire, signaux), en **complément** du document de révision : pas un résumé du document.
- **1 ou 2 diapos par section**, et **au plus 2 diapos de révision** (ex. l'exercice d'examen et la feuille de notes).
- **Le plus de représentations visuelles possible**, avec des **animations pas à pas** : les schémas SVG se construisent étape par étape, avec une légende par étape (j'ai beaucoup aimé ces animations).
- Quelques petites questions (QCM, calcul) dans certaines diapos.
- Une ligne « Sigles introduits ici » sur chaque diapo et un lexique à la fin.
- En plus d'un diaporama par thème : un **diaporama 0 des prérequis** (ce que j'étais censé savoir avant, ex. la matière de l'intra) et un **grand diaporama de synthèse finale** qui montre le système entier (ex. tout ce qui se passe dans le microcontrôleur en même temps, sur l'exemple du projet). Demandé le 9 déc. 2026.
- Technique : un script générateur par diaporama et **un moteur commun** (`outils/diapo_commun.py` : CSS, JS de navigation et d'animation, aides `slide`, `caps`, `sig`, `lexique`, `T`, `codebox`). Corriger le moteur une fois corrige tous les diaporamas ; adapter la liste `THEMES` au cours.
- Vérifier le rendu par captures d'écran : `firefox --headless --no-remote --profile <dossier> --window-size=1290,790 --screenshot sortie.png "file:///chemin.html#5.3"`.

## 7. Examens pratiques

- Reproduire le format réel de l'examen (Moodle : choix multiples et questions développées en points avec temps maximal), chronométrés.
- S'inspirer en priorité des anciens examens et du guide de révision du cours.
- Fichiers `examen_pratique_N.html`, mêmes règles de style (dark mode, infobulles, lexique).
- **Corrigé détaillé à chaque numéro** (`details.sol`) + « Explication de la démarche » (`details.why`) : quand je manque de temps, je regarde le corrigé tout de suite.
- **Cases pour programmer** (`textarea.code`) et cases de calcul (décimal, hexadécimal ou binaire acceptés), **correction automatique** des choix multiples et des cases numériques, points vérifiés affichés en haut, chrono, réponses gardées dans le navigateur.
- Pour le code et les réponses ouvertes : bouton **« Demander à Claude si ma réponse est bonne »** (ouvre `https://claude.ai/new?q=` avec la question, ma réponse et le corrigé ; texte aussi copié).
- Au bas de chaque question, un encadré bleu **« Pour revoir cette matière »** avec des liens (nouvel onglet) vers la **section exacte** des documents de révision.
- Bouton **« Exporter mes réponses »** : texte avec [JUSTE] / [FAUX] / [VIDE] / [À CORRIGER PAR CLAUDE] pour chaque case ; quand je le colle, analyser mes erreurs par concept et compléter ma feuille de notes.
- **Ma note** : petite case « Ma note : __ / N » sous chaque question corrigée par Claude, compteur de ma note en haut à côté du chrono, avec une animation (les points gagnés sautent jusqu'au compteur, qui monte graduellement), et bouton « Calculer ma note finale » (script `outils/ajouter_note_examen.py`).

### Anciens examens et examens formatifs du prof : fidélité d'abord (18 déc. 2026)

Ces règles **remplacent** celles ci-dessus quand le document vient du prof :

- **Le plus fidèle possible à l'original** : même mise en page, mêmes énoncés mot pour mot, figures d'origine, barèmes, zones de réponse et numérotation. Ça doit ressembler à un vrai examen.
- **Pas de page de présentation** : commencer directement au premier problème.
- **Rien d'ajouté dans l'examen** : pas de contexte, d'infobulles, de lexique, d'indices ni de liens « Pour revoir cette matière ».
- Ce que j'aime garder : le **dark mode**, les **animations** et le **chrono** (durée réelle de l'examen, avec pause).
- **Points en direct** : total et sous-totaux toujours visibles en haut ; chaque réponse finale est vérifiée quand je l'entre, et le total monte avec une petite animation. Sous chaque question, je peux écrire moi-même mes points, **décimales acceptées** (ma note remplace alors le calcul automatique).
- **Corrigé du prof** recopié fidèlement, caché au départ, à afficher ou masquer par étape, par question ou au complet. Des **commentaires** (pièges, vérifications, quoi écrire sur la copie) s'y ajoutent, visuellement distincts et masquables séparément.
- Windows a les animations désactivées sur mon ordinateur : ne pas faire dépendre les animations que je demande de `prefers-reduced-motion`.
- Exemple complet : `outils/construire_examen_cahier.py`, `contenu_examen_cahier.py` et `gabarit_examen_cahier.html` (branche `ELE3400-electrotechnique`).

## 8. Organisation des fichiers d'un cours

```
~/Documents/SIGLE/
├── 00_COMMENCER_ICI.html     page d'accueil : ordre d'étude, carte du dossier
├── 1_mes_documents/          tout ce que Claude prépare pour moi
├── 2_documents_du_prof/      originaux du professeur (jamais sur GitHub)
├── 3_projet_.../             code des labos (jamais sur GitHub)
├── outils/                   scripts (sigles, diaporamas…)
└── CLAUDE.md                 contexte du cours + préférences (copier CLAUDE_modele.md)
```

- **Mettre à jour le `CLAUDE.md` du cours** chaque fois que j'exprime une préférence ou que je demande que quelque chose soit toujours fait d'une certaine façon.

## 9. Git (dépôt public `github.com/ouicmoijim/Mes_revisions`)

- **Une branche par cours** (`SIGLE-sujet`), `main` = index des cours dans son README, `commun-methode` = ce qui est réutilisable (ce document, les gabarits, les outils).
- **Le dépôt est public** : ne **jamais** ajouter les documents du professeur ni le code des projets de labo (dans le `.gitignore`).
- Faire un commit et un push **seulement quand je le demande**.
- **À chaque nouvelle branche de cours, adapter les README** : ajouter la ligne du cours au tableau du README de `main` (cours, branche, session, dossier local) et écrire un `README.md` propre au cours sur sa branche (contenu des dossiers, ce qui n'est pas publié).

## 10. Démarrer un nouveau cours (checklist pour Claude)

1. Lire ce document et regarder les deux gabarits (les ouvrir dans un navigateur).
2. Créer le dossier du cours avec la structure ci-dessus et un `CLAUDE.md` à partir de `CLAUDE_modele.md`.
3. Lire les documents du prof (diapos, guide de révision, anciens examens) et remplir le `CLAUDE.md` : conditions de l'examen, thèmes et poids, faits vérifiés, aide-mémoire.
4. Faire `0_plan_etude.html`, puis un document d'apprentissage par thème (gabarit), puis les diaporamas si je les demande, puis les examens pratiques.
5. Passer `outils/ajouter_sigles.py` puis `outils/ajouter_infobulles.py` sur chaque document (compléter les dictionnaires avec les sigles et le vocabulaire technique du cours).
6. Ajouter chaque document à `00_COMMENCER_ICI.html`.
