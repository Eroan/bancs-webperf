# Résultats : quarante icônes, six façons de les poser

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113. Processeur ralenti quatre fois.

## Témoins

- 392 pages, 7 par case ; tout en h2 : oui. Transmis : sprite 14,1 Ko, quarante fichiers 19,1 Ko, police 6,1 Ko.

## 40 icônes différentes, une fois chacune

| Méthode | HTML en gzip (Ko) | HTML en Brotli, niveau 5 (Ko) | Requêtes d’icônes | Reçu, page 1 (Ko) | page 2 (Ko) | Éléments | Style et mise en page (ms) | Travail total (ms) |
|---|---|---|---|---|---|---|---|---|
| aucune icône (témoin) | 1,2 | 1,1 | 0 | 1,2 | 1,2 | 89 | 16,2 | 34,6 |
| SVG en ligne à chaque emploi | 15,7 | 14,8 | 0 | 15,7 | 15,7 | 129 | 16,8 | 38,3 |
| sprite dans la page, `<use>` | 15,9 | 14,9 | 0 | 16,0 | 16,0 | 210 | 17,6 | 38,4 |
| sprite en fichier, `<use>` | 1,4 | 1,3 | 1 | 15,5 | 1,4 | 129 | 17,2 | 44,1 |
| un fichier par icône, `<img>` | 1,4 | 1,3 | 40 | 20,7 | 1,4 | 89 | 16,6 | 89,5 |
| un fichier par icône, masque CSS | 1,6 | 1,4 | 40 | 20,9 | 1,6 | 89 | 20,6 | 91,5 |
| police d’icônes réduite aux 40 signes | 1,7 | 1,5 | 1 | 7,8 | 1,7 | 89 | 22,6 | 44,4 |

1,6 Mbit/s et 150 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 844 | 844 | 184 | 184 |
| SVG en ligne à chaque emploi | 924 | 924 | 264 | 264 |
| sprite dans la page, `<use>` | 916 | 916 | 268 | 268 |
| sprite en fichier, `<use>` | 856 | 1052 | 192 | 192 |
| un fichier par icône, `<img>` | 848 | 1226 | 200 | 200 |
| un fichier par icône, masque CSS | 840 | 1235 | 196 | 196 |
| police d’icônes réduite aux 40 signes | 844 | 1018 | 192 | 192 |

9 Mbit/s et 60 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 376 | 376 | 92 | 92 |
| SVG en ligne à chaque emploi | 392 | 392 | 108 | 108 |
| sprite dans la page, `<use>` | 376 | 376 | 116 | 116 |
| sprite en fichier, `<use>` | 376 | 416 | 96 | 96 |
| un fichier par icône, `<img>` | 380 | 494 | 104 | 104 |
| un fichier par icône, masque CSS | 376 | 491 | 104 | 104 |
| police d’icônes réduite aux 40 signes | 376 | 440 | 96 | 96 |

## 40 icônes différentes, dix fois chacune (400)

| Méthode | HTML en gzip (Ko) | HTML en Brotli, niveau 5 (Ko) | Requêtes d’icônes | Reçu, page 1 (Ko) | page 2 (Ko) | Éléments | Style et mise en page (ms) | Travail total (ms) |
|---|---|---|---|---|---|---|---|---|
| aucune icône (témoin) | 8,8 | 8,6 | 0 | 8,8 | 8,8 | 809 | 22,9 | 45,2 |
| SVG en ligne à chaque emploi | 146,8 | 25,5 | 0 | 146,8 | 146,8 | 1209 | 28,9 | 75,5 |
| sprite dans la page, `<use>` | 25,0 | 23,3 | 0 | 25,1 | 25,1 | 1290 | 29,1 | 65,8 |
| sprite en fichier, `<use>` | 9,9 | 9,7 | 1 | 24,1 | 9,9 | 1209 | 31,0 | 74,2 |
| un fichier par icône, `<img>` | 9,9 | 9,7 | 40 | 29,2 | 9,9 | 809 | 25,2 | 119,0 |
| un fichier par icône, masque CSS | 10,0 | 9,7 | 40 | 29,3 | 10,0 | 809 | 27,6 | 114,6 |
| police d’icônes réduite aux 40 signes | 10,0 | 9,8 | 1 | 16,1 | 10,0 | 809 | 36,4 | 67,2 |

1,6 Mbit/s et 150 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 892 | 892 | 232 | 232 |
| SVG en ligne à chaque emploi | 924 | 1558 | 268 | 913 |
| sprite dans la page, `<use>` | 924 | 929 | 264 | 286 |
| sprite en fichier, `<use>` | 908 | 1095 | 264 | 264 |
| un fichier par icône, `<img>` | 908 | 1291 | 260 | 260 |
| un fichier par icône, masque CSS | 908 | 1286 | 256 | 256 |
| police d’icônes réduite aux 40 signes | 908 | 1050 | 248 | 248 |

9 Mbit/s et 60 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 404 | 404 | 112 | 112 |
| SVG en ligne à chaque emploi | 396 | 485 | 104 | 200 |
| sprite dans la page, `<use>` | 392 | 392 | 128 | 128 |
| sprite en fichier, `<use>` | 392 | 430 | 128 | 128 |
| un fichier par icône, `<img>` | 404 | 511 | 124 | 124 |
| un fichier par icône, masque CSS | 404 | 509 | 124 | 124 |
| police d’icônes réduite aux 40 signes | 408 | 453 | 120 | 120 |

Durées en millisecondes, médianes. « Page et icônes reçues » : fin de réception du HTML ou du dernier fichier d’icônes, jamais avant le premier affichage. Seul le gzip est servi au navigateur ; le poids en Brotli est calculé sur les mêmes pages.
