# Protocole : filtres et tri d'un catalogue WooCommerce de 1 000 et 10 000 produits

## Questions

1. Quel est le coût d'une page de boutique triée ou filtrée quand le catalogue passe de 1 000 à 10 000 produits ?
2. La table des attributs (`wc_product_attributes_lookup`) accélère-t-elle les filtres et leurs comptes, et donne-t-elle les mêmes résultats ?
3. Quelle part revient au produit filtré, et quelle part aux nombres affichés à côté de chaque filtre ?

## Montage

- 200 produits créés par l'API (160 simples, 40 variables à quatre tailles), recopiés en SQL dans toutes les tables utiles : 1 000 puis 10 000 produits. Trois attributs globaux de 12, 8 et 4 valeurs. Thème Storefront, trois filtres d'attribut et un filtre de prix dans la colonne.
- Cinq états choisis par en-tête sur la même installation : tout gardé en cache (Redis garde le résultat de la requête de catalogue et WooCommerce les comptes) ; résultat rejoué, table active ou non, sans filtres affichés ; résultat rejoué, table active ou non, avec filtres et comptes recalculés. « Rejoué » est le cas d'une combinaison jamais demandée, ou de n'importe quelle page après l'enregistrement d'un produit, qui invalide ces résultats.
- Le pilote ne rejouait que les comptes : la requête de catalogue, servie par Redis, ressortait à 0 ms. Les états « rejoué » ont été ajoutés avant la série.
- Redis actif, base en mémoire vive, une requête à la fois, ordre tiré au sort, un tour d'échauffement jeté.
- Témoins : nombre de résultats et comptes affichés comparés entre états.

## Attendus écrits avant la série

Temps presque constant à 1 000 produits. À 10 000 : tri et recherche plus lents, comptes recalculés plus lourds que le filtre lui-même, table des attributs plus rapide que les taxonomies.

## Limites

Catalogue fait de copies : la répartition des attributs est celle de 200 produits. Une requête à la fois, sans charge ; `SAVEQUERIES` actif, qui ajoute un peu à chaque requête. Filtres classiques de WooCommerce, pas les blocs ni une extension. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`bash run.sh 10 && python3 synthese.py`
