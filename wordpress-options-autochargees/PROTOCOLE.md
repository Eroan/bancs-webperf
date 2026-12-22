# Options autochargées de WordPress : poids, temps et valeurs d'`autoload`

Questions :

1. Que coûtent, sans cache objet persistant, des options autochargées inutiles de 1, 5 et 20 Mo sur une page rendue par PHP ?
2. Les mêmes options passées à `off` coûtent-elles encore quelque chose ?
3. Quelle valeur `autoload` WordPress écrit-il selon l'appel (`add_option()`, `update_option()`) et la taille ?
4. Les commandes de mesure et de correction publiées dans le wiki fonctionnent-elles telles qu'imprimées ?

Montage : conteneurs `wordpress:7.2-php8.4-apache` et `mariadb:11.4` sur le même réseau Docker, WordPress installé par WP-CLI
(`wordpress:cli-php8.4`), thème livré, aucune extension. Un mu-plugin de mesure (`mesure.php`) renvoie en en-têtes la durée
du premier `wp_load_alloptions()`, la mémoire de pointe et le nombre d'options chargées. Les options d'essai pèsent 100 Ko
chacune (texte pseudo-aléatoire en base 64), ajoutées avec `autoload` à `true`.

Mesure : pour chaque état, 5 requêtes de chauffe puis 40 requêtes de l'accueil par `curl` depuis l'intérieur du conteneur
web (ni TLS ni réseau) ; médiane et quartiles. États passés dans l'ordre, puis dans l'ordre inverse. Témoins : nombre d'options
et octets renvoyés par le mu-plugin, lus à chaque requête.

Limite : base sur la même machine, sans latence réseau ; les écarts absolus dépendent de la machine, l'ordre de grandeur et le
sens sont le résultat. Lancement : `bash run.sh`, conteneurs préfixés `edl-cache-perf-wordpress-`, supprimés à la fin.
