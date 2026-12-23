# Résultats : importer des articles avec un cache objet Redis

Fichier produit par `synthese.py`. WordPress 7.2 ; Redis Object Cache 3.1.2 ; PHP 8.4.26 ; phpredis 6.3.0 ; Redis 8.10.2.

4 passages par case, 200 articles par passage.

## Redis sur la même machine

| Réglage | Durée (s) | min à max | Requêtes SQL | Commandes Redis | Pic de mémoire (Mio) | Dernier article vu ensuite | Compteur de la catégorie ensuite |
|---|---|---|---|---|---|---|---|
| aucun réglage | 0,79 | 0,74 à 0,82 | 7403 | 12818 | 54,6 | le nouveau (4) | 200 (4) |
| `wp_suspend_cache_addition` | 0,86 | 0,79 à 0,88 | 8001 | 12815 | 54,7 | le nouveau (4) | 200 (4) |
| `wp_defer_term_counting` | 0,70 | 0,65 à 0,71 | 5807 | 11222 | 54,6 | le nouveau (4) | 200 (4) |
| les deux | 0,69 | 0,53 à 0,76 | 6006 | 10820 | 54,6 | le nouveau (4) | 200 (4) |
| les deux et `wp_suspend_cache_invalidation` | 0,58 | 0,54 à 0,67 | 6005 | 8417 | 54,6 | le nouveau (4) | 0 (4) |
| `WP_REDIS_DISABLED` et `wp_defer_term_counting` | 0,28 | 0,27 à 0,29 | 6007 | 0 | 54,5 | le nouveau (4) | 200 (4) |

Import avec Redis coupé, avant tout vidage du cache : dernier article vu {'un ancien': 4}, compteur {'0': 4} ; après `wp cache flush`, valeurs du tableau.

## Redis à 0,5 ms

| Réglage | Durée (s) | min à max | Requêtes SQL | Commandes Redis | Pic de mémoire (Mio) | Dernier article vu ensuite | Compteur de la catégorie ensuite |
|---|---|---|---|---|---|---|---|
| aucun réglage | 14,92 | 14,84 à 15,03 | 7403 | 12818 | 54,7 | le nouveau (4) | 200 (4) |
| `wp_suspend_cache_addition` | 15,13 | 15,03 à 15,41 | 8001 | 12815 | 54,7 | le nouveau (4) | 200 (4) |
| `wp_defer_term_counting` | 13,14 | 12,93 à 13,47 | 5807 | 11222 | 54,6 | le nouveau (4) | 200 (4) |
| les deux | 12,79 | 12,53 à 13,02 | 6006 | 10820 | 54,6 | le nouveau (4) | 200 (4) |
| les deux et `wp_suspend_cache_invalidation` | 10,14 | 10,08 à 10,29 | 6005 | 8417 | 54,6 | le nouveau (4) | 0 (4) |
| `WP_REDIS_DISABLED` et `wp_defer_term_counting` | 0,28 | 0,27 à 0,28 | 6007 | 0 | 54,5 | le nouveau (4) | 200 (4) |

Import avec Redis coupé, avant tout vidage du cache : dernier article vu {'un ancien': 4}, compteur {'0': 4} ; après `wp cache flush`, valeurs du tableau.

