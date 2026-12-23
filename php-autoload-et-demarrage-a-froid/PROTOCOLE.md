# Autoload de Composer, préchargement, premier affichage après un redémarrage de PHP

Questions : que rend chaque niveau d'optimisation de l'autoload une fois OPcache chaud ? Combien coûte la première page après un redémarrage de PHP-FPM, et que rend `opcache.file_cache` ? Ce cache peut-il servir un ancien code ?

- `genere.php` : 3 000 classes PSR-4 dans 60 espaces de noms, la page en charge 300 et renvoie sa durée (`hrtime()`). PHP-FPM à un processus derrière nginx, 30 pages de chauffe puis 150 mesurées par réglage.
- `froid.sh` : accueil de WordPress 7.2 (thème par défaut, MariaDB 11.4 voisine), quinze redémarrages de PHP-FPM par réglage, première et quatrième page.
- `perime.sh` : fichier modifié, puis lu sans rien faire, après `opcache_reset()`, après redémarrage, après suppression du dossier de cache ; démarrage avec une liste de préchargement en défaut.
- `opcache.file_update_protection = 0` partout : à sa valeur d'usine, OPcache refuse de garder un fichier écrit depuis moins de deux secondes, et la table de classes qui sort de Composer passait à tort pour la plus lente (première série écartée).
- Témoins : somme des 300 constantes, code 200 de l'accueil, dossier de cache rempli, ancien code vu quand il doit l'être.
- Limite : fichiers déjà en mémoire du système, disque rapide. Rien n'est dit d'un stockage réseau.

`bash run.sh && python3 synthese.py`. Image `phpbanc-fpm` : `docker build -t phpbanc-fpm ../php-sessions-verrou`.
