# Résultats : `position: sticky` qui ne colle pas, `z-index` sans effet

Série du 2026-12-22, Playwright 1.65.0 : chrome 159.0.8154.113, firefox 159.0, webkit 27.2.

Témoins : conformes.

## Élément collant après 600 px de défilement

| Cas | chrome | firefox | webkit |
|---|---|---|---|
| témoin : parent haut, aucun overflow | colle | colle | colle |
| parent en overflow: hidden | ne colle pas (-400 px) | ne colle pas (-400 px) | ne colle pas (-400 px) |
| parent en overflow-x: hidden seul | ne colle pas (-400 px) | ne colle pas (-400 px) | ne colle pas (-400 px) |
| parent en overflow: auto, sans hauteur limitée | ne colle pas (-400 px) | ne colle pas (-400 px) | ne colle pas (-400 px) |
| parent en overflow: clip | colle | colle | colle |
| parent en overflow-x: clip | colle | colle | colle |
| overflow-x: hidden sur body seul | colle | colle | colle |
| overflow-x: hidden sur html et body | ne colle pas (-400 px) | ne colle pas (-400 px) | ne colle pas (-400 px) |
| overflow-x: hidden sur html et body, body en height: 100% | colle | colle | colle |
| parent pas plus haut que lui (enveloppe) | ne colle pas (-400 px) | ne colle pas (-400 px) | ne colle pas (-400 px) |
| aucun top ni inset | ne colle pas (-400 px) | ne colle pas (-400 px) | ne colle pas (-400 px) |
| colonne de grille, align-items par défaut, hauteur auto | ne colle pas (-400 px) | ne colle pas (-400 px) | ne colle pas (-400 px) |
| colonne de grille, align-self: start | colle | colle | colle |
| colonne flex, align-items par défaut, hauteur auto | ne colle pas (-400 px) | ne colle pas (-400 px) | ne colle pas (-400 px) |
| colonne flex, align-self: flex-start | colle | colle | colle |
| parent en transform | colle | colle | colle |
| parent en contain: paint | colle | colle | colle |

## Contexte d'empilement créé par la déclaration du parent

« oui » : l'enfant en `z-index: 9999` passe sous le voisin en `z-index: 1`, son `z-index` ne vaut plus que dans son parent.

| Déclaration sur le parent | chrome | firefox | webkit |
|---|---|---|---|
| témoin : aucune déclaration | non | non | non |
| `position: relative` | non | non | non |
| `position: relative; z-index: 0` | oui | oui | oui |
| `position: sticky` | oui | oui | oui |
| `position: fixed; top: 0` | oui | oui | oui |
| `opacity: 0.99` | oui | oui | oui |
| `transform: translateZ(0)` | oui | oui | oui |
| `translate: 0 0` | oui | oui | oui |
| `scale: 1` | oui | oui | oui |
| `rotate: 0deg` | oui | oui | oui |
| `filter: brightness(1)` | oui | oui | oui |
| `backdrop-filter: blur(0px)` | oui | oui | oui |
| `perspective: 100px` | oui | oui | oui |
| `clip-path: inset(0)` | oui | oui | oui |
| `mask-image: linear-gradient(#000, #000)` | oui | oui | oui |
| `mix-blend-mode: multiply` | oui | oui | oui |
| `isolation: isolate` | oui | oui | oui |
| `will-change: transform` | oui | oui | oui |
| `will-change: opacity` | oui | oui | oui |
| `will-change: scroll-position` | non | non | non |
| `contain: layout` | oui | oui | oui |
| `contain: paint` | oui | oui | oui |
| `contain: content` | oui | oui | oui |
| `contain: size` | non | non | non |
| `container-type: inline-size` | non | non | non |
| `container-type: size` | non | non | non |
| `content-visibility: auto` | oui | oui | oui |
| `view-transition-name: a` | oui | oui | oui |
| `overflow: hidden` | non | non | non |
| `display: flow-root` | non | non | non |
| `z-index: 0` | non | non | non |
| `z-index: 0 sur un enfant de flex, sans position` | oui | oui | oui |

## Couche supérieure

| Cas | chrome | firefox | webkit |
|---|---|---|---|
| popover ouvert dans un parent isolé, sous un voisin en z-index: 1 : élément au point commun | le popover | le popover | le popover |
