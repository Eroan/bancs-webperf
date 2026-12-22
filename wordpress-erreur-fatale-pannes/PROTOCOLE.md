# Protocole : pannes WordPress provoquées

Question : que voient le visiteur, le journal et l'administrateur pour chaque panne qui donne une erreur 500, un écran blanc ou « erreur critique » ?

- Deux conteneurs jetables (`wordpress:7.2-php8.4-apache`, `mariadb:11.4`), supprimés à la fin. Mot de passe tiré au hasard à chaque passage, jamais écrit.
- Une extension du banc (`panne.php`) reçoit tour à tour un code fautif. Après chaque cas, le site doit revenir en 200 complet, sinon la série est refusée.
- Journal PHP dirigé vers un fichier à part, OPcache relisant les fichiers à chaque requête (`opcache.revalidate_freq=0`), envois de courriel interceptés par `pre_wp_mail`.
- Les attendus viennent du code du cœur 7.2 et sont vérifiés par `synthese.py`.

Limites : mod_php et Apache seulement (avec PHP-FPM, une erreur fatale rend les mêmes codes, l'emplacement du journal change) ; pas de multisite ; aucun envoi réel de courriel.

Lancer : `WPCLI=<chemin de wp-cli.phar> python3 banc.py brut/<série>.json && python3 synthese.py brut/<série>.json`
