# Résultats : base de données et disque plein, mémoire insuffisante, fichier abîmé

Passages du 22 décembre 2026 : MariaDB 11.4.14, MySQL 8.4.13. Sorties brutes dans `brut/`.

## Disque plein, MySQL 8.4.13 (passages 2 et 3, mêmes réponses)

| Geste | Résultat |
|---|---|
| insertion, disque à 100 % | bloquée, aucune réponse en 12 s |
| `SELECT count(*)` | servi |
| `SHOW BINARY LOGS` | **bloqué**, aucune réponse en 8 s |
| `PURGE BINARY LOGS BEFORE NOW()` | **bloqué**, aucune réponse en 8 s |
| 30 Mo libérés à côté de la base (passage 2) | toujours bloqué après 106 s : l'insertion en attente en demandait 40 |
| 150 Mo libérés à côté de la base (passage 3) | écritures reparties d'elles-mêmes, constaté 52 s après, sans redémarrage |
| `FLUSH BINARY LOGS`, puis `PURGE BINARY LOGS`, ensuite | acceptés : occupation du disque de 740 Mo à 362 Mo |

Journal : `Disk is full writing './binlog.000002' (OS errno 28 - No space left on device). Waiting for someone to free space...
Retry in 60 secs. Message reprinted in 600 secs.`

Écart à l'attendu : la purge du journal binaire par SQL devait rendre la place. Elle attend elle aussi.

## Disque plein, MariaDB 11.4.14 (passage 3)

**Le serveur s'est arrêté de lui-même** pendant l'insertion, code 133, `OOMKilled false`. Journal :
`[ERROR] InnoDB: preallocating 117440512 bytes for file ./b/t.ibd failed with error 28`, répété. Même arrêt au passage 2.
Au premier passage (sortie non gardée), sans fichier de lest, elle attendait de la place comme MySQL : selon que le fichier de
la table ou le journal binaire manque de place le premier, les deux comportements existent.

## Mémoire insuffisante, MariaDB 11.4.14

Buffer pool de 1 Go dans un conteneur limité à 450 Mo : la base démarre et répond (357,6 Mo occupés), puis est tuée pendant des
insertions. `OOMKilled true`, code 137. Les dernières lignes de son journal sont celles du démarrage : rien n'y signale l'arrêt.
Relancée avec 1 Go : `Starting crash recovery from checkpoint`, annulation de la transaction en cours, base rouverte.

Avec 200 Mo (premier passage, sortie non gardée), elle était tuée avant de servir.

## Fichier de table abîmé, MariaDB 11.4.14

Trois pages de `u.ibd` remplacées par des octets aléatoires :

| Geste | Résultat |
|---|---|
| démarrage | réussi, le serveur reste en marche |
| `mariadb-check b u` | `Warning : InnoDB: The B-tree of index PRIMARY is corrupted.`, `error : Corrupt` |
| lecture de la table abîmée | `ERROR 1030 (HY000): Got error 1877 "Unknown error 1877" from storage engine InnoDB` |
| lecture d'une autre table | servie |
| journal | `Space id and page no stored in the page, read in from ./b/u.ibd are […], should be […]` |
