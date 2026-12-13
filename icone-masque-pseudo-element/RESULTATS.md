# Résultats : icône masquée sur un pseudo-élément

Série `serie-p3.json` du 2026-12-13, 3 passage(s) par moteur, Playwright 1.65.0.

Moteurs lancés : chrome 159.0.8154.58, firefox 159.0, webkit 27.2.

Relevés : 504. Témoins : tous conformes. Chaque valeur est identique d'un passage à l'autre.

## Taille calculée de `::before` (largeur × hauteur, px)

`ar` : `width: 1em; aspect-ratio: 1` ; `wh` : `width` et `height` de `1em` ; `fn` : les mêmes avec `flex: none`. Bouton `display: flex` de 120 px, police de 13,3333 px ; libellé court sur une ligne, long sur plusieurs.

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `ar-court` | 13.3 × 15.0 | 13.3 × 15.0 | 13.3 × 15.0 |
| `ar-long` | 6.6 × 45.0 | 6.7 × 45.0 | 6.6 × 45.0 |
| `wh-long` | 6.6 × 13.3 | 6.7 × 13.3 | 6.6 × 13.3 |
| `fn-long` | 13.3 × 13.3 | 13.3 × 13.3 | 13.3 × 13.3 |
| `grille` | 13.3 × 13.3 | 13.3 × 13.3 | 13.3 × 13.3 |
| `bloc` | 13.3 × 13.3 | 13.3 × 13.3 | 13.3 × 13.3 |

## Part de pixels sombres dans la boîte de 40 px (1 = carré plein, 0 = rien de peint)

Carré noir masqué par un triangle qui couvre la moitié de la boîte.

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `temoin-carre` | 1 | 1 | 1 |
| `temoin-vide` | 0 | 0 | 0 |
| `icone` | 0.513 | 0.513 | 0.513 |
| `sans-repli` | 1 | 1 | 1 |
| `avec-repli` | 0 | 0 | 0 |
| `diese-brut` | 0 | 0 | 0 |
| `sans-xmlns` | 0 | 0 | 0 |
| `fichier` | 0.513 | 0.513 | 0.513 |
| `introuvable` | 0 | 0 | 0 |
| `cors-sans` | 0 | 0 | 0 |
| `cors-avec` | 0.513 | 0.513 | 0.513 |

## Requêtes reçues par l'autre origine

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `/sans/i-cors.svg` | mode cors, Origin présent | mode cors, Origin présent | mode cors, Origin présent |
| `/avec/i-cors.svg` | mode cors, Origin présent | mode cors, Origin présent | mode cors, Origin présent |

## `summary::marker` : part de pixels sombres dans la boîte du `summary` (60 px de large)

`temoin` : marqueur par défaut ; `masque` : `width`, `height`, `background-color` et `mask` sur `::marker` ; `vide` : les mêmes avec `content: ""` ; `avant` : `list-style: none` et icône masquée sur `summary::before`.

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `temoin` | 0.105 | 0.071 | 0.135 |
| `masque` | 0.105 | 0.071 | 0.135 |
| `vide` | 0 | 0 | 0 |
| `avant` | 0.279 | 0.273 | 0.279 |
| `styles-calcules-masque` | width auto, background-color rgba(0, 0, 0, 0), mask-image none | width auto, background-color rgba(0, 0, 0, 0), mask-image none | width auto, background-color rgba(0, 0, 0, 0), mask-image none |

## Répertoire où l'icône `url("i-….svg")` est demandée

Valeur déclarée dans `/css/jetons/`, employée par `mask: var(--i)` dans `/css/composants/`, page sous `/p/`.

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `non-enregistree` | /css/composants/ | /css/composants/ | /css/composants/ |
| `image` | /css/composants/ | /css/jetons/ | /css/jetons/ |
| `image-url` | /css/composants/ | /css/jetons/ | /css/jetons/ |
| `url` | /css/jetons/ | /css/jetons/ | /css/jetons/ |
| `url-image` | /css/jetons/ | /css/jetons/ | /css/jetons/ |
| `url-image-none` | /css/jetons/ | /css/jetons/ | /css/jetons/ |
| `initiale-url` | /p/ | /css/jetons/ | /p/ |
| `initiale-image` | /css/composants/ | /css/jetons/ | /p/ |
| `initiale-hors-syntaxe` | /css/composants/ | /css/composants/ | /css/composants/ |

## Même page : part de pixels sombres de la cible (l'icône est-elle peinte ?)

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `non-enregistree` | 0.513 | 0.513 | 0.513 |
| `image` | 0.513 | 0.513 | 0.513 |
| `image-url` | 0.513 | 0.513 | 0.513 |
| `url` | 0.513 | 0.513 | 0.513 |
| `url-image` | 0.513 | 0.513 | 0.513 |
| `url-image-none` | 0.513 | 0.513 | 0.513 |
| `initiale-url` | 0.513 | 0.513 | 0.513 |
| `initiale-image` | 0.513 | 0.513 | 0.513 |
| `initiale-hors-syntaxe` | 0.513 | 0.513 | 0.513 |

## Sans couleurs forcées (témoin)

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `media forced-colors: active` | false | false | false |
| `CSS.supports none / preserve-parent-color` | true / true | true / false | false / false |
| `page (fond / texte)` | rgb(255, 255, 255) / rgb(0, 0, 0) | rgb(255, 255, 255) / rgb(0, 0, 0) | rgb(255, 255, 255) / rgb(0, 0, 0) |
| `aucun` | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) |
| `none` | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) |
| `ppc` | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) |
| `ppc-couleur` | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) |

## Couleurs forcées émulées par Playwright (`forcedColors: 'active'`)

Bouton `color: #c00` sur fond blanc ; icône `background-color: currentColor`. `ppc-couleur` : `preserve-parent-color` et une `color` déclarée sur le pseudo-élément.

| Cas | chrome 159.0.8154.58 | firefox 159.0 | webkit 27.2 |
|---|---|---|---|
| `media forced-colors: active` | true | true | true |
| `CSS.supports none / preserve-parent-color` | true / true | true / false | false / false |
| `page (fond / texte)` | rgb(255, 255, 255) / rgb(0, 0, 0) | rgb(255, 255, 255) / rgb(0, 0, 0) | rgb(255, 255, 255) / rgb(0, 0, 0) |
| `aucun` | texte du bouton rgb(0, 0, 0), fond de l'icône rgb(255, 255, 255) | texte du bouton rgb(0, 0, 0), fond de l'icône rgb(0, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) |
| `none` | texte du bouton rgb(0, 0, 0), fond de l'icône rgb(204, 0, 0) | texte du bouton rgb(0, 0, 0), fond de l'icône rgb(0, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) |
| `ppc` | texte du bouton rgb(0, 0, 0), fond de l'icône rgb(0, 0, 0) | texte du bouton rgb(0, 0, 0), fond de l'icône rgb(0, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) |
| `ppc-couleur` | texte du bouton rgb(0, 0, 0), fond de l'icône rgb(204, 0, 0) | texte du bouton rgb(0, 0, 0), fond de l'icône rgb(0, 0, 0) | texte du bouton rgb(204, 0, 0), fond de l'icône rgb(204, 0, 0) |
