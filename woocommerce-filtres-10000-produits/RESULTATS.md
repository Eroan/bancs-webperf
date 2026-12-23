# Résultats : filtres et tri d’un catalogue WooCommerce de 1 000 et 10 000 produits

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.1 ; PHP 8.4.26 ; MariaDB 11.4.14 ; Redis 8.10.2. Thème Storefront, Redis actif, base en mémoire.

## Témoins

- Catalogue : option par défaut : no ; après régénération : yes, 560 lignes ; produits 1000 declinaisons 800 prix 1800 attributs 2800 ; produits 10000 declinaisons 8000 prix 18000 attributs 28000.
- 900 pages, codes {'200': 900} ; même nombre de résultats dans tous les états : 18 cas sur 18 ; mêmes comptes affichés avec et sans table : 18 cas sur 18.

## 1000 produits

| Page | Résultats | Gardé en cache (ms) | Rejoué, table, sans filtres affichés (ms) | Rejoué, sans table, sans filtres affichés (ms) | Rejoué, table, filtres et comptes (ms) | Rejoué, sans table, filtres et comptes (ms) | dont SQL, mêmes états (ms) | Requête la plus longue, table, sans filtres affichés (ms) |
|---|---|---|---|---|---|---|---|---|
| ordre par défaut | 1000 | 32 | 31 | 31 | 35 | 35 | 2 / 2 / 2 / 4 / 4 | 1 |
| tri par prix | 1000 | 33 | 31 | 31 | 35 | 35 | 2 / 2 / 2 / 5 / 5 | 1 |
| tri par popularité | 1000 | 33 | 31 | 31 | 35 | 35 | 2 / 2 / 2 / 5 / 4 | 1 |
| une couleur | 75 | 33 | 31 | 31 | 35 | 33 | 3 / 2 / 1 / 4 / 3 | 1 |
| deux couleurs et une matière | 10 | 30 | 29 | 28 | 32 | 31 | 3 / 2 / 1 / 4 / 3 | 1 |
| une taille (déclinaisons) | 200 | 34 | 32 | 32 | 35 | 35 | 3 / 2 / 2 / 4 / 4 | 1 |
| prix de 50 à 100 | 226 | 33 | 31 | 31 | 35 | 35 | 2 / 2 / 2 / 5 / 5 | 1 |
| page 20 | 1000 | 32 | 31 | 30 | 35 | 34 | 2 / 2 / 2 / 5 / 4 | 1 |
| recherche | 1000 | 36 | 31 | 31 | 36 | 36 | 6 / 2 / 2 / 6 / 6 | 1 |

## 10000 produits

| Page | Résultats | Gardé en cache (ms) | Rejoué, table, sans filtres affichés (ms) | Rejoué, sans table, sans filtres affichés (ms) | Rejoué, table, filtres et comptes (ms) | Rejoué, sans table, filtres et comptes (ms) | dont SQL, mêmes états (ms) | Requête la plus longue, table, sans filtres affichés (ms) |
|---|---|---|---|---|---|---|---|---|
| ordre par défaut | 10000 | 42 | 36 | 35 | 66 | 63 | 11 / 6 / 6 / 35 / 32 | 5 |
| tri par prix | 10000 | 46 | 39 | 39 | 69 | 66 | 14 / 9 / 9 / 38 / 35 | 8 |
| tri par popularité | 10000 | 45 | 39 | 38 | 68 | 67 | 14 / 9 / 9 / 37 / 35 | 8 |
| une couleur | 750 | 43 | 38 | 32 | 55 | 46 | 13 / 8 / 3 / 25 / 16 | 7 |
| deux couleurs et une matière | 100 | 48 | 40 | 34 | 54 | 45 | 15 / 10 / 3 / 22 / 13 | 9 |
| une taille (déclinaisons) | 2000 | 46 | 39 | 35 | 62 | 60 | 14 / 9 / 5 / 29 / 27 | 8 |
| prix de 50 à 100 | 2194 | 44 | 38 | 38 | 68 | 67 | 14 / 9 / 9 / 37 / 35 | 8 |
| page 20 | 10000 | 44 | 36 | 36 | 65 | 63 | 12 / 7 / 7 / 35 / 32 | 6 |
| recherche | 10000 | 84 | 39 | 39 | 85 | 82 | 52 / 10 / 10 / 53 / 51 | 9 |

## Requête la plus longue à 10 000 produits, sans filtres affichés

