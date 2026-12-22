# Recherche interne de WordPress : ce qu'elle trouve, ce qu'elle rate, ce qu'elle coûte

Montage : `wordpress:cli-php8.4` (WordPress 7.2) et `mariadb:11.8` en mémoire. Dix contenus témoins, puis 20 000 articles fabriqués (graine fixe, environ 300 mots, vocabulaire de 3 000 mots). Relevanssi, version courante de wordpress.org, indexe ensuite le même contenu.

Attendus, écrits avant le passage, recherche native :

1. trouve sans les accents (`reservation` pour « réservation ») et à l'intérieur d'un mot (`art` dans « partie ») ;
2. rate le pluriel vers le singulier (`formations` quand le texte dit « formation »), un champ personnalisé, le nom d'une catégorie, une faute de frappe ;
3. exige tous les mots ;
4. trouve un mot du balisage des blocs (`paragraph`) dans des articles qui ne le contiennent pas à l'écran ;
5. `post_search_columns` borné au titre retire ce faux positif ;
6. son temps croît avec le nombre de contenus, puisque `LIKE '%…%'` lit toute la table.

Relevanssi : trouve le champ personnalisé et la catégorie une fois réglé, table d'index mesurée par `COUNT(*)` et `information_schema` après `ANALYZE TABLE`.

Durées : temps de `WP_Query` seul, médiane de 30 recherches de mots tirés du vocabulaire, à 1 000, 5 000 et 20 000 articles, connexion ouverte et base en mémoire. C'est un ordre de grandeur et un rapport entre tailles, pas un temps de page.
