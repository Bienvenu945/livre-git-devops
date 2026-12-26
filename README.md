# Git, GitHub & GitHub Actions — De zéro à expert

Manuel universitaire modulaire consacré à Git, GitHub et GitHub Actions, destiné aux étudiants de premier cycle universitaire, aux développeurs débutants et aux autodidactes.

L'ouvrage est progressif : il part des fondations du contrôle de version distribué et conduit jusqu'aux usages avancés de GitHub Actions, en distinguant systématiquement théorie, démonstration et pratique.

## État d'avancement

| Module | Chapitre | État |
|--------|----------|------|
| 1 — Fondations de Git | 01 — Philosophie du contrôle de version distribué | Rédigé |
| 1 — Fondations de Git | 02 — Cycle de vie des fichiers et premiers commits | Rédigé |
| 1 — Fondations de Git | 03 — Annulation et récupération des modifications | Rédigé |
| 2 — Gestion des branches | 04 — Branches, fusion et résolution de conflits | Rédigé |
| 2 — Gestion des branches | 05 — Réécriture de l'historique | Rédigé |
| 3 — Collaboration avec GitHub | 06 — Dépôts distants et authentification | Rédigé |
| 3 — Collaboration avec GitHub | 07 — Pull Requests, Forks, Issues | À venir |
| 4 — Automatisation avec GitHub Actions | 08 — Anatomie d'un workflow et syntaxe YAML | À venir |
| 4 — Automatisation avec GitHub Actions | 09 — Intégration continue | À venir |
| 4 — Automatisation avec GitHub Actions | 10 — Déploiement continu, environnements et secrets | À venir |
| 5 — Niveau expert et dépannage | 11 — Stratégies de branches et protection | À venir |
| 5 — Niveau expert et dépannage | 12 — Réparation de dépôt | À venir |
| 5 — Niveau expert et dépannage | 13 — GitHub Actions avancé | À venir |

Version courante : 0.2 — novembre 2026.

## Structure du projet

```text
livre-git-devops/
├── livre-git.tex                  Document principal (classe report + exo7book)
├── exo7book.sty                 Style principal (options screen / print)
├── exo7book-screen.sty          Mise en page, titres, environnements pédagogiques
├── exo7book-common.sty          Langue, couleurs, figures, listings
├── exo7tikz.sty                Styles TikZ partagés
├── README.md
├── autres/
│   └── preface.tex
├── controle-version/
│   ├── ch_controle_version.tex  Chapitre 01
│   ├── figures/
│   └── codes/
├── cycle-vie-fichiers/
│   ├── ch_cycle_vie.tex         Chapitre 02
│   ├── figures/
│   └── codes/
├── annulation/
│   ├── ch_annulation.tex        Chapitre 03
│   ├── figures/
│   └── codes/
├── branches/
│   ├── ch_branches.tex          Chapitre 04
│   ├── figures/
│   └── codes/
├── rebase/
│   ├── ch_rebase.tex            Chapitre 05
│   ├── figures/
│   └── codes/
├── depots-distants/
│   ├── ch_depots_distants.tex   Chapitre 06
│   ├── figures/
│   └── codes/
├── collaboration/                 Chapitre 07 (à venir)
├── workflows/                     Chapitre 08 (à venir)
├── integration-continue/          Chapitre 09 (à venir)
├── deploiement/                   Chapitre 10 (à venir)
├── strategies-branches/           Chapitre 11 (à venir)
├── reparation/                     Chapitre 12 (à venir)
└── actions-avancees/              Chapitre 13 (à venir)
```

Chaque chapitre occupe un dossier autonome, avec ses propres sous-dossiers `figures/` et `codes/`. Il est importé dans `livre-git.tex` au moyen de la commande `\import`. Un chapitre n'est décommenté dans le document principal qu'une fois sa rédaction validée.

## Dépendances

- Distribution LaTeX complète : TeX Live (Linux, macOS) ou MiKTeX (Windows).
- Classe de document : `report` (standard).
- Packages principaux : `standalone`, `import`, `tcolorbox`, `listingsutf8`, `titlesec`, `tikz`, `hyperref`, `babel-french`, `microtype`, `mathdesign` (ou `charter` en repli).
- Moteur de compilation : `pdfLaTeX`.

Vérification rapide de la disponibilité des packages :

```bash
kpsewhich exo7book.sty
kpsewhich standalone.sty
kpsewhich import.sty
kpsewhich babel-french.sty
```

## Compilation

