# Mes_revisions

C'est où il y a toutes les révisions de mes cours que j'ai faites par itérations avec l'aide de Claude Code.

## Organisation : une branche par cours

La branche `main` sert seulement d'index. **Chaque cours a sa propre branche**, et sur mon ordinateur chaque cours est dans son propre dossier, qui est un clone positionné sur la branche du cours.

| Cours | Branche | Session | Dossier local |
|---|---|---|---|
| ELE3312 – Microcontrôleurs et applications | [`ELE3312-microcontroleur`](../../tree/ELE3312-microcontroleur) | Automne 2026 | `~/Documents/ELE3312` |
| ELE3400 – Électrotechnique | [`ELE3400-electrotechnique`](../../tree/ELE3400-electrotechnique) | Automne 2026 | `~/Documents/ELE3400` |

Nom des branches : `SIGLE-sujet` (ex. `ELE3312-microcontroleur`).

## Branche commune : `commun-methode`

La branche [`commun-methode`](../../tree/commun-methode) contient ce qui sert à **tous** les cours : ma méthode d'apprentissage et mes préférences (`PREFERENCES_ET_METHODE.md`), un modèle de `CLAUDE.md`, les gabarits des documents interactifs et des diaporamas animés, et les outils (sigles, questions rapides). **À lire en premier quand je commence un nouveau cours.** Sur mon ordinateur : `~/Documents/COMMUN`.

## Ajouter un nouveau cours

```bash
mkdir ~/Documents/SIGLE && cd ~/Documents/SIGLE
git init -b SIGLE-sujet
git remote add origin https://github.com/ouicmoijim/Mes_revisions.git
git fetch origin && git reset --soft origin/main   # part de main
# récupérer la méthode et les gabarits (voir le README de commun-methode)
git fetch origin commun-methode
# ... ajouter les fichiers, un README.md propre au cours et un .gitignore ...
git add -A && git commit -m "SIGLE : premiers documents"
git push -u origin SIGLE-sujet
```

Puis ajouter une ligne au tableau ci-dessus (sur la branche `main`) : Claude le fait à chaque nouvelle branche de cours, en adaptant aussi ce README si la procédure change.

## Retrouver un cours sur un autre ordinateur

```bash
git clone -b ELE3312-microcontroleur https://github.com/ouicmoijim/Mes_revisions.git ELE3312
```
