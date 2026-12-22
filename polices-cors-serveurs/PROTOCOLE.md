# Protocole : poser `Access-Control-Allow-Origin` sur les polices, par serveur

Essai fonctionnel du 2026-12-22 (en-têtes de réponse seulement, pas de mesure de temps ni de navigateur).

## Questions

1. Le bloc `.htaccess` à valeur `*` pose-t-il l'en-tête sous Apache 2.4.71, sur les polices et elles seules ?
2. Une liste d'origines (`SetEnvIf` et `Vary: Origin` sous Apache, `map` sous nginx 1.31.9) ne répond-elle qu'aux origines admises ?
3. OpenLiteSpeed 1.9.6 applique-t-il ce `.htaccess` ? Un contexte de sa configuration le remplace-t-il ?
4. L'en-tête est-il encore là sur une réponse 304 ?

## Montage

- `banc.sh` : images Docker `httpd:2.4.71`, `nginx:1.31.9`, `litespeedtech/openlitespeed:1.9.6-lsphp84`, ports locaux 18474 à 18476, conteneurs retirés à la fin. Déposer un fichier `.woff2` quelconque dans `www/` avant de lancer.
- `www/.htaccess` et `nginx.conf` : liste d'origines à la racine, valeur `*` sous `/simple/`.
- Trois en-têtes `Origin` : admis, refusé, absent. Témoin : une page HTML, qui ne doit rien recevoir.
- `synthese.py` écrit `RESULTATS.md` à partir de `brut/cors.log`.

## Limites

LiteSpeed Enterprise n'est pas essayé, faute de licence. Le contexte d'OpenLiteSpeed est écrit dans le modèle de configuration de l'image Docker, non saisi dans la console d'administration.
