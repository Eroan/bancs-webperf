# Rank Math : redirections en base, journal des 404, sitemap

Questions :

1. Que coûtent 500 et 5 000 redirections actives sur une page qui n'est **pas** redirigée ?
2. Que garde le journal des 404, réglé par défaut (100 lignes), quand des adresses toutes différentes sont demandées ?
3. Où est le cache du sitemap, que fait `wp rankmath sitemap generate`, qu'est-ce qui vide ce cache (SQL, WP-CLI, API REST, contexte d'administration) ?
4. Que deviennent balise robots, `robots.txt` et sitemap quand le site est déconseillé aux moteurs (`blog_public` à 0) ?

0. Que fait l'extension activée par WP-CLI tant que l'étape de connexion au compte n'est ni faite ni ignorée ?

Montage : conteneurs `wordpress:7.2-php8.4-apache` et `mariadb:11.4`, WordPress installé par WP-CLI, thème livré, Rank Math
depuis wordpress.org, modules `redirections` et `404-monitor` activés, ni cache de page ni cache objet, constante
`RANK_MATH_REGISTRATION_SKIP` posée après la question 0.
Le passage de mesure cité est du 2026-12-22 ; les questions 0, 3 et 4 ont ensuite été sorties de `run.sh` vers `essai.sh`, qui attend la relecture de
`wp-config.php` par opcache : sans cette attente, l'état « avec la constante » était lu trop tôt. Redirections d'essai :
une adresse exacte chacune, écrites en base au format de l'extension.

Mesure : 5 requêtes de chauffe puis 40 requêtes d'un article par `curl` depuis le conteneur web ; médiane et quartiles.
États dans l'ordre croissant puis décroissant. Témoins par requête : code 200, nombre et durée des `SELECT` sur la table des
redirections (`SAVEQUERIES`, qui alourdit un peu chaque page), mémoire de pointe.

Limite : base et site sur la même machine ; l'ordre de grandeur et le sens sont le résultat.
Lancement : `bash run.sh` (questions 1 et 2, mesure de temps), puis `bash essai.sh` (questions 0, 3 et 4, sans mesure de temps) ; conteneurs préfixés `edl-seo-ia-rm-`, supprimés à la fin.
