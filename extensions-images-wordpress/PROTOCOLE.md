# Extensions d'images WordPress : ce qu'elles activent seules, ce qui est servi, ce qui reste après désinstallation

## Question

Pour chaque extension d'optimisation d'images, sur un WordPress neuf qui contient déjà deux photos :

1. Que fait-elle sans autre réglage que son activation (dérivés, règles `.htaccess`, HTML) ?
2. Une fois la conversion locale lancée, quel type reçoit un navigateur qui accepte AVIF et WebP, par Apache et par un nginx qui sert lui-même les fichiers du même site ?
3. Que laisse-t-elle après « désactiver puis supprimer » : options, tables, fichiers, règles ?

## Montage

- MariaDB 11.4, `wordpress:7.2-php8.4-apache`, WP-CLI (`wordpress:cli-php8.6`), nginx 1.31.11 devant : il sert les `.jpg` et `.png` depuis le disque et passe le reste à Apache.
- Extensions téléchargées sur downloads.wordpress.org, versions dans `run.sh`. Requêtes HTTP sortantes de WordPress bloquées (`WP_HTTP_BLOCK_EXTERNAL`) : aucune clé d'API, aucun envoi d'image.
- Photos synthétiques (`images.py`), sans droit de tiers. Deux importées avant l'extension, une après l'activation.
- État initial (base et fichiers) restauré avant chaque extension.
- Extensions à conversion locale (EWWW, Converter for Media, Modern Image Formats) : conversion lancée ; celle d'EWWW a échoué dans le conteneur WP-CLI du banc (« Image could not be converted to WebP », poste ARM), sa livraison n'est donc pas observée. Imagify, ShortPixel, Smush, Optimole, TinyPNG et Image Optimizer envoient les images à leur service : seules l'activation et la désinstallation sont observées.
- L'activation est suivie d'une visite de l'administration connectée (`wp-admin/index.php`, `plugins.php`), où plusieurs extensions créent leurs tables.

- Un passage témoin sans extension (`temoin`) fait les mêmes gestes ; le reste après suppression est la différence avec lui.

## Limites

Aucune mesure de temps ni de qualité. Le reste après désinstallation des extensions à service distant est un minimum : sans clé, elles n'ont produit ni dérivé ni sauvegarde.
Désactivation puis suppression par WP-CLI, en deux commandes. La suppression exécute `uninstall.php` ou le rappel de désinstallation, sous un compte administrateur (`--user`).
