# Résultats : en-têtes de cache, compression et Early Hints selon le serveur

Série du 2026-12-22, curl 8.7.1.

| Conteneur | Version |
|---|---|
| nginxbr | nginx version: nginx/1.26.3 |
| nginx1.30.6 | nginx version: nginx/1.30.6 |
| nginx1.31.11 | nginx version: nginx/1.31.11 |
| apache | Server version: Apache/2.4.71 (Unix) Server built: Nov 24 2026 04:15:31 |
| ols | 1.9.6 |
| caddy | v2.11.7 h1:yj0Y4fYZGPkSvibBJ1sTWE33xC0fxztVyXEW5iIdUT4= |
| frankenphp | FrankenPHP v1.14.2 PHP 8.5.14 Caddy v2.11.9 h1:bhZtcRKQOq0fuLvEgCdPYvUxXyGn9kzjG4lh2332DTE= |

Fichiers d'essai (octets) : `app.css` 26489, `app.js` 23629, `donnees.json` 17945, `hints.php` 182, `lent.cgi` 101, `lent.php` 125, `logo.svg` 9820, `page.html` 26861, `page.php` 40, `photo.webp` 9004, `police.woff2` 9004, `style.4f8d9a1c.css` 26489.

## nginx : ce qui sort compressé

Encodage reçu et octets du corps ; `V` : `Vary: Accept-Encoding` présent.

| Réglage | Accept-Encoding | page.html | app.css | app.js | donnees.json | logo.svg | police.woff2 |
|---|---|---|---|---|---|---|---|
| gzip on seul | `br, gzip` | gzip, 6005 | aucun, 26489 | aucun, 23629 | aucun, 17945 | aucun, 9820 | aucun, 9004 |
| gzip on seul | `gzip` | gzip, 6005 | aucun, 26489 | aucun, 23629 | aucun, 17945 | aucun, 9820 | aucun, 9004 |
| gzip réglé | `br, gzip` | gzip, 4725 (V) | gzip, 7298 (V) | gzip, 4793 (V) | gzip, 4551 (V) | gzip, 1541 (V) | aucun, 9004 |
| gzip réglé | `gzip` | gzip, 4725 (V) | gzip, 7298 (V) | gzip, 4793 (V) | gzip, 4551 (V) | gzip, 1541 (V) | aucun, 9004 |
| brotli et gzip | `br, gzip` | br, 4994 (V) | br, 6967 (V) | br, 4431 (V) | br, 4111 (V) | br, 1501 (V) | aucun, 9004 |
| brotli et gzip | `gzip` | gzip, 4725 (V) | gzip, 7298 (V) | gzip, 4793 (V) | gzip, 4551 (V) | gzip, 1541 (V) | aucun, 9004 |
| brotli seul, sans gzip_vary | `br, gzip` | br, 4994 | br, 6967 | br, 4431 | br, 4111 | br, 1501 | aucun, 9004 |
| brotli seul, sans gzip_vary | `gzip` | gzip, 6005 | aucun, 26489 | aucun, 23629 | aucun, 17945 | aucun, 9820 | aucun, 9004 |

## nginx : requête portant l'en-tête `Via` (`page.html`, `Accept-Encoding: gzip`)

| Réglage | Encodage, octets |
|---|---|
| gzip on seul, requête sans Via | gzip, 6005 |
| gzip on seul, requête avec Via | aucun, 26861 |
| gzip réglé, gzip_proxied any, requête sans Via | gzip, 4725 (V) |
| gzip réglé, gzip_proxied any, requête avec Via | gzip, 4725 (V) |
| gzip réglé, gzip_proxied off, requête sans Via | gzip, 4725 (V) |
| gzip réglé, gzip_proxied off, requête avec Via | aucun, 26861 (V) |

## nginx (Brotli et gzip) mandataire d'Apache

