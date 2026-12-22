# Protocole : cinq réglages de base de nginx, observés

Question : que font `add_header` et son héritage, `open_file_cache` sur un fichier remplacé, `client_max_body_size`,
`worker_connections` une fois plein, et une négociation AVIF puis WebP écrite avec `map` et `try_files` ?

Écrit avant la mesure (2026-12-22).

## Montage

Image officielle `nginx:1.30.6`, `conf/nginx.conf`, fichiers fictifs dont le contenu est le nom du fichier servi.

## Attendu, écrit avant le passage

1. `/a/` hérite de `X-Frame-Options` ; `/b/`, qui pose son propre `add_header`, le perd ; `/c/`, avec
   `add_header_inherit merge`, garde les deux.
2. Avec `open_file_cache_valid 5s`, un fichier remplacé par `mv` est encore servi dans son ancienne version au premier
   appel, puis dans la nouvelle au plus tard après 5 s.
3. 2 Mo : 413 à la limite par défaut (1m), 200 avec `client_max_body_size 3m` ; 4 Mo : 413.
4. 30 connexions ouvertes pour `worker_connections 20` : une partie sans réponse, un message dans le journal d'erreurs.
5. AVIF au client qui l'annonce, sinon WebP, sinon l'original ; `Vary: Accept` sur toutes les réponses ; les deux
   conventions de nommage (`photo.jpg.avif` et `photo.avif`) servies.

## Ajout au second passage

- 30 connexions oisives ne suffisent pas à épuiser `worker_connections 20`, nginx les reprend : ajout de 30 téléchargements
  ralentis, donc non réutilisables.
- `client_max_body_size 0` sur l'amont interne, qui refusait lui-même l'envoi de 2 Mo.
- Suffixe `.refuse` à la place de la valeur vide dans les `map` d'images, l'ancienne forme étant gardée comme témoin.

## Limites

- Une version de nginx, un seul processus de travail, aucun PHP ; aucune mesure de performance.

## Rejouer

```bash
bash run.sh
```
