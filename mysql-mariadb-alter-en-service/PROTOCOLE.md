# Protocole : modifier une grosse table pendant que le site l'utilise

## Questions

1. Quelles modifications (`ALTER TABLE`, `OPTIMIZE TABLE`) arrêtent les lectures ou les écritures, et combien de temps, sous MySQL 8.4, MariaDB 11.4 et 10.11 ?
2. Que devient une modification instantanée quand une transaction ouverte tient la table ?

## Montage

- Table de la forme de `wp_postmeta`, 1,5 million de lignes, InnoDB ; données en mémoire (`tmpfs`), journal binaire coupé.
- Deux sondes pendant toute la série, chacune sur sa connexion : une lecture par clé primaire et une insertion toutes les 10 ms. Pour chaque modification, la plus longue durée des requêtes qui la recouvrent.
- Aucune clause `ALGORITHM` ni `LOCK`, sauf mention : le serveur choisit.
- Transaction ouverte : `START TRANSACTION`, une lecture d'une ligne, puis cinq secondes sans rien faire.
- Séries l'une après l'autre.

## Attendus écrits avant la série

Index et colonne ajoutés sans arrêt. Changement de type : écritures arrêtées pendant toute la copie sous MySQL et MariaDB 10.11, pas sous MariaDB 11.4 (`ALGORITHM=COPY` avec `LOCK=NONE` depuis 11.2).
Témoin : `DO SLEEP(1)` à la place d'une modification, aucune requête de plus de 100 ms.

## Limites

Disque en mémoire : les durées sont plus courtes que sur un serveur ; la répartition entre « bloque » et « ne bloque pas » n'en dépend pas. Réplication non testée.

## Rejouer

`bash run.sh [mysql|mariadb|mariadb1011] && python3 synthese.py`