| Apache | Fichier | Accept-Encoding | Encodage reçu, octets | Lignes Vary |
|---|---|---|---|---|
| Apache compresse (mod_deflate) | page.html | `br, gzip` | gzip, 4585 | 1 |
| Apache compresse (mod_deflate) | page.html | `gzip` | gzip, 4585 | 1 |
| Apache compresse (mod_deflate) | page.html | `br` | br, 4994 | 2 |
| Apache compresse (mod_deflate) | app.css | `br, gzip` | gzip, 7181 | 1 |
| Apache compresse (mod_deflate) | app.css | `gzip` | gzip, 7181 | 1 |
| Apache compresse (mod_deflate) | app.css | `br` | br, 6967 | 2 |
| Apache avec SetEnv no-gzip 1 | page.html | `br, gzip` | br, 4994 | 1 |
| Apache avec SetEnv no-gzip 1 | page.html | `gzip` | gzip, 4725 | 1 |
| Apache avec SetEnv no-gzip 1 | page.html | `br` | br, 4994 | 1 |
| Apache avec SetEnv no-gzip 1 | app.css | `br, gzip` | br, 6967 | 1 |
| Apache avec SetEnv no-gzip 1 | app.css | `gzip` | gzip, 7298 | 1 |
| Apache avec SetEnv no-gzip 1 | app.css | `br` | br, 6967 | 1 |

## Cache des statiques, nginx 1.30.6

`X-Content-Type-Options: nosniff` est posé au niveau `server` ; la dernière colonne dit s'il est encore là.

| Réglage | Fichier | Code | Cache-Control | Expires | nosniff |
|---|---|---|---|---|---|
| aucun réglage | app.css | 200 | absent | absent | oui |
| aucun réglage | app.css?ver=6.5 | 200 | absent | absent | oui |
| aucun réglage | style.4f8d9a1c.css | 200 | absent | absent | oui |
| aucun réglage | photo.webp | 200 | absent | absent | oui |
| aucun réglage | page.html | 200 | absent | absent | oui |
| aucun réglage | absent.css | 404 | absent | absent | non |
| expires 1y | app.css | 200 | `max-age=31536000` | présent | oui |
| expires 1y | app.css?ver=6.5 | 200 | `max-age=31536000` | présent | oui |
| expires 1y | style.4f8d9a1c.css | 200 | `max-age=31536000` | présent | oui |
| expires 1y | photo.webp | 200 | absent | absent | oui |
| expires 1y | page.html | 200 | absent | absent | oui |
| expires 1y | absent.css | 404 | absent | absent | non |
| expires 1y et add_header Cache-Control | app.css | 200 | `max-age=31536000` **et** `public, immutable` | présent | non |
| expires 1y et add_header Cache-Control | app.css?ver=6.5 | 200 | `max-age=31536000` **et** `public, immutable` | présent | non |
| expires 1y et add_header Cache-Control | style.4f8d9a1c.css | 200 | `max-age=31536000` **et** `public, immutable` | présent | non |
| expires 1y et add_header Cache-Control | photo.webp | 200 | absent | absent | oui |
| expires 1y et add_header Cache-Control | page.html | 200 | absent | absent | oui |
| expires 1y et add_header Cache-Control | absent.css | 404 | absent | absent | non |
| bloc recommandé | app.css | 200 | `public, max-age=2592000` | absent | non |
| bloc recommandé | app.css?ver=6.5 | 200 | `public, max-age=31536000, immutable` | absent | non |
| bloc recommandé | style.4f8d9a1c.css | 200 | `public, max-age=31536000, immutable` | absent | non |
| bloc recommandé | photo.webp | 200 | `public, max-age=2592000` | absent | non |
| bloc recommandé | page.html | 200 | absent | absent | oui |
| bloc recommandé | absent.css | 404 | absent | absent | non |
| bloc recommandé et add_header_inherit merge au niveau server | app.css | 200 | `public, max-age=2592000` | absent | oui |
| bloc recommandé et add_header_inherit merge au niveau server | app.css?ver=6.5 | 200 | `public, max-age=31536000, immutable` | absent | oui |
| bloc recommandé et add_header_inherit merge au niveau server | style.4f8d9a1c.css | 200 | `public, max-age=31536000, immutable` | absent | oui |
| bloc recommandé et add_header_inherit merge au niveau server | photo.webp | 200 | `public, max-age=2592000` | absent | oui |
| bloc recommandé et add_header_inherit merge au niveau server | page.html | 200 | absent | absent | oui |
| bloc recommandé et add_header_inherit merge au niveau server | absent.css | 404 | absent | absent | non |
| bloc recommandé et add_header_inherit merge dans la location | app.css | 200 | `public, max-age=2592000` | absent | oui |
| bloc recommandé et add_header_inherit merge dans la location | app.css?ver=6.5 | 200 | `public, max-age=31536000, immutable` | absent | oui |
| bloc recommandé et add_header_inherit merge dans la location | style.4f8d9a1c.css | 200 | `public, max-age=31536000, immutable` | absent | oui |
| bloc recommandé et add_header_inherit merge dans la location | photo.webp | 200 | `public, max-age=2592000` | absent | oui |
| bloc recommandé et add_header_inherit merge dans la location | page.html | 200 | absent | absent | oui |
| bloc recommandé et add_header_inherit merge dans la location | absent.css | 404 | absent | absent | non |