- ordre par défaut : `SELECT SQL_CALC_FOUND_ROWS wp_posts.ID FROM wp_posts WHERE 1=1 AND ( wp_posts.ID NOT IN ( SELECT object_id FROM wp_term_relationships WHERE term_taxonomy_id IN (7) ) ) AND ((wp_posts.post_type = 'product' AND (wp_posts.post_status = 'publish'))) GROUP BY wp_posts.ID ORDER BY wp_posts.menu_order ASC, wp_posts.post_title ASC LIMIT 0, 16`
- tri par prix : `SELECT SQL_CALC_FOUND_ROWS wp_posts.ID FROM wp_posts LEFT JOIN wp_wc_product_meta_lookup wc_product_meta_lookup ON wp_posts.ID = wc_product_meta_lookup.product_id WHERE 1=1 AND ( wp_posts.ID NOT IN ( SELECT object_id FROM wp_term_relationships WHERE term_taxonomy_id IN (7) ) ) AND ((wp_posts.post_type = 'product' AND (wp_posts.post_status = 'publish'))) GROUP BY wp_posts.ID ORDER BY wc_product_meta_lookup.min_price A`
- tri par popularité : `SELECT SQL_CALC_FOUND_ROWS wp_posts.ID FROM wp_posts LEFT JOIN wp_wc_product_meta_lookup wc_product_meta_lookup ON wp_posts.ID = wc_product_meta_lookup.product_id WHERE 1=1 AND ( wp_posts.ID NOT IN ( SELECT object_id FROM wp_term_relationships WHERE term_taxonomy_id IN (7) ) ) AND ((wp_posts.post_type = 'product' AND (wp_posts.post_status = 'publish'))) GROUP BY wp_posts.ID ORDER BY wc_product_meta_lookup.total_sales`
- une couleur : `SELECT SQL_CALC_FOUND_ROWS wp_posts.ID FROM wp_posts WHERE 1=1 AND ( wp_posts.ID NOT IN ( SELECT object_id FROM wp_term_relationships WHERE term_taxonomy_id IN (7) ) ) AND ((wp_posts.post_type = 'product' AND (wp_posts.post_status = 'publish'))) AND ( wp_posts.ID IN ( SELECT product_or_parent_id FROM ( SELECT product_or_parent_id FROM wp_wc_product_attributes_lookup lt WHERE term_id in (19) ) temp )) GROUP BY wp_post`
- deux couleurs et une matière : `SELECT SQL_CALC_FOUND_ROWS wp_posts.ID FROM wp_posts WHERE 1=1 AND ( wp_posts.ID NOT IN ( SELECT object_id FROM wp_term_relationships WHERE term_taxonomy_id IN (7) ) ) AND ((wp_posts.post_type = 'product' AND (wp_posts.post_status = 'publish'))) AND ( wp_posts.ID IN ( SELECT product_or_parent_id FROM ( SELECT product_or_parent_id FROM wp_wc_product_attributes_lookup lt WHERE term_id in (19,21) ) temp ) AND wp_posts.I`
- une taille (déclinaisons) : `SELECT SQL_CALC_FOUND_ROWS wp_posts.ID FROM wp_posts WHERE 1=1 AND ( wp_posts.ID NOT IN ( SELECT object_id FROM wp_term_relationships WHERE term_taxonomy_id IN (7) ) ) AND ((wp_posts.post_type = 'product' AND (wp_posts.post_status = 'publish'))) AND ( wp_posts.ID IN ( SELECT product_or_parent_id FROM ( SELECT product_or_parent_id FROM wp_wc_product_attributes_lookup lt WHERE term_id in (37) ) temp )) GROUP BY wp_post`
- prix de 50 à 100 : `SELECT SQL_CALC_FOUND_ROWS wp_posts.ID FROM wp_posts LEFT JOIN wp_wc_product_meta_lookup wc_product_meta_lookup ON wp_posts.ID = wc_product_meta_lookup.product_id WHERE 1=1 AND ( wp_posts.ID NOT IN ( SELECT object_id FROM wp_term_relationships WHERE term_taxonomy_id IN (7) ) ) AND ((wp_posts.post_type = 'product' AND (wp_posts.post_status = 'publish'))) AND NOT (100.000000<wc_product_meta_lookup.min_price OR 50.00000`
- page 20 : `SELECT SQL_CALC_FOUND_ROWS wp_posts.ID FROM wp_posts WHERE 1=1 AND ( wp_posts.ID NOT IN ( SELECT object_id FROM wp_term_relationships WHERE term_taxonomy_id IN (7) ) ) AND ((wp_posts.post_type = 'product' AND (wp_posts.post_status = 'publish'))) GROUP BY wp_posts.ID ORDER BY wp_posts.menu_order ASC, wp_posts.post_title ASC LIMIT 304, 16`
- recherche : `SELECT SQL_CALC_FOUND_ROWS wp_posts.ID FROM wp_posts WHERE 1=1 AND ( wp_posts.ID NOT IN ( SELECT object_id FROM wp_term_relationships WHERE term_taxonomy_id IN (6) ) ) AND (((wp_posts.post_title LIKE '%lin%') OR (wp_posts.post_excerpt LIKE '%lin%') OR (wp_posts.post_content LIKE '%lin%'))) AND (wp_posts.post_password = '') AND ((wp_posts.post_type = 'product' AND (wp_posts.post_status = 'publish'))) GROUP BY wp_posts`
