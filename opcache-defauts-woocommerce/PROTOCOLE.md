# OPcache aux valeurs par défaut sous WooCommerce : à partir de quand cela coûte

Question : une boutique WooCommerce servie avec les valeurs par défaut de PHP 8.6 (128 Mo, 8 Mo de chaînes internées, 10 000 fichiers) est-elle plus lente qu'avec un OPcache largement dimensionné ? Que coûte un cache saturé, et comment le reconnaître quand `opcache_get_status()` est désactivée ?

- `run.sh` : WordPress et WooCommerce (Storefront, 130 produits), images `wordpress:php8.6-apache`, MariaDB 11.4 en mémoire, 4 cœurs par conteneur, même code et même base pour tous les réglages. Six réglages : `defaut` (128 / 8 / 10 000), `chaines` (128 / 32 / 10 000), `parc` (512 / 32 / 20 000), `large` (512 / 64 / 50 000), `memoire` (48 Mo, trop peu de mémoire), `cles` (900 fichiers, trop peu de clés).
- Cinq pages, dont le panier rempli et la liste des produits de l'administration. Huit tours de chauffe, puis une requête à la fois, réglage tiré au sort. Chaque réponse est contrôlée (code 200, contenu attendu).
- `sonde.sh` : `opcache_get_status()` et `opcache_get_configuration()` désactivées ; `sonde.php` compte les fichiers chargés par WordPress que `opcache_is_script_cached()` dit absents.

Limites : un seul site par PHP, peu d'extensions, une requête à la fois. La mémoire nécessaire croît avec le nombre de sites servis par le même maître PHP-FPM. JIT au défaut (désactivé).
