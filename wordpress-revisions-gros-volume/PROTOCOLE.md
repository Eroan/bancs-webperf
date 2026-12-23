# Protocole : 100 000 révisions, effet sur les pages et coût du nettoyage

## Questions

1. Une table `wp_posts` gonflée de révisions ralentit-elle les pages ?
2. Combien durent les suppressions du wiki à ce volume, et rendent-elles la place ?

## Montage

- WordPress 7.2, 2 000 articles de 4 Ko et 50 révisions chacun, une méta par révision, écrits en SQL. MariaDB 11.4, buffer pool de 128 Mo (défaut), plus petit que la table.
- Pages sans cache : accueil, article, recherche, liste des articles et éditeur (administrateur), une requête à la fois, ordre tiré au sort.
- Relevés : avant, juste après la suppression en SQL (5 révisions gardées par article), une minute après, après `OPTIMIZE TABLE`.
- 1 000 révisions supprimées par `wp_delete_post_revision()` pour comparer le rythme de WordPress à celui du SQL, durée de démarrage de WP-CLI comprise.

## Attendus écrits avant la série, après un passage pilote

Pages d'article et accueil inchangées (index sur `post_type`). Fichier de la table inchangé après la suppression, réduit par `OPTIMIZE`. Recherche plus lente juste après la suppression.
Témoins : nombre de lignes à chaque étape, code 200 partout.

## Limites

Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ : les écarts de quelques pour cent ne sont pas à interpréter.
Poste rapide, disque SSD, aucune autre activité. `OPTIMIZE` reconstruit la table : son temps suit ce qui reste, pas ce qui a été retiré.

## Rejouer

`bash run.sh 20 && python3 synthese.py`
