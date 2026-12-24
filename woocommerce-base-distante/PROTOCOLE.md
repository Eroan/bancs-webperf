# Protocole : une boutique WooCommerce dont la base de données est sur une autre machine

## Questions

1. De combien chaque page d'une boutique ralentit-elle quand la base s'éloigne de 0,5 puis 1,5 ms ?
2. Un cache objet Redis rattrape-t-il la distance, selon qu'il est voisin de PHP ou aussi loin que la base ?

## Montage

- WordPress 7.2, WooCommerce 11.4.1, Storefront, 120 produits simples et 10 variables, aucun cache de pages, OPcache réglé. MariaDB 11.4 en mémoire. Redis Object Cache avec phpredis.
- Retard ajouté à la sortie du conteneur de la base, puis de celui de Redis (`tc netem`), relu par la durée de `SELECT 1`. « Sans Redis » : `WP_REDIS_DISABLED` posée par un en-tête de requête.
- Accueil (boutique), catégorie, fiche d'un produit variable, panier et commande avec un article ; pages tirées au sort, trois tours d'échauffement jetés.
- Témoins : codes, page complète, produit présent au panier et à la commande, commandes reçues par Redis.

## Attendus écrits avant la série

Écart sans Redis : environ (requêtes SQL + 12) allers-retours, règle tirée du banc `php-fpm-socket-unix-ou-tcp`. Redis voisin : écart réduit en proportion des requêtes évitées. Redis distant : gain faible ou perte, une commande coûtant le même trajet qu'une requête.

## Limites

Une seule extension en plus de WooCommerce ; un visiteur à la fois. Retard constant, sans perte ni TLS. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`bash run.sh 15 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
