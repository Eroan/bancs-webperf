# Résultats : combien de processus PHP-FPM, et qui doit exécuter le cron

Fichier produit par `synthese.py`. WordPress 7.2 ; PHP 8.4.28 ; /docker-entrypoint.sh: /docker-entrypoint.d/ is not empty, will attempt to perform configuration ; /docker-entrypoint.sh: Looking for shell scripts in /docker-entrypoint.d/ ; /docker-entrypoint.sh: Launching /docker-entrypoint.d/10-listen-on-ipv6-by-default.sh ; 10-listen-on-ipv6-by-default.sh: info: Getting the checksum of /etc/nginx/conf.d/default.conf ; 10-listen-on-ipv6-by-default.sh: info: Enabled listen on IPv6 in /etc/nginx/conf.d/default.conf ; /docker-entrypoint.sh: Sourcing /docker-entrypoint.d/15-local-resolvers.envsh ; /docker-entrypoint.sh: Launching /docker-entrypoint.d/20-envsubst-on-templates.sh ; /docker-entrypoint.sh: Launching /docker-entrypoint.d/30-tune-worker-processes.sh ; /docker-entrypoint.sh: Configuration complete; ready for start up ; nginx version: nginx/1.30.9. PHP limité à 4 cœurs.

Témoin : codes reçus {'200': 20586}. Deux séries par case, dans un ordre puis dans l'autre.

## 40 visiteurs, pages qui calculent

| Processus | Pages par seconde | Médiane (ms) | 95e centile (ms) |
|---|---|---|---|
| 5 | 241,5 et 236,5 | 167 et 169 | 176 et 178 |
| 10 | 216,4 et 233,5 | 192 et 183 | 207 et 194 |
| 20 | 223,2 et 221 | 187 et 191 | 267 et 214 |
| 40 | 199,2 et 210,5 | 197 et 190 | 373 et 319 |

## 40 visiteurs, pages qui attendent 500 ms un service extérieur

| Processus | Pages par seconde | Médiane (ms) | 95e centile (ms) |
|---|---|---|---|
| 5 | 9,2 et 9,3 | 4326 et 4288 | 4352 et 4320 |
| 10 | 18,5 et 18,5 | 2159 et 2151 | 2172 et 2171 |
| 20 | 34,5 et 34,9 | 1087 et 1088 | 1142 et 1133 |
| 40 | 70,4 et 71,4 | 534 et 535 | 594 et 726 |

## 4 visiteurs, pendant que 5 pages lentes (3 s d'attente) tournent en boucle

| Processus | Pages par seconde | Médiane (ms) | 95e centile (ms) |
|---|---|---|---|
| 5 | 1,4 et 1,4 | 3048 et 3045 | 3060 et 3063 |
| 10 | 214,8 et 212,2 | 18 et 18 | 20 et 21 |
| 20 | 199,9 et 222,1 | 19 et 18 | 25 et 19 |
| 40 | 216,6 et 217,5 | 18 et 18 | 19 et 19 |

## Mémoire propre du pool après les séries

| Processus | Mémoire anonyme (`RssAnon`) cumulée, maître compris |
|---|---|
| 5 | 64 Mo |
| 10 | 126 Mo |
| 20 | 250 Mo |
| 40 | 500 Mo |

## Douze tâches planifiées d'une seconde de calcul, pool de 5 processus, 5 visiteurs

### Pages qui calculent

| Déclenchement des tâches | Médiane (ms) | 95e centile (ms) | Pages par seconde | Tâches distinctes / exécutions | Exécutées par |
|---|---|---|---|---|---|
| aucune tâche | 19 et 18 | 32 et 32 | 235,9 et 238,6 | 0 / 0 et 0 / 0 | sans objet |
| visites (cron natif) | 22 et 22 | 48 et 48 | 157 et 184,1 | 12 / 12 et 12 / 12 | fpm-fcgi |
| appel HTTP de `wp-cron.php` | 24 et 24 | 46 et 48 | 182,7 et 179,1 | 12 / 12 et 12 / 12 | fpm-fcgi |
| `php wp-cron.php` | 20 et 19 | 50 et 50 | 184,5 et 192,7 | 12 / 12 et 12 / 12 | cli |
| WP-CLI | 20 et 19 | 50 et 50 | 184 et 189,5 | 12 / 12 et 12 / 12 | cli |

### Pages qui attendent 200 ms

| Déclenchement des tâches | Médiane (ms) | 95e centile (ms) | Pages par seconde | Tâches distinctes / exécutions | Exécutées par |
|---|---|---|---|---|---|
| aucune tâche | 241 et 242 | 246 et 262 | 20,7 et 20,4 | 0 / 0 et 0 / 0 | sans objet |
| visites (cron natif) | 225 et 224 | 446 et 446 | 17,5 et 17,1 | 12 / 12 et 12 / 12 | fpm-fcgi |
| appel HTTP de `wp-cron.php` | 224 et 223 | 449 et 443 | 17,4 et 17,6 | 12 / 12 et 12 / 12 | fpm-fcgi |
| `php wp-cron.php` | 222 et 222 | 232 et 226 | 22,4 et 22,5 | 12 / 12 et 12 / 12 | cli |
| WP-CLI | 221 et 221 | 226 et 225 | 22,5 et 22,6 | 12 / 12 et 12 / 12 | cli |

