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
| aucune | CSS de base en ligne | 0 | 856 | 840 à 904 | +0 | 1776 | 1772 à 1904 | +0 |
| 7 Ko | bloquante | 1005 | 1028 | 1020 à 1036 | +172 | 2040 | 2036 à 2056 | +264 |
| 14 Ko | bloquante | 1042 | 1072 | 1060 à 1088 | +216 | 2076 | 2072 à 2088 | +300 |
| 14 Ko | critique en ligne, feuille sans bloquer | 2119 | 892 | 876 à 908 | +36 | 1836 | 1824 à 1912 | +60 |
| 30 Ko | bloquante | 1126 | 1156 | 1152 à 1180 | +300 | 2156 | 2156 à 2180 | +380 |
| 30 Ko | critique en ligne, feuille sans bloquer | 2198 | 888 | 876 à 888 | +32 | 1824 | 1808 à 1904 | +48 |
| 50 Ko | bloquante | 1230 | 1260 | 1252 à 1272 | +404 | 2276 | 2260 à 2580 | +500 |
| 50 Ko | critique en ligne, feuille sans bloquer | 2303 | 888 | 876 à 908 | +32 | 1820 | 1812 à 1920 | +44 |
| 100 Ko | bloquante | 1763 | 1804 | 1784 à 1888 | +948 | 2672 | 2660 à 2676 | +896 |
| 100 Ko | critique en ligne, feuille sans bloquer | 2560 | 888 | 880 à 908 | +32 | 1832 | 1816 à 1920 | +56 |
| 200 Ko | bloquante | 2171 | 2220 | 2188 à 2324 | +1364 | 3336 | 3324 à 3376 | +1560 |
| 200 Ko | critique en ligne, feuille sans bloquer | 3224 | 884 | 872 à 940 | +28 | 1824 | 1808 à 1908 | +48 |

## 9 Mbit/s et 60 ms

| Feuille transmise | Chargement | Feuille reçue | FCP | min à max | FCP, écart à la page sans feuille | LCP (image) | min à max | LCP, écart |
|---|---|---|---|---|---|---|---|---|
| aucune | CSS de base en ligne | 0 | 372 | 356 à 404 | +0 | 560 | 540 à 572 | +0 |
| 7 Ko | bloquante | 401 | 440 | 428 à 468 | +68 | 620 | 604 à 680 | +60 |
| 14 Ko | bloquante | 410 | 440 | 436 à 504 | +68 | 624 | 616 à 648 | +64 |
| 14 Ko | critique en ligne, feuille sans bloquer | 643 | 388 | 368 à 420 | +16 | 608 | 584 à 644 | +48 |
| 30 Ko | bloquante | 427 | 456 | 456 à 460 | +84 | 648 | 640 à 672 | +88 |
| 30 Ko | critique en ligne, feuille sans bloquer | 654 | 376 | 372 à 404 | +4 | 608 | 600 à 628 | +48 |
| 50 Ko | bloquante | 439 | 472 | 472 à 492 | +100 | 652 | 636 à 672 | +92 |
| 50 Ko | critique en ligne, feuille sans bloquer | 674 | 376 | 368 à 404 | +4 | 608 | 604 à 624 | +48 |
| 100 Ko | bloquante | 555 | 592 | 572 à 620 | +220 | 772 | 748 à 808 | +212 |
| 100 Ko | critique en ligne, feuille sans bloquer | 725 | 388 | 372 à 436 | +16 | 620 | 596 à 636 | +60 |
| 200 Ko | bloquante | 648 | 688 | 672 à 724 | +316 | 916 | 900 à 960 | +356 |
| 200 Ko | critique en ligne, feuille sans bloquer | 872 | 372 | 360 à 396 | +0 | 608 | 604 à 632 | +48 |

Durées en millisecondes depuis le début de la navigation, connexion comprise.
