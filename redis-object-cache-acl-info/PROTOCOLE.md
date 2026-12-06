# Protocole : Redis Object Cache fonctionne-t-il avec un utilisateur ACL qui n'a pas la commande `INFO` ?

Écrit le 2026-12-06, avant la série. Mesures précédentes non publiées : 2026-10-17 (Redis 8.10.2, Redis Object Cache
3.0.0) et essai de tri du 2026-12-06 (mêmes versions que ci-dessous, ports et image non épinglés).

## Question

Pour isoler plusieurs sites WordPress sur une instance Redis, chaque site reçoit un utilisateur ACL limité aux clés
de son préfixe (`~site2:*`) et privé de la catégorie `@dangerous`, qui contient `INFO`, `FLUSHDB`, `FLUSHALL`,
`KEYS` et `MONITOR`. Le drop-in de Redis Object Cache 3.0.0 appelle `INFO` à la connexion ; le journal des
modifications de la 3.0.1 annonce « Run `INFO` only when needed ». Sans `+info`, le site fonctionne-t-il en 3.0.0,
en 3.0.2 ?

## Montage

- Image `bw-acl-wp-redis` (`Dockerfile`) : `wordpress:7.1.5-php8.4-apache`, phpredis 6.3.0 par PECL, WP-CLI 3.0.1
  (phar de la release, empreinte SHA-256 contrôlée). Base `mariadb:11.8`, serveur `redis:8.12.1`, réseau dédié.
- `run.sh` : installation de WordPress, `WP_REDIS_HOST`, `WP_REDIS_PREFIX site2:` ; pour chaque version de
  l'extension (installée par WP-CLI à la version demandée), drop-in activé, puis deux règles ACL pour l'utilisateur
  `site2` : `+@all -@dangerous` (sans `+info`) et `+@all -@dangerous +info`. Avant chaque cas : utilisateur recréé,
  `FLUSHALL`, journal ACL remis à zéro, Apache rechargé (OPcache). Mesures : code HTTP final de `/?p=1` suivi des
  redirections, présence du message « Error establishing a Redis connection » dans la page, `wp redis status`,
  nombre de clés sous `site2:`, commandes refusées au journal ACL.
- Mot de passe ACL tiré au hasard à chaque série, jamais écrit dans `brut/` (le lanceur retire la série sinon).
- Conteneurs et réseau `bw-acl-*` retirés en fin de banc. `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

| Extension | Règle | Attendu |
|---|---|---|
| 3.0.0 | sans `+info` | page en 500 avec le message d'erreur, `wp redis status` en erreur `NOPERM … 'info'`, 0 clé, `info` refusé |
| 3.0.0 | avec `+info` | page en 200, « Connected », clés écrites, aucun refus |
| 3.0.2 | sans `+info` | page en 200, « Connected », clés écrites, `info` refusé une fois au plus |
| 3.0.2 | avec `+info` | page en 200, « Connected », clés écrites, aucun refus |

## Témoins

- Positifs : avec `+info`, les deux versions sont connectées, servent la page en 200 et écrivent des clés sous le
  préfixe (montage, préfixe et ACL corrects).

## Limites

- Une page et la ligne de commande ; l'administration, le vidage du cache depuis l'interface et les statistiques de
  l'extension (qui lisent `INFO`) ne sont pas rejoués sans `+info`.
- Redis Object Cache seul : Object Cache Pro et LiteSpeed Cache ne sont pas mesurés ici.
