# Résultats : ce que coûtent flous, ombres et effets de verre pendant le défilement

Chrome 159.0.8154.113, sans fenêtre, 5 passages. Écran de 390 × 844 à densité 3 ; 240 images par passage, 60 par seconde. Processeur consommé par tous les processus de Chrome, divisé par le nombre d'images peintes.

| Effet | Avec carte graphique (ms par image) | Écart | Sans carte graphique (ms par image) | Écart | Étendue sans carte graphique |
|---|---|---|---|---|---|
| aucun effet | 2,4 |  | 2,6 |  | 2,2 à 2,9 |
| aucun effet, seconde mesure (témoin) | 2,4 | +1 % | 2,9 | +10 % | 2,6 à 3,0 |
| `box-shadow: 0 1px 3px` sur les cartes | 2,3 | -3 % | 2,8 | +6 % | 2,5 à 3,1 |
| `box-shadow: 0 24px 64px` sur les cartes | 2,5 | +5 % | 2,8 | +9 % | 2,2 à 3,2 |
| `filter: drop-shadow()` sur les cartes | 2,6 | +10 % | 3,3 | +28 % | 3,1 à 3,7 |
| halo en `radial-gradient` dans chaque carte | 2,4 | +1 % | 3,0 | +15 % | 2,7 à 3,2 |
| halo en `filter: blur(40px)` dans chaque carte | 2,5 | +8 % | 3,3 | +26 % | 3,0 à 3,7 |
| `filter: blur(12px)` sur les photos | 2,4 | +3 % | 2,9 | +10 % | 2,8 à 3,5 |
| `mask-image` en dégradé sur les photos | 2,4 | +3 % | 2,8 | +8 % | 2,6 à 3,5 |
| `mix-blend-mode: multiply` sur les photos | 2,2 | -4 % | 2,5 | -5 % | 2,2 à 2,7 |
| fond de page en `background-attachment: fixed` | 2,4 | +2 % | 3,3 | +27 % | 3,0 à 3,6 |
| en-tête fixe translucide, sans flou | 2,3 | -3 % | 2,9 | +12 % | 2,7 à 3,0 |
| en-tête fixe, `backdrop-filter: blur(8px)` | 3,9 | +64 % | 4,3 | +67 % | 4,2 à 4,5 |
| en-tête fixe, `backdrop-filter: blur(24px)` | 4,0 | +69 % | 5,3 | +104 % | 4,9 à 5,7 |
| 60 cartes en `backdrop-filter: blur(12px)` | 5,4 | +131 % | 6,0 | +132 % | 6,0 à 6,0 |

Témoins : 35996 images peintes pour 36000 demandées, 21 perdues ; même position finale à chaque passage : oui.
