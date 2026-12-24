# Résultats : poids de la feuille bloquante et CSS critique en ligne

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113. Processeur ralenti quatre fois.

## Témoins

- 168 chargements, 7 par case ; tous en h2 : oui ; largeur 390 px ; élément du LCP : {'hero.jpg': 168} ; CLS le plus fort : 0.

## Poids

| Feuille | Transmis (Ko) | Décodé (Ko) |
|---|---|---|
| 7 Ko | 7,2 | 25,0 |
| 14 Ko | 14,2 | 51,4 |
| 30 Ko | 30,1 | 111,3 |
| 50 Ko | 50,1 | 187,6 |
| 100 Ko | 100,0 | 376,9 |
| 200 Ko | 200,2 | 757,6 |

HTML transmis : 3,1 Ko avec la feuille externe, 10,5 Ko avec 7 Ko de CSS critique en ligne. Image principale : 107,7 Ko.

## 1,6 Mbit/s et 150 ms

| Feuille transmise | Chargement | Feuille reçue | FCP | min à max | FCP, écart à la page sans feuille | LCP (image) | min à max | LCP, écart |
|---|---|---|---|---|---|---|---|---|
| aucune | CSS de base en ligne | 0 | 540 | 536 à 556 | +0 | 1328 | 1300 à 1340 | +0 |
| 7 Ko | bloquante | 686 | 716 | 708 à 736 | +176 | 1840 | 1804 à 1876 | +512 |
| 14 Ko | bloquante | 725 | 756 | 748 à 768 | +216 | 1876 | 1860 à 1888 | +548 |
| 14 Ko | critique en ligne, feuille sans bloquer | 1941 | 668 | 656 à 676 | +128 | 1396 | 1388 à 1424 | +68 |
| 30 Ko | bloquante | 904 | 932 | 912 à 952 | +392 | 1972 | 1956 à 1972 | +644 |
| 30 Ko | critique en ligne, feuille sans bloquer | 2031 | 660 | 656 à 688 | +120 | 1396 | 1396 à 1428 | +68 |
| 50 Ko | bloquante | 1011 | 1040 | 1016 à 1056 | +500 | 2072 | 2056 à 2092 | +744 |
| 50 Ko | critique en ligne, feuille sans bloquer | 2136 | 672 | 656 à 680 | +132 | 1400 | 1392 à 1404 | +72 |
| 100 Ko | bloquante | 1268 | 1300 | 1280 à 1324 | +760 | 2340 | 2300 à 2356 | +1012 |
| 100 Ko | critique en ligne, feuille sans bloquer | 2403 | 668 | 656 à 676 | +128 | 1400 | 1392 à 1416 | +72 |
| 200 Ko | bloquante | 1809 | 1856 | 1840 à 1872 | +1316 | 2876 | 2864 à 2888 | +1548 |
| 200 Ko | critique en ligne, feuille sans bloquer | 2943 | 660 | 656 à 680 | +120 | 1400 | 1392 à 1416 | +72 |

## 9 Mbit/s et 60 ms

| Feuille transmise | Chargement | Feuille reçue | FCP | min à max | FCP, écart à la page sans feuille | LCP (image) | min à max | LCP, écart |
|---|---|---|---|---|---|---|---|---|
| aucune | CSS de base en ligne | 0 | 240 | 236 à 244 | +0 | 448 | 444 à 456 | +0 |
| 7 Ko | bloquante | 270 | 304 | 292 à 324 | +64 | 540 | 528 à 556 | +92 |
| 14 Ko | bloquante | 279 | 312 | 304 à 332 | +72 | 548 | 540 à 556 | +100 |
| 14 Ko | critique en ligne, feuille sans bloquer | 570 | 300 | 288 à 308 | +60 | 484 | 472 à 492 | +36 |
| 30 Ko | bloquante | 343 | 372 | 372 à 420 | +132 | 564 | 560 à 620 | +116 |
| 30 Ko | critique en ligne, feuille sans bloquer | 586 | 296 | 288 à 328 | +56 | 480 | 472 à 512 | +32 |
| 50 Ko | bloquante | 358 | 400 | 384 à 428 | +160 | 588 | 572 à 592 | +140 |
| 50 Ko | critique en ligne, feuille sans bloquer | 605 | 292 | 288 à 324 | +52 | 488 | 468 à 500 | +40 |
| 100 Ko | bloquante | 433 | 468 | 456 à 484 | +228 | 628 | 620 à 636 | +180 |
| 100 Ko | critique en ligne, feuille sans bloquer | 658 | 288 | 280 à 320 | +48 | 484 | 476 à 520 | +36 |
| 200 Ko | bloquante | 534 | 572 | 560 à 580 | +332 | 728 | 716 à 736 | +280 |
| 200 Ko | critique en ligne, feuille sans bloquer | 748 | 292 | 288 à 300 | +52 | 476 | 472 à 488 | +28 |

Durées en millisecondes depuis le début de la navigation, connexion comprise.
