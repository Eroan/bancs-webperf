# Protocole : WooCommerce de PHP 8.1 à 8.6

## Question

Que gagne une boutique WooCommerce, page par page et sans cache de page, à changer de version de PHP ?

## Montage

- Un seul site (fichiers et base partagés), six conteneurs `wordpress:php8.x-apache`, quatre cœurs chacun, OPcache de 256 Mo, JIT coupé. MariaDB 11.4 en mémoire.
- 130 produits, thème Storefront. Pages : article, boutique, produit variable, panier d'un client qui a un produit.
- Une requête à la fois, version tirée au sort à chaque tour. Six tours à vide par version.

## Attendus écrits avant la série

Quelques pour cent entre versions voisines.
Témoins : réponses 200, tailles égales à 2 % près d'une version à l'autre, produit présent dans le panier.

## Limites

L'image officielle 8.6 est compilée en ZTS (gestion des fils d'exécution), les autres en NTS : son écart mêle les deux effets. Un site chargé d'extensions a d'autres proportions.

## Rejouer

`bash run.sh 40 && python3 synthese.py`