## Cache des statiques, nginx 1.31.11

`X-Content-Type-Options: nosniff` est posé au niveau `server` ; la dernière colonne dit s'il est encore là.

| Réglage | Fichier | Code | Cache-Control | Expires | nosniff |
|---|---|---|---|---|---|
| aucun réglage | app.css | 200 | absent | absent | oui |
| aucun réglage | app.css?ver=6.5 | 200 | absent | absent | oui |
| aucun réglage | style.4f8d9a1c.css | 200 | absent | absent | oui |
| aucun réglage | photo.webp | 200 | absent | absent | oui |
| aucun réglage | page.html | 200 | absent | absent | oui |
| aucun réglage | absent.css | 404 | absent | absent | non |
| expires 1y | app.css | 200 | `max-age=31536000` | présent | oui |
| expires 1y | app.css?ver=6.5 | 200 | `max-age=31536000` | présent | oui |
| expires 1y | style.4f8d9a1c.css | 200 | `max-age=31536000` | présent | oui |
| expires 1y | photo.webp | 200 | absent | absent | oui |
| expires 1y | page.html | 200 | absent | absent | oui |
| expires 1y | absent.css | 404 | absent | absent | non |
| expires 1y et add_header Cache-Control | app.css | 200 | `max-age=31536000` **et** `public, immutable` | présent | non |
| expires 1y et add_header Cache-Control | app.css?ver=6.5 | 200 | `max-age=31536000` **et** `public, immutable` | présent | non |
| expires 1y et add_header Cache-Control | style.4f8d9a1c.css | 200 | `max-age=31536000` **et** `public, immutable` | présent | non |
| expires 1y et add_header Cache-Control | photo.webp | 200 | absent | absent | oui |
| expires 1y et add_header Cache-Control | page.html | 200 | absent | absent | oui |
| expires 1y et add_header Cache-Control | absent.css | 404 | absent | absent | non |
| bloc recommandé | app.css | 200 | `public, max-age=2592000` | absent | non |
| bloc recommandé | app.css?ver=6.5 | 200 | `public, max-age=31536000, immutable` | absent | non |
| bloc recommandé | style.4f8d9a1c.css | 200 | `public, max-age=31536000, immutable` | absent | non |
| bloc recommandé | photo.webp | 200 | `public, max-age=2592000` | absent | non |
| bloc recommandé | page.html | 200 | absent | absent | oui |
| bloc recommandé | absent.css | 404 | absent | absent | non |
| bloc recommandé et add_header_inherit merge au niveau server | app.css | 200 | `public, max-age=2592000` | absent | oui |
| bloc recommandé et add_header_inherit merge au niveau server | app.css?ver=6.5 | 200 | `public, max-age=31536000, immutable` | absent | oui |
| bloc recommandé et add_header_inherit merge au niveau server | style.4f8d9a1c.css | 200 | `public, max-age=31536000, immutable` | absent | oui |
| bloc recommandé et add_header_inherit merge au niveau server | photo.webp | 200 | `public, max-age=2592000` | absent | oui |
| bloc recommandé et add_header_inherit merge au niveau server | page.html | 200 | absent | absent | oui |
| bloc recommandé et add_header_inherit merge au niveau server | absent.css | 404 | absent | absent | non |
| bloc recommandé et add_header_inherit merge dans la location | app.css | 200 | `public, max-age=2592000` | absent | oui |
| bloc recommandé et add_header_inherit merge dans la location | app.css?ver=6.5 | 200 | `public, max-age=31536000, immutable` | absent | oui |
| bloc recommandé et add_header_inherit merge dans la location | style.4f8d9a1c.css | 200 | `public, max-age=31536000, immutable` | absent | oui |
| bloc recommandé et add_header_inherit merge dans la location | photo.webp | 200 | `public, max-age=2592000` | absent | oui |
| bloc recommandé et add_header_inherit merge dans la location | page.html | 200 | absent | absent | oui |
| bloc recommandé et add_header_inherit merge dans la location | absent.css | 404 | absent | absent | non |

