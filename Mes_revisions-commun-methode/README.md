# Mes_revisions – branche `commun-methode`

Cette branche contient **ce qui est réutilisable d'un cours à l'autre** : ma méthode d'apprentissage, mes préférences, les gabarits des documents et les outils. Les cours eux-mêmes sont chacun sur leur propre branche (voir la branche `main`).

## Contenu

| Fichier | Rôle |
|---|---|
| [`PREFERENCES_ET_METHODE.md`](PREFERENCES_ET_METHODE.md) | **Toutes mes consignes** pour Claude : comment j'apprends (en me questionnant constamment, de façon très interactive), format et style des documents, structure d'une section, types d'interactions, diaporamas, examens pratiques, git. À lire avant de démarrer un nouveau cours. |
| [`CLAUDE_modele.md`](CLAUDE_modele.md) | Modèle de `CLAUDE.md` à copier à la racine du dossier d'un nouveau cours. |
| [`gabarits/template_document.html`](gabarits/template_document.html) | Gabarit d'un document d'apprentissage interactif : Repères, But, « Tu dois être capable de », Difficulté, « Devine d'abord », un exemple de **chaque** type d'interaction (choix multiples, ordre, classement, liaison, grille, calcul, pas à pas, réponse rédigée, chrono), exercices d'examen, réponse courte, lexique. Le moteur JS est intégré. |
| [`gabarits/template_diaporama.html`](gabarits/template_diaporama.html) | Gabarit d'un diaporama animé pas à pas (complément visuel d'un document) : attributs `data-s`, `data-e`, `data-hl`, `data-txt`, `data-pos` expliqués en tête du fichier. |
| [`outils/ajouter_sigles.py`](outils/ajouter_sigles.py) | Ajoute la signification de chaque sigle à sa première apparition et un lexique en fin de document. Le dictionnaire actuel vient d'ELE3312 : le compléter pour chaque cours. |
| [`outils/r`](outils/r) | Commande de terminal pour les questions rapides (réponse en 2 à 4 phrases, petit modèle, sans historique). |
| [`exemples/construire_diaporama_ELE3312.py`](exemples/construire_diaporama_ELE3312.py) | Exemple complet : le script qui génère le diaporama des interruptions d'ELE3312 (schémas SVG animés). |
| [`outils/diapo_commun.py`](outils/diapo_commun.py) | Moteur commun des diaporamas animés (style sombre, navigation, animations pas à pas, QCM, lexique). Adapter `THEMES` au cours. |
| [`exemples/construire_diaporama_synthese_ELE3312.py`](exemples/construire_diaporama_synthese_ELE3312.py) | Exemple d'un script qui utilise le moteur commun : la grande synthèse finale d'ELE3312 (15 diapos). |

Ouvrir les deux gabarits dans un navigateur : tous les exemples fonctionnent, hors ligne.

## Démarrer un nouveau cours

1. Créer le dossier et la branche du cours (instructions dans le README de `main`).
2. Récupérer cette branche dans le dossier du cours :
   ```bash
   git fetch origin commun-methode
   git show origin/commun-methode:PREFERENCES_ET_METHODE.md > PREFERENCES_ET_METHODE.md
   git show origin/commun-methode:CLAUDE_modele.md > CLAUDE.md
   mkdir -p gabarits outils
   git show origin/commun-methode:gabarits/template_document.html > gabarits/template_document.html
   git show origin/commun-methode:gabarits/template_diaporama.html > gabarits/template_diaporama.html
   git show origin/commun-methode:outils/ajouter_sigles.py > outils/ajouter_sigles.py
   ```
3. Dire à Claude : « Lis `PREFERENCES_ET_METHODE.md` et les gabarits, puis remplis le `CLAUDE.md` à partir des documents du cours. »

## Mettre à jour

Quand je donne une nouvelle préférence dans un cours, elle est ajoutée au `CLAUDE.md` du cours **et** à `PREFERENCES_ET_METHODE.md` sur cette branche.
