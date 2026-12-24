# Ce que coûte un journal de requêtes laissé ouvert

Question : que perd un serveur de base de données quand le journal des requêtes lentes est ouvert, selon le seuil, et que coûtent le journal général et `performance_schema` ?

MariaDB 11.4 et MySQL 8.4 dans des conteneurs limités à deux processeurs, données en mémoire (`--tmpfs`), buffer pool de 512 Mo, journal binaire coupé. Journaux écrits sur le disque du conteneur (`/tmp`). Tables à la forme de WordPress : 2 000 options, 50 000 articles, 500 000 métadonnées. Charge : `mariadb-slap` depuis un autre conteneur, sans TLS, huit connexions, dix requêtes tirées d'une page (options, liste d'articles, métadonnées, une recherche `LIKE` bornée). Réglages posés à chaud par `SET GLOBAL`, ordre tiré au sort à chaque passage ; `performance_schema`, qui ne change qu'au démarrage, a son propre serveur.

Attentes, écrites avant tout passage :

1. Seuil à 0,5 s : aucun écart, puisqu'aucune requête du banc ne l'atteint.
2. Seuil à 0 : perte de quelques pour cent à 20 %, et un journal de plusieurs centaines d'octets par requête.
3. Le journal général coûte moins que le seuil à 0 par requête (une ligne au lieu de cinq).
4. `performance_schema` coûte moins de 10 %.

Constat contraire à l'attente 2 : écrire toutes les requêtes n'a pas fait perdre plus que la dispersion d'un passage à l'autre. Le coût lisible est le volume écrit.

Limites : requêtes très courtes, donc cas défavorable au journal ; machine de bureau ; un disque lent ou plein aggraverait le seuil à 0.
