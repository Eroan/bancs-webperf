# Résultats : `sizes` faux sur une grille de douze photos

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9.

## Témoins

- 56 visites, 7 par case ; douze images demandées une fois : 56 ; une photo de la grille en LCP : 56.

## Mobile de 390 px, densité 3, 1,6 Mbit/s et 150 ms

Largeur nécessaire : 531 pixels.

| `sizes` | Fichier choisi, quatre premières | Fichier choisi, huit suivantes | Poids au `load` (Ko) | Poids des douze (Ko) | LCP (ms) | min à max | `load` (ms) |
|---|---|---|---|---|---|---|---|
| `sizes` juste | 600 | 600 | 244 | 587 | 1036 | 1016 à 1064 | 1808 |
| `sizes` absent | 1200 | 1200 | 527 | 1581 | 1472 | 1464 à 1532 | 3596 |
| `sizes` par défaut de WordPress, sans `auto` | 1200 | 1200 | 527 | 1581 | 1468 | 1456 à 1500 | 3592 |
| le même, `auto` sur les images en `loading="lazy"` | 1200 | 600 | 576 | 918 | 1480 | 1456 à 1540 | 3596 |

## Ordinateur de 1 440 px, densité 1, 9 Mbit/s et 60 ms

Largeur nécessaire : 291 pixels.

| `sizes` | Fichier choisi, quatre premières | Fichier choisi, huit suivantes | Poids au `load` (Ko) | Poids des douze (Ko) | LCP (ms) | min à max | `load` (ms) |
|---|---|---|---|---|---|---|---|
| `sizes` juste | 300 | 300 | 236 | 236 | 356 | 340 à 396 | 432 |
| `sizes` absent | 1600 | 1600 | 1059 | 2541 | 576 | 564 à 628 | 1169 |
| `sizes` par défaut de WordPress, sans `auto` | 1600 | 1600 | 1059 | 2541 | 576 | 568 à 604 | 1172 |
| le même, `auto` sur les images en `loading="lazy"` | 1600 | 300 | 1004 | 1004 | 572 | 564 à 612 | 1168 |
