# Résultats : quarante icônes, six façons de les poser

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; chrome 159.0.8154.113. Processeur ralenti quatre fois.

## Témoins

- 392 pages, 7 par case ; tout en h2 : oui. Transmis : sprite 14,1 Ko, quarante fichiers 19,1 Ko, police 6,1 Ko.

## 40 icônes différentes, une fois chacune

| Méthode | HTML en gzip (Ko) | HTML en Brotli, niveau 5 (Ko) | Requêtes d’icônes | Reçu, page 1 (Ko) | page 2 (Ko) | Éléments | Style et mise en page (ms) | Travail total (ms) |
|---|---|---|---|---|---|---|---|---|
| aucune icône (témoin) | 1,2 | 1,1 | 0 | 1,2 | 1,2 | 89 | 17,3 | 36,1 |
| SVG en ligne à chaque emploi | 15,7 | 14,8 | 0 | 15,7 | 15,7 | 129 | 18,1 | 41,2 |
| sprite dans la page, `<use>` | 15,9 | 14,9 | 0 | 16,0 | 16,0 | 210 | 18,8 | 41,6 |
| sprite en fichier, `<use>` | 1,4 | 1,3 | 1 | 15,5 | 1,4 | 129 | 19,1 | 47,1 |
| un fichier par icône, `<img>` | 1,4 | 1,3 | 40 | 20,7 | 1,4 | 89 | 18,1 | 103,8 |
| un fichier par icône, masque CSS | 1,6 | 1,4 | 40 | 20,9 | 1,6 | 89 | 22,2 | 105,6 |
| police d’icônes réduite aux 40 signes | 1,7 | 1,5 | 1 | 7,7 | 1,7 | 89 | 23,4 | 45,8 |

1,6 Mbit/s et 150 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 524 | 524 | 192 | 192 |
| SVG en ligne à chaque emploi | 688 | 688 | 268 | 268 |
| sprite dans la page, `<use>` | 704 | 704 | 268 | 322 |
| sprite en fichier, `<use>` | 536 | 813 | 196 | 196 |
| un fichier par icône, `<img>` | 528 | 906 | 200 | 200 |
| un fichier par icône, masque CSS | 528 | 910 | 196 | 196 |
| police d’icônes réduite aux 40 signes | 524 | 698 | 184 | 184 |

9 Mbit/s et 60 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 244 | 244 | 92 | 92 |
| SVG en ligne à chaque emploi | 300 | 300 | 100 | 100 |
| sprite dans la page, `<use>` | 296 | 296 | 112 | 130 |
| sprite en fichier, `<use>` | 244 | 332 | 96 | 96 |
| un fichier par icône, `<img>` | 248 | 350 | 104 | 104 |
| un fichier par icône, masque CSS | 244 | 349 | 104 | 104 |
| police d’icônes réduite aux 40 signes | 244 | 294 | 92 | 92 |

## 40 icônes différentes, dix fois chacune (400)

| Méthode | HTML en gzip (Ko) | HTML en Brotli, niveau 5 (Ko) | Requêtes d’icônes | Reçu, page 1 (Ko) | page 2 (Ko) | Éléments | Style et mise en page (ms) | Travail total (ms) |
|---|---|---|---|---|---|---|---|---|
| aucune icône (témoin) | 8,8 | 8,6 | 0 | 8,8 | 8,8 | 809 | 24,1 | 47,8 |
| SVG en ligne à chaque emploi | 146,8 | 25,5 | 0 | 146,8 | 146,8 | 1209 | 32,3 | 87,6 |
| sprite dans la page, `<use>` | 25,0 | 23,3 | 0 | 25,1 | 25,1 | 1290 | 32,1 | 71,0 |
| sprite en fichier, `<use>` | 9,9 | 9,7 | 1 | 24,1 | 9,9 | 1209 | 34,2 | 82,9 |
| un fichier par icône, `<img>` | 9,9 | 9,7 | 40 | 29,2 | 9,9 | 809 | 27,1 | 139,8 |
| un fichier par icône, masque CSS | 10,0 | 9,7 | 40 | 29,3 | 10,0 | 809 | 28,8 | 123,9 |
| police d’icônes réduite aux 40 signes | 10,0 | 9,8 | 1 | 16,1 | 10,0 | 809 | 39,8 | 72,2 |

1,6 Mbit/s et 150 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 572 | 572 | 240 | 240 |
| SVG en ligne à chaque emploi | 708 | 1379 | 264 | 944 |
| sprite dans la page, `<use>` | 708 | 708 | 268 | 348 |
| sprite en fichier, `<use>` | 688 | 867 | 260 | 260 |
| un fichier par icône, `<img>` | 676 | 1016 | 264 | 264 |
| un fichier par icône, masque CSS | 688 | 1021 | 264 | 264 |
| police d’icônes réduite aux 40 signes | 688 | 829 | 252 | 252 |

9 Mbit/s et 60 ms :

| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |
|---|---|---|---|---|
| aucune icône (témoin) | 256 | 256 | 104 | 104 |
| SVG en ligne à chaque emploi | 304 | 435 | 100 | 203 |
| sprite dans la page, `<use>` | 300 | 300 | 180 | 180 |
| sprite en fichier, `<use>` | 308 | 337 | 132 | 132 |
| un fichier par icône, `<img>` | 320 | 402 | 132 | 132 |
| un fichier par icône, masque CSS | 320 | 402 | 132 | 132 |
| police d’icônes réduite aux 40 signes | 312 | 337 | 120 | 120 |

Durées en millisecondes, médianes. « Page et icônes reçues » : fin de réception du HTML ou du dernier fichier d’icônes, jamais avant le premier affichage. Seul le gzip est servi au navigateur ; le poids en Brotli est calculé sur les mêmes pages.