### Compilation du livre entier

Depuis la racine du projet :

```bash
latexmk -pdf livre-git.tex
```

Sans `latexmk`, deux passes sont nécessaires pour la table des matières et les références croisées :

```bash
pdflatex livre-git.tex
pdflatex livre-git.tex
```

Le fichier produit est `livre-git.pdf`.

### Compilation d'un chapitre isolé

L'architecture repose sur le package `standalone` et la variable `\mainfolder` définie dans `exo7book.sty`. Chaque chapitre est donc compilable seul, depuis son propre dossier, avec la même charte graphique que le livre complet :

```bash
cd controle-version/
latexmk -pdf ch_controle_version.tex
```

Le PDF est produit dans le dossier du chapitre. Les chemins vers les figures (`figures/`) et les codes (`codes/`) sont résolus relativement au dossier du chapitre, ce qui est le comportement attendu.

Limites de la compilation isolée : les références croisées vers d'autres chapitres apparaissent en `??`, et le titre du chapitre s'affiche sans numéro (comportement voulu par `\ifstandalone` dans `exo7book-screen.sty`).

## Nettoyage des fichiers auxiliaires

```bash
latexmk -c livre-git.tex
```

Ou, pour supprimer aussi le PDF :

```bash
latexmk -C livre-git.tex
```

## Ajouter un nouveau chapitre

1. Créer un dossier portant le nom du chapitre (par exemple `branches/`), avec ses sous-dossiers `figures/` et `codes/`.
2. Y placer le fichier source, par exemple `ch_branches.tex`, en respectant la structure pédagogique imposée : introduction, objectifs, cours théorique, démonstrations, travaux pratiques, pièges et bonnes pratiques, quiz d'auto-évaluation, synthèse, bibliographie.
3. Le fichier doit commencer par :

```latex
\documentclass[class=report,12pt,crop=false]{standalone}
\usepackage[screen]{../exo7book}

\begin{document}
\chapitre{Titre du chapitre}
% ...
\finchapitre
\end{document}
```

4. Décommenter la ligne correspondante dans `livre-git.tex` :

```latex
\import{branches/}{ch_branches.tex}
```

5. Compiler le chapitre isolément pour vérifier, puis le livre entier.

## Convention de commits

Les messages de commit suivent une convention simple et lisible :

- `Ajout du chapitre NN : <titre>` pour un nouveau chapitre ;
- `Correction chapitre NN : <description>` pour une correction ;
- `Mise à jour préface` pour les pages liminaires ;
- `Configuration : <description>` pour les fichiers de projet (`.gitignore`, workflow, styles, etc.).

Le chapitre 02 présente la convention Conventional Commits, qui pourra être adoptée lorsque l'équipe du livre le jugera utile.

## Publication automatique du PDF (optionnel)

Un workflow GitHub Actions peut compiler l'ouvrage à chaque push sur la branche principale et publier le PDF produit comme artifact.

Le fichier correspondant serait placé dans `.github/workflows/latex.yml`.

## Licence

© 2026 — Bienvenu945

Cet ouvrage est distribué sous licence **Creative Commons
Attribution – Pas d'utilisation commerciale – Partage dans les mêmes conditions 4.0 International (CC BY-NC-SA 4.0)**.

Vous êtes libre de :

- **Partager** — copier, distribuer et communiquer le contenu par tout moyen ou sous tout format ;
- **Adapter** — remixer, transformer et créer à partir de ce contenu.

Selon les conditions suivantes :

- **Attribution (BY)** — Vous devez créditer l'auteur, fournir un lien vers la licence et indiquer si des modifications ont été effectuées.
- **Pas d'utilisation commerciale (NC)** — Vous ne pouvez pas utiliser ce contenu à des fins commerciales sans autorisation préalable de l'auteur.
- **Partage dans les mêmes conditions (SA)** — Si vous modifiez, transformez ou créez à partir de ce contenu, vous devez distribuer vos contributions sous la même licence.

Aucune restriction supplémentaire — Vous ne pouvez pas appliquer de conditions légales ou de mesures techniques qui empêchent les autres d'exercer les droits accordés par cette licence.

Licence complète :
https://creativecommons.org/licenses/by-nc-sa/4.0/

Cette licence s'applique au contenu pédagogique, aux textes, aux illustrations et aux ressources originales de cet ouvrage, sauf mention contraire.

Les marques Git, GitHub et GitHub Actions, ainsi que leurs logos, restent la propriété de leurs détenteurs respectifs.
