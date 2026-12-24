# Résultats : cache objet Redis, page par page

WordPress 7.2, WooCommerce 11.4.1, Redis Object Cache 3.1.2, PHP 8.4.26, phpredis 6.3.0, Redis 8.10.2, MariaDB 11.4.14. Médianes de 30 lectures par page et par état (10 pour le cache vide). Aucun cache de page.

## 200 produits, base locale

| Page | SQL sans | SQL avec | Commandes Redis | Durée sans (ms) | Durée avec (ms) | Écart | Durée, cache vide (ms) | Écart, cache vide |
|---|---|---|---|---|---|---|---|---|
| article | 59 | 12 | 77 | 22 | 22 | +2 % | 31 | +42 % |
| boutique | 76 | 13 | 186 | 30 | 31 | +3 % | 51 | +70 % |
| boutique filtrée | 77 | 13 | 175 | 31 | 31 | +1 % | 50 | +62 % |
| fiche produit | 84 | 17 | 194 | 27 | 28 | +2 % | 41 | +50 % |
| panier | 85 | 13 | 154 | 32 | 33 | +1 % | non joué |  |
| mon compte, connecté | 67 | 14 | 87 | 23 | 24 | +3 % | 32 | +41 % |
| administration : liste des produits | 145 | 29 | 208 | 56 | 56 | +0 % | 88 | +57 % |
| administration : modifier un article | 150 | 28 | 129 | 95 | 93 | -1 % | 115 | +21 % |

## 10 000 produits, base locale

| Page | SQL sans | SQL avec | Commandes Redis | Durée sans (ms) | Durée avec (ms) | Écart | Durée, cache vide (ms) | Écart, cache vide |
|---|---|---|---|---|---|---|---|---|
| article | 59 | 12 | 77 | 22 | 22 | -0 % | 32 | +45 % |
| boutique | 76 | 13 | 164 | 40 | 38 | -5 % | 73 | +82 % |
| boutique filtrée | 77 | 13 | 165 | 32 | 33 | +1 % | 57 | +75 % |
| fiche produit | 84 | 14 | 191 | 30 | 29 | -2 % | 43 | +44 % |
| panier | 85 | 13 | 154 | 33 | 33 | +1 % | non joué |  |
| mon compte, connecté | 67 | 14 | 86 | 23 | 24 | +3 % | 32 | +37 % |
| administration : liste des produits | 145 | 29 | 204 | 59 | 57 | -4 % | 90 | +52 % |
| administration : modifier un article | 150 | 28 | 126 | 97 | 94 | -2 % | 117 | +21 % |

## 10 000 produits, base à 1 ms, Redis local

| Page | SQL sans | SQL avec | Commandes Redis | Durée sans (ms) | Durée avec (ms) | Écart | Durée, cache vide (ms) | Écart, cache vide |
|---|---|---|---|---|---|---|---|---|
| article | 59 | 16 | 81 | 140 | 64 | -54 % | 151 | +8 % |
| boutique | 76 | 15 | 165 | 195 | 85 | -56 % | 245 | +25 % |
| boutique filtrée | 77 | 15 | 166 | 184 | 76 | -58 % | 219 | +19 % |
| fiche produit | 83 | 17 | 194 | 194 | 80 | -59 % | 226 | +17 % |
| panier | 85 | 16 | 156 | 205 | 80 | -61 % | non joué |  |
| mon compte, connecté | 67 | 16 | 88 | 157 | 71 | -55 % | 174 | +11 % |
| administration : liste des produits | 145 | 31 | 205 | 349 | 132 | -62 % | 448 | +29 % |
| administration : modifier un article | 156 | 38 | 136 | 397 | 177 | -55 % | 443 | +11 % |

## Débit, huit requêtes de front

| Base | Page | Sans cache objet (pages/s, deux passages) | Avec (pages/s) | Écart des moyennes | Échecs |
|---|---|---|---|---|---|
| 200 produits | boutique | 133 et 139 | 127 et 126 | -7 % | 0 |
| 200 produits | fiche produit | 151 et 155 | 150 et 149 | -2 % | 0 |
| 200 produits | administration : liste des produits | 70 et 69 | 67 et 68 | -3 % | 0 |
| 10 000 produits | boutique | 41 et 41 | 63 et 61 | +52 % | 0 |
| 10 000 produits | fiche produit | 134 et 131 | 148 et 150 | +12 % | 0 |
| 10 000 produits | administration : liste des produits | 70 et 69 | 66 et 67 | -5 % | 0 |
| 10 000 produits, base à 1 ms | boutique | 49 et 49 | 84 et 90 | +77 % | 0 |
| 10 000 produits, base à 1 ms | fiche produit | 51 et 51 | 120 et 121 | +138 % | 0 |
| 10 000 produits, base à 1 ms | administration : liste des produits | 28 et 28 | 66 et 65 | +132 % | 0 |

Mémoire de Redis après chaque série : 200 4.02M, 10000 3.69M, 10000-distante 3.66M.
