# Résultats : CSS critique en ligne ou feuille externe, sur une visite de trois pages

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113. Processeur ralenti quatre fois.

## Témoins

- 100 visites, 5 par case ; protocole {'h2': 300} ; élément du LCP : {'hero1.jpg': 100, 'hero2.jpg': 100, 'hero3.jpg': 100} ; CLS le plus fort : 0.
- Script commun, provenance page 1, 2 puis 3 : {'réseau': 100}, {'cache': 100}, {'cache': 100}. Feuille : {'réseau': 90, 'aucune': 10}, {'cache': 90, 'aucune': 10}, {'cache': 90, 'aucune': 10}.
- Connexion ouverte à la page 1 seulement : oui.

| Feuille | HTML transmis, feuille externe (Ko) | HTML, critique en ligne (Ko) | HTML, tout en ligne (Ko) |
|---|---|---|---|
| 14 Ko | 3,0 | 10,4 | 17,4 |
| 50 Ko | 3,0 | 10,4 |  |
| 100 Ko | 3,0 | 10,4 |  |

## 1,6 Mbit/s et 150 ms : premier affichage

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 1072 | 200 | 204 | 1472 | 1468 à 1520 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 880 | 252 | 240 | 1376 | 1360 à 1396 |
| 14 Ko | critique sur la première page seulement | 888 | 200 | 200 | 1284 | 1272 à 1308 |
| 14 Ko | toute la feuille en ligne | 916 | 276 | 272 | 1460 | 1440 à 1476 |
| 50 Ko | feuille bloquante partout | 1256 | 200 | 204 | 1660 | 1652 à 1668 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 888 | 240 | 240 | 1372 | 1352 à 1392 |
| 50 Ko | critique sur la première page seulement | 884 | 200 | 200 | 1292 | 1264 à 1316 |
| 100 Ko | feuille bloquante partout | 1796 | 208 | 204 | 2200 | 2176 à 2316 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 876 | 240 | 244 | 1360 | 1344 à 1388 |
| 100 Ko | critique sur la première page seulement | 880 | 200 | 196 | 1288 | 1268 à 1292 |

## 1,6 Mbit/s et 150 ms : image principale (LCP)

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 2076 | 904 | 900 | 3880 | 3864 à 3936 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 1820 | 948 | 944 | 3712 | 3700 à 3728 |
| 14 Ko | critique sur la première page seulement | 1908 | 900 | 896 | 3700 | 3616 à 3728 |
| 14 Ko | toute la feuille en ligne | 1620 | 972 | 972 | 3556 | 3548 à 4008 |
| 50 Ko | feuille bloquante partout | 2272 | 900 | 900 | 4068 | 4060 à 4084 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 1840 | 944 | 944 | 3720 | 3696 à 3800 |
| 50 Ko | critique sur la première page seulement | 1820 | 900 | 896 | 3624 | 3620 à 3636 |
| 100 Ko | feuille bloquante partout | 2672 | 900 | 904 | 4480 | 4456 à 4492 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 1824 | 940 | 944 | 3712 | 3688 à 3724 |
| 100 Ko | critique sur la première page seulement | 1820 | 900 | 904 | 3628 | 3620 à 3720 |

## 9 Mbit/s et 60 ms : premier affichage

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 440 | 100 | 96 | 636 | 616 à 656 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 372 | 108 | 100 | 588 | 568 à 640 |
| 14 Ko | critique sur la première page seulement | 372 | 96 | 92 | 560 | 552 à 564 |
| 14 Ko | toute la feuille en ligne | 392 | 108 | 116 | 612 | 600 à 644 |
| 50 Ko | feuille bloquante partout | 472 | 104 | 100 | 680 | 664 à 684 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 372 | 104 | 100 | 580 | 568 à 600 |
| 50 Ko | critique sur la première page seulement | 392 | 96 | 100 | 588 | 572 à 616 |
| 100 Ko | feuille bloquante partout | 592 | 96 | 96 | 792 | 768 à 796 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 376 | 108 | 104 | 592 | 576 à 604 |
| 100 Ko | critique sur la première page seulement | 384 | 96 | 100 | 576 | 568 à 584 |

## 9 Mbit/s et 60 ms : image principale (LCP)

| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |
|---|---|---|---|---|---|---|
| 14 Ko | feuille bloquante partout | 624 | 252 | 248 | 1128 | 1116 à 1136 |
| 14 Ko | 7 Ko critiques en ligne sur chaque page | 608 | 268 | 264 | 1136 | 1132 à 1148 |
| 14 Ko | critique sur la première page seulement | 620 | 268 | 256 | 1128 | 1116 à 1152 |
| 14 Ko | toute la feuille en ligne | 544 | 268 | 264 | 1080 | 1060 à 1116 |
| 50 Ko | feuille bloquante partout | 656 | 252 | 248 | 1148 | 1136 à 1176 |
| 50 Ko | 7 Ko critiques en ligne sur chaque page | 608 | 268 | 256 | 1140 | 1120 à 1144 |
| 50 Ko | critique sur la première page seulement | 624 | 248 | 252 | 1120 | 1104 à 1148 |
| 100 Ko | feuille bloquante partout | 772 | 256 | 248 | 1272 | 1260 à 1328 |
| 100 Ko | 7 Ko critiques en ligne sur chaque page | 608 | 264 | 268 | 1144 | 1124 à 1152 |
| 100 Ko | critique sur la première page seulement | 616 | 248 | 252 | 1120 | 1100 à 1128 |

Durées en millisecondes depuis le début de chaque navigation.
