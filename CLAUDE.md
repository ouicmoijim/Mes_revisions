# ELE3400 – Électrotechnique (Polytechnique Montréal, automne 2026)

## Contexte de l'étudiant (à lire en premier)

- **Examen final : samedi 19 décembre 2026.** Dossier préparé le 10 décembre 2026.
- Langue : **français**. Professeur : Alex Mouapi.
- Préférences complètes : `Mes_revisions-commun-methode/PREFERENCES_ET_METHODE.md`. En bref : HTML autonomes hors ligne, **dark mode**, aucun emoji ni ASCII art, couleurs sombres teintées / bordures vives / texte pastel, sigles expliqués + lexique, diaporamas animés pas à pas avec QCM et petits calculs, **au plus 2 diapos de révision** par diaporama, correction : seule la bonne réponse en vert, jamais de rouge. Pas de documents claude.ai (artifacts / Claude Docs).
- Documents déjà créés : diaporamas ch. 1-5 (révision), 6, 7, 8 dans `résumés Diaporama/` ; exercices ch. 6, 7, 8 et examen formatif corrigé dans `exercices/` ; page d'accueil `00_COMMENCER_ICI.html`.

## Conditions de l'examen

- Aide-mémoire (`notes du prof/Aide_Memoire_Examen_Final_ELE3400_A2026.pdf`) : ch. 3 section 5 (transformateur monophasé), ch. 4, 5, 7, 8. **Le ch. 6 (machine CC) n'y est pas.**
- Examen formatif dans `notes du prof/` : ne pas recopier ses données dans les exercices de révision.

## Structure du dossier

| Dossier / fichier | Contenu |
|---|---|
| `00_COMMENCER_ICI.html` | Page d'accueil (y ajouter chaque nouveau document) |
| `résumés Diaporama/` | Diaporamas générés |
| `notes du prof/` | Originaux du professeur (jamais sur GitHub) |
| `exercices/` | `exercices_ch6/7/8_*.html`, `examen_formatif_final_corrige.html` |
| `outils/` | `diapo_commun.py` (diaporamas), `doc_commun.py` (documents : CSS + moteur du gabarit, tolérance numérique data-tol), `construire_diaporama_*.py`, `construire_exercices.py`, `construire_examen_formatif.py` |

**Git** : branche `ELE3400-electrotechnique` du dépôt public `github.com/ouicmoijim/Mes_revisions`. À chaque nouvelle branche de cours, adapter les README (ligne du cours dans le tableau du README de `main` + `README.md` propre au cours sur sa branche). Commit et push seulement sur demande. Ne jamais publier les documents du prof. `examen_formatif_final_corrige.html` recopie l'énoncé du prof : demander avant de le pousser sur le dépôt public.

## Notation du cours

Point décimal, j, barre sur les phaseurs, convention récepteur, p = nombre **total** de pôles (ch. 6-7), pertes en p minuscule (p_js, p_jr, p_fer, p_méc, p_t).

## Faits vérifiés (machines de référence du cours)

- MCC-24 (ch. 6) : 24 V, 150 A, 1800 tr/min, R_a 0.016 Ω à 75 °C, kΦ 0.1146, E 21.60 V, P_c 180 W, η 80 %.
- MAS-075 (ch. 7) : 3/4 HP, 230 V, 2.4 A, 1725 tr/min, 4 pôles, R_LL 6.5 Ω ; R1 3.25, R2' 2.533, X_éq 11.146, X_m 103.94 Ω ; T_d 4.51, T_max 9.44 (1407 tr/min), T_n 3.10 N·m.
- Ch. 8 : Dyn1 500 kVA 25 kV/600 V (m 72.17, m_g 41.67) ; banc Yd1 3×50 kVA 7200/600 V (m_g 20.78) ; exemple 8.5 : V_Ls 12 515 V, η 98.2 %. Indice : V_AB à 0°, h = (θ_AB − θ_ab)/30°.
