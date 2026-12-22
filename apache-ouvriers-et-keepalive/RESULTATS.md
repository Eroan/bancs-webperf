# Résultats : les places d'Apache, prefork et event

Passage du 22 décembre 2026, Apache 2.4.72 (Debian 13), `MaxRequestWorkers 4`, `KeepAliveTimeout 5`, sortie brute dans
`brut/sortie.txt`. Essai fonctionnel sur une machine partagée : les durées valent par leur ordre de grandeur.

| Fichier texte demandé par un cinquième visiteur | prefork + mod_php | event + PHP-FPM |
|---|---|---|
| aucune autre connexion | 0,0004 s | 0,0003 s |
| 4 connexions keep-alive ouvertes, sans demande en cours | **3,98 s** | 0,0004 s |
| 4 scripts PHP de 2 s en cours | 1,49 s | 1,50 s |
| message au journal | `AH00161: server reached MaxRequestWorkers setting…`, une fois | `AH00484: server reached MaxRequestWorkers setting…`, une fois |

- Sous prefork, `server-status` n'a rien rendu en 2 s pendant que les 4 places étaient prises : il lui en faut une aussi.
- Sous prefork, les 4 places ont été prises deux fois (keep-alive, puis scripts) pour un seul message.

## Valeurs du paquet Debian 13

| | prefork | event |
|---|---|---|
| `MaxRequestWorkers` | 150 | 150 |
| `ThreadsPerChild` | sans objet | 25 |
| `MaxConnectionsPerChild` | 0 | 0 |

`KeepAlive On`, `KeepAliveTimeout 5`, `MaxKeepAliveRequests 100`, `Timeout 300`.
