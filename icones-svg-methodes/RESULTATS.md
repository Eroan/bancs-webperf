# Résultats : quarante icônes, six façons de les poser

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113. Processeur ralenti quatre fois.

## Témoins

- 392 pages, 7 par case ; tout en h2 : oui. Transmis : sprite 14,1 Ko, quarante fichiers 19,1 Ko, police 6,1 Ko.

## 40 icônes différentes, une fois chacune

| Méthode | HTML en gzip (Ko) | HTML en Brotli, niveau 5 (Ko) | Requêtes d’icônes | Reçu, page 1 (Ko) | page 2 (Ko) | Éléments | Style et mise en page (ms) | Travail total (ms) |
|---|---|---|---|---|---|---|---|---|
| aucune icône (témoin) | 1,2 | 1,1 | 0 | 1,2 | 1,2 | 89 | 16,4 | 34,5 |
| SVG en ligne à chaque emploi | 15,7 | 14,8 | 0 | 15,7 | 15,7 | 129 | 17,4 | 37,9 |
| sprite dans la page, `<use>` | 15,9 | 14,9 | 0 | 16,0 | 16,0 | 210 | 18,4 | 40,5 |
| sprite en fichier, `<use>` | 1,4 | 1,3 | 1 | 15,5 | 1,4 | 129 | 18,6 | 45,0 |
| un fichier par icône, `<img>` | 1,4 | 1,3 | 40 | 20,7 | 1,4 | 89 | 17,3 | 93,3 |
| un fichier par icône, masque CSS | 1,6 | 1,4 | 40 | 20,9 | 1,6 | 89 | 20,6 | 94,2 |
| police d’icônes réduite aux 40 signes | 1,7 | 1,5 | 1 | 7,7 | 1,7 | 89 | 22,6 | 43,7 |

1,6 Mbit/s et 150 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 844 | 844 | 188 | 188 |
| SVG en ligne à chaque emploi | 1016 | 1016 | 264 | 264 |
| sprite dans la page, `<use>` | 1012 | 1012 | 264 | 322 |
| sprite en fichier, `<use>` | 844 | 1138 | 188 | 188 |
| un fichier par icône, `<img>` | 844 | 1220 | 192 | 192 |
| un fichier par icône, masque CSS | 848 | 1225 | 196 | 196 |
| police d’icônes réduite aux 40 signes | 848 | 997 | 192 | 192 |

9 Mbit/s et 60 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 360 | 360 | 88 | 88 |
| SVG en ligne à chaque emploi | 424 | 424 | 96 | 96 |
| sprite dans la page, `<use>` | 424 | 424 | 100 | 128 |
| sprite en fichier, `<use>` | 376 | 466 | 96 | 96 |
| un fichier par icône, `<img>` | 376 | 479 | 100 | 100 |
| un fichier par icône, masque CSS | 384 | 492 | 104 | 104 |
| police d’icônes réduite aux 40 signes | 376 | 420 | 92 | 92 |

## 40 icônes différentes, dix fois chacune (400)

| Méthode | HTML en gzip (Ko) | HTML en Brotli, niveau 5 (Ko) | Requêtes d’icônes | Reçu, page 1 (Ko) | page 2 (Ko) | Éléments | Style et mise en page (ms) | Travail total (ms) |
|---|---|---|---|---|---|---|---|---|
| aucune icône (témoin) | 8,8 | 8,6 | 0 | 8,8 | 8,8 | 809 | 23,4 | 46,0 |
| SVG en ligne à chaque emploi | 146,8 | 25,5 | 0 | 146,8 | 146,8 | 1209 | 30,9 | 80,4 |
| sprite dans la page, `<use>` | 25,0 | 23,3 | 0 | 25,1 | 25,1 | 1290 | 31,0 | 69,4 |
| sprite en fichier, `<use>` | 9,9 | 9,7 | 1 | 24,1 | 9,9 | 1209 | 31,4 | 78,0 |
| un fichier par icône, `<img>` | 9,9 | 9,7 | 40 | 29,2 | 9,9 | 809 | 27,2 | 134,1 |
| un fichier par icône, masque CSS | 10,0 | 9,7 | 40 | 29,3 | 10,0 | 809 | 28,0 | 123,3 |
| police d’icônes réduite aux 40 signes | 10,0 | 9,8 | 1 | 16,1 | 10,0 | 809 | 37,4 | 69,0 |

1,6 Mbit/s et 150 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 976 | 976 | 236 | 236 |
| SVG en ligne à chaque emploi | 1028 | 1700 | 264 | 945 |
| sprite dans la page, `<use>` | 1028 | 1028 | 264 | 349 |
| sprite en fichier, `<use>` | 996 | 1182 | 260 | 260 |
| un fichier par icône, `<img>` | 1008 | 1336 | 260 | 260 |
| un fichier par icône, masque CSS | 992 | 1341 | 256 | 256 |
| police d’icônes réduite aux 40 signes | 992 | 1140 | 252 | 252 |

9 Mbit/s et 60 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 372 | 372 | 112 | 112 |
| SVG en ligne à chaque emploi | 428 | 563 | 104 | 203 |
| sprite dans la page, `<use>` | 428 | 428 | 180 | 180 |
| sprite en fichier, `<use>` | 444 | 465 | 132 | 132 |
| un fichier par icône, `<img>` | 444 | 528 | 132 | 132 |
| un fichier par icône, masque CSS | 440 | 527 | 124 | 124 |
| police d’icônes réduite aux 40 signes | 444 | 461 | 116 | 116 |

Durées en millisecondes, médianes. « Page et icônes reçues » : fin de réception du HTML ou du dernier fichier d’icônes, jamais avant le premier affichage. Seul le gzip est servi au navigateur ; le poids en Brotli est calculé sur les mêmes pages.
