# Protocole : réduire les révisions à cinq par contenu, WP-CLI contre SQL

Question : sous WordPress 7.2 et WP-CLI 3, `wp post revision prune --latest=5` garde-t-il bien les cinq dernières
révisions de chaque contenu, en passant par les crochets de WordPress ? La suppression en SQL par `ROW_NUMBER()`
partitionné par `post_parent` donne-t-elle le même résultat quand toutes les révisions d'un contenu ont la même
date à la seconde près, et que laisse-t-elle derrière elle ?

## Montage

`run.sh` monte un WordPress jetable (images Docker `wordpress:php8.6-apache`, `wordpress:cli-php8.6`, `mariadb:11.4`,
base en mémoire) et lance `b/scenario.sh` dans le conteneur client. Le scénario attend la base par une requête
réelle, dépose `b/compteur-mu.php` en mu-plugin, puis joue deux passages, chacun sur un site réinstallé et un jeu
recréé par `b/generer.php` (3 articles publiés, 12 modifications de contenu chacun, faites à la suite) :

1. `wp post revision prune --latest=5` sans `--yes`, entrée standard fermée, puis la même commande avec `--yes` ;
2. les deux requêtes de `b/suppression-revisions.sql` et `b/suppression-metas.sql`, par `wp db query`.

Le mu-plugin pose une méta sur chaque révision créée (pour que la suppression d'une révision ait une méta à
emporter) et compte les passages par le crochet `wp_delete_post_revision`. Les ressources du banc (préfixe
`banc-rev-`) sont retirées à la sortie.

## Instruments

`b/compter.php`, à chaque étape : identifiants des révisions de chaque article, compteur du crochet lu en base,
nombre de métas dont le contenu n'existe plus, contenu publié de chaque article. Témoins écrits avant le passage :
les quatre étapes numérotées du scénario figurent dans la sortie ; avant chaque passage, chaque article porte le
même nombre de révisions, au moins 12 ; le contenu publié est le même avant et après ; sans `--yes`, aucune révision n'est supprimée. `synthese.py` sort en erreur
sinon.

## Limites

- Trois articles et quelques dizaines de révisions : le banc dit ce que chaque voie supprime, pas sa durée sur une
  table de plusieurs milliers de révisions.
- MariaDB seulement ; MySQL n'est pas rejoué.
- Les révisions d'un article naissent dans la même seconde, cas défavorable au tri par date ; un site réel a des
  dates distinctes.

## Rejouer

```bash
bash run.sh
```
