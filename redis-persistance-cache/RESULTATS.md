# Résultats : persistance de Redis pour un cache

Série du 2026-12-23, Redis 8.10.2, valeurs de 4 Ko non compressibles, un lecteur-écrivain pendant 8 s, données sur le volume Docker du poste.

Témoins : conformes (nombre de clés, mode actif, instantané réussi dans la série et échoué dans l'essai de panne).

Réglages par défaut sans fichier de configuration : `save 3600 1 300 100 60 10000`, `appendonly no`, `appendfsync everysec`, `stop-writes-on-bgsave-error yes`.

## Latence des commandes (ms)

| Données | Persistance | `GET` médiane | `GET` 99 % | `SET` médiane | `SET` 99 % | Dernier `fork` | Mémoire recopiée |
|---|---|---|---|---|---|---|---|
| 125 Mo | aucune (`--save ''`) | 0,09 | 0,94 | 0,05 | 0,71 | aucun | 0 Mo |
| 125 Mo | un instantané (`BGSAVE`) pendant la mesure | 0,08 | 1,05 | 0,05 | 1,69 | 4,29 | 4 Mo |
| 125 Mo | AOF, `appendfsync everysec` | 0,09 | 0,79 | 0,07 | 1,22 | 0,99 | 0 Mo |
| 125 Mo | AOF, `appendfsync always` | 0,08 | 0,54 | 0,46 | 3,22 | 1,05 | 0 Mo |
| 1233 Mo | aucune (`--save ''`) | 0,11 | 0,83 | 0,07 | 0,96 | aucun | 0 Mo |
| 1233 Mo | un instantané (`BGSAVE`) pendant la mesure | 0,07 | 0,60 | 0,05 | 0,52 | 12 | 30 Mo |
| 1233 Mo | AOF, `appendfsync everysec` | 0,09 | 1,31 | 0,07 | 0,88 | 2,79 | 0 Mo |
| 1233 Mo | AOF, `appendfsync always` | 0,09 | 0,75 | 0,42 | 5,29 | 13 | 0 Mo |

Les maxima isolés (jusqu'à 230 ms) apparaissent dans plusieurs modes et viennent aussi de la machine virtuelle Docker : ils ne sont pas attribués.

## Instantané impossible (disque plein), réglage par défaut

| Relevé | Valeur |
|---|---|
| versions | WordPress 7.2, Redis Object Cache 3.1.2, v=8.10.2 |
| titre lu avant | Ancien titre ; Redis branché : 1 |
| GET | valeur de 4096 octets |
| SET | exception : MISCONF Redis is configured to save RDB snapshots, but it's currently unable to persist to disk |
| DEL | exception : MISCONF Redis is configured to save RDB snapshots, but it's currently unable to persist to disk |
| FLUSHDB | exception : MISCONF Redis is configured to save RDB snapshots, but it's currently unable to persist to disk |
| dernière erreur | valeur de 340 octets |
| message | MISCONF Redis is configured to save RDB snapshots, but it's currently unable to persist to disk. Commands that may modify the data set are disabled, because this instance is configured to report errors during writes if RDB snapshotting fails (stop-writes-on-bgsave-error option). Please check the Redis logs for details about the RDB error. |
| rdb_last_bgsave_status | err |
| enregistrement | page d'erreur : Error establishing a Redis connection |
| titre en base | Ancien titre |
| titre lu par la page suivante | page d'erreur : Error establishing a Redis connection |
| enregistrement après correctif | bool(true) |
| titre lu ensuite | Titre final |
| journal | 45:C 23 Dec 2026 13:18:13.103 # Write error while saving DB to the disk(rdbSaveRio): No space left on device |
| journal | 1:M 23 Dec 2026 13:18:13.200 # Background saving error |

## Même panne avec le drop-in de SpinupWP

| Relevé | Valeur |
|---|---|
| drop-in | SpinupWP Redis Object Cache Drop-In 1.9.0 (sha256 3dc517b6fe9cabb2…) |
| titre lu avant | Ancien titre ; Redis branché : 1 |
| rdb_last_bgsave_status | err |
| enregistrement | erreur fatale PHP : Call to a member function get() on null |
| titre en base | Ancien titre |
| titre lu par la page suivante | erreur fatale PHP : Call to a member function get() on null |
| enregistrement après correctif | bool(true) |
| titre lu ensuite | Titre final |

## Persistance coupée, puis redémarrage

Valeur « ancien » enregistrée sur disque, persistance coupée, valeur changée en « nouveau », Redis redémarré.

| Réglage | Valeur relue | Persistance après redémarrage |
|---|---|---|
| CONFIG SET save '' seul | ancien | 3600 1 300 100 60 10000 |
| save "" aussi dans redis.conf, dump.rdb laissé | ancien | coupée |
| save "" dans redis.conf, dump.rdb supprimé | vide | coupée |
