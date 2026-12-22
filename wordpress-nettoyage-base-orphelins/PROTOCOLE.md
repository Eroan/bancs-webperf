# Nettoyage de la base WordPress : commandes publiées, ce qu'elles retirent, ce qu'elles gardent

Question : les commandes WP-CLI et SQL du wiki retirent-elles les transients périmés, la corbeille, les commentaires
indésirables et les métas orphelines, sans toucher au reste ?

Montage : `wordpress:7.2-php8.4-apache`, `mariadb:11.4`, WP-CLI de l'image `wordpress:cli-php8.4`. `remplir.php` crée 14
transients périmés (7 du site, 7 du réseau), 3 contenus à la corbeille, 3 commentaires indésirables, 7 métas de contenus et 7
métas de commentaires sans parent, plus cinq témoins : contenu publié, sa méta, commentaire approuvé, sa méta, transient valide.

Mesure : comptage par `compter.sql` avant, après WP-CLI, après `supprimer.sql` ; lecture des témoins à la fin.

Limites : essai fonctionnel, aucune durée relevée ; site neuf sans extension ni cache objet.
Lancement : `bash run.sh` ; conteneurs préfixés `edl-cache-perf-wordpress-nb-`, supprimés à la fin.
