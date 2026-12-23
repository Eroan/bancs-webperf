# Résultats : robots sur les pages filtrées d’une boutique de 10 000 produits

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.1 ; PHP 8.4.28 ; nginx 1.30.9 ; PHP limité à 2 cœurs.

## Témoins

- 1680 requêtes de visiteur, 78/81 par case. Page en cache servie par nginx (`HIT`) : 567 sur 567 ; fiche produit et page filtrée jamais prises en cache : oui.
- Réponses 200 complètes : 1614 sur 1614 ; autres codes que 200 et 429 : 0.

| Situation | Page en cache, médiane | 95e centile | Fiche produit avec panier, médiane | 95e centile | Page filtrée, médiane | 95e centile | Pages filtrées refusées au visiteur | Pages servies aux robots, par seconde | Refus aux robots, par seconde |
|---|---|---|---|---|---|---|---|---|---|
| aucun robot | 1 | 5 | 53 | 72 | 70 | 98 | 0 sur 78 | 0,0 | 0,0 |
| 5 robots | 0 | 1 | 38 | 75 | 81 | 99 | 0 sur 78 | 66,3 | 0,0 |
| 20 robots | 0 | 1 | 298 | 348 | 361 | 420 | 0 sur 78 | 57,2 | 0,0 |
| 50 robots | 0 | 1 | 830 | 897 | 888 | 946 | 0 sur 78 | 58,6 | 0,0 |
| 50 robots, limite sur les robots déclarés | 1 | 2 | 52 | 59 | 69 | 84 | 0 sur 78 | 1,0 | 239,9 |
| 50 robots, limite sur toutes les pages filtrées | 1 | 2 | 50 | 56 | 70 | 117 | 66 sur 78 | 1,8 | 241,2 |
| 50 robots, processus PHP à part pour les pages filtrées | 0 | 1 | 29 | 32 | 1123 | 1156 | 0 sur 78 | 45,0 | 0,0 |

Durées en millisecondes, réponse complète, réseau local. Dix processus PHP, deux cœurs.
