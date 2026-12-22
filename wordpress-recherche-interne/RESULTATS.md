# Résultats : recherche interne de WordPress

WordPress 7.2, Relevanssi 4.28.12, MariaDB 11.8, 20007 articles.

| Durée de la requête (ms) | médiane | min | max | résultats cumulés |
|---|---|---|---|---|
| duree_native_1000 | 10.6 | 5.2 | 13.2 | 6215 |
| duree_native_5000 | 51.1 | 24.9 | 64.2 | 31389 |
| duree_native_20000 | 197.6 | 98.5 | 256.8 | 125289 |
| duree_relevanssi_20000 | 34.0 | 28.8 | 43.0 | 15000 |

- `version_wp` : 7.2
- `version_relevanssi` : 4.28.12
- `natif[reservation]` : resa
- `natif[art]` : partie
- `natif[formations]` : rien
- `natif[formation]` : singulier
- `natif[XK4471]` : rien
- `natif[alpinisme]` : rien
- `natif[audit performance]` : deux
- `natif["audit de performance"]` : deux
- `natif[performence]` : rien
- `natif[paragraph]` : resa,partie,singulier,champ,cat,deux,contenu
- `natif_titre[paragraph]` : rien
- `natif_titre[audit]` : deux
- `natif_argument[paragraph]` : rien
- `sql` : SELECT SQL_CALC_FOUND_ROWS wp_posts.ID FROM wp_posts WHERE 1=1 AND (((wp_posts.post_title LIKE '%audit%') OR (wp_posts.post_excerpt LIKE '%audit%') OR (wp_posts.post_content LIKE '%audit%')) AND ((wp_posts.post_title LIKE '%performance%') OR (wp_posts.post_excerpt LIKE '%performance%') OR (wp_posts.post_content LIKE '%performance%'))) AND (wp_posts.post_password = '') AND ((wp_posts.post_type = 'post' AND (wp_posts.post_status = 'publish'))) ORDER BY (CASE WHEN wp_posts.post_title LIKE '%audit performance%' THEN 1 WHEN wp_posts.post_title LIKE '%audit%' AND wp_posts.post_title LIKE '%performance%' THEN 2 WHEN wp_posts.post_title LIKE '%audit%' OR wp_posts.post_title LIKE '%performance%' THEN 3 WHEN wp_posts.post_excerpt LIKE '%audit performance%' THEN 4 WHEN wp_posts.post_content LIKE '%audit performance%' THEN 5 ELSE 6 END), wp_posts.post_date DESC LIMIT 0, 10
- `articles_en_base` : 20007
- `indexation_s` : 95
- `lignes_index` : 5707939
- `taille_mo_posts` : 69
- `taille_mo_index` : 1772
- `relevanssi[reservation]` : resa
- `relevanssi[art]` : rien
- `relevanssi[formations]` : rien
- `relevanssi[formation]` : singulier
- `relevanssi[XK4471]` : champ
- `relevanssi[alpinisme]` : cat
- `relevanssi[audit performance]` : deux,contenu
- `relevanssi["audit de performance"]` : deux
- `relevanssi[performence]` : rien
- `relevanssi[paragraph]` : rien
- `relevanssi_partiel[formations]` : rien
- `relevanssi_partiel[formation]` : singulier
- `relevanssi_partiel[art]` : rien
- `operateur_defaut` : OR
