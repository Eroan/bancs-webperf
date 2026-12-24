# Résultats : importer des articles avec un cache objet Redis

Fichier produit par `synthese.py`. WordPress 7.2 ; Redis Object Cache 3.1.2 ; PHP 8.4.26 ; phpredis 6.3.0 ; Redis 8.10.2.

5 passages par case, 300 articles par passage.

## Redis sur la même machine

| Réglage | Durée (s) | min à max | Requêtes SQL | Commandes Redis | Pic de mémoire (Mio) | Dernier article vu ensuite | Compteur de la catégorie ensuite |
|---|---|---|---|---|---|---|---|
| aucun réglage | 1,11 | 1,00 à 1,14 | 11103 | 19218 | 55,3 | le nouveau (5) | 300 (5) |
| `wp_suspend_cache_addition` | 1,16 | 1,07 à 1,19 | 12001 | 19215 | 55,3 | le nouveau (5) | 300 (5) |
| `wp_defer_term_counting` | 0,95 | 0,93 à 1,03 | 8707 | 16822 | 55,3 | le nouveau (5) | 300 (5) |
| les deux | 0,94 | 0,91 à 0,97 | 9006 | 16220 | 55,3 | le nouveau (5) | 300 (5) |
| les deux et `wp_suspend_cache_invalidation` | 0,81 | 0,67 à 0,85 | 9005 | 12617 | 55,3 | le nouveau (5) | 0 (5) |
| `WP_REDIS_DISABLED` et `wp_defer_term_counting` | 0,39 | 0,39 à 0,43 | 9007 | 0 | 55,2 | le nouveau (5) | 300 (5) |

Import avec Redis coupé, avant tout vidage du cache : dernier article vu {'un ancien': 5}, compteur {'0': 5} ; après `wp cache flush`, valeurs du tableau.

## Redis à 0,5 ms

| Réglage | Durée (s) | min à max | Requêtes SQL | Commandes Redis | Pic de mémoire (Mio) | Dernier article vu ensuite | Compteur de la catégorie ensuite |
|---|---|---|---|---|---|---|---|
| aucun réglage | 24,52 | 24,38 à 25,99 | 11103 | 19218 | 55,3 | le nouveau (5) | 300 (5) |
| `wp_suspend_cache_addition` | 25,06 | 24,48 à 27,61 | 12001 | 19215 | 55,3 | le nouveau (5) | 300 (5) |
| `wp_defer_term_counting` | 21,29 | 20,93 à 25,86 | 8707 | 16822 | 55,3 | le nouveau (5) | 300 (5) |
| les deux | 20,61 | 20,21 à 21,01 | 9006 | 16220 | 55,3 | le nouveau (5) | 300 (5) |
| les deux et `wp_suspend_cache_invalidation` | 16,60 | 16,26 à 18,26 | 9005 | 12617 | 55,3 | le nouveau (5) | 0 (5) |
| `WP_REDIS_DISABLED` et `wp_defer_term_counting` | 0,39 | 0,38 à 0,39 | 9007 | 0 | 55,2 | le nouveau (5) | 300 (5) |

Import avec Redis coupé, avant tout vidage du cache : dernier article vu {'un ancien': 5}, compteur {'0': 5} ; après `wp cache flush`, valeurs du tableau.

