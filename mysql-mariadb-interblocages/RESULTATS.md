# Résultats : interblocages et attentes de verrou

Série du 2026-12-23, MySQL 8.4.13, MariaDB 11.4.14, réglages d'usine. Vingt clients, soixante commandes chacun, trois produits sur dix par commande.

Témoins : conformes (stock final égal à trois fois les commandes passées).

## 1 200 commandes simultanées sur dix produits

| Base | Écriture | Commandes passées | Erreurs 1213 | Commandes perdues | Plus longue commande (ms) |
|---|---|---|---|---|---|
| MySQL | produits pris dans l'ordre du panier | 680 | 520 | 520 | 83 |
| MySQL | produits triés par identifiant | 1 200 | 0 | 0 | 159 |
| MySQL | ordre du panier, transaction rejouée après l'erreur 1213 | 1 190 | 888 | 10 | 368 |
| MariaDB | produits pris dans l'ordre du panier | 432 | 768 | 768 | 211 |
| MariaDB | produits triés par identifiant | 1 200 | 0 | 0 | 170 |
| MariaDB | ordre du panier, transaction rejouée après l'erreur 1213 | 1 146 | 1 665 | 54 | 334 |

## Deux connexions, la première garde une transaction ouverte (attente réglée à 2 s)

| Essai de la seconde | MySQL 8.4.13 | MariaDB 11.4.14 |
|---|---|---|
| innodb_lock_wait_timeout d'usine | 50 | 50 |
| innodb_rollback_on_timeout d'usine | 0 | 0 |
| innodb_print_all_deadlocks d'usine | 0 | 0 |
| même ligne, écriture | erreur 1205 en 2001 ms | erreur 1205 en 2000 ms |
| même ligne, lecture simple | réussi en 0 ms | réussi en 0 ms |
| même ligne, `SELECT … FOR UPDATE` | erreur 1205 en 2004 ms | erreur 1205 en 2001 ms |
| même ligne, `FOR UPDATE NOWAIT` | erreur 3572 en 0 ms | erreur 1205 en 0 ms |
| dix lignes, `FOR UPDATE SKIP LOCKED` | réussi en 1 ms | réussi en 0 ms |
| autre ligne, écriture | réussi en 0 ms | réussi en 0 ms |
| après l'erreur 1205, `COMMIT` : lignes gardées de la première requête | 1 | 1 |
| filtre sans index, écriture sur une autre ligne | erreur 1205 en 2005 ms | erreur 1205 en 2005 ms |
| filtre avec index, écriture sur une autre ligne | réussi en 0 ms | réussi en 0 ms |
