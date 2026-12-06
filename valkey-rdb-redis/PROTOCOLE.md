# Protocole : Valkey démarre-t-il sur le fichier de sauvegarde (RDB) d'un Redis 8 ?

Écrit le 2026-12-06, avant la série. Mesures précédentes non publiées : 2026-10-23 (Valkey 9.1.2 sur un dump de
Redis 8.10.2) et essai de tri du 2026-12-06 (Valkey 9.2.1 sur un dump de Redis 8.12.1).

## Question

Valkey a bifurqué de Redis 7.2.4. Redis 8 écrit ses sauvegardes dans un format RDB plus récent. Une migration de
Redis 8 vers Valkey qui garde le volume de données peut-elle repartir du `dump.rdb` existant ?

## Montage

- `run.sh` (Docker) : trois volumes neufs `bw-rdb-*`. Dans chacun, un serveur écrit une clé `cle = valeur` puis
  `SAVE` : `redis:8.12.1`, `redis:7.2.17` (dernière 7.2 au 2026-12-06), `valkey/valkey:9.2.1`. En-tête du fichier
  (9 premiers octets, `REDIS00nn` = version du format) lu par un conteneur `alpine:3.24`.
- Puis `valkey/valkey:9.2.1` démarre sur chaque volume : état du conteneur après 4 s, clé relue par `valkey-cli`,
  lignes du journal sur le chargement du RDB.
- Conteneurs et volumes retirés en fin de banc. `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

- Dump de Redis 8.12.1 : en-tête `REDIS0017` ; Valkey s'arrête (code 1) avec « Can't handle RDB format version 17 ».
- Dump de Redis 7.2.17 : en-tête `REDIS0011` ; Valkey démarre et relit la clé.
- Dump de Valkey 9.2.1 : Valkey démarre et relit la clé.

## Témoins

- Positifs : Valkey relit la clé de son propre dump et de celui de Redis 7.2 (l'instrument sait voir un chargement
  réussi, et le volume est bien monté).

## Limites

- Un seul sens et une seule version de chaque côté ; le chemin inverse (Redis 8 sur un dump de Valkey) n'est pas
  mesuré. Une migration par réplication ou par export de clés (`MIGRATE`, `redis-cli --rdb` puis conversion) n'est
  pas couverte.
