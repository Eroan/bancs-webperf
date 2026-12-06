# Résultats : Valkey 9.2.1 démarré sur le `dump.rdb` d'un autre serveur

Série `serie-2026-12-06T15-28.jsonl`, Docker 29.10.1, `valkey/valkey:9.2.1` (sha256:1b0f8bddc9e92cfb06880738844dcfab84133c7b6a4825f5379cfcd7b8d53c70). Protocole : `PROTOCOLE.md`.

## Témoins

- OK : Valkey relit la clé : dump écrit par Valkey 9.2.1 (témoin positif)
- OK : Valkey relit la clé : dump écrit par Redis 7.2.17 (témoin positif)

## Dumps écrits

| Serveur | Version | En-tête du fichier |
|---|---|---|
| `redis:8.12.1` | 8.12.1 | `REDIS0017` |
| `redis:7.2.17` | 7.2.17 | `REDIS0011` |
| `valkey/valkey:9.2.1` | 9.2.1 | `VALKEY081` |

## Démarrage de Valkey 9.2.1 sur chaque dump

| Dump | État du conteneur | Clé relue | Journal |
|---|---|---|---|
| dump écrit par Valkey 9.2.1 (témoin positif) | running code 0 | valeur | Loading RDB produced by Valkey version 9.2.1 ; DB loaded from disk: 0.000 seconds |
| dump écrit par Redis 7.2.17 (témoin positif) | running code 0 | valeur | Loading RDB produced by Redis version 7.2.17 ; DB loaded from disk: 0.000 seconds |
| dump écrit par Redis 8.12.1 | exited code 1 | - | Can't handle RDB format version 17 ; Fatal error loading the DB, check server logs. Exiting. |
