# Cache objet Redis : ce qu'il change page par page

Question : sur une boutique WooCommerce, quelles pages gagnent à un cache objet persistant, et dans quelles conditions (petit ou grand catalogue, cache vide, charge, base distante) ?

WordPress et WooCommerce avec le thème Storefront, Redis Object Cache, phpredis, PHP 8.4 sous Apache (quatre processeurs), MariaDB 11.4 (un processeur, tables en mémoire), Redis 8.10. Deux conteneurs PHP sur les mêmes fichiers et la même base, l'un avec cache objet, l'autre sans (`WP_REDIS_DISABLED`). Aucun cache de page. Trois états de la base : 200 produits, 10 000 produits, 10 000 produits avec une base à 1 ms (Redis restant local). Huit pages, état tiré au sort à chaque tour ; « vide » : Redis vidé juste avant la page. Débit : huit requêtes de front pendant 8 s, deux passages alternés. Requêtes SQL comptées par WordPress, commandes par Redis.

Attentes : Un passage pilote a servi à régler le banc ; ces attentes ont été écrites avant la série, après la lecture du pilote.

1. Base locale et petite : cinq à dix fois moins de requêtes SQL, durée presque inchangée.
2. Cache vide : page plus lente que sans cache objet.
3. Grand catalogue sous charge : débit plus élevé avec Redis là où une requête lourde est mise en cache.
4. Base à 1 ms : gain proportionnel au nombre de requêtes SQL évitées.

Limites : boutique d'essai sans commandes ni clients, trois extensions, MariaDB sans disque, machine de bureau.

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
