# Résultats : ce qu'un navigateur télécharge pour un élément masqué

Série `serie-p3.json` du 2026-12-13, 3 passage(s), fenêtres de 375 et 1280 px de large, Playwright 1.65.0 : chrome 159.0.8154.58, firefox 159.0, webkit 27.2 (Chrome stable installé, Firefox et WebKit de Playwright).

Témoins : conformes. La liste des ressources demandées est identique d'un passage à l'autre.

## images

| Ressource | chrome | firefox | webkit |
|---|---|---|---|
| `<img>` visible (témoin) | téléchargée | téléchargée | téléchargée |
| `<img>` en `display: none` | téléchargée | téléchargée | téléchargée |
| `<img>` dans un parent masqué | téléchargée | téléchargée | téléchargée |
| `<img>` insérée par script dans un parent masqué | téléchargée | téléchargée | téléchargée |
| `<img loading="lazy">` dans un parent masqué | non téléchargée | non téléchargée | non téléchargée |

## fonds

| Ressource | chrome | firefox | webkit |
|---|---|---|---|
| fond d'un élément visible (témoin) | téléchargée | téléchargée | téléchargée |
| fond en attribut `style`, élément en `display: none` | non téléchargée | non téléchargée | non téléchargée |
| fond en feuille externe, élément en `display: none` | non téléchargée | non téléchargée | non téléchargée |
| fond dans une media query correspondante, élément en `display: none` | non téléchargée | non téléchargée | non téléchargée |
| fond dans une media query `min-width` non correspondante, élément visible | non téléchargée | non téléchargée | non téléchargée |
| fond d'un élément dont le parent est masqué | non téléchargée | non téléchargée | non téléchargée |

## police

| Ressource | chrome | firefox | webkit |
|---|---|---|---|
| `@font-face` utilisée par un texte visible (témoin) | téléchargée | téléchargée | téléchargée |
| `@font-face` utilisée par un texte en `display: none` | non téléchargée | non téléchargée | non téléchargée |
| `@font-face` utilisée par un texte dans un parent masqué | non téléchargée | non téléchargée | non téléchargée |
| `@font-face` déclarée, jamais utilisée | non téléchargée | non téléchargée | non téléchargée |

## video

| Ressource | chrome | firefox | webkit |
|---|---|---|---|
| poster, vidéo visible `preload="metadata"` (témoin) | téléchargée | téléchargée | téléchargée |
| flux, vidéo visible `preload="metadata"` (témoin) | téléchargée | téléchargée | téléchargée |
| poster, vidéo masquée `preload="none"` | téléchargée | téléchargée | téléchargée |
| flux, vidéo masquée `preload="none"` | non téléchargée | non téléchargée | non téléchargée |
| poster, vidéo masquée `preload="metadata"` | téléchargée | téléchargée | téléchargée |
| flux, vidéo masquée `preload="metadata"` | téléchargée | téléchargée | téléchargée |
| poster, vidéo masquée `preload="auto"` | téléchargée | téléchargée | téléchargée |
| flux, vidéo masquée `preload="auto"` | téléchargée | téléchargée | téléchargée |
| poster, vidéo masquée `loading="lazy"` | non téléchargée | téléchargée | téléchargée |
| flux, vidéo masquée `loading="lazy"` | non téléchargée | téléchargée | téléchargée |
| poster, vidéo hors écran `loading="lazy"` | non téléchargée | téléchargée | téléchargée |
| flux, vidéo hors écran `loading="lazy"` | non téléchargée | téléchargée | téléchargée |

## iframe

| Ressource | chrome | firefox | webkit |
|---|---|---|---|
| iframe visible (témoin) | téléchargée | téléchargée | téléchargée |
| iframe en `display: none` | téléchargée | téléchargée | téléchargée |
| script de l'iframe en `display: none`, exécuté | téléchargée | téléchargée | téléchargée |
| iframe dans un parent masqué | téléchargée | téléchargée | téléchargée |
| script de l'iframe dans un parent masqué, exécuté | téléchargée | téléchargée | téléchargée |
| `<iframe loading="lazy">` dans un parent masqué | non téléchargée | non téléchargée | non téléchargée |

## Feuille de style à `media` non correspondant, servie en 3 s

| Moteur | Feuille demandée | Premier rendu, médiane (ms) | `load`, médiane (ms) | Règle de la feuille appliquée | Priorité initiale (Chrome) |
|---|---|---|---|---|---|
| chrome | oui | 46 | 3008 | non | VeryLow |
| firefox | oui | 19 | 3013 | non | non relevée |
| webkit | oui | 22 | 3008 | non | non relevée |

## Recalcul de style, 20 000 `<span>` visés par une règle activée par une classe sur `body` (Chrome, trace)

| Cas | Éléments recalculés |
|---|---|
| `<span>` sous un parent en `display: none` | 0 |
| `<span>` sous un parent visible (témoin) | 20000 |

## Extraits de console de la fiche, collés en un seul bloc (`extraits-console.js`)

| Moteur | Largeur | Sorties | Première sortie | Images masquées chargées | Iframes masquées chargées |
|---|---|---|---|---|---|
| chrome | 375 | 3 | 32 / 55 éléments masqués (58 %) à 375 px | 2 | 1 |
| chrome | 1280 | 3 | 29 / 55 éléments masqués (53 %) à 1280 px | 2 | 1 |
| firefox | 375 | 3 | 32 / 55 éléments masqués (58 %) à 375 px | 2 | 1 |
| firefox | 1280 | 3 | 29 / 55 éléments masqués (53 %) à 1280 px | 2 | 1 |
| webkit | 375 | 3 | 32 / 55 éléments masqués (58 %) à 375 px | 2 | 1 |
| webkit | 1280 | 3 | 29 / 55 éléments masqués (53 %) à 1280 px | 2 | 1 |
