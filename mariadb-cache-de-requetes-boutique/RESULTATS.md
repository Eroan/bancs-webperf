# Résultats : cache de requêtes de MariaDB, boutique de 10 000 produits sans cache objet

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.1 ; PHP 8.4.29 ; MariaDB 11.4.14. Catalogue : produits 10000 declinaisons 8000 prix 18000 attributs 0.

« et » sépare les deux séries. Taux de succès : part des lectures servies par le cache de requêtes.

## Boutique calme : personne n’écrit

### Une page à la fois, médianes en millisecondes

| Page | Requêtes SQL | coupé (usine) | 64 Mo | 256 Mo | taux, 64 Mo | taux, 256 Mo |
|---|---|---|---|---|---|---|
| accueil | 54 | 24,3 et 25,2 | 23,3 et 21,6 | 22,6 et 23,1 | 96 % et 96 % | 96 % et 96 % |
| boutique | 74 | 42,6 et 44,8 | 30,8 et 32,7 | 30,1 et 30,3 | 97 % et 97 % | 97 % et 97 % |
| boutique filtrée | 75 | 36,3 et 36,6 | 30,8 et 32,8 | 30,6 et 30,2 | 97 % et 97 % | 97 % et 97 % |
| catégorie, page 40 | 76 | 39,8 et 42,2 | 30,8 et 32,3 | 29,3 et 30,7 | 97 % et 97 % | 97 % et 97 % |
| fiche produit | 77 ou 78 ou 81 ou 82 | 32,9 et 33,7 | 28,5 et 29,4 | 28,1 et 27,9 | 93 % et 94 % | 94 % et 93 % |

### Débit, 400 fiches et quatre catégories tirées au sort

| Configuration | 8 visiteurs : pages par seconde | médiane (ms) | 95e centile (ms) | taux de succès | évictions | 32 visiteurs : pages par seconde | médiane (ms) | 95e centile (ms) | taux de succès | évictions |
|---|---|---|---|---|---|---|---|---|---|---|
| coupé (usine) | 146,2 et 143,7 | 42 et 45 | 75 et 77 | 0 % et 0 % | 0 et 0 | 139,9 et 139,3 | 182 et 183 | 382 et 378 | 0 % et 0 % | 0 et 0 |
| 64 Mo | 150,5 et 148,0 | 37 et 44 | 79 et 80 | 87 % et 86 % | 0 et 0 | 135,4 et 128,5 | 194 et 199 | 374 et 399 | 94 % et 94 % | 0 et 0 |
| 256 Mo | 152,2 et 151,2 | 36 et 36 | 79 et 81 | 87 % et 87 % | 0 et 0 | 137,7 et 135,6 | 190 et 193 | 373 et 382 | 94 % et 94 % | 0 et 0 |

## Boutique vivante : cinq écritures de stock par seconde

### Une page à la fois, médianes en millisecondes

| Page | Requêtes SQL | coupé (usine) | 64 Mo | 256 Mo | taux, 64 Mo | taux, 256 Mo |
|---|---|---|---|---|---|---|
| accueil | 54 | 24,3 et 24,9 | 22,9 et 24,6 | 22,3 et 22,9 | 71 % et 68 % | 70 % et 70 % |
| boutique | 74 | 42,8 et 44,0 | 30,6 et 30,8 | 30,5 et 29,9 | 69 % et 65 % | 69 % et 69 % |
| boutique filtrée | 75 | 35,4 et 36,2 | 30,9 et 31,5 | 31,9 et 30,8 | 71 % et 67 % | 71 % et 70 % |
| catégorie, page 40 | 76 | 41,1 et 41,0 | 30,6 et 32,9 | 30,4 et 34,0 | 70 % et 67 % | 71 % et 69 % |
| fiche produit | 77 ou 81 ou 82 ou 83 | 32,2 et 33,3 | 28,7 et 28,4 | 28,4 et 28,6 | 66 % et 65 % | 67 % et 66 % |

### Débit, 400 fiches et quatre catégories tirées au sort

| Configuration | 8 visiteurs : pages par seconde | médiane (ms) | 95e centile (ms) | taux de succès | évictions | 32 visiteurs : pages par seconde | médiane (ms) | 95e centile (ms) | taux de succès | évictions |
|---|---|---|---|---|---|---|---|---|---|---|
| coupé (usine) | 145,2 et 145,0 | 62 et 61 | 77 et 76 | 0 % et 0 % | 0 et 0 | 140,9 et 136,5 | 210 et 212 | 390 et 400 | 0 % et 0 % | 0 et 0 |
| 64 Mo | 153,2 et 148,2 | 62 et 63 | 75 et 78 | 80 % et 79 % | 0 et 0 | 135,7 et 133,8 | 226 et 231 | 292 et 293 | 77 % et 76 % | 0 et 0 |
| 256 Mo | 153,3 et 153,3 | 61 et 61 | 76 et 76 | 79 % et 80 % | 0 et 0 | 134,7 et 129,9 | 227 et 234 | 296 et 320 | 76 % et 76 % | 0 et 0 |

Écritures : A 0 tours 121 en 26 s ; A 64 tours 119 en 25 s ; A 256 tours 119 en 25 s ; B 256 tours 119 en 25 s ; B 64 tours 119 en 25 s ; B 0 tours 122 en 26 s (série, taille en Mo, tours de l’écrivain, durée).
