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
| aucune | CSS de base en ligne | 0 | 872 | 840 à 888 | +0 | 1648 | 1632 à 1668 | +0 |
| 7 Ko | bloquante | 1012 | 1036 | 1032 à 1056 | +164 | 2172 | 2132 à 2192 | +524 |
| 14 Ko | bloquante | 1049 | 1076 | 1064 à 1088 | +204 | 2192 | 2160 à 2208 | +544 |
| 14 Ko | critique en ligne, feuille sans bloquer | 2268 | 992 | 972 à 1008 | +120 | 1724 | 1712 à 1744 | +76 |
| 30 Ko | bloquante | 1218 | 1244 | 1236 à 1272 | +372 | 2288 | 2272 à 2304 | +640 |
| 30 Ko | critique en ligne, feuille sans bloquer | 2353 | 988 | 976 à 1008 | +116 | 1724 | 1708 à 1740 | +76 |
| 50 Ko | bloquante | 1335 | 1364 | 1356 à 1372 | +492 | 2392 | 2388 à 2408 | +744 |
| 50 Ko | critique en ligne, feuille sans bloquer | 2459 | 992 | 972 à 1024 | +120 | 1720 | 1708 à 1756 | +72 |
| 100 Ko | bloquante | 1595 | 1624 | 1616 à 1644 | +752 | 2660 | 2656 à 2680 | +1012 |
| 100 Ko | critique en ligne, feuille sans bloquer | 2737 | 992 | 980 à 1012 | +120 | 1724 | 1716 à 1752 | +76 |
| 200 Ko | bloquante | 2139 | 2192 | 2156 à 2208 | +1320 | 3208 | 3188 à 3228 | +1560 |
| 200 Ko | critique en ligne, feuille sans bloquer | 3271 | 992 | 988 à 1008 | +120 | 1732 | 1720 à 1744 | +84 |

## 9 Mbit/s et 60 ms

| Feuille transmise | Chargement | Feuille reçue | FCP | min à max | FCP, écart à la page sans feuille | LCP (image) | min à max | LCP, écart |
|---|---|---|---|---|---|---|---|---|
| aucune | CSS de base en ligne | 0 | 372 | 364 à 396 | +0 | 584 | 564 à 592 | +0 |
| 7 Ko | bloquante | 399 | 424 | 424 à 460 | +52 | 688 | 660 à 708 | +104 |
| 14 Ko | bloquante | 422 | 456 | 440 à 472 | +84 | 688 | 684 à 708 | +104 |
| 14 Ko | critique en ligne, feuille sans bloquer | 711 | 440 | 412 à 440 | +68 | 624 | 604 à 636 | +40 |
| 30 Ko | bloquante | 471 | 508 | 504 à 508 | +136 | 692 | 680 à 724 | +108 |
| 30 Ko | critique en ligne, feuille sans bloquer | 728 | 440 | 424 à 460 | +68 | 624 | 616 à 648 | +40 |
| 50 Ko | bloquante | 502 | 540 | 512 à 572 | +168 | 728 | 700 à 776 | +144 |
| 50 Ko | critique en ligne, feuille sans bloquer | 740 | 424 | 420 à 440 | +52 | 620 | 608 à 636 | +36 |
| 100 Ko | bloquante | 577 | 620 | 596 à 676 | +248 | 772 | 756 à 836 | +188 |
| 100 Ko | critique en ligne, feuille sans bloquer | 793 | 432 | 424 à 440 | +60 | 620 | 616 à 628 | +36 |
| 200 Ko | bloquante | 669 | 708 | 692 à 748 | +336 | 864 | 848 à 912 | +280 |
| 200 Ko | critique en ligne, feuille sans bloquer | 885 | 424 | 424 à 456 | +52 | 620 | 604 à 656 | +36 |

Durées en millisecondes depuis le début de la navigation, connexion comprise.
