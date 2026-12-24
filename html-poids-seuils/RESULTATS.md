# Résultats : poids du HTML et premier écran

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9 ; sonde lent : 483 ms ligne libre ; sonde rapide : 194 ms ligne libre.

## Témoins

- 234 premières visites, 9 par case ; photo principale en LCP : 234 ; décalage de mise en page le plus haut : 0,0000.
- Feuille de style 10,0 Ko en gzip, photo 101,5 Ko.

## 1,6 Mbit/s et 150 ms

| Où est le surplus | HTML transféré (Ko) | HTML décodé (Ko) | Éléments | HTML reçu | FCP | min à max | Écart | LCP | min à max | Écart |
|---|---|---|---|---|---|---|---|---|---|---|
| page de base | 7 | 15 | 219 | 513 | 756 | 732 à 772 | +0 | 1328 | 1308 à 1340 | +0 |
| balises en fin de page | 26 | 69 | 1179 | 725 | 928 | 912 à 960 | +172 | 1456 | 1444 à 1476 | +128 |
| balises en fin de page | 56 | 152 | 2659 | 916 | 1016 | 996 à 1064 | +260 | 1520 | 1500 à 1584 | +192 |
| balises en fin de page | 96 | 263 | 4659 | 1129 | 1224 | 1216 à 1268 | +468 | 1732 | 1716 à 1772 | +404 |
| balises en fin de page | 196 | 541 | 9619 | 1675 | 1796 | 1756 à 1816 | +1040 | 2268 | 2256 à 2300 | +940 |
| données JSON en fin de page | 27 | 58 | 220 | 730 | 928 | 912 à 940 | +172 | 1456 | 1440 à 1484 | +128 |
| données JSON en fin de page | 57 | 125 | 220 | 908 | 992 | 972 à 1012 | +236 | 1516 | 1500 à 1564 | +188 |
| données JSON en fin de page | 96 | 213 | 220 | 1129 | 1208 | 1196 à 1216 | +452 | 1736 | 1720 à 1752 | +408 |
| données JSON en fin de page | 196 | 434 | 220 | 1669 | 1748 | 1740 à 1784 | +992 | 2268 | 2260 à 2296 | +940 |
| styles en ligne dans le `head` | 27 | 66 | 220 | 729 | 924 | 916 à 952 | +168 | 1468 | 1452 à 1476 | +140 |
| styles en ligne dans le `head` | 57 | 146 | 220 | 922 | 992 | 964 à 1000 | +236 | 1640 | 1616 à 1660 | +312 |
| styles en ligne dans le `head` | 97 | 252 | 220 | 1126 | 1200 | 1188 à 1228 | +444 | 1848 | 1832 à 1884 | +520 |
| styles en ligne dans le `head` | 197 | 517 | 220 | 1665 | 1740 | 1720 à 1764 | +984 | 2364 | 2356 à 2400 | +1036 |

## 9 Mbit/s et 60 ms

| Où est le surplus | HTML transféré (Ko) | HTML décodé (Ko) | Éléments | HTML reçu | FCP | min à max | Écart | LCP | min à max | Écart |
|---|---|---|---|---|---|---|---|---|---|---|
| page de base | 7 | 15 | 219 | 207 | 308 | 288 à 380 | +0 | 452 | 436 à 544 | +0 |
| balises en fin de page | 26 | 69 | 1179 | 282 | 376 | 356 à 412 | +68 | 480 | 460 à 548 | +28 |
| balises en fin de page | 56 | 152 | 2659 | 346 | 392 | 376 à 412 | +84 | 480 | 464 à 528 | +28 |
| balises en fin de page | 96 | 263 | 4659 | 400 | 456 | 432 à 468 | +148 | 516 | 492 à 532 | +64 |
| balises en fin de page | 196 | 541 | 9619 | 489 | 560 | 540 à 584 | +252 | 612 | 596 à 632 | +160 |
| données JSON en fin de page | 27 | 58 | 220 | 277 | 376 | 360 à 404 | +68 | 492 | 476 à 516 | +40 |
| données JSON en fin de page | 57 | 125 | 220 | 347 | 380 | 360 à 420 | +72 | 476 | 464 à 512 | +24 |
| données JSON en fin de page | 96 | 213 | 220 | 403 | 432 | 416 à 440 | +124 | 516 | 496 à 524 | +64 |
| données JSON en fin de page | 196 | 434 | 220 | 496 | 528 | 516 à 640 | +220 | 612 | 608 à 792 | +160 |
| styles en ligne dans le `head` | 27 | 66 | 220 | 280 | 380 | 368 à 428 | +72 | 488 | 476 à 556 | +36 |
| styles en ligne dans le `head` | 57 | 146 | 220 | 347 | 380 | 372 à 400 | +72 | 528 | 504 à 568 | +76 |
| styles en ligne dans le `head` | 97 | 252 | 220 | 399 | 424 | 416 à 448 | +116 | 576 | 556 à 612 | +124 |
| styles en ligne dans le `head` | 197 | 517 | 220 | 508 | 572 | 528 à 612 | +264 | 704 | 664 à 796 | +252 |

Durées en millisecondes, médianes, depuis le début de la navigation. Écart avec la page de base.
