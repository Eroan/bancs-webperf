# Robots sur les pages filtrées : ce que ressent le visiteur, et quelle parade

## Question

Des robots parcourent les combinaisons de filtres d'une boutique, jamais en cache. Que deviennent une page en cache, une fiche produit vue avec un panier rempli, une page filtrée ? Que rendent une limite sur les robots déclarés, une limite sur toutes les pages filtrées, des processus PHP à part ?

## Montage

- 10 000 produits (générateur de `woocommerce-filtres-10000-produits`), WooCommerce 11.4.1, Storefront, Redis, MariaDB 11.4 en mémoire. PHP-FPM 8.4, dix processus, deux cœurs. nginx 1.30.9 avec `fastcgi_cache` pour les adresses sans paramètre de filtre ni cookie.
- N robots en boucle fermée demandent des combinaisons tirées au sort. Un visiteur envoie une requête toutes les 250 ms, à rythme fixe, sur trois pages à tour de rôle.
- Sept cas, ordre tiré au sort à chaque tour, deux secondes de mise en charge non comptées.
- `nginx.conf` porte les parades : `limit_req` à 1 page par seconde et par adresse pour les agents déclarés ; `limit_req` à 2 par seconde pour l'ensemble des pages filtrées ; second groupe de deux processus PHP.
- Témoins : page en cache servie en `HIT`, réponses complètes, codes inattendus.

## Attendus écrits avant la série

Page en cache jamais touchée. Fiche produit ralentie en proportion de la file d'attente. Limite globale : visiteurs qui filtrent refusés avec les robots. Processus à part : fiche produit presque épargnée, page filtrée lente.

## Limites

Tous les robots viennent d'une même adresse et se déclarent ; de vrais robots changent d'adresse et imitent un navigateur, auquel cas seule la limite globale ou les processus à part tiennent. Base sur ses propres cœurs. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`bash run.sh 3 20 && python3 synthese.py` (archives de `woocommerce-page-produit-galerie-et-stripe/vendor/`)