## Règles du `.htaccess` sous Apache

`Accept-Encoding: br, gzip` ; un sous-dossier par `.htaccess` de `conf/htaccess/`.

| `.htaccess` | Fichier | Encodage, octets | Cache-Control | Expires | ETag |
|---|---|---|---|---|---|
| autoptimize | app.css | gzip, 7181 | `max-age=30672000, public, immutable` | date | oui |
| autoptimize | app.js | gzip, 4704 | `max-age=30672000, public, immutable` | date | oui |
| autoptimize | app.css?ver=6.5 | gzip, 7181 | `max-age=30672000, public, immutable` | date | oui |
| autoptimize | style.4f8d9a1c.css | gzip, 7181 | `max-age=30672000, public, immutable` | date | oui |
| autoptimize | police.woff2 | aucun, 9004 | `public, immutable` | absent | oui |
| autoptimize | photo.webp | aucun, 9004 | `public, immutable` | absent | oui |
| autoptimize | page.html | gzip, 4585 | `public, immutable` | absent | oui |
| deflate | app.css | gzip, 7181 | absent | absent | oui |
| deflate | app.js | gzip, 4704 | absent | absent | oui |
| deflate | app.css?ver=6.5 | gzip, 7181 | absent | absent | oui |
| deflate | style.4f8d9a1c.css | gzip, 7181 | absent | absent | oui |
| deflate | police.woff2 | aucun, 9004 | absent | absent | oui |
| deflate | photo.webp | aucun, 9004 | absent | absent | oui |
| deflate | page.html | gzip, 4585 | absent | absent | oui |
| expires-sans-text-javascript | app.css | gzip, 7181 | `max-age=31536000` | date | oui |
| expires-sans-text-javascript | app.js | gzip, 4704 | absent | absent | oui |
| expires-sans-text-javascript | app.css?ver=6.5 | gzip, 7181 | `max-age=31536000` | date | oui |
| expires-sans-text-javascript | style.4f8d9a1c.css | gzip, 7181 | `max-age=31536000` | date | oui |
| expires-sans-text-javascript | police.woff2 | aucun, 9004 | absent | absent | oui |
| expires-sans-text-javascript | photo.webp | aucun, 9004 | absent | absent | oui |
| expires-sans-text-javascript | page.html | gzip, 4585 | absent | absent | oui |
| litespeed-cache | app.css | gzip, 7181 | `max-age=31557600` | date | oui |
| litespeed-cache | app.js | gzip, 4704 | `max-age=31557600` | date | oui |
| litespeed-cache | app.css?ver=6.5 | gzip, 7181 | `max-age=31557600` | date | oui |
| litespeed-cache | style.4f8d9a1c.css | gzip, 7181 | `max-age=31557600` | date | oui |
| litespeed-cache | police.woff2 | aucun, 9004 | `max-age=31557600` | date | oui |
| litespeed-cache | photo.webp | aucun, 9004 | `max-age=31557600` | date | oui |
| litespeed-cache | page.html | gzip, 4585 | absent | absent | oui |
| recommande | app.css | gzip, 7181 | `public, max-age=2592000` | absent | oui |
| recommande | app.js | gzip, 4704 | `public, max-age=2592000` | absent | oui |
| recommande | app.css?ver=6.5 | gzip, 7181 | `public, max-age=31536000, immutable` | absent | oui |
| recommande | style.4f8d9a1c.css | gzip, 7181 | `public, max-age=31536000, immutable` | absent | oui |
| recommande | police.woff2 | aucun, 9004 | `public, max-age=2592000` | absent | oui |
| recommande | photo.webp | aucun, 9004 | `public, max-age=2592000` | absent | oui |
| recommande | page.html | gzip, 4585 | absent | absent | oui |
| recommande-mod-expires | app.css | gzip, 7181 | `max-age=31536000` | date | oui |
| recommande-mod-expires | app.js | gzip, 4704 | `max-age=31536000` | date | oui |
| recommande-mod-expires | app.css?ver=6.5 | gzip, 7181 | `max-age=31536000` | date | oui |
| recommande-mod-expires | style.4f8d9a1c.css | gzip, 7181 | `max-age=31536000` | date | oui |
| recommande-mod-expires | police.woff2 | aucun, 9004 | `max-age=31536000` | date | oui |
| recommande-mod-expires | photo.webp | aucun, 9004 | `max-age=2592000` | date | oui |
| recommande-mod-expires | page.html | gzip, 4585 | absent | absent | oui |
| rewrite-no-gzip | app.css | aucun, 26489 | absent | absent | oui |
| rewrite-no-gzip | app.js | aucun, 23629 | absent | absent | oui |
| rewrite-no-gzip | app.css?ver=6.5 | aucun, 26489 | absent | absent | oui |
| rewrite-no-gzip | style.4f8d9a1c.css | aucun, 26489 | absent | absent | oui |
| rewrite-no-gzip | police.woff2 | aucun, 9004 | absent | absent | oui |
| rewrite-no-gzip | photo.webp | aucun, 9004 | absent | absent | oui |
| rewrite-no-gzip | page.html | aucun, 26861 | absent | absent | oui |
| setenv-no-gzip | app.css | aucun, 26489 | absent | absent | oui |
| setenv-no-gzip | app.js | aucun, 23629 | absent | absent | oui |
| setenv-no-gzip | app.css?ver=6.5 | aucun, 26489 | absent | absent | oui |
| setenv-no-gzip | style.4f8d9a1c.css | aucun, 26489 | absent | absent | oui |
| setenv-no-gzip | police.woff2 | aucun, 9004 | absent | absent | oui |
| setenv-no-gzip | photo.webp | aucun, 9004 | absent | absent | oui |
| setenv-no-gzip | page.html | aucun, 26861 | absent | absent | oui |
| temoin-reecriture | app.css | gzip, 7181 | absent | absent | oui |
| temoin-reecriture | app.js | gzip, 4704 | absent | absent | oui |
| temoin-reecriture | app.css?ver=6.5 | gzip, 7181 | absent | absent | oui |
| temoin-reecriture | style.4f8d9a1c.css | gzip, 7181 | absent | absent | oui |
| temoin-reecriture | police.woff2 | aucun, 9004 | absent | absent | oui |
| temoin-reecriture | photo.webp | aucun, 9004 | absent | absent | oui |
| temoin-reecriture | page.html | gzip, 4585 | absent | absent | oui |
| vide | app.css | gzip, 7181 | absent | absent | oui |
| vide | app.js | gzip, 4704 | absent | absent | oui |
| vide | app.css?ver=6.5 | gzip, 7181 | absent | absent | oui |
| vide | style.4f8d9a1c.css | gzip, 7181 | absent | absent | oui |
| vide | police.woff2 | aucun, 9004 | absent | absent | oui |
| vide | photo.webp | aucun, 9004 | absent | absent | oui |
| vide | page.html | gzip, 4585 | absent | absent | oui |
| wp-fastest-cache | app.css | gzip, 7181 | `max-age=10368000` | `max-age=10368000, public` (invalide) | non |
| wp-fastest-cache | app.js | gzip, 4704 | `max-age=10368000` | `max-age=10368000, public` (invalide) | non |
| wp-fastest-cache | app.css?ver=6.5 | gzip, 7181 | `max-age=10368000` | `max-age=10368000, public` (invalide) | non |
| wp-fastest-cache | style.4f8d9a1c.css | gzip, 7181 | `max-age=10368000` | `max-age=10368000, public` (invalide) | non |
| wp-fastest-cache | police.woff2 | aucun, 9004 | `max-age=10368000` | `max-age=10368000, public` (invalide) | non |
| wp-fastest-cache | photo.webp | aucun, 9004 | `max-age=10368000` | `max-age=10368000, public` (invalide) | non |
| wp-fastest-cache | page.html | gzip, 4585 | absent | absent | oui |
| wp-rocket | app.css | gzip, 7181 | `max-age=31536000` | date | oui |
| wp-rocket | app.js | gzip, 4704 | `max-age=31536000` | date | oui |
| wp-rocket | app.css?ver=6.5 | gzip, 7181 | `max-age=31536000` | date | oui |
| wp-rocket | style.4f8d9a1c.css | gzip, 7181 | `max-age=31536000` | date | oui |
| wp-rocket | police.woff2 | gzip, 9027 | `max-age=10368000` | date | oui |
| wp-rocket | photo.webp | aucun, 9004 | `max-age=10368000` | date | oui |
| wp-rocket | page.html | gzip, 4585 | `max-age=0` | date | oui |
| wp-rocket-et-exclusion-woff2 | app.css | gzip, 7181 | `max-age=31536000` | date | oui |
| wp-rocket-et-exclusion-woff2 | app.js | gzip, 4704 | `max-age=31536000` | date | oui |
| wp-rocket-et-exclusion-woff2 | app.css?ver=6.5 | gzip, 7181 | `max-age=31536000` | date | oui |
| wp-rocket-et-exclusion-woff2 | style.4f8d9a1c.css | gzip, 7181 | `max-age=31536000` | date | oui |
| wp-rocket-et-exclusion-woff2 | police.woff2 | aucun, 9004 | `max-age=10368000` | date | oui |
| wp-rocket-et-exclusion-woff2 | photo.webp | aucun, 9004 | `max-age=10368000` | date | oui |
| wp-rocket-et-exclusion-woff2 | page.html | gzip, 4585 | `max-age=0` | date | oui |
| wp-rocket-et-recommande | app.css | gzip, 7181 | `public, max-age=2592000` | date | oui |
| wp-rocket-et-recommande | app.js | gzip, 4704 | `public, max-age=2592000` | date | oui |
| wp-rocket-et-recommande | app.css?ver=6.5 | gzip, 7181 | `public, max-age=31536000, immutable` | date | oui |
| wp-rocket-et-recommande | style.4f8d9a1c.css | gzip, 7181 | `public, max-age=31536000, immutable` | date | oui |
| wp-rocket-et-recommande | police.woff2 | gzip, 9027 | `public, max-age=2592000` | date | oui |
| wp-rocket-et-recommande | photo.webp | aucun, 9004 | `public, max-age=2592000` | date | oui |
| wp-rocket-et-recommande | page.html | gzip, 4585 | `max-age=0` | date | oui |

