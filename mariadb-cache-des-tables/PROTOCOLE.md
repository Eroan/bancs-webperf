# MariaDB : le cache des tables ouvertes est-il divisé par ses instances ?

Le banc `mysql-buffer-pool-parc` a montré que MySQL 8.4 partage `table_open_cache` entre ses instances : avec 4 000 places et 16 instances, une connexion n'en a que 250, et chaque page WordPress d'un serveur de quinze sites rouvre une vingtaine de tables. Question : MariaDB fait-il de même ?

Même jeu et mêmes scripts (`genere.php`, `tables.php` de `mysql-buffer-pool-parc`) sur MariaDB 11.4 : quatorze bases de 93 tables, 1 302 tables au total ; une « page » ouvre une connexion et lit une ligne dans 25 tables d'un site tiré au hasard. Buffer pool de 1 Go, quatre processeurs pour un client, huit pour huit clients. Réglages : usine (`table_open_cache` 2000, 8 instances, `table_definition_cache` 400) ; puis, avec 2 000 définitions, 2000 et 8 instances, 2000 et 1, 400 et 8, 400 et 1, 8000 et 8. Deux passages. 2 500 pages de chauffe puis 1 500 mesurées ; huit clients : 1 500 pages chacun.

Attentes écrites avant la série :

1. D'usine, aucune table rouverte : la documentation de MariaDB dit que le serveur commence avec une seule instance et n'en active d'autres que sous contention, et 2 000 places dépassent les 1 302 tables.
2. À 400 places, des réouvertures, quel que soit le nombre d'instances.
3. Huit clients : une instance de plus activée au besoin, sans réouverture.

Témoins : 25 lignes lues par page ; réglages et instances actives relus sur le serveur en fin de passage.

Limites : lectures d'une ligne, base entière en mémoire, une machine de bureau.

Lecture :

1. Confirmée : une seule instance active, aucune table rouverte, `table_definition_cache` d'usine compris.
2. Confirmée, pour un coût bien moindre que sous MySQL : quelques centièmes de milliseconde par page.
3. Aucune instance supplémentaire activée à huit clients ; aucune réouverture.
