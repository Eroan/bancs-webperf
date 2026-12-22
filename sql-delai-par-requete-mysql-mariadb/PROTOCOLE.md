# Protocole : borner la durée d'une requête sous MySQL et sous MariaDB

**Question.** Quelle écriture arrête une lecture trop longue sur chaque moteur, et que fait l'autre moteur quand il la reçoit : l'accepter, l'ignorer sans rien dire, la refuser ?

**Moteurs.** Images officielles `mysql:8.4`, `mysql:9.7`, `mariadb:11.4`, `mariadb:12.3`, un conteneur à la fois, client du même conteneur.

**Requête.** Une jointure croisée de quatre copies d'`information_schema.COLLATIONS`, purement calculée, qui dépasse 8 s. `SLEEP()` est écarté : interrompu, il rend 1 sans erreur, ce qui se lit comme un succès.

**Écritures essayées.** L'indication `/*+ MAX_EXECUTION_TIME(1000) */` (millisecondes), `SET STATEMENT max_statement_time=1 FOR …` (secondes), et les deux variables de session.

**Témoin.** La même requête sans délai doit atteindre l'arrêt du banc à 8 s sur chaque moteur, sinon le relevé ne vaut rien.

**Relevé.** Arrêt avant 3 s ou non, message rendu, avertissements affichés (`--show-warnings`). La durée elle-même n'est pas publiée.
