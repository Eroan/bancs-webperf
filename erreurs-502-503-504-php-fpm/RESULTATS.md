# Résultats : erreurs 502, 503 et 504 devant PHP-FPM

Second passage du 22 décembre 2026, Debian 13 : nginx 1.26.3, Apache 2.4.72, PHP-FPM 8.4.29. Sortie brute dans
`brut/sortie.txt`. Délai du serveur web réglé à 3 s dans les deux cas.

## Une panne à la fois

| Panne provoquée | nginx | Message de nginx | Apache | Message d'Apache |
|---|---|---|---|---|
| script plus long que le délai | 504 | `upstream timed out (110: Connection timed out) while reading response header from upstream` | 504 | `(70007)The timeout specified has expired … AH01075: Error dispatching request to` |
| worker tué (SIGKILL) | 502 | `recv() failed (104: Connection reset by peer) while reading response header from upstream` | 503 | `AH01067: Failed to read FastCGI header`, puis `(104)Connection reset by peer … AH01075` |
| 12 Ko d'en-têtes de réponse | 502 | `upstream sent too big header while reading response header from upstream` | 200 | aucun |
| mémoire PHP épuisée | 500 | `FastCGI sent in stderr: "PHP message: PHP Fatal error: Allowed memory size of…` | 500 | `AH01071: Got error 'PHP message: PHP Fatal error: …` |
| `max_execution_time` dépassé | 500 | `… Maximum execution time of 1 second exceeded` | 500 | `AH01071`, même texte |
| `request_terminate_timeout` dépassé | 502 | `recv() failed (104: Connection reset by peer)` | 503 | `AH01067`, puis `AH01075` |
| droits refusés sur le socket | 502 | `connect() to unix:… failed (13: Permission denied)`, niveau `crit` | 503 | `(13)Permission denied: AH02454: FCGI: attempt to connect to Unix domain socket … failed`, puis `AH01079` |
| PHP-FPM arrêté, socket Unix | 502 | `connect() to unix:… failed (2: No such file or directory)`, niveau `crit` | 503 | `(2)No such file or directory: AH02454`, puis `AH01079` |
| PHP-FPM arrêté, port TCP | 502 | `connect() failed (111: Connection refused)` | 503 | `(111)Connection refused: AH00957`, puis `AH01079` |
| chemin du script absent | 404 | `FastCGI sent in stderr: "Primary script unknown"` | non essayé | |

Journal de PHP-FPM : `child N exited on signal 9 (SIGKILL)` pour le worker tué ; `script '…' (request: "GET …") execution timed
out (… sec), terminating`, puis `exited on signal 15 (SIGTERM)` pour `request_terminate_timeout`.

## Workers tous occupés

| Charge | Résultat |
|---|---|
| 4 requêtes de 1 s, 2 workers | quatre 200, les deux dernières en 2 s |
| 6 requêtes de 2 s, 2 workers, délai 3 s, socket Unix | 200 pour les premières servies, 504 pour les autres : la file ne donne aucun message propre |
| 8 requêtes de 1 s, 1 worker, `listen.backlog = 1`, nginx | cinq 502 immédiates, `connect() to unix:… failed (11: Resource temporarily unavailable)` ; le reste en 200 ou 504 |
| la même, Apache | aucune erreur immédiate, puis des 504 au bout de 3 à 8 s |

## Avertissement `max_children`

| Mode | Message |
|---|---|
| `static` | aucun, aux deux passages |
| `dynamic` | `server reached pm.max_children setting (2), consider raising it`, une fois |
| `ondemand` | `server reached max_children setting (2), consider raising it` (sans `pm.`) au second passage, **aucun au premier**, même charge |

## Mesurer la file d'attente : 6 requêtes de 2 s pour 2 workers, lu pendant la charge

| Écoute du pool | `listen queue` de la page de statut | `ss -lx` ou `ss -lnt`, colonne Recv-Q |
|---|---|---|
| socket Unix | **0** | 4 |
| `127.0.0.1:9000` | 4 | 4 |

- Sur un socket Unix, PHP-FPM ne lit pas la file : `listen queue`, `max listen queue` et `listen queue len` restent à 0.
- La page de statut servie par le pool lui-même attend son tour comme une page ordinaire. Par `pm.status_listen`, elle répond
  pendant la saturation.
- `listen.backlog` non réglé : `ss` indique 4096.
- Journal lent (`request_slowlog_timeout = 1s`, capacité `SYS_PTRACE` accordée) : 4 traces, avec la fonction et la ligne.
