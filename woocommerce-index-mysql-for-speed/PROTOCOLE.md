# Les index d'Index WP MySQL For Speed sur une boutique de 10 000 produits

## Question

Quelles pages et quelles requêtes gagnent à remplacer les index de WordPress par ceux de l'extension, et que coûtent-ils à l'écriture ?

## Montage

- WordPress 7.2 sous PHP 8.4, WooCommerce 11.4.1, Storefront, MariaDB 11.4 en mémoire, 1 Go de tampon InnoDB. 10 000 produits et 20 000 annonces d'un type personnalisé à dix champs.
- Quatre phases alternées sur la même base : index d'origine, index de l'extension, retour à l'origine, index de l'extension. Bascule par `wp index-mysql enable --all` et `disable --all`.
- Pages par HTTP : boutique, boutique triée par prix, fiche produit, liste des produits de l'administration, recherche d'un produit. Requêtes par `WP_Query` sur les champs personnalisés, lecture des champs de 100 contenus, écritures. Cache d'objets vidé avant chaque requête, ordre tiré au sort, premier tour jeté, mêmes valeurs cherchées dans les deux états.
- Relevés : durée totale, part passée en SQL (`SAVEQUERIES`), index et taille des tables, plan de trois requêtes.
- Témoins : mêmes nombres de résultats dans les deux états, index comparés entre la phase 1 et la phase 3.

## Attendus écrits avant la série

Recherche d'un champ par sa valeur : cinq à vingt fois plus rapide, l'index d'origine ne portant que sur le nom du champ. Condition `NUMERIC` : pas de gain, la valeur étant convertie. Pages de la boutique : quelques pour cent, WooCommerce passant par ses propres tables. Écritures : 10 à 30 % plus lentes. Index deux fois plus gros sur `postmeta`.

Le passage pilote a montré qu'une clé du cœur, `type_status_author` sur `wp_posts`, ne revient pas après `disable --all`. Un contrôle final a été ajouté avant la série : retour à l'origine, liste des index, puis `dbDelta( wp_get_db_schema( 'blog' ) )` et nouvelle liste.

## Limites

Base entière en mémoire : le gain d'une lecture sur disque évitée n'apparaît pas. Un seul client à la fois. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`bash run.sh 15 && python3 synthese.py`
