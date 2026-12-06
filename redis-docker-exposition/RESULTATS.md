# Résultats : Redis 8 sous Docker, exposition du port et réglages par défaut de l'image officielle

Série `serie-2026-12-06T15-26.jsonl` : Docker 29.10.1 (macOS 27.2.1), image `redis:8.12.1` (sha256:0bcd6f821eb9c2f05eb90b2442f3dde12785a76d006f57b1c524a2ced486ff96), Redis 8.12.1, lancée sans fichier de configuration. Protocole : `PROTOCOLE.md`.

## Témoins

- OK : a répond depuis 127.0.0.1
- OK : b répond depuis 127.0.0.1

## Publication du port

| Conteneur | Publication | Ports publiés (`docker port`) |
|---|---|---|
| a | `-p 6379` | `6379/tcp -> 0.0.0.0:<port> 6379/tcp -> [::]:<port>` |
| b | `-p 127.0.0.1::6379` | `6379/tcp -> 127.0.0.1:<port>` |

| Accès (`PING`) | Réponse |
|---|---|
| a depuis 127.0.0.1 (témoin) | `+PONG` |
| a depuis l'adresse IP du poste | `+PONG` |
| b depuis 127.0.0.1 (témoin) | `+PONG` |
| b depuis l'adresse IP du poste | `aucune (connexion refusée ou sans réponse)` |

## Réglages en vigueur (`CONFIG GET`)

| Paramètre | Valeur |
|---|---|
| `protected-mode` | `no` |
| `bind` | `* -::*` |
| `requirepass` | (vide) |
| `maxmemory` | `0` |
| `maxmemory-policy` | `noeviction` |
| `save` | `3600 1 300 100 60 10000` |
| `appendonly` | `no` |

## Divers

- commande : `CONFIG REWRITE`
- reponse : `ERR The server is running without a config file`
- avertissement_au_demarrage : `WARNING: Redis does not require authentication and is not protected by network restrictions. Redis will accept connections from any IP address on any network interface.`
- redis_conf_livre : `88:bind 127.0.0.1 -::1`
- protected_mode : `112:protected-mode yes`
