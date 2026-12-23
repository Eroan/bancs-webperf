# Résultats : vidéo de fond au premier écran

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9 ; sonde lent : 474 ms ligne libre ; sonde rapide : 193 ms ligne libre.

## Témoins

- 84 premières visites, 6 par case ; vidéo lue dans tous les cas qui en portent une : oui ; file du réseau vidée avant chaque visite, attente la plus longue 6,8 s ; décalage maximal 0,000.
- Élément LCP : image fixe, sans vidéo : IMG poster.jpg ; vidéo automatique avec `poster` : VIDEO poster.jpg ; la même, `poster` préchargé en priorité haute : VIDEO poster.jpg ; vidéo automatique sans `poster` : VIDEO v.mp4 ; image, vidéo ajoutée après `load` : VIDEO v.mp4 ; la même, vidéo en opacité 0 puis révélée en fondu : VIDEO v.mp4 ; balise `<video>` avec `poster` préchargé, fichier vidéo donné après `load` : VIDEO poster.jpg.
- Surface retenue par le LCP (pixels CSS) : image fixe, sans vidéo : 85410 ; vidéo automatique avec `poster` : 85410 ; la même, `poster` préchargé en priorité haute : 85410 ; vidéo automatique sans `poster` : 85556 ; image, vidéo ajoutée après `load` : 85556 ; la même, vidéo en opacité 0 puis révélée en fondu : 85556 ; balise `<video>` avec `poster` préchargé, fichier vidéo donné après `load` : 85410.
- Priorité à la demande : `poster` de la vidéo Medium, préchargé High, vidéo Low, image fixe High.

## 1,6 Mbit/s et 150 ms

| Premier écran | FCP | LCP | LCP, min à max | Script différé exécuté | Première image du contenu reçue | `load` | Première image de la vidéo | Arrêts de lecture | Reçu au `load` (Ko) | Reçu en tout (Ko) | Travail par seconde de lecture (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| image fixe, sans vidéo | 746 | 1366 | 1352 à 1372 | 1032 | 1842 | 2404 | sans objet | 0 | 264 | 264 | 0,3 |
| vidéo automatique avec `poster` | 752 | 1378 | 1356 à 1384 | 1042 | 2010 | 3094 | 6227 | 0 | 312 | 1329 | 2,9 |
| la même, `poster` préchargé en priorité haute | 766 | 992 | 968 à 1004 | 2726 | 1365 | 2842 | 5964 | 0 | 264 | 1329 | 3,0 |
| vidéo automatique sans `poster` | 756 | 2846 | 2832 à 2912 | 1041 | 1354 | 2832 | 6697 | 0 | 248 | 1257 | 2,9 |
| image, vidéo ajoutée après `load` | 760 | 2708 | 2684 à 3048 | 1041 | 1713 | 2190 | 2822 | 0 | 264 | 960 | 2,8 |
| la même, vidéo en opacité 0 puis révélée en fondu | 754 | 2854 | 2700 à 3124 | 1042 | 1772 | 2328 | 2967 | 0 | 264 | 888 | 3,6 |
| balise `<video>` avec `poster` préchargé, fichier vidéo donné après `load` | 746 | 982 | 968 à 1000 | 2408 | 1354 | 2410 | 3047 | 0 | 264 | 944 | 2,7 |

## 9 Mbit/s et 60 ms

| Premier écran | FCP | LCP | LCP, min à max | Script différé exécuté | Première image du contenu reçue | `load` | Première image de la vidéo | Arrêts de lecture | Reçu au `load` (Ko) | Reçu en tout (Ko) | Travail par seconde de lecture (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| image fixe, sans vidéo | 312 | 442 | 420 à 460 | 346 | 596 | 673 | sans objet | 0 | 264 | 264 | 1,2 |
| vidéo automatique avec `poster` | 304 | 432 | 424 à 464 | 342 | 575 | 859 | 1168 | 0 | 312 | 2157 | 6,8 |
| la même, `poster` préchargé en priorité haute | 316 | 350 | 340 à 396 | 679 | 434 | 790 | 1030 | 0 | 328 | 2157 | 6,5 |
| vidéo automatique sans `poster` | 310 | 810 | 800 à 848 | 346 | 425 | 802 | 1186 | 0 | 248 | 2109 | 7,4 |
| image, vidéo ajoutée après `load` | 318 | 854 | 784 à 916 | 346 | 528 | 686 | 885 | 0 | 264 | 2157 | 7,2 |
| la même, vidéo en opacité 0 puis révélée en fondu | 326 | 896 | 756 à 964 | 344 | 544 | 741 | 936 | 0 | 264 | 2157 | 7,5 |
| balise `<video>` avec `poster` préchargé, fichier vidéo donné après `load` | 310 | 348 | 340 à 364 | 614 | 422 | 614 | 820 | 0 | 264 | 2157 | 6,3 |

Durées en millisecondes, médianes, depuis le début de la navigation. Travail : thread principal pendant quatre secondes de lecture.
