# Analyse statique d’une extension WordPress : ce que chaque outil voit

Question : PHPCS (WordPressCS et PHPCompatibilityWP), PHPStan (avec les stubs de WordPress) et Plugin Check signalent-ils les mêmes défauts ?

- Une extension d’essai, `exemple/exemple-banc.php`, porte sept défauts, un par fonction, chacun annoncé en commentaire.
- PHPCS avec `phpcs.xml.dist`, PHPStan au niveau 8 avec `phpstan.neon.dist`, Plugin Check par `wp plugin check` (contrôles statiques, catégories par défaut) dans un WordPress neuf.
- Versions épinglées dans `run.sh` ; aucune mesure de durée.

Rejouer : `bash run.sh`.
