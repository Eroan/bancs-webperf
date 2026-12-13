# Résultats : réduire les révisions à cinq par contenu, `wp post revision prune` contre le SQL

Relevé du 2026-12-14, WordPress 7.2, PHP 8.6.0, base 11.4.14-MariaDB-ubu2404 (images Docker `wordpress:php8.6-apache` et `wordpress:cli-php8.6`). WP-CLI 3.0.1 ; WordPress 7.2 installé, préfixe wp_.

Témoins : conformes.

Jeu d'essai, recréé à l'identique avant chaque passage : 3 articles publiés, modifiés 12 fois chacun. Un mu-plugin du banc pose une méta sur chaque révision créée et compte les passages par le crochet `wp_delete_post_revision`.

| Étape | Révisions par article | Révisions en tout | Passages par `wp_delete_post_revision` | Métas sans contenu |
|---|---|---|---|---|
| WP-CLI, avant | 12, 12, 12 | 36 | 0 | 0 |
| WP-CLI, après `wp post revision prune --latest=5` sans `--yes`, entrée standard fermée | 12, 12, 12 | 36 | 0 | 0 |
| WP-CLI, après `wp post revision prune --latest=5 --yes` | 5, 5, 5 | 15 | 21 | 0 |
| SQL, avant | 12, 12, 12 | 36 | 0 | 0 |
| SQL, après la première requête (révisions) | 5, 5, 5 | 15 | 0 | 21 |
| SQL, après la seconde requête (métas) | 5, 5, 5 | 15 | 0 | 0 |

Révisions gardées = les plus récentes de chaque article (identifiants les plus élevés) : WP-CLI oui, SQL oui.

Sortie de `wp post revision prune --latest=5`, sans `--yes`, entrée standard fermée :

```
Are you sure you want to prune revisions for 3 posts? [y/n] 
```

Sortie de `wp post revision prune --latest=5 --yes` :

```
Success: Deleted 7 revisions for post 4.
Success: Deleted 7 revisions for post 17.
Success: Deleted 7 revisions for post 30.
Success: Deleted 21 revisions across 3 posts.
```
