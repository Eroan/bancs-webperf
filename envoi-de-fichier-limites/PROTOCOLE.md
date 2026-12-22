# Protocole : quelle limite refuse un envoi de fichier, et sous quelle forme

Question : quand un envoi dépasse la limite du serveur web, `upload_max_filesize`, `post_max_size` ou `max_input_vars`,
que voient l'application et les journaux ?

Écrit avant la mesure (2026-12-22).

## Montage

Image des bancs `erreurs-502-503-504-php-fpm` (Debian 13, nginx, Apache 2.4 event, PHP-FPM 8.4). `www/envoi.php` compte
les champs reçus et rend le code d'erreur du fichier. Une seule limite est basse à la fois, le même envoi passe par nginx
(80) et Apache (8080).

## Attendu, écrit avant le passage

| Cas | Attendu |
|---|---|
| témoin, 1 Mo | 200, 2 champs, code 0 |
| 3 Mo, limite du serveur web à 2 Mo | 413, PHP jamais atteint |
| 3 Mo, `upload_max_filesize` 2M | 200, 2 champs, code 1 (`UPLOAD_ERR_INI_SIZE`) |
| 12 Mo, `post_max_size` 8M | 200, 0 champ, aucun fichier, avertissement PHP |
| 1 500 champs | 200, 1 000 champs, avertissement PHP |
| `php.ini` de production, nginx par défaut, 3 Mo | 413 de nginx (1m) ; Apache : code 1 (2M) |

## Ajout au second passage

`LimitRequestBody` dans un `VirtualHost` n'a pas agi avec PHP-FPM au premier passage. Le second l'essaie aussi dans
`Directory`, dans un `.htaccess`, et avec `mod_php`.

## Limites

Une version de chaque logiciel ; pas de CDN devant, pas de WordPress.

## Rejouer

```bash
bash run.sh
```
