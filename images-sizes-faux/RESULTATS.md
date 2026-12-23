# Résultats : `sizes` faux sur une grille de douze photos

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9.

## Témoins

- 56 visites, 7 par case ; douze images demandées une fois : 56 ; une photo de la grille en LCP : 56.

## Mobile de 390 px, densité 3, 1,6 Mbit/s et 150 ms

Largeur nécessaire : 531 pixels.

| `sizes` | Fichier choisi, quatre premières | Fichier choisi, huit suivantes | Poids au `load` (Ko) | Poids des douze (Ko) | LCP (ms) | min à max | `load` (ms) |
|---|---|---|---|---|---|---|---|
| `sizes` juste | 600 | 600 | 196 | 587 | 920 | 904 à 952 | 1837 |
| `sizes` absent | 1200 | 1200 | 527 | 1581 | 1372 | 1360 à 1444 | 4701 |
| `sizes` par défaut de WordPress, sans `auto` | 1200 | 1200 | 527 | 1581 | 1380 | 1364 à 1444 | 4092 |
| le même, `auto` sur les images en `loading="lazy"` | 1200 | 600 | 527 | 918 | 1380 | 1360 à 1464 | 4057 |

## Ordinateur de 1 440 px, densité 1, 9 Mbit/s et 60 ms

Largeur nécessaire : 291 pixels.

| `sizes` | Fichier choisi, quatre premières | Fichier choisi, huit suivantes | Poids au `load` (Ko) | Poids des douze (Ko) | LCP (ms) | min à max | `load` (ms) |
|---|---|---|---|---|---|---|---|
| `sizes` juste | 300 | 300 | 236 | 236 | 324 | 288 à 376 | 342 |
| `sizes` absent | 1600 | 1600 | 1059 | 2541 | 504 | 488 à 592 | 1736 |
| `sizes` par défaut de WordPress, sans `auto` | 1600 | 1600 | 1059 | 2541 | 540 | 488 à 672 | 1736 |
| le même, `auto` sur les images en `loading="lazy"` | 1600 | 300 | 1004 | 1004 | 516 | 508 à 596 | 1757 |
