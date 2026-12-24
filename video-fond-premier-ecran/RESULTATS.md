# Résultats : vidéo de fond au premier écran

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9 ; sonde lent : 477 ms ligne libre ; sonde rapide : 193 ms ligne libre.

## Témoins

- 84 premières visites, 6 par case ; vidéo lue dans tous les cas qui en portent une : oui ; file du réseau vidée avant chaque visite, attente la plus longue 2,8 s ; décalage maximal 0,000.
- Élément LCP : image fixe, sans vidéo : IMG poster.jpg ; vidéo automatique avec `poster` : VIDEO poster.jpg ; la même, `poster` préchargé en priorité haute : VIDEO poster.jpg ; vidéo automatique sans `poster` : VIDEO v.mp4 ; image, vidéo ajoutée après `load` : VIDEO v.mp4 ; la même, vidéo en opacité 0 puis révélée en fondu : VIDEO v.mp4 ; balise `<video>` avec `poster` préchargé, fichier vidéo donné après `load` : VIDEO poster.jpg.
- Surface retenue par le LCP (pixels CSS) : image fixe, sans vidéo : 85410 ; vidéo automatique avec `poster` : 85410 ; la même, `poster` préchargé en priorité haute : 85410 ; vidéo automatique sans `poster` : 85556 ; image, vidéo ajoutée après `load` : 85556 ; la même, vidéo en opacité 0 puis révélée en fondu : 85556 ; balise `<video>` avec `poster` préchargé, fichier vidéo donné après `load` : 85410.
- Priorité à la demande : `poster` de la vidéo Medium, préchargé High, vidéo Low, image fixe High.

## 1,6 Mbit/s et 150 ms

| Premier écran | FCP | LCP | LCP, min à max | Script différé exécuté | Première image du contenu reçue | `load` | Première image de la vidéo | Arrêts de lecture | Reçu au `load` (Ko) | Reçu en tout (Ko) | Travail par seconde de lecture (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| image fixe, sans vidéo | 864 | 1444 | 1416 à 1448 | 1178 | 1688 | 2182 | sans objet | 0 | 264 | 264 | 0,2 |
| vidéo automatique avec `poster` | 844 | 1428 | 1412 à 1444 | 1163 | 1676 | 2544 | 2676 | 0 | 320 | 1081 | 4,3 |
| la même, `poster` préchargé en priorité haute | 854 | 1102 | 1084 à 1144 | 2187 | 1352 | 2552 | 2676 | 0 | 320 | 1081 | 5,0 |
| vidéo automatique sans `poster` | 860 | 2314 | 2292 à 2324 | 1168 | 1423 | 2294 | 2410 | 0 | 264 | 1033 | 4,2 |
| image, vidéo ajoutée après `load` | 860 | 2716 | 2696 à 2728 | 1166 | 1680 | 2179 | 2838 | 0 | 264 | 1081 | 4,1 |
| la même, vidéo en opacité 0 puis révélée en fondu | 864 | 2748 | 2712 à 2804 | 1174 | 1688 | 2182 | 2825 | 0 | 264 | 1081 | 4,5 |
| balise `<video>` avec `poster` préchargé, fichier vidéo donné après `load` | 856 | 1108 | 1100 à 1120 | 2188 | 1358 | 2189 | 2832 | 0 | 264 | 1081 | 4,5 |

## 9 Mbit/s et 60 ms

| Premier écran | FCP | LCP | LCP, min à max | Script différé exécuté | Première image du contenu reçue | `load` | Première image de la vidéo | Arrêts de lecture | Reçu au `load` (Ko) | Reçu en tout (Ko) | Travail par seconde de lecture (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| image fixe, sans vidéo | 370 | 514 | 500 à 528 | 442 | 546 | 634 | sans objet | 0 | 264 | 264 | 1,4 |
| vidéo automatique avec `poster` | 358 | 500 | 484 à 512 | 432 | 531 | 702 | 744 | 0 | 344 | 2146 | 8,2 |
| la même, `poster` préchargé en priorité haute | 366 | 432 | 424 à 464 | 630 | 482 | 708 | 750 | 0 | 328 | 2146 | 7,3 |
| vidéo automatique sans `poster` | 356 | 668 | 644 à 720 | 427 | 482 | 651 | 710 | 0 | 280 | 2099 | 8,1 |
| image, vidéo ajoutée après `load` | 360 | 778 | 756 à 784 | 430 | 528 | 617 | 811 | 0 | 264 | 2146 | 7,2 |
| la même, vidéo en opacité 0 puis révélée en fondu | 368 | 786 | 776 à 832 | 434 | 540 | 628 | 832 | 0 | 264 | 2146 | 8,5 |
| balise `<video>` avec `poster` préchargé, fichier vidéo donné après `load` | 356 | 430 | 412 à 440 | 634 | 486 | 634 | 836 | 0 | 264 | 2146 | 7,8 |

Durées en millisecondes, médianes, depuis le début de la navigation. Travail : thread principal pendant quatre secondes de lecture.
