# Protocole : quel message pour quelle panne entre nginx ou Apache et PHP-FPM

Question : pour chaque panne courante de PHP-FPM (arrêté, socket refusé, file pleine, délai dépassé, worker tué,
en-têtes trop gros, fatale), quel statut HTTP et quelle ligne de journal rendent nginx et Apache ?

Écrit avant la mesure (2026-12-22).

## Montage

- `Dockerfile` : Debian 13, paquets de la distribution (nginx, apache2, php8.4-fpm), sans base ni site.
- `scenario.sh` : exécuté dans le conteneur. nginx sur 80 et Apache (event, `proxy_fcgi`) sur 8080 servent les mêmes
  scripts par le même pool PHP-FPM ; chaque cas réécrit le pool, redémarre PHP-FPM, vide les journaux, envoie la
  requête, puis imprime statut, durée et lignes de journal.
- Capacité `SYS_PTRACE` accordée au conteneur : le journal lent de PHP-FPM en a besoin pour lire la pile d’un worker.
- Délais raccourcis pour le banc : `fastcgi_read_timeout 3s`, `ProxyTimeout 3`, `request_terminate_timeout = 2s`.

## Attendu, écrit avant le passage

| Cas | nginx | Apache |
|---|---|---|
| témoin | 200 | 200 |
| socket absent | 502 | 503 |
| port TCP fermé | 502 | 503 |
| socket sans droit | 502 | 503 |
| file d'attente pleine | 502 | sans attendu |
| script plus long que le délai du serveur web | 504 | 504 |
| `request_terminate_timeout` | 502 | sans attendu |
| worker tué (SIGKILL) | 502 | sans attendu |
| en-têtes plus gros que le tampon | 502 | sans attendu |
| fatale de mémoire, `max_execution_time` | 500 | 500 |
| `pm.max_children` atteint, attente courte | 200, retardé | sans objet |

Avertissement « max_children » attendu d'après le code de PHP 8.4.29 : aucun en `static`, « pm.max_children setting » en
`dynamic`, « max_children setting » en `ondemand`.

## Ajout au second passage

Au premier passage, la page de statut servie par le pool annonçait `listen queue: 0` alors que des requêtes attendaient. Le
second lit la file autrement : `pm.status_listen` (page de statut à part) et `ss`, sur un socket Unix puis en TCP.
Attendu, d'après le code de PHP-FPM : 0 sur le socket Unix, 4 en TCP.

## Limites

- Une version de chaque logiciel, celle de Debian 13 ; les messages d'une autre version peuvent différer.
- Délais raccourcis : les statuts ne dépendent pas de leur valeur, les durées si.
- Aucune mesure de performance.

## Rejouer

```bash
bash run.sh
```
