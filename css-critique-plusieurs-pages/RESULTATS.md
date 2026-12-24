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
| 14 Ko | feuille bloquante partout | 1072 | 200 | 196 | 1464 | 1460 à 1504 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 988 | 240 | 240 | 1476 | 1460 à 1496 |
| 14 Ko | critique sur la première page seulement | 996 | 204 | 204 | 1400 | 1388 à 1420 |
| 14 Ko | toute la feuille en ligne | 1020 | 272 | 276 | 1568 | 1556 à 1580 |
| 50 Ko | feuille bloquante partout | 1348 | 200 | 204 | 1756 | 1748 à 1768 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 988 | 244 | 240 | 1472 | 1468 à 1492 |
| 50 Ko | critique sur la première page seulement | 988 | 204 | 200 | 1392 | 1384 à 1408 |
| 100 Ko | feuille bloquante partout | 1624 | 204 | 200 | 2028 | 2020 à 2052 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 984 | 244 | 240 | 1468 | 1452 à 1492 |
| 100 Ko | critique sur la première page seulement | 992 | 200 | 200 | 1396 | 1380 à 1412 |

## 1,6 Mbit/s et 150 ms : image principale (LCP)

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 2200 | 920 | 920 | 4044 | 4008 à 4048 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 1720 | 960 | 964 | 3648 | 3632 à 3668 |
| 14 Ko | critique sur la première page seulement | 1728 | 920 | 920 | 3568 | 3552 à 3576 |
| 14 Ko | toute la feuille en ligne | 1744 | 988 | 992 | 3720 | 3696 à 3744 |
| 50 Ko | feuille bloquante partout | 2376 | 924 | 920 | 4224 | 4208 à 4268 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 1720 | 960 | 960 | 3644 | 3620 à 3660 |
| 50 Ko | critique sur la première page seulement | 1716 | 924 | 920 | 3556 | 3548 à 3580 |
| 100 Ko | feuille bloquante partout | 2664 | 924 | 916 | 4504 | 4496 à 4528 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 1720 | 960 | 968 | 3652 | 3628 à 3688 |
| 100 Ko | critique sur la première page seulement | 1724 | 920 | 920 | 3564 | 3556 à 3576 |

## 9 Mbit/s et 60 ms : premier affichage

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 440 | 96 | 96 | 632 | 624 à 700 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 424 | 104 | 104 | 632 | 612 à 648 |
| 14 Ko | critique sur la première page seulement | 424 | 96 | 96 | 620 | 592 à 688 |
| 14 Ko | toute la feuille en ligne | 424 | 104 | 112 | 648 | 628 à 684 |
| 50 Ko | feuille bloquante partout | 520 | 96 | 96 | 712 | 700 à 768 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 424 | 100 | 100 | 620 | 616 à 636 |
| 50 Ko | critique sur la première page seulement | 424 | 96 | 88 | 604 | 584 à 628 |
| 100 Ko | feuille bloquante partout | 604 | 96 | 92 | 788 | 764 à 816 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 420 | 100 | 100 | 624 | 604 à 676 |
| 100 Ko | critique sur la première page seulement | 420 | 96 | 92 | 612 | 596 à 648 |

## 9 Mbit/s et 60 ms : image principale (LCP)

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 680 | 256 | 248 | 1184 | 1180 à 1256 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 616 | 256 | 260 | 1136 | 1120 à 1148 |
| 14 Ko | critique sur la première page seulement | 612 | 252 | 252 | 1116 | 1104 à 1176 |
| 14 Ko | toute la feuille en ligne | 604 | 268 | 264 | 1148 | 1116 à 1156 |
| 50 Ko | feuille bloquante partout | 720 | 260 | 260 | 1232 | 1216 à 1336 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 612 | 264 | 260 | 1132 | 1116 à 1212 |
| 50 Ko | critique sur la première page seulement | 604 | 248 | 252 | 1108 | 1100 à 1132 |
| 100 Ko | feuille bloquante partout | 756 | 248 | 252 | 1256 | 1248 à 1284 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 604 | 260 | 260 | 1124 | 1120 à 1188 |
| 100 Ko | critique sur la première page seulement | 620 | 248 | 256 | 1128 | 1104 à 1148 |

Durées en millisecondes depuis le début de chaque navigation.
