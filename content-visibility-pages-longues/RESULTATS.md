# Résultats : `content-visibility: auto` sur une page longue

Fichier produit par `synthese.py`. chrome 159.0.8154.113. Processeur ralenti quatre fois.

## Témoins

- 30 pages, 5 par case ; clics relevés : 600 sur 600 ; hauteur moyenne réelle d’un bloc : 1016 px.

## 60 blocs, 1692 éléments

| `content-visibility` | Style (ms) | Mise en page (ms) | Travail total au chargement (ms) | min à max | Premier affichage (ms) | Ouvrir un menu, médiane (ms) | plus long | Agrandir le texte, médiane (ms) | plus long |
|---|---|---|---|---|---|---|---|---|---|
| sans | 3,4 | 45,5 | 76,1 | 76 à 85 | 92 | 16 | 16 | 24 | 32 |
| `auto`, hauteur réservée de 700 px | 1,7 | 28,2 | 55,5 | 50 à 61 | 68 | 16 | 16 | 16 | 24 |
| `auto`, sans hauteur réservée | 4,5 | 47,4 | 81,0 | 77 à 89 | 100 | 16 | 16 | 16 | 24 |

| `content-visibility` | Hauteur de page au départ (px) | après défilement | Cible d’une ancre, écart au haut de l’écran (px) | Décalage pendant le défilement (CLS) | Images de plus de 34 ms | Image la plus longue (ms) |
|---|---|---|---|---|---|---|
| sans | 60228 | 60276 | 0 | 0 | 0 sur 149 | 18 |
| `auto`, hauteur réservée de 700 px | 44640 | 60276 | 0 | 0 | 0 sur 149 | 18 |
| `auto`, sans hauteur réservée | 60228 | 60276 | 0 | 0 | 0 sur 149 | 19 |

## 240 blocs, 6732 éléments

| `content-visibility` | Style (ms) | Mise en page (ms) | Travail total au chargement (ms) | min à max | Premier affichage (ms) | Ouvrir un menu, médiane (ms) | plus long | Agrandir le texte, médiane (ms) | plus long |
|---|---|---|---|---|---|---|---|---|---|
| sans | 10,4 | 98,5 | 158,3 | 157 à 166 | 176 | 16 | 16 | 80 | 96 |
| `auto`, hauteur réservée de 700 px | 2,5 | 22,8 | 61,4 | 61 à 65 | 72 | 16 | 16 | 16 | 24 |
| `auto`, sans hauteur réservée | 5,7 | 50,3 | 102,9 | 96 à 109 | 120 | 16 | 16 | 16 | 24 |

| `content-visibility` | Hauteur de page au départ (px) | après défilement | Cible d’une ancre, écart au haut de l’écran (px) | Décalage pendant le défilement (CLS) | Images de plus de 34 ms | Image la plus longue (ms) |
|---|---|---|---|---|---|---|
| sans | 247272 | 247320 | 0 | 0 | 0 sur 617 | 19 |
| `auto`, hauteur réservée de 700 px | 174516 | 247320 | 0 | 0 | 0 sur 617 | 19 |
| `auto`, sans hauteur réservée | 90048 | 247320 | 0 | 0 | 0 sur 617 | 19 |

Clics : durée Event Timing (pas de 8 ms), l’un ouvre un menu au-dessus des blocs, l’autre change la taille du texte de tous les blocs. Défilement par script, 400 px par image.