## Règles du `.htaccess` sous OpenLiteSpeed

`Accept-Encoding: br, gzip` ; un sous-dossier par `.htaccess` de `conf/htaccess/`.

| `.htaccess` | Fichier | Encodage, octets | Cache-Control | Expires | ETag |
|---|---|---|---|---|---|
| autoptimize | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| autoptimize | app.js | br, 4406 | absent | absent | oui |
| autoptimize | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| autoptimize | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| autoptimize | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| autoptimize | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| autoptimize | page.html | br, 4675 | absent | absent | oui |
| deflate | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| deflate | app.js | br, 4406 | absent | absent | oui |
| deflate | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| deflate | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| deflate | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| deflate | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| deflate | page.html | br, 4675 | absent | absent | oui |
| expires-sans-text-javascript | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| expires-sans-text-javascript | app.js | br, 4406 | absent | absent | oui |
| expires-sans-text-javascript | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| expires-sans-text-javascript | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| expires-sans-text-javascript | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| expires-sans-text-javascript | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| expires-sans-text-javascript | page.html | br, 4675 | absent | absent | oui |
| litespeed-cache | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| litespeed-cache | app.js | br, 4406 | absent | absent | oui |
| litespeed-cache | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| litespeed-cache | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| litespeed-cache | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| litespeed-cache | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| litespeed-cache | page.html | br, 4675 | absent | absent | oui |
| recommande | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| recommande | app.js | br, 4406 | absent | absent | oui |
| recommande | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| recommande | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| recommande | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| recommande | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| recommande | page.html | br, 4675 | absent | absent | oui |
| recommande-mod-expires | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| recommande-mod-expires | app.js | br, 4406 | absent | absent | oui |
| recommande-mod-expires | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| recommande-mod-expires | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| recommande-mod-expires | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| recommande-mod-expires | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| recommande-mod-expires | page.html | br, 4675 | absent | absent | oui |
| rewrite-no-gzip | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| rewrite-no-gzip | app.js | br, 4406 | absent | absent | oui |
| rewrite-no-gzip | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| rewrite-no-gzip | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| rewrite-no-gzip | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| rewrite-no-gzip | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| rewrite-no-gzip | page.html | br, 4675 | absent | absent | oui |
| setenv-no-gzip | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| setenv-no-gzip | app.js | br, 4406 | absent | absent | oui |
| setenv-no-gzip | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| setenv-no-gzip | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| setenv-no-gzip | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| setenv-no-gzip | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| setenv-no-gzip | page.html | br, 4675 | absent | absent | oui |
| temoin-reecriture | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| temoin-reecriture | app.js | br, 4406 | absent | absent | oui |
| temoin-reecriture | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| temoin-reecriture | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| temoin-reecriture | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| temoin-reecriture | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| temoin-reecriture | page.html | br, 4675 | absent | absent | oui |
| vide | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| vide | app.js | br, 4406 | absent | absent | oui |
| vide | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| vide | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| vide | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| vide | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| vide | page.html | br, 4675 | absent | absent | oui |
| wp-fastest-cache | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| wp-fastest-cache | app.js | br, 4406 | absent | absent | oui |
| wp-fastest-cache | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| wp-fastest-cache | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| wp-fastest-cache | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| wp-fastest-cache | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| wp-fastest-cache | page.html | br, 4675 | absent | absent | oui |
| wp-rocket | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| wp-rocket | app.js | br, 4406 | absent | absent | oui |
| wp-rocket | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| wp-rocket | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| wp-rocket | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| wp-rocket | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| wp-rocket | page.html | br, 4675 | absent | absent | oui |
| wp-rocket-et-exclusion-woff2 | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| wp-rocket-et-exclusion-woff2 | app.js | br, 4406 | absent | absent | oui |
| wp-rocket-et-exclusion-woff2 | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| wp-rocket-et-exclusion-woff2 | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| wp-rocket-et-exclusion-woff2 | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| wp-rocket-et-exclusion-woff2 | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| wp-rocket-et-exclusion-woff2 | page.html | br, 4675 | absent | absent | oui |
| wp-rocket-et-recommande | app.css | br, 6874 | `public, max-age=604800` | date | oui |
| wp-rocket-et-recommande | app.js | br, 4406 | absent | absent | oui |
| wp-rocket-et-recommande | app.css?ver=6.5 | br, 6874 | `public, max-age=604800` | date | oui |
| wp-rocket-et-recommande | style.4f8d9a1c.css | br, 6874 | `public, max-age=604800` | date | oui |
| wp-rocket-et-recommande | police.woff2 | aucun, 9004 | `public, max-age=604800` | date | oui |
| wp-rocket-et-recommande | photo.webp | aucun, 9004 | `public, max-age=604800` | date | oui |
| wp-rocket-et-recommande | page.html | br, 4675 | absent | absent | oui |

