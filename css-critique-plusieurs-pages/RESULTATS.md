# Résultats : CSS critique en ligne ou feuille externe, sur une visite de trois pages

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113. Processeur ralenti quatre fois.

## Témoins

- 140 visites, 7 par case ; protocole {'h2': 420} ; élément du LCP : {'hero1.jpg': 140, 'hero2.jpg': 140, 'hero3.jpg': 140} ; CLS le plus fort : 0.
- Script commun, provenance page 1, 2 puis 3 : {'réseau': 140}, {'cache': 140}, {'cache': 140}. Feuille : {'réseau': 126, 'aucune': 14}, {'cache': 126, 'aucune': 14}, {'cache': 126, 'aucune': 14}.
- Connexion ouverte à la page 1 seulement : oui.

| Feuille | HTML transmis, feuille externe (Ko) | HTML, critique en ligne (Ko) | HTML, tout en ligne (Ko) |
|---|---|---|---|
| 14 Ko | 3,0 | 10,4 | 17,4 |
| 50 Ko | 3,0 | 10,4 |  |
| 100 Ko | 3,0 | 10,4 |  |

## 1,6 Mbit/s et 150 ms : premier affichage

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 752 | 200 | 204 | 1156 | 1136 à 1184 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 672 | 236 | 244 | 1164 | 1140 à 1176 |
| 14 Ko | critique sur la première page seulement | 672 | 204 | 200 | 1084 | 1048 à 1104 |
| 14 Ko | toute la feuille en ligne | 708 | 272 | 268 | 1248 | 1236 à 1268 |
| 50 Ko | feuille bloquante partout | 1040 | 200 | 200 | 1436 | 1412 à 1460 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 672 | 244 | 240 | 1156 | 1144 à 1168 |
| 50 Ko | critique sur la première page seulement | 668 | 208 | 204 | 1084 | 1044 à 1128 |
| 100 Ko | feuille bloquante partout | 1304 | 200 | 204 | 1712 | 1688 à 1724 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 668 | 248 | 244 | 1160 | 1144 à 1176 |
| 100 Ko | critique sur la première page seulement | 672 | 204 | 204 | 1080 | 1060 à 1104 |

## 1,6 Mbit/s et 150 ms : image principale (LCP)

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 1876 | 920 | 928 | 3728 | 3700 à 3808 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 1404 | 964 | 960 | 3324 | 3320 à 3340 |
| 14 Ko | critique sur la première page seulement | 1404 | 920 | 924 | 3264 | 3228 à 3280 |
| 14 Ko | toute la feuille en ligne | 1428 | 988 | 988 | 3408 | 3396 à 3876 |
| 50 Ko | feuille bloquante partout | 2076 | 924 | 920 | 3924 | 3900 à 3932 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 1404 | 960 | 960 | 3328 | 3316 à 3348 |
| 50 Ko | critique sur la première page seulement | 1396 | 924 | 920 | 3236 | 3232 à 3260 |
| 100 Ko | feuille bloquante partout | 2336 | 916 | 924 | 4176 | 4160 à 4200 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 1404 | 964 | 964 | 3328 | 3324 à 3356 |
| 100 Ko | critique sur la première page seulement | 1416 | 924 | 932 | 3264 | 3244 à 3332 |

## 9 Mbit/s et 60 ms : premier affichage

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 324 | 96 | 100 | 524 | 496 à 536 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 304 | 100 | 104 | 508 | 488 à 528 |
| 14 Ko | critique sur la première page seulement | 292 | 92 | 92 | 480 | 468 à 500 |
| 14 Ko | toute la feuille en ligne | 308 | 104 | 112 | 536 | 520 à 568 |
| 50 Ko | feuille bloquante partout | 396 | 100 | 96 | 588 | 572 à 616 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 292 | 104 | 112 | 512 | 500 à 524 |
| 50 Ko | critique sur la première page seulement | 296 | 96 | 96 | 488 | 468 à 512 |
| 100 Ko | feuille bloquante partout | 472 | 100 | 96 | 672 | 652 à 688 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 300 | 112 | 104 | 520 | 484 à 544 |
| 100 Ko | critique sur la première page seulement | 304 | 96 | 92 | 496 | 480 à 520 |

## 9 Mbit/s et 60 ms : image principale (LCP)

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 560 | 256 | 256 | 1064 | 1056 à 1140 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 492 | 264 | 256 | 1016 | 1004 à 1024 |
| 14 Ko | critique sur la première page seulement | 480 | 256 | 260 | 992 | 972 à 1036 |
| 14 Ko | toute la feuille en ligne | 484 | 268 | 264 | 1016 | 988 à 1044 |
| 50 Ko | feuille bloquante partout | 592 | 260 | 260 | 1100 | 1084 à 1268 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 488 | 260 | 264 | 1016 | 996 à 1032 |
| 50 Ko | critique sur la première page seulement | 488 | 256 | 256 | 1000 | 964 à 1060 |
| 100 Ko | feuille bloquante partout | 636 | 256 | 260 | 1148 | 1136 à 1204 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 484 | 264 | 260 | 1004 | 992 à 1032 |
| 100 Ko | critique sur la première page seulement | 492 | 252 | 256 | 1008 | 980 à 1016 |

Durées en millisecondes depuis le début de chaque navigation.
