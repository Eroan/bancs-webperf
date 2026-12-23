# MySQL 8.4 partagé par quinze sites : buffer pool par défaut et cache des tables

Questions : que coûte un buffer pool laissé à 128 Mo quand plusieurs sites, dont un gros, se partagent le serveur ? Que coûte un cache de tables ouvertes qui déborde ?

- `genere.php` : une grosse base et quatorze petites au schéma de WordPress (articles d'environ 6 Ko, dix métadonnées par article, options autochargées), avec 90 tables d'extension dans chaque petite.
- `pages.php` : une connexion par page et les requêtes d'un article sans cache objet (options, article, métadonnées, précédent et suivant, dix derniers articles). 15 % des pages visent la grosse base, au hasard dans tout le site, comme un robot. Même suite de pages pour chaque taille (graine fixe). 1 500 pages de chauffe après un démarrage à vide, puis la mesure ; deux passages alternés.
- Données sur le disque de la VM Docker, `O_DIRECT` : une page absente du pool est relue. La durée moyenne d'une lecture vient de `performance_schema`.
- `tables.php` : 25 tables d'un site tiré au hasard, une ligne chacune, quatre réglages de `table_open_cache` et `table_open_cache_instances`, tampon de 2 Go.
- `complement.sh` : `recherche.php` (six recherches WordPress à la suite sur la grosse base, un petit site relu après chacune) et le même `tables.php` lancé par huit clients à la fois, mémoire de `mysqld` relevée.

Limites : un seul client à la fois pour les pages et la recherche, disque virtualisé de Docker Desktop, pas de cache objet (Redis retire une partie de ces lectures en production). Les durées sont des ordres de grandeur.
