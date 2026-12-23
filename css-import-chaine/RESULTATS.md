# Résultats : `@import` et premier affichage

Fichier produit par `synthese.py`. chrome 159.0.8154.113 ; nginx 1.30.9.

## Témoins

- 126 premières visites, 9 par case ; feuilles reçues par cas : une 1, liens 3, import 3, chaine 3, chaine-precharge 3, tierce-lien 2, tierce-import 2 ; CSS reçu : 23,5 à 24,3 Ko.

## 1,6 Mbit/s et 150 ms

| Livraison du CSS | Première feuille demandée | Dernière feuille demandée | CSS complet | FCP | min à max | Écart avec une seule feuille |
|---|---|---|---|---|---|---|
| une seule feuille | 491 | 491 | 770 | 792 | 776 à 808 | +0 |
| trois `<link>` | 494 | 494 | 782 | 808 | 792 à 844 | +16 |
| une feuille qui en importe deux | 488 | 690 | 943 | 964 | 956 à 976 | +172 |
| chaîne de trois : a importe b, b importe c | 491 | 902 | 1112 | 1136 | 1112 à 1168 | +344 |
| la même chaîne, b et c préchargées | 490 | 490 | 776 | 808 | 788 à 812 | +16 |
| un `<link>` local, un `<link>` vers une autre origine | 492 | 493 | 1024 | 1048 | 1028 à 1180 | +256 |
| une feuille locale qui importe depuis une autre origine | 490 | 732 | 1271 | 1296 | 1276 à 1328 | +504 |

## 9 Mbit/s et 60 ms

| Livraison du CSS | Première feuille demandée | Dernière feuille demandée | CSS complet | FCP | min à max | Écart avec une seule feuille |
|---|---|---|---|---|---|---|
| une seule feuille | 196 | 196 | 282 | 304 | 288 à 340 | +0 |
| trois `<link>` | 199 | 199 | 287 | 312 | 304 à 348 | +8 |
| une feuille qui en importe deux | 198 | 275 | 365 | 388 | 376 à 396 | +84 |
| chaîne de trois : a importe b, b importe c | 201 | 361 | 447 | 472 | 456 à 492 | +168 |
| la même chaîne, b et c préchargées | 201 | 201 | 290 | 308 | 292 à 324 | +4 |
| un `<link>` local, un `<link>` vers une autre origine | 201 | 201 | 417 | 440 | 416 à 480 | +136 |
| une feuille locale qui importe depuis une autre origine | 197 | 278 | 497 | 524 | 504 à 608 | +220 |

Durées en millisecondes, médianes, depuis le début de la navigation. Même CSS, 24 Ko en gzip au total, dans tous les cas.
