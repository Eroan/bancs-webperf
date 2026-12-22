# Résultats : borner la durée d'une requête sous MySQL et sous MariaDB

| Moteur | Écriture | Verdict | Message ou avertissement |
|---|---|---|---|
| mysql:8.4 (8.4.13) | `aucun délai (témoin)` | non coupée (arrêtée par le banc à 8 s) | aucun |
| mysql:8.4 (8.4.13) | `indication MAX_EXECUTION_TIME(1000)` | coupée avant 3 s | ERROR 3024 (HY000) at line 1: Query execution was interrupted, maximum statement execution time exceeded |
| mysql:8.4 (8.4.13) | `SET STATEMENT max_statement_time=1 FOR` | refusée | ERROR 1064 (42000) at line 1: You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'max_s |
| mysql:8.4 (8.4.13) | `SET SESSION max_execution_time=1000` | coupée avant 3 s | ERROR 3024 (HY000) at line 1: Query execution was interrupted, maximum statement execution time exceeded |
| mysql:8.4 (8.4.13) | `SET SESSION max_statement_time=1` | refusée | ERROR 1193 (HY000) at line 1: Unknown system variable 'max_statement_time' |
| mysql:9.7 (9.7.4) | `aucun délai (témoin)` | non coupée (arrêtée par le banc à 8 s) | aucun |
| mysql:9.7 (9.7.4) | `indication MAX_EXECUTION_TIME(1000)` | coupée avant 3 s | ERROR 3024 (HY000) at line 1: Query execution was interrupted, maximum statement execution time exceeded |
| mysql:9.7 (9.7.4) | `SET STATEMENT max_statement_time=1 FOR` | refusée | ERROR 1064 (42000) at line 1: You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'max_s |
| mysql:9.7 (9.7.4) | `SET SESSION max_execution_time=1000` | coupée avant 3 s | ERROR 3024 (HY000) at line 1: Query execution was interrupted, maximum statement execution time exceeded |
| mysql:9.7 (9.7.4) | `SET SESSION max_statement_time=1` | refusée | ERROR 1193 (HY000) at line 1: Unknown system variable 'max_statement_time' |
| mariadb:11.4 (11.4.14-MariaDB-ubu2404) | `aucun délai (témoin)` | non coupée (arrêtée par le banc à 8 s) | aucun |
| mariadb:11.4 (11.4.14-MariaDB-ubu2404) | `indication MAX_EXECUTION_TIME(1000)` | non coupée (arrêtée par le banc à 8 s) | aucun |
| mariadb:11.4 (11.4.14-MariaDB-ubu2404) | `SET STATEMENT max_statement_time=1 FOR` | coupée avant 3 s | ERROR 1969 (70100) at line 1: Query execution was interrupted (max_statement_time exceeded) |
| mariadb:11.4 (11.4.14-MariaDB-ubu2404) | `SET SESSION max_execution_time=1000` | refusée | -------------- SET SESSION max_execution_time=1000 --------------  ERROR 1193 (HY000) at line 1: Unknown system variable 'max_execution_time' |
| mariadb:11.4 (11.4.14-MariaDB-ubu2404) | `SET SESSION max_statement_time=1` | coupée avant 3 s | ERROR 1969 (70100) at line 1: Query execution was interrupted (max_statement_time exceeded) |
| mariadb:12.3 (12.3.3-MariaDB-ubu2404) | `aucun délai (témoin)` | non coupée (arrêtée par le banc à 8 s) | aucun |
| mariadb:12.3 (12.3.3-MariaDB-ubu2404) | `indication MAX_EXECUTION_TIME(1000)` | coupée avant 3 s | ERROR 1969 (70100) at line 1: Query was interrupted: execution time limit 1.0 sec exceeded |
| mariadb:12.3 (12.3.3-MariaDB-ubu2404) | `SET STATEMENT max_statement_time=1 FOR` | coupée avant 3 s | ERROR 1969 (70100) at line 1: Query was interrupted: execution time limit 1.0 sec exceeded |
| mariadb:12.3 (12.3.3-MariaDB-ubu2404) | `SET SESSION max_execution_time=1000` | refusée | -------------- SET SESSION max_execution_time=1000 --------------  ERROR 1193 (HY000) at line 1: Unknown system variable 'max_execution_time' |
| mariadb:12.3 (12.3.3-MariaDB-ubu2404) | `SET SESSION max_statement_time=1` | coupée avant 3 s | ERROR 1969 (70100) at line 1: Query was interrupted: execution time limit 1.0 sec exceeded |
