# WordPress multisite : ce qui est commun, ce qui est propre à chaque site

Question : sur un réseau WordPress de 120 sites, que touche chaque commande ou fonction courante, et que laisse-t-elle de côté sans le dire ?

Montage : `wordpress:7.2-php8.4-apache` (web), `wordpress:cli-php8.4` (client), `mariadb:11.8` en mémoire. Réseau en sous-dossiers, 120 sites vides créés par `wp site create`. Aucune durée publiée : seulement des comptes et des verdicts.

Attendus, écrits avant le passage :

1. un site ajoute 10 tables ; `users` et `usermeta` restent uniques ;
2. `get_sites()` sans argument rend 100 sites sur 120 ; `wp site list` les rend tous ;
3. un événement planifié échu sur le site 2 n'est lancé ni par `wp cron event run --due-now` sans `--url`, ni par un appel de `wp-cron.php` à la racine ; il l'est par la boucle sur les sites ;
4. `wp search-replace` sans `--network` ne touche que les tables du site courant ; avec `--network`, toutes, `blogs` et `site` comprises ;
5. l'administrateur d'un site (pas du réseau) perd `<iframe>` et `<script>` à l'enregistrement et ne peut ni installer ni activer une extension du réseau ;
6. `switch_to_blog()` ne charge pas les extensions actives sur l'autre site seulement ; chaque site visité coûte au moins une requête ;
7. `wp db export` sans option exporte tout le réseau ; la liste de `wp db tables --url=` est celle d'un site.

`DISABLE_WP_CRON` est posé, comme sur un site dont le cron est confié au serveur : sans lui, la visite d'un site lance ses propres événements.

Témoins : versions imprimées, 120 sites comptés en base, événement échu visible avant l'essai.

Premier passage du 2026-12-22 : l'attendu 4 est démenti. Sans `--network`, la commande touche aussi les tables communes (`wp_blogs`). Le scénario liste depuis les tables modifiées dans chaque forme de la commande.
