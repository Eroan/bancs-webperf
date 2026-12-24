# Cache de requêtes de MariaDB : aide-t-il une boutique WooCommerce ?

Question : le cache de requêtes (`query_cache_type`, coupé d'usine sous MariaDB, retiré de MySQL 8) accélère-t-il une boutique sans cache objet, et que devient ce gain quand la boutique écrit ?

Montage : WordPress 7.2, WooCommerce 11.4.1, thème Storefront, 10 000 produits, PHP 8.4 sous Apache (quatre processeurs), MariaDB 11.4 (deux processeurs, buffer pool de 1 Go, base sur un volume). Aucun cache de page ni cache objet : c'est le seul cas où le cache de requêtes a quelque chose à rendre. Trois configurations, chacune posée au démarrage du serveur, base identique : coupé (usine) ; 64 Mo ; 256 Mo. Deux séries d'ordre inverse, serveur relancé et réchauffé à chaque fois.

Deux états de la boutique :

- **calme** : personne n'écrit ;
- **vivante** : un processus PHP change cinq fois par seconde le stock d'un produit par l'API de WooCommerce, écrit un transient et une session. Le cache de requêtes oublie tout résultat qui lit une table modifiée.

Mesures : cinq pages, une à la fois, vingt passages ; puis débit, 8 et 32 visiteurs en boucle fermée pendant 8 s sur 400 fiches produit et quatre catégories tirées au sort. Taux de succès : `Qcache_hits / Com_select` relevé autour de chaque mesure ; MariaDB 11.4 compte aussi dans `Com_select` les lectures servies par le cache (vérifié : dix lectures identiques, `Com_select` +10, `Qcache_hits` +9).

Attentes écrites avant la série :

1. Boutique calme : 10 à 30 % de temps gagné sur les pages à requêtes lourdes (boutique, filtre), taux de succès au-delà de 80 %.
2. Boutique vivante : le taux tombe et le gain disparaît.
3. À 32 visiteurs, le verrou unique du cache fait perdre du débit par rapport à « coupé ».

Témoins : chaque page contient sa balise de fin et son nombre de requêtes SQL, égal entre configurations ; `Qcache_hits` nul quand le cache est coupé ; écritures comptées.

Limites : boutique d'essai, table de correspondance des attributs vide (le filtre passe par les termes), une seule machine, deux processeurs pour la base : un serveur à nombreux cœurs souffrirait davantage du verrou.

Lecture :

1. Confirmée dans l'ordre de grandeur, une page à la fois ; taux de succès de 93 à 97 %.
2. Démentie en partie : avec cinq écritures par seconde, le taux tombe à 65 à 71 % page à page, mais le gain reste.
3. Le débit baisse un peu à 32 visiteurs (2 à 8 %, déduit), monte un peu à 8 (2 à 6 %, déduit) : PHP est le goulot, la base n'est jamais saturée.
