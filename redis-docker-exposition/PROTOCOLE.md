# Protocole : l'image officielle Redis 8 sous Docker est-elle joignable depuis le réseau, et avec quels réglages ?

Écrit le 2026-12-06, avant la série. Mesure précédente non publiée : 2026-10-02 avec l'image `redis:8` ; essai de tri
du 2026-12-06 sur `redis:8.12.1`.

## Question

L'image officielle `redis` démarre `redis-server` sans fichier de configuration. Avec un port publié sans adresse
(`-p 6379`), Redis est-il joignable depuis l'adresse IP du poste, et l'est-il encore avec `-p 127.0.0.1::6379` ?
Quels réglages de sécurité et de mémoire sont alors en vigueur, `CONFIG REWRITE` peut-il les écrire, et que contient
le `redis.conf` livré avec la même version ?

## Montage

- `run.sh` (Docker Desktop, macOS) : deux conteneurs `redis:8.12.1`, `bw-redis-expo-a` publié par `-p 6379` et
  `bw-redis-expo-b` par `-p 127.0.0.1::6379` (port de l'hôte choisi par Docker). `PING` envoyé par `nc` depuis
  `127.0.0.1` et depuis l'adresse de l'interface `en0` du poste. `CONFIG GET` des réglages, `CONFIG REWRITE`,
  avertissement du journal au démarrage. `redis.conf` de l'étiquette `8.12.1` lu sur GitHub (lignes `bind` et
  `protected-mode`). Conteneurs retirés en fin de banc.
- L'adresse du poste n'est jamais écrite dans `brut/` : le lanceur retire la série si elle y figure.
- `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

- `a` publié sur `0.0.0.0` et `[::]`, `+PONG` depuis l'adresse du poste ; `b` publié sur `127.0.0.1` seulement,
  aucune réponse depuis l'adresse du poste.
- `protected-mode no`, `bind * -::*`, `requirepass` vide, `maxmemory 0`, `maxmemory-policy noeviction`,
  `save 3600 1 300 100 60 10000`.
- `CONFIG REWRITE` refusé (« The server is running without a config file ») ; avertissement « Redis does not require
  authentication » au démarrage.
- `redis.conf` livré : `bind 127.0.0.1 -::1`, `protected-mode yes`.

## Témoins

- Les deux conteneurs répondent `+PONG` depuis `127.0.0.1` (l'instrument `nc` fonctionne et le port est le bon).

## Limites

- Docker Desktop sur macOS : la publication passe par la VM et le proxy de ports de Docker Desktop ; sous Linux
  (iptables ou nftables), le chemin diffère, pas le principe de l'adresse `0.0.0.0`.
- Joignabilité testée depuis le poste lui-même par son adresse réseau, pas depuis une autre machine ; un pare-feu du
  poste peut encore filtrer les connexions entrantes venues d'ailleurs.
