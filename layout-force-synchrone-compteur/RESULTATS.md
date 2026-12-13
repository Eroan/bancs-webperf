# Résultats : mises en page forcées, compteur et Long Animation Frames

Série `serie-p3.json` du 2026-12-13, 3 passage(s), Playwright 1.65.0.

Moteurs lancés : chrome 159.0.8154.58, firefox 159.0, webkit 27.2.

Relevés : 54. Témoins : conformes. Chaque valeur est identique d'un passage à l'autre.

Variantes : `aucune` (témoin, ni écriture ni lecture) ; `melee` (pour chaque élément, `classList.add('open')` puis `offsetHeight`) ; `lecturesAvant` (toutes les lectures, puis toutes les écritures) ; `ecrituresAvant` (toutes les écritures, puis toutes les lectures).

## Compteur `LayoutCount` du protocole DevTools, 500 éléments

| Moteur | Cas | Valeur |
|---|---|---|
| chrome 159.0.8154.58 | `aucune` | 0 mise(s) en page après l'image suivante, somme des hauteurs lues 0 |
| chrome 159.0.8154.58 | `melee` | 500 mise(s) en page après l'image suivante, somme des hauteurs lues 10000 |
| chrome 159.0.8154.58 | `lecturesAvant` | 1 mise(s) en page après l'image suivante, somme des hauteurs lues 5000 |
| chrome 159.0.8154.58 | `ecrituresAvant` | 1 mise(s) en page après l'image suivante, somme des hauteurs lues 10000 |

## Entrée `long-animation-frame` de la même variante jouée dans une tâche de plus de 50 ms

| Moteur | Cas | Valeur |
|---|---|---|
| chrome 159.0.8154.58 | `melee : entrée` | trame de plus de 50 ms rapportée (true), script tacheDuBanc |
| chrome 159.0.8154.58 | `melee : forcedStyleAndLayoutDuration du script` | non nul |
| chrome 159.0.8154.58 | `champs de la trame` | styleDuration, layoutDuration, styleAndLayoutStart, blockingDuration |
| chrome 159.0.8154.58 | `champs du script` | forcedStyleAndLayoutDuration, forcedStyleDuration, forcedLayoutDuration |
| chrome 159.0.8154.58 | `lecturesAvant : entrée` | trame de plus de 50 ms rapportée (true), script tacheDuBanc |
| chrome 159.0.8154.58 | `lecturesAvant : forcedStyleAndLayoutDuration du script` | nul |
| chrome 159.0.8154.58 | `ecrituresAvant : entrée` | trame de plus de 50 ms rapportée (true), script tacheDuBanc |
| chrome 159.0.8154.58 | `ecrituresAvant : forcedStyleAndLayoutDuration du script` | non nul |

## Prise en charge de l'API hors Chromium

| Moteur | Cas | Valeur |
|---|---|---|
| firefox 159.0 | `API Long Animation Frames` | long-animation-frame dans supportedEntryTypes : false |
| webkit 27.2 | `API Long Animation Frames` | long-animation-frame dans supportedEntryTypes : false |
