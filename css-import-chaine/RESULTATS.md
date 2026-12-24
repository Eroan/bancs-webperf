# Résultats : `@import` et premier affichage

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9.

## Témoins

- 126 premières visites, 9 par case ; feuilles reçues par cas : une 1, liens 3, import 3, chaine 3, chaine-precharge 3, tierce-lien 2, tierce-import 2 ; CSS reçu : 23,5 à 24,3 Ko.

## 1,6 Mbit/s et 150 ms

| Livraison du CSS | Première feuille demandée | Dernière feuille demandée | CSS complet | FCP | min à max | Écart avec une seule feuille |
|---|---|---|---|---|---|---|
| une seule feuille | 522 | 522 | 898 | 912 | 872 à 932 | +0 |
| trois `<link>` | 516 | 516 | 902 | 916 | 888 à 964 | +4 |
| une feuille qui en importe deux | 506 | 724 | 977 | 1004 | 968 à 1076 | +92 |
| chaîne de trois : a importe b, b importe c | 516 | 950 | 1156 | 1176 | 1108 à 1188 | +264 |
| la même chaîne, b et c préchargées | 528 | 528 | 903 | 928 | 904 à 956 | +16 |
| un `<link>` local, un `<link>` vers une autre origine | 511 | 511 | 1059 | 1076 | 1040 à 1124 | +164 |
| une feuille locale qui importe depuis une autre origine | 504 | 861 | 1397 | 1424 | 1328 à 1572 | +512 |

## 9 Mbit/s et 60 ms

| Livraison du CSS | Première feuille demandée | Dernière feuille demandée | CSS complet | FCP | min à max | Écart avec une seule feuille |
|---|---|---|---|---|---|---|
| une seule feuille | 232 | 232 | 376 | 392 | 384 à 428 | +0 |
| trois `<link>` | 220 | 220 | 367 | 392 | 364 à 432 | +0 |
| une feuille qui en importe deux | 240 | 320 | 414 | 432 | 388 à 460 | +40 |
| chaîne de trois : a importe b, b importe c | 227 | 404 | 496 | 520 | 424 à 540 | +128 |
| la même chaîne, b et c préchargées | 232 | 232 | 392 | 404 | 372 à 436 | +12 |
| un `<link>` local, un `<link>` vers une autre origine | 235 | 235 | 485 | 496 | 484 à 516 | +104 |
| une feuille locale qui importe depuis une autre origine | 229 | 348 | 588 | 608 | 552 à 668 | +216 |

Durées en millisecondes, médianes, depuis le début de la navigation. Même CSS, 24 Ko en gzip au total, dans tous les cas.
