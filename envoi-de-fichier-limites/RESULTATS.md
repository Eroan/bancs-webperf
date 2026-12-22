# Résultats : envoi de fichier, une limite dépassée à la fois

Second passage du 22 décembre 2026, Debian 13 : nginx 1.26.3, Apache 2.4.72, PHP 8.4.29. Sortie brute dans
`brut/sortie.txt`.

`php.ini` de production du paquet : `upload_max_filesize = 2M`, `post_max_size = 8M`, `max_file_uploads = 20`,
`memory_limit = 128M`, `max_input_vars` en commentaire (1000).

| Limite dépassée | Code | Ce que PHP reçoit | Journal |
|---|---|---|---|
| `client_max_body_size` (nginx) | 413 | rien | `client intended to send too large body: 3146125 bytes` |
| `upload_max_filesize` | 200 | les champs ; fichier refusé, code 1 | rien |
| `post_max_size` | 200 | **aucun champ, aucun fichier** | `PHP Request Startup: POST Content-Length of 12583310 bytes exceeds the limit of 8388608 bytes` |
| `max_input_vars` (1 500 champs envoyés) | 200 | 1 001 champs | `PHP Request Startup: Input variables exceeded 1000…` |

nginx sans `client_max_body_size`, 3 Mo : 413.

## Apache : `LimitRequestBody 2097152`, envoi de 3 Mo

| Contexte | PHP par | Code |
|---|---|---|
| `VirtualHost` | PHP-FPM (`SetHandler "proxy:unix:…"`) | **200, la limite n'agit pas** |
| `Directory` | PHP-FPM | **200** |
| `.htaccess` | PHP-FPM | **200** |
| `VirtualHost` | `mod_php` | 413 |

Écart à l'attendu : 413 était prévu partout. La lecture du code d'Apache n'a pas été faite pour l'expliquer.
