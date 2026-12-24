# Protocole : importer des articles avec un cache objet Redis

## Questions

1. `wp_suspend_cache_addition()`, `wp_defer_term_counting()` et `wp_suspend_cache_invalidation()` accélèrent-ils un import quand le cache objet est dans Redis, sur la même machine puis à 0,5 ms ?
2. Après un import sans invalidation, ou avec Redis coupé pour la commande, que voit une page ordinaire ?

## Montage

- WordPress 7.2, extension Redis Object Cache avec phpredis, MariaDB 11.4 en mémoire. Import en WP-CLI : articles de 1,6 Ko, trois métas, une catégorie ; articles supprimés et cache vidé entre deux passages.
- Six modes, ordre inversé un passage sur deux, premier passage jeté. Durée, requêtes SQL, commandes reçues par Redis (compteur du serveur), pic de mémoire.
- Témoin après import, dans un autre processus : titre du dernier article rendu par une requête de liste lue avant l'import, et compteur de la catégorie.

## Attendus écrits avant la série

Suspension des ajouts : moins de commandes Redis, gain de durée faible en local, visible à 0,5 ms. Sans invalidation : liste périmée.

## Limites

Aucune autre extension : pas d'indexation SEO ni de WooCommerce. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`bash run.sh 5 300 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.

La première série importait 200 articles en quatre passages, celle-ci 300 en cinq (`bash run.sh 5 300`) : les durées se comparent entre lignes d'un même tableau, pas d'une série à l'autre.
