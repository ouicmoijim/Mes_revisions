# ELE3400 – Électrotechnique (Polytechnique Montréal, automne 2026)

## Contexte de l'étudiant (à lire en premier)

- **Examen final : samedi 19 décembre 2026.** Dossier préparé le 10 décembre 2026.
- Langue : **français**. Professeur : Alex Mouapi.
- Préférences complètes : `Mes_revisions-commun-methode/PREFERENCES_ET_METHODE.md`. En bref : HTML autonomes hors ligne, **dark mode**, aucun emoji ni ASCII art, couleurs sombres teintées / bordures vives / texte pastel, sigles expliqués + lexique, diaporamas animés pas à pas avec QCM et petits calculs, **au plus 2 diapos de révision** par diaporama, correction : seule la bonne réponse en vert, jamais de rouge. Pas de documents claude.ai (artifacts / Claude Docs). **Ancien examen ou examen formatif du prof : le plus fidèle possible à l'original** (sans page de présentation, contexte ni liens), mais avec dark mode, animations, chrono et points en direct (détails : section 7 des préférences).
- Documents déjà créés (refaits le 15 décembre 2026 à partir des seules notes du prof ; ch. 6 et révision ch. 1-5 supprimés à la demande de l'étudiant) : diaporamas courts d'introduction visuelle ch. 3, 4, 5, 7, 8 dans `résumés Diaporama/` ; notes de cours interactives ch. 3, 4, 5, 7, 8 dans `notes de cours/` (accent sur l'examen formatif, simulateurs) ; exercices ch. 7, 8 et examen formatif corrigé dans `exercices/` ; guide corrigé du devoir récapitulatif (8 questions, 16 déc.) dans `exercices/devoir_recapitulatif.html` ; ancien examen final corrigé au même format (17 déc. ; même questionnaire que l'examen formatif) dans `recapitulatif/ancien_examen_corrige.html` ; aide-mémoire interactif (17 déc. ; recopie fidèle du PDF, fond blanc par exception voulue, variables cliquables : contexte, définition, représentation, unités) dans `exercices/aide_memoire.html` ; page d'accueil `00_COMMENCER_ICI.html`.

## Conditions de l'examen

- Aide-mémoire (`recapitulatif/Aide_Memoire_Examen_Final_ELE3400_A2026.pdf`, aussi dans `notes du prof/`) : ch. 3 section 5 (transformateur monophasé), ch. 4, 5, 7, 8. **Le ch. 6 (machine CC) n'y est pas.**
- Examen formatif (recopié dans `exercices/examen_formatif_final_corrige.html`) : ne pas recopier ses données dans les exercices de révision.

## Structure du dossier

| Dossier / fichier | Contenu |
|---|---|
| `00_COMMENCER_ICI.html` | Page d'accueil (y ajouter chaque nouveau document) |
| `résumés Diaporama/` | Diaporamas `diaporama_chN_*.html` (N = 3, 4, 5, 7, 8) |
| `notes de cours/` | Notes de cours `notes_chN_*.html` (N = 3, 4, 5, 7, 8) |
| `documents prof/` | Chapitres 3, 4, 5, 7, 8 du professeur en PDF (jamais sur GitHub) |
| `exercices/` | `exercices_ch7/8_*.html`, `examen_formatif_final_corrige.html` |
| `feuille_de_notes.html` | Formules absentes de l'aide-mémoire et concepts en mots clés (par `outils/construire_feuille_notes.py`) |
| `exercices/devoir_recapitulatif.html`, `exercices/aide_memoire.html` | Dans `exercices/` depuis le 18 déc. (déplacés par l'étudiant, qui a aussi supprimé `ancien_examen_corrige.html`) ; aide-mémoire construit par `outils/construire_aide_memoire.py` |
| `outils/` | `construire_examen_cahier.py` + `contenu_examen_cahier.py` + `gabarit_examen_cahier.html` + `construire_examen_ipad.py` (version iPad : `exercices/examen_formatif_ipad.pdf` à annoter dans GoodNotes et `examen_formatif_ipad_corrige.pdf`) (examen formatif : cahier fidèle au PDF du prof, refait le 18 déc. : aucun contexte ni lien vers les notes, pointage en direct, minuterie, corrigé du prof commenté ; figures dans `figures_examen/`), `diapo_commun.py` (diaporamas), `doc_commun.py` (documents : CSS + moteur du gabarit, tolérance numérique data-tol), `diapo_intro.py` (aides des diaporamas courts), `notes_commun.py` (notes : repères, simulateurs JS), `construire_diaporama_chN.py`, `construire_notes_chN.py`, `construire_exercices.py`, `construire_examen_formatif.py` (ne sert plus qu'aux figures de l'ancien examen) (lancer avec `python -X utf8`) |

**Git** : branche `ELE3400-electrotechnique` du dépôt public `github.com/ouicmoijim/Mes_revisions`. À chaque nouvelle branche de cours, adapter les README (ligne du cours dans le tableau du README de `main` + `README.md` propre au cours sur sa branche). Commit et push seulement sur demande. Ne jamais publier les documents du prof. Les documents qui recopient l'énoncé du prof (examen formatif, versions iPad, aide-mémoire) sont sur le dépôt public avec l'accord de l'étudiant (18 déc. 2026).

## Notation du cours

Point décimal, j, barre sur les phaseurs, convention récepteur, p = nombre **total** de pôles (ch. 6-7), pertes en p minuscule (p_js, p_jr, p_fer, p_méc, p_t).

## Faits vérifiés (machines de référence du cours)

- MCC-24 (ch. 6) : 24 V, 150 A, 1800 tr/min, R_a 0.016 Ω à 75 °C, kΦ 0.1146, E 21.60 V, P_c 180 W, η 80 %.
- MAS-075 (ch. 7) : 3/4 HP, 230 V, 2.4 A, 1725 tr/min, 4 pôles, R_LL 6.5 Ω ; R1 3.25, R2' 2.533, X_éq 11.146, X_m 103.94 Ω ; T_d 4.51, T_max 9.44 (1407 tr/min), T_n 3.10 N·m.
- Ch. 8 : Dyn1 500 kVA 25 kV/600 V (m 72.17, m_g 41.67) ; banc Yd1 3×50 kVA 7200/600 V (m_g 20.78) ; exemple 8.5 : V_Ls 12 515 V, η 98.2 %. Indice : V_AB à 0°, h = (θ_AB − θ_ab)/30°.
