# Protocole : en-têtes de cache, compression et Early Hints selon le serveur

Questions :

1. nginx : avec `gzip on` seul, quels types sortent compressés ? Que changent `gzip_types`, `gzip_vary`, `gzip_proxied`
   (requête portant `Via`) et le module Brotli ? Que reçoit le client quand Apache, derrière nginx, compresse déjà ?
2. nginx : quels en-têtes de cache produisent `expires`, `add_header`, leur cumul, et un `map` sur l'URL ? Un
   `add_header` dans une `location` fait-il perdre ceux du niveau `server` ?
3. Apache et OpenLiteSpeed : le même `.htaccess` (blocs écrits par WP Rocket, WP Fastest Cache, LiteSpeed Cache et
   Autoptimize, bloc de l'agence, `SetEnv no-gzip 1`) est-il suivi, et avec quels en-têtes ?
4. Early Hints : quel réglage fait sortir un `103` de nginx, Apache, Caddy et FrankenPHP, en HTTP/1.1 et en HTTP/2 ?

## Montage

- `conf/lancer.sh` : conteneurs nommés `edl-http-cache-compression-…`, ports publiés sur `127.0.0.1` seulement :
  nginx 1.26.3 de Debian 13 avec `libnginx-mod-http-brotli-filter`, nginx 1.30.6 et 1.31.11, Apache 2.4.71,
  OpenLiteSpeed 1.9.6 (image officielle, configuration d'usine), Caddy 2.11.7, FrankenPHP 1.14.2, et un amont Node
  (`conf/amont.mjs`) qui envoie un `103`, attend 400 ms, puis répond `200`.
- `www/` : fichiers synthétiques (texte tiré au sort, graine fixe) ; `police.woff2` et `photo.webp` sont des octets
  aléatoires précédés d'une signature, qui jouent le rôle d'un format déjà compressé.
- `conf/htaccess/` : un fichier par cas, copié dans son sous-dossier. Les blocs d'extensions sont extraits du code
  publié (WP Rocket 3.24.3, WP Fastest Cache 1.5.7, Autoptimize 3.1.18 : GPL-2.0 ; LiteSpeed Cache 7.9.5 : GPL-3.0),
  sans installer WordPress : c'est l'effet des règles qui est mesuré, pas leur écriture par l'extension.
- Certificat autosigné créé dans un dossier temporaire, jamais versionné.

## Instruments

`releve.py` : une requête `curl` par cas, en-têtes et taille du corps tels que reçus. Ce sont des verdicts (en-tête
présent, valeur), pas des durées : la charge de la machine ne les change pas. Les temps des Early Hints ne servent qu'à
situer le premier octet avant ou après les 400 ms d'attente de l'amont.

Témoins (`synthese.py` sort en erreur sinon) : code HTTP attendu pour chaque fichier, règle de réécriture du même
`.htaccess` suivie par Apache et OpenLiteSpeed, statiques sans `Cache-Control` sous un `.htaccess` vide, police jamais
compressée par nginx.

## Limites

- LiteSpeed Enterprise, sous licence, n'est pas mesuré : les verdicts valent pour OpenLiteSpeed.
- Fichiers synthétiques : les tailles comparent des réglages entre eux, elles ne prédisent pas le gain d'un site.
- `H2EarlyHint` est mesuré devant un script CGI, pas devant PHP-FPM.

## Rejouer

```bash
bash run.sh
```
