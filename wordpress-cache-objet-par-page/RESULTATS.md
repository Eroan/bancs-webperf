# Résultats : cache objet Redis, page par page

WordPress 7.2, WooCommerce 11.4.1, Redis Object Cache 3.1.2, PHP 8.4.26, phpredis 6.3.0, Redis 8.10.2, MariaDB 11.4.14. Médianes de 30 lectures par page et par état (10 pour le cache vide). Aucun cache de page.

## 200 produits, base locale

| Page | SQL sans | SQL avec | Commandes Redis | Durée sans (ms) | Durée avec (ms) | Écart | Durée, cache vide (ms) | Écart, cache vide |
|---|---|---|---|---|---|---|---|---|
| article | 59 | 12 | 77 | 22 | 22 | +2 % | 29 | +34 % |
| boutique | 76 | 13 | 186 | 29 | 31 | +4 % | 50 | +69 % |
| boutique filtrée | 77 | 13 | 175 | 29 | 30 | +3 % | 48 | +63 % |
| fiche produit | 83 | 14 | 190 | 26 | 27 | +3 % | 39 | +48 % |
| panier | 85 | 13 | 154 | 32 | 32 | +1 % | non joué |  |
| mon compte, connecté | 67 | 14 | 87 | 23 | 23 | +2 % | 31 | +37 % |
| administration : liste des produits | 145 | 29 | 207 | 56 | 56 | +0 % | 84 | +50 % |
| administration : modifier un article | 150 | 28 | 129 | 94 | 93 | -1 % | 114 | +21 % |

## 10 000 produits, base locale

| Page | SQL sans | SQL avec | Commandes Redis | Durée sans (ms) | Durée avec (ms) | Écart | Durée, cache vide (ms) | Écart, cache vide |
|---|---|---|---|---|---|---|---|---|
| article | 59 | 12 | 77 | 22 | 22 | +1 % | 29 | +34 % |
| boutique | 76 | 13 | 164 | 40 | 36 | -9 % | 72 | +80 % |
| boutique filtrée | 77 | 13 | 165 | 33 | 32 | -2 % | 56 | +70 % |
| fiche produit | 83 | 14 | 191 | 30 | 28 | -4 % | 44 | +51 % |
| panier | 85 | 13 | 154 | 33 | 33 | +1 % | non joué |  |
| mon compte, connecté | 67 | 14 | 86 | 23 | 24 | +3 % | 32 | +37 % |
| administration : liste des produits | 145 | 29 | 203 | 59 | 57 | -4 % | 87 | +47 % |
| administration : modifier un article | 150 | 28 | 126 | 98 | 95 | -3 % | 118 | +20 % |

## 10 000 produits, base à 1 ms, Redis local

| Page | SQL sans | SQL avec | Commandes Redis | Durée sans (ms) | Durée avec (ms) | Écart | Durée, cache vide (ms) | Écart, cache vide |
|---|---|---|---|---|---|---|---|---|
| article | 59 | 16 | 81 | 139 | 62 | -55 % | 152 | +9 % |
| boutique | 76 | 15 | 165 | 196 | 88 | -55 % | 241 | +23 % |
| boutique filtrée | 77 | 15 | 166 | 187 | 77 | -59 % | 215 | +15 % |
| fiche produit | 83 | 17 | 192 | 194 | 81 | -58 % | 216 | +11 % |
| panier | 85 | 16 | 156 | 206 | 84 | -59 % | non joué |  |
| mon compte, connecté | 67 | 16 | 88 | 158 | 72 | -54 % | 174 | +10 % |
| administration : liste des produits | 145 | 31 | 204 | 351 | 135 | -61 % | 441 | +26 % |
| administration : modifier un article | 156 | 34 | 127 | 398 | 170 | -57 % | 442 | +11 % |

## Débit, huit requêtes de front

| Base | Page | Sans cache objet (pages/s, deux passages) | Avec (pages/s) | Écart des moyennes | Échecs |
|---|---|---|---|---|---|
| 200 produits | boutique | 137 et 138 | 128 et 129 | -6 % | 0 |
| 200 produits | fiche produit | 152 et 154 | 149 et 149 | -3 % | 0 |
| 200 produits | administration : liste des produits | 71 et 70 | 68 et 68 | -3 % | 0 |
| 10 000 produits | boutique | 40 et 41 | 67 et 67 | +67 % | 0 |
| 10 000 produits | fiche produit | 138 et 137 | 150 et 149 | +8 % | 0 |
| 10 000 produits | administration : liste des produits | 70 et 70 | 68 et 68 | -3 % | 0 |
| 10 000 produits, base à 1 ms | boutique | 48 et 48 | 81 et 93 | +81 % | 0 |
| 10 000 produits, base à 1 ms | fiche produit | 51 et 52 | 126 et 121 | +139 % | 0 |
| 10 000 produits, base à 1 ms | administration : liste des produits | 28 et 29 | 69 et 69 | +141 % | 0 |

Mémoire de Redis après chaque série : 200 4.02M, 10000 3.72M, 10000-distante 3.70M.