Témoin, règle de réécriture du même `.htaccess` : apache 200, openlitespeed 200.

Type MIME de `app.js` : Apache `text/javascript`, OpenLiteSpeed `text/javascript`, nginx 1.26.3 `application/javascript`.

## OpenLiteSpeed : compression sans aucun réglage

| Fichier | `br, gzip` | `gzip` | `zstd` |
|---|---|---|---|
| app.css | br, 6874 (V) | gzip, 7180 (V) | aucun, 26489 |
| app.js | br, 4406 (V) | gzip, 4703 (V) | aucun, 23629 |
| donnees.json | br, 4082 (V) | gzip, 4438 (V) | aucun, 17945 |
| logo.svg | br, 1486 (V) | gzip, 1533 (V) | aucun, 9820 |
| page.html | br, 4675 (V) | gzip, 4585 (V) | aucun, 26861 |
| page.php | gzip, 4585 (V) | gzip, 4585 (V) | aucun, 26861 |
| police.woff2 | aucun, 9004 | aucun, 9004 | aucun, 9004 |

## Early Hints

Amont qui répond en 400 ms. `premier` : temps du premier octet selon curl, donc du 103 quand il est transmis.

| Serveur | Réglage | Requête | 103 avec `Link` | Premier octet (s) | Fin (s) |
|---|---|---|---|---|---|
| nginx 1.30.6 | early_hints conditionné (map) | HTTP/2, navigation | oui | 0,033 | 0,447 |
| nginx 1.30.6 | early_hints conditionné (map) | HTTP/2, sans Sec-Fetch-Mode | non | 0,408 | 0,408 |
| nginx 1.30.6 | early_hints conditionné (map) | HTTP/1.1, navigation | non | 0,416 | 0,416 |
| nginx 1.30.6 | sans directive | HTTP/2, navigation | non | 0,416 | 0,416 |
| nginx 1.30.6 | sans directive | HTTP/2, sans Sec-Fetch-Mode | non | 0,412 | 0,412 |
| nginx 1.30.6 | sans directive | HTTP/1.1, navigation | non | 0,411 | 0,411 |
| nginx 1.30.6 | early_hints 1 | HTTP/2, navigation | oui | 0,008 | 0,410 |
| nginx 1.30.6 | early_hints 1 | HTTP/2, sans Sec-Fetch-Mode | oui | 0,008 | 0,413 |
| nginx 1.30.6 | early_hints 1 | HTTP/1.1, navigation | oui | 0,013 | 0,417 |
| nginx 1.31.11 | early_hints conditionné (map) | HTTP/2, navigation | oui | 0,011 | 0,412 |
| nginx 1.31.11 | early_hints conditionné (map) | HTTP/2, sans Sec-Fetch-Mode | non | 0,410 | 0,410 |
| nginx 1.31.11 | early_hints conditionné (map) | HTTP/1.1, navigation | non | 0,411 | 0,411 |
| nginx 1.31.11 | sans directive | HTTP/2, navigation | non | 0,408 | 0,408 |
| nginx 1.31.11 | sans directive | HTTP/2, sans Sec-Fetch-Mode | non | 0,410 | 0,410 |
| nginx 1.31.11 | sans directive | HTTP/1.1, navigation | non | 0,407 | 0,408 |
| nginx 1.31.11 | early_hints 1 | HTTP/2, navigation | oui | 0,007 | 0,409 |
| nginx 1.31.11 | early_hints 1 | HTTP/2, sans Sec-Fetch-Mode | oui | 0,008 | 0,411 |
| nginx 1.31.11 | early_hints 1 | HTTP/1.1, navigation | oui | 0,008 | 0,412 |
| apache | H2EarlyHints on, H2EarlyHint dans la configuration | HTTP/2 | oui | 0,008 | 0,418 |
| apache | H2EarlyHints on, H2EarlyHint dans le .htaccess | HTTP/2 | oui | 0,009 | 0,413 |
| apache | H2EarlyHints on, H2EarlyHint dans la configuration | HTTP/1.1 | non | 0,411 | 0,411 |
| apache | H2EarlyHints on, H2EarlyHint dans le .htaccess | HTTP/1.1 | non | 0,412 | 0,412 |
| apache | H2EarlyHints absent, H2EarlyHint dans la configuration | HTTP/2 | non | 0,417 | 0,417 |
| apache | H2EarlyHints absent, H2EarlyHint dans le .htaccess | HTTP/2 | non | 0,415 | 0,415 |
| apache | H2EarlyHints absent, H2EarlyHint dans la configuration | HTTP/1.1 | non | 0,409 | 0,409 |
| apache | H2EarlyHints absent, H2EarlyHint dans le .htaccess | HTTP/1.1 | non | 0,411 | 0,411 |
| caddy | reverse_proxy, sans réglage | HTTP/2 | oui | 0,011 | 0,414 |
| caddy | reverse_proxy, sans réglage | HTTP/1.1 | oui | 0,008 | 0,411 |
| frankenphp | headers_send(103) | HTTP/2 | oui | 0,009 | 0,414 |
| frankenphp | headers_send(103) | HTTP/1.1 | oui | 0,008 | 0,410 |

## Témoins

- tous les fichiers présents répondent 200, les absents 404 : conforme
- la réécriture du .htaccess est suivie par les deux serveurs : conforme
- sous Apache, le .htaccess vide laisse les statiques sans Cache-Control : conforme
- woff2 et webp jamais compressés par nginx : conforme
