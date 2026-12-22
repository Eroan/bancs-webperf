# Résultats : ce que le `.htaccess` commande sous OpenLiteSpeed

Deux passages le 22 décembre 2026, OpenLiteSpeed 1.9.6 et lsphp 8.4 (image officielle). Sortie brute dans `brut/sortie.txt`
(second passage) et `brut/sortie-passage-1.txt`. Les deux donnent les mêmes résultats, sauf mention.

## Directives

| Directive du `.htaccess` | Agit ? | Observé |
|---|---|---|
| `RewriteRule`, cible absolue ou relative, avec `RewriteBase /` | oui | 200 |
| `RewriteRule … [F]` sur un `.php` de `uploads/` | oui | 403, image voisine en 200 |
| `RewriteRule … [F]` dans un sous-dossier | oui | 403 |
| `Redirect 301` (mod_alias) | non | 404 |
| `ErrorDocument 404` | non | page d'erreur du serveur |
| `Header set` (mod_headers) | non | en-tête absent |
| `ExpiresByType image/png "access plus 1 year"` | non | `max-age=604800`, valeur de la configuration livrée |
| `<FilesMatch>` + `Require all denied` | **non** | fichier `.json` servi en 200 |
| `<Files>` + `Deny from all`, et `Require all denied` seul dans le dossier | **non** | fichier servi en 200 |
| `php_value upload_max_filesize 99M` | non | 1024M, valeur de lsphp |

Le fichier `.htaccess` lui-même répond 403. Journal d'erreurs : `Invalid rewrite directive: Require all denied` pour le
`.htaccess` qui ne contient que cette ligne ; rien pour les directives ignorées du fichier de la racine.

## Relecture

| Geste | Prise en compte |
|---|---|
| `.htaccess` créé là où il n'y en avait pas, à la racine ou dans un sous-dossier | immédiate |
| `.htaccess` modifié, sans redémarrage | non : 40 réponses sur 40 suivent l'ancienne règle, 2 s et 12 s après |
| le même, après `lswsctrl restart` | oui : 40 sur 40 |

Au premier passage, une requête isolée avait suivi la nouvelle règle 2 s après la modification, et une autre l'ancienne 10 s
plus tard : huit processus de travail, chacun avec sa copie. Sans redémarrage, le résultat n'est donc pas prévisible.

## PHP

| Geste | Processus parent de lsphp | OPcache | Requête PHP de 6 s en cours |
|---|---|---|---|
| `lswsctrl restart` | inchangé | **gardé** | terminée, 200 |
| `touch /usr/local/lsws/admin/tmp/.lsphp_restart.txt` | nouveau, en moins de 7 s | vide | non essayé |

Deux processus lsphp frères annoncent le même démarrage d'OPcache : le cache est partagé.

## Places

`maxConns 2` et `PHP_LSAPI_CHILDREN=2`, quatre scripts de 1 s en même temps : deux réponses en 1 s, une en 2 s, une en 503
après 180 s. Un seul passage, cause non cherchée. Au premier passage, le changement n'avait pas été appliqué (quatre
réponses en 1 s) : ne rien en conclure.
