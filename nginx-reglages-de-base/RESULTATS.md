# Résultats : cinq réglages de base de nginx, observés

Second passage du 22 décembre 2026, nginx 1.30.6, sortie brute dans `brut/sortie.txt`.

## 1. `add_header` et l'héritage

| `location` | En-têtes reçus |
|---|---|
| sans `add_header` | `X-Frame-Options` du niveau `server` |
| avec son propre `add_header Cache-Control` | `Cache-Control` seul, **`X-Frame-Options` perdu** |
| le même, avec `add_header_inherit merge` | les deux |

## 2. `open_file_cache`, `open_file_cache_valid 5s`

Fichier remplacé par `mv` : l'ancien contenu est servi à 0 et 2 s, le nouveau à 4 et 6 s. Au premier passage, l'ancien
l'était encore à 4 s : le délai court depuis le dernier contrôle du fichier, pas depuis son remplacement.

## 3. `client_max_body_size`

| Limite | Envoi de 2 Mo | Envoi de 4 Mo |
|---|---|---|
| par défaut | 413 | non essayé |
| 3 Mo | 200 | 413 |

Journal : `client intended to send too large body: 2097152 bytes`.

## 4. `worker_connections 20`

| Situation | Reçu | Journal |
|---|---|---|
| 30 connexions keep-alive, une réponse courte chacune | 30 réponses 200 | `20 worker_connections are not enough, reusing connections`, une fois |
| 30 téléchargements ralentis en même temps | 17 réponses 200, 13 connexions fermées sans réponse (curl 56) | `20 worker_connections are not enough`, 13 fois |

Écart à l'attendu : nginx reprend d'abord les connexions keep-alive oisives ; il ne ferme sans réponse que lorsque toutes
servent.

## 5. Négociation AVIF, puis WebP, puis original

`map` dont la valeur par défaut est un suffixe inexistant (`.refuse`), `try_files $uri$avif $sans_ext$avif $uri$webp
$sans_ext$webp $uri` : AVIF au client qui l'accepte, sinon WebP, sinon l'original ; les deux conventions de nommage
(`photo.jpg.avif` et `photo.avif`) sont servies, `Vary: Accept` sur les quinze réponses, 404 sur une image absente.

**Erreur trouvée au premier passage** : avec une valeur par défaut vide, le client qui accepte WebP mais pas AVIF reçoit le
JPEG d'origine alors que le WebP existe. `$uri$avif` vaut alors `$uri`, que `try_files` trouve en premier. La variante
fautive reste dans `conf/nginx.conf` (`/vide/`) et le défaut s'y reproduit.
