# Déployer un WordPress par git : ce que chaque commande efface

Un WordPress 7.2 de « production » contient ce que le dépôt n'a pas : médias, une extension commerciale posée par l'administration, une traduction téléchargée, `wp-config.php`, un `object-cache.php`. Le dépôt ne suit que le thème et une extension maison, avec le `.gitignore` publié (`gitignore.txt`).

Attendus, écrits avant le passage :

1. `git status` après `git add -A` : seuls le thème enfant, l'extension maison et les fichiers de configuration du dépôt sont suivis ;
2. `rsync -a --delete depot/ production/` efface médias, extension commerciale, traductions et `wp-config.php` ; la synchronisation limitée aux dossiers suivis n'efface rien d'autre que les fichiers retirés du dépôt ;
3. `git clean -fdx` dans la production efface les mêmes fichiers ; `git clean -fd` épargne ce que `.gitignore` ignore ;
4. `git pull` refuse d'écraser un fichier suivi modifié sur le serveur ; `git reset --hard` l'écrase sans rien dire, et une extension suivie mise à jour par l'administration revient à l'ancienne version ;
5. un dossier `.git` à la racine du site coupe les mises à jour automatiques de WordPress ; `/.git/config` est servi par un serveur sans règle.
