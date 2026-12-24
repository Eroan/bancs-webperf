# Résultats : index de l’extension Index WP MySQL For Speed

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.1 ; Index WP MySQL For Speed 1.6.1 ; PHP 8.4.26 ; MariaDB 11.4.14.

## Témoins

- 780 mesures, 15 par opération et par phase. Base : produits 10000 declinaisons 8000 prix 18000 attributs 0 annonces 20000 produits 10000 contenus 38010 champs 543954.
- Index de WordPress absents après `disable --all` : `posts.type_status_author` (post_type, post_status, post_author) en phase 3, `posts.type_status_author` (post_type, post_status, post_author) en fin de série ; absents après `dbDelta( wp_get_db_schema( 'blog' ) )` : aucun. Index de la phase 4 identiques à ceux de la phase 2 : oui. Bascules : enable 1 s, disable 1 s, enable 1 s.
- Pages en erreur : 0 ; opérations aux résultats différents d’un état à l’autre : aucune.

## Durées (ms, médianes)

| Opération | Résultats | Origine, total | dont SQL | Extension, total | dont SQL | Écart total | SQL divisé par | Phases 1 / 3 | Phases 2 / 4 |
|---|---|---|---|---|---|---|---|---|---|
| page : boutique | 200/16 | 42,5 | 17,5 | 42,6 | 17,8 | +0 % | 1,0 | 43,9 / 42,4 | 42,7 / 42,6 |
| page : boutique triée par prix | 200/16 | 43,6 | 18,9 | 42,2 | 17,1 | -3 % | 1,1 | 42,2 / 44,0 | 42,1 / 42,5 |
| page : fiche produit | 200/3 | 29,0 | 6,8 | 28,8 | 6,8 | -1 % | 1,0 | 29,7 / 28,9 | 28,8 / 28,8 |
| administration : liste des produits | 200/21 | 60,4 | 12,6 | 57,5 | 9,9 | -5 % | 1,3 | 58,5 / 61,7 | 57,4 / 58,0 |
| administration : recherche d’un produit | 200/21 | 141,5 | 93,8 | 138,9 | 90,9 | -2 % | 1,0 | 140,2 / 141,8 | 138,8 / 138,9 |
| champ égal à une valeur rare | 1/1 | 9,8 | 9,6 | 0,4 | 0,2 | -96 % | 38,4 | 10,0 / 9,4 | 0,5 / 0,4 |
| champ égal à une valeur sur 200 | 19 valeurs | 10,4 | 10,1 | 0,8 | 0,6 | -92 % | 18,1 | 10,7 / 10,2 | 0,8 / 0,8 |
| champs de 100 contenus | 100/100 | 1,1 | 0,8 | 1,3 | 1,0 | +16 % | 0,8 | 1,1 / 1,1 | 1,4 / 1,3 |
| date à venir, tri par cette date | 12/3464 | 116,9 | 116,6 | 13,4 | 13,1 | -89 % | 8,9 | 118,5 / 115,1 | 13,4 / 13,2 |
| nombre entre deux bornes (NUMERIC) | 12/446 | 10,9 | 10,6 | 18,6 | 18,3 | +71 % | 0,6 | 11,3 / 10,8 | 18,8 / 18,4 |
| trois champs à la fois | 13 valeurs | 23,6 | 23,3 | 0,9 | 0,7 | -96 % | 33,7 | 23,9 / 23,1 | 1,0 / 0,9 |
| écriture : 20 contenus à dix champs | 20/20 | 59,8 | 39,0 | 62,4 | 41,6 | +4 % | 0,9 | 61,7 / 59,1 | 63,3 / 61,8 |
| écriture : 200 champs modifiés | 200/200 | 34,1 | 24,5 | 33,9 | 24,7 | -0 % | 1,0 | 35,0 / 33,2 | 33,6 / 34,1 |

## Tailles (Mo)

| Table | État | Données | Index |
|---|---|---|---|
| `posts` | origine | 26,5 | 10,6 |
| `postmeta` | origine | 33,6 | 35,1 |
| `options` | origine | 0,1 | 0,0 |
| `posts` | extension | 26,5 | 11,1 |
| `postmeta` | extension | 33,6 | 60,7 |
| `options` | extension | 0,1 | 0,1 |

## Index

| Table | État | Index | Colonnes |
|---|---|---|---|
| `posts` | origine | `PRIMARY` | ID |
| `posts` | origine | `post_name` | post_name(191) |
| `posts` | origine | `type_status_date` | post_type, post_status, post_date, ID |
| `posts` | origine | `post_parent` | post_parent |
| `posts` | origine | `post_author` | post_author |
| `posts` | origine | `type_status_author` | post_type, post_status, post_author |
| `postmeta` | origine | `PRIMARY` | meta_id |
| `postmeta` | origine | `post_id` | post_id |
| `postmeta` | origine | `meta_key` | meta_key(191) |
| `options` | origine | `PRIMARY` | option_id |
| `options` | origine | `option_name` | option_name |
| `options` | origine | `autoload` | autoload |
| `posts` | extension | `PRIMARY` | ID |
| `posts` | extension | `post_name` | post_name |
| `posts` | extension | `post_parent` | post_parent, post_type, post_status |
| `posts` | extension | `type_status_date` | post_type, post_status, post_date, post_author |
| `posts` | extension | `post_author` | post_author, post_type, post_status, post_date |
| `posts` | extension | `type_status_post_date_gmt` | post_type, post_status, post_date_gmt |
| `posts` | extension | `type_status_modified_date_gmt` | post_type, post_status, post_modified_gmt |
| `postmeta` | extension | `PRIMARY` | post_id, meta_key, meta_id |
| `postmeta` | extension | `meta_id` | meta_id |
| `postmeta` | extension | `meta_key` | meta_key, meta_value(32), post_id, meta_id |
| `postmeta` | extension | `meta_value` | meta_value(32), meta_id |
| `options` | extension | `PRIMARY` | option_name |
| `options` | extension | `option_id` | option_id |
| `options` | extension | `autoload` | autoload |

## Plans

| Requête | État | Table | Accès | Index | Lignes estimées | Remarque |
|---|---|---|---|---|---|---|
| valeur rare | origine | m | ref | meta_key | 40690 | Using where; Using temporary; Using filesort |
| valeur rare | origine | p | eq_ref | PRIMARY | 1 | Using where |
| date à venir | origine | m | ref | meta_key | 37108 | Using where; Using filesort |
| date à venir | origine | p | eq_ref | PRIMARY | 1 | Using where |
| champs de contenus | origine | wp_postmeta | range | post_id | 40 | Using index condition |
| valeur rare | extension | m | ref | meta_key | 1 | Using index condition; Using where; Using temporary; Using filesort |
| valeur rare | extension | p | eq_ref | PRIMARY | 1 | Using where |
| date à venir | extension | m | range | meta_key | 3464 | Using index condition; Using where; Using filesort |
| date à venir | extension | p | eq_ref | PRIMARY | 1 | Using where |
| champs de contenus | extension | wp_postmeta | range | PRIMARY | 40 | Using where |
