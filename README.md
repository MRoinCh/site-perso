# Personal Website & Research Notes (Quarto)

Dépôt source de mon site personnel et des mes notes de recherche, construit avec Quarto dans un style éditorial inspiré de Distill.pub.

## 1. Structure du dépôt

```
site-perso/
├── _quarto.yml                 # Configuration globale (navbar, footer, thème Cosmo, grille, KaTeX)
├── styles.css                  # Design system personnalisé (palette #0C5A85/#0E6391, OJS, grilles, typographie)
├── index.qmd                   # Page d'accueil (template Solana, bio, liens rapides)
├── blog.qmd                    # Page "Research Notes" (listing automatique des billets)
├── assets/
│   ├── img/                    # Favicon et photo de profil
│   └── pdf/                    # Notes techniques et CV en PDF (ex. 01-multi-head-attention-dmft.pdf)
└── posts/
    ├── _metadata.yml           # Métadonnées partagées (cap-location: margin, citation: true, etc.)
    ├── 01-attention-specialization-statics/
    │   ├── index.qmd           # Billet 1 : limites online, répliques RS, gap statistique-computationnel
    │   ├── references.bib      # Bibliographie locale du Billet 1
    │   ├── rs_phase_explorer.json # Données pré-calculées pour les explorateurs OJS
    │   └── img/                # Figures vectorielles (.svg, fond transparent, thème web)
    └── 02-attention-specialization-dmft/
        ├── index.qmd           # Billet 2 : DMFT hors équilibre, critical slowing down, Langevin vs SGD
        ├── references.bib      # Bibliographie locale du Billet 2
        ├── dmft_dynamics_explorer.json
        ├── noise_explorer.json
        └── img/                # Figures vectorielles (.svg)
```

## 2. Commandes essentielles

**Prévisualisation locale en direct**

`quarto preview`


*(Utiliser Ctrl + F5 dans le navigateur après une modification de styles.css ou d'un fichier .json.)*

**Compilation complète du site (`_site/`)**

`quarto render`

## 3. Ajouter un nouveau billet (Research Note)

1. Créer un dossier daté ou numéroté dans `posts/`, par exemple `posts/03-mon-nouveau-sujet/`, avec un sous-dossier `img/`.

2. Créer `posts/03-mon-nouveau-sujet/index.qmd` avec l'en-tête YAML minimal :
```
---
title: "Titre du billet"
subtitle: "Sous-titre explicatif"
author: "Matéo Roinard-Chauvet"
date: "YYYY-MM-DD"
draft: true                  # Passer à false pour publier dans blog.qmd
image: img/vignette.svg      # Vignette affichée dans Research Notes
bibliography: references.bib
---
```

## 4. Conventions visuelles & composants réutilisables

### Palette & typographie (styles.css)

- Polices : Inter (corps & titres) et JetBrains Mono (code, badges numériques, valeurs de sliders).

- Couleurs principales : Header #0C5A85, accent principal #0E6391, accent secondaire ambre #D97706, alerte/courbe active #C83E37, fond teinté #f7f9fb.

- Corps de texte : justifié avec césure automatique (hyphens: auto) sur desktop ; repasse en alignement à gauche dans les tableaux, légendes, marges et écrans mobiles (< 600px).

### Figures et grilles Quarto

- Export des figures scientifiques : privilégier le format .svg avec fond transparent (profil web dans les scripts Python). Pour les cartes de chaleur (pcolormesh), activer rasterized=True et ax.grid(False) afin d'éviter les fissures blanches entre cellules en SVG.

- Légendes : ne pas ajouter de préfixe Figure X: ; dans le texte entouré de mathématiques, préférer \lbrack ... \rbrack plutôt que [...] dans les légendes d'images Markdown.

- Classes de largeur :

 .column-body-outset : débordement modéré (idéal pour les figures hautes, ex. heatmaps 2x2, ou les grilles OJS à deux colonnes).

.column-page-inset : débordement large dans les deux marges (idéal pour les figures panoramiques à 3 panneaux ou les .panel-tabset).

### Composants interactifs Observable JS (OJS)

- Grille côte à côte : encapsuler deux graphes Plot/SVG dans <div class="ojs-plot-grid"> ... <div class="ojs-plot-card">, avec <div class="ojs-plot-title"> au-dessus et marginTop: 32 dans Plot.plot (pour éviter le chevauchement avec l'axe Y).

- Slider discret sans flickering : utiliser le helper discreteSlider(values, { label, value, format }) combiné à la classe CSS .ojs-discrete-slider et aux variables --slider-label-width / --slider-val-width.

- Badges animés : utiliser .anim-badge avec la variable inline --badge-width: XXch pour verrouiller la largeur lors des animations.