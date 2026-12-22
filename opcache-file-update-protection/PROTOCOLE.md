# Protocole : `opcache.file_update_protection` et sonde OPcache gardée

**Questions.**
1. Un fichier PHP écrit il y a moins de deux secondes entre-t-il dans OPcache ? Après combien de temps ? Que change la valeur 0 ?
2. La protection se juge-t-elle à la date de modification du fichier, ou au moment de sa création ? (cas d'un déploiement qui conserve les dates)
3. Une sonde qui teste `function_exists('opcache_get_status')` rend-elle une réponse juste quand l'hébergeur a mis cette fonction dans `disable_functions` ?

**Montage.** Image officielle `php:8.4-apache`, OPcache compilé au démarrage, un conteneur par réglage. Requêtes par le serveur web (`curl` dans le conteneur), pas en ligne de commande : OPcache y est éteint par défaut.

**Témoins.** `etat.php` relit le réglage en vigueur et la synthèse échoue s'il diffère de la valeur posée. La même série avec la protection à 0 doit montrer le fichier neuf en cache.

**Relevé.** `opcache_is_script_cached()` et le nombre de lectures servies par le cache (`hits`). Aucune durée n'est publiée.
