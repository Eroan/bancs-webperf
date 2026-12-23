# Protocole : PostgreSQL 19 contre 18, lecture séquentielle et réorganisation d'une table

## Questions

1. Le réglage automatique des workers d'E/S de la 19 change-t-il un scan séquentiel, et corrige-t-il le ralentissement
   observé en 18 quand la requête est elle-même parallélisée ?
2. `REPACK (CONCURRENTLY)` laisse-t-il passer les écritures, là où `VACUUM FULL` les bloque ?

## Montage

- Images officielles `postgres:18.7` et `postgres:19.0`, Docker Desktop (arm64), un volume par version, table
  `pgbench_accounts` à l'échelle 100 (10 millions de lignes), sommes de contrôle actives, `shared_buffers` par défaut.
- Profil seccomp désactivé pour toutes les variantes (io_uring l'exige).
- Lecture : `SELECT count(*) FROM pgbench_accounts WHERE abalance <> 0`. Trois mesures par démarrage : cache de la VM vidé sans
  parallélisme, cache noyau chaud sans parallélisme, cache vidé avec deux workers parallèles. Sept variantes alternées à
  chaque tour, un tour d'échauffement non enregistré.
- Réorganisation : deux clients `pgbench` écrivent une ligne au hasard par transaction pendant que la table (échelle 20,
  2 millions de lignes) est réorganisée ; latence maximale d'une écriture lue dans le journal de `pgbench`, durée de l'opération
  lue par `\timing`. Trois passages alternés par commande.

- JIT : actif par défaut en 18, coupé par défaut en 19. Une première série aux seules valeurs par défaut confondait donc la version et
  le JIT ; la 18.7 est aussi mesurée avec `jit = off`, ajouté avant la série publiée.

## Critères, écrits avant la série

- Un écart de durée ne s'écrit que si les plages ne se recouvrent pas.
- Écritures bloquées : latence maximale du même ordre que la durée de l'opération. Non bloquées : latence maximale au moins dix
  fois plus courte. Entre les deux : ni l'un ni l'autre, les valeurs seules.
- Témoins : 10 000 000 de lignes comptées, sommes de contrôle à `on`, `io_method` relu dans le serveur ; `pgbench` sans
  réorganisation, dont la latence maximale sert de repère.

## Limites

Disque virtuel d'une VM sur un poste : « froid » l'est pour la VM, pas forcément pour le SSD de l'hôte. Une seule requête.
