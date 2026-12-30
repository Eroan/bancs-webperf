# Résultats : MD5() et SHA1() absents de MySQL depuis la 9.6, montée sur place 8.4 vers 9.7

Protocole : `PROTOCOLE.md`. Images : `mysql@sha256:40cbe63f35f4ebcf8261d4bf3eceabce8a7d0043fef38b36315206a0c91a60ea` ; `mysql@sha256:c9a3824e69ce61f18b2573ec26639904bd83e772e922439523729983d0d12330` ; `mariadb@sha256:99c125f103f5d081ebbc9ffe064e63daf7f688ac33a5f7f29af2d7260a96debf`.

## Cas requetes

| Étape | Résultat | Sortie |
|---|---|---|
| `temoin 8.4 : select md5('a')` | OK | 8.4.13 0cc175b9c0f1b6a831c399e269772661 |
| `detection avant montee` | OK | vue banc v  declencheur banc tr t routine banc p PROCEDURE |
| `demarrage apres montee` | OK | 9.7.4 |
| `sans composant : select md5(email) from t where id = 1` | ERREUR | ERROR 1305 (42000) at line 1: FUNCTION banc.md5 does not exist |
| `sans composant : update u set user_pass = md5('essai') where id = 1` | ERREUR | ERROR 1305 (42000) at line 1: FUNCTION banc.md5 does not exist |
| `sans composant : select h from v where id = 1` | ERREUR | ERROR 1356 (HY000) at line 1: View 'banc.v' references invalid table(s) or column(s) or function(s) or definer/invoker of view lack rights to use them |
| `sans composant : insert into t (id, email) values (3,'c@exemple.fr')` | ERREUR | ERROR 1305 (42000) at line 1: FUNCTION banc.md5 does not exist |
| `sans composant : delete from t where id = 3` | OK |  |
| `sans composant : call p()` | ERREUR | ERROR 1305 (42000) at line 1: FUNCTION banc.sha1 does not exist |
| `sans composant : select sha2(email,256) from t where id = 1` | OK | 3b10b8e9a2ed3efbf7dc69b0d80f2dce9ed5ef3c47953cf6c37549afd36b9e8d |
| `installation du composant` | OK |  |
| `avec composant : select md5(email) from t where id = 1` | OK | 9c4d3e686b27465d1bf78ee0f631b1fc |
| `avec composant : update u set user_pass = md5('essai') where id = 1` | OK |  |
| `avec composant : select h from v where id = 1` | OK | 9c4d3e686b27465d1bf78ee0f631b1fc |
| `avec composant : insert into t (id, email) values (3,'c@exemple.fr')` | OK |  |
| `avec composant : delete from t where id = 3` | OK |  |
| `avec composant : call p()` | OK | 2f49eab3eefddda73b9e995f69375319c8f8f3fc |
| `avec composant : select sha2(email,256) from t where id = 1` | OK | 3b10b8e9a2ed3efbf7dc69b0d80f2dce9ed5ef3c47953cf6c37549afd36b9e8d |
| `apres redemarrage : select md5('a')` | OK | 0cc175b9c0f1b6a831c399e269772661 86f7e437faa5a7fce15d1ddcb9eaeaea377667b8 |

## Cas colonne-generee

| Étape | Résultat | Sortie |
|---|---|---|
| `temoin 8.4 : select md5('a')` | OK | 8.4.13 0cc175b9c0f1b6a831c399e269772661 |
| `detection avant montee` | OK | colonne banc t h |
| `demarrage apres montee` | OK | 9.7.4 |
| `sans composant : select id, email from t` | ERREUR | ERROR 1305 (42000) at line 1: FUNCTION banc.md5 does not exist |
| `sans composant : insert into t (id, email) values (3,'c@exemple.fr')` | ERREUR | ERROR 1305 (42000) at line 1: FUNCTION banc.md5 does not exist |
| `sans composant : alter table t drop column h` | ERREUR | ERROR 1305 (42000) at line 1: FUNCTION banc.md5 does not exist |
| `sans composant : drop table t` | ERREUR | ERROR 1305 (42000) at line 1: FUNCTION banc.md5 does not exist |
| `installation du composant` | OK |  |
| `avec composant : select id, email from t` | ERREUR | ERROR 3763 (HY000) at line 1: Expression of generated column 'h' contains a disallowed function: md5. |
| `avec composant : insert into t (id, email) values (3,'c@exemple.fr')` | ERREUR | ERROR 3763 (HY000) at line 1: Expression of generated column 'h' contains a disallowed function: md5. |
| `avec composant : alter table t drop column h` | ERREUR | ERROR 3763 (HY000) at line 1: Expression of generated column 'h' contains a disallowed function: md5. |
| `avec composant : drop table t` | ERREUR | ERROR 3763 (HY000) at line 1: Expression of generated column 'h' contains a disallowed function: md5. |
| `apres redemarrage : select md5('a')` | OK | 0cc175b9c0f1b6a831c399e269772661 86f7e437faa5a7fce15d1ddcb9eaeaea377667b8 |

## Cas index-fonctionnel

| Étape | Résultat | Sortie |
|---|---|---|
| `temoin 8.4 : select md5('a')` | OK | 8.4.13 0cc175b9c0f1b6a831c399e269772661 |
| `detection avant montee` | OK | index banc t k |
| `demarrage apres montee` | ERREUR | [ERROR] [MY-013135] [Server] Incorrect information in file: './banc/t.frm' |
| `retour en 8.4 sur les memes donnees` | OK | 8.4.13 2 |

## Cas contrainte-check

| Étape | Résultat | Sortie |
|---|---|---|
| `temoin 8.4 : select md5('a')` | OK | 8.4.13 0cc175b9c0f1b6a831c399e269772661 |
| `detection avant montee` | OK | check banc c ((`h` is null) or (`h` = md5(`email`))) |
| `demarrage apres montee` | ERREUR | [ERROR] [MY-013135] [Server] Incorrect information in file: './banc/t.frm' |
| `retour en 8.4 sur les memes donnees` | OK | 8.4.13 2 |

## Cas valeur-par-defaut

| Étape | Résultat | Sortie |
|---|---|---|
| `temoin 8.4 : select md5('a')` | OK | 8.4.13 0cc175b9c0f1b6a831c399e269772661 |
| `detection avant montee` | OK | colonne banc t h |
| `demarrage apres montee` | ERREUR | [ERROR] [MY-013135] [Server] Incorrect information in file: './banc/t.frm' |
| `retour en 8.4 sur les memes donnees` | OK | 8.4.13 2 |

## Cas corrige-avant

| Étape | Résultat | Sortie |
|---|---|---|
| `temoin 8.4 : select md5('a')` | OK | 8.4.13 0cc175b9c0f1b6a831c399e269772661 |
| `detection avant montee` | OK |  |
| `demarrage apres montee` | OK | 9.7.4 |
| `sans composant : select h = left(sha2(email,256),32) from t where id = 1` | OK | 1 |
| `sans composant : insert into t (id, email) values (3,'c@exemple.fr')` | OK |  |
| `sans composant : select h = left(sha2(email,256),32) from t where id = 3` | OK | 1 |
| `sans composant : delete from t where id = 3` | OK |  |
| `installation du composant` | OK |  |
| `avec composant : select h = left(sha2(email,256),32) from t where id = 1` | OK | 1 |
| `avec composant : insert into t (id, email) values (3,'c@exemple.fr')` | OK |  |
| `avec composant : select h = left(sha2(email,256),32) from t where id = 3` | OK | 1 |
| `avec composant : delete from t where id = 3` | OK |  |
| `apres redemarrage : select md5('a')` | OK | 0cc175b9c0f1b6a831c399e269772661 86f7e437faa5a7fce15d1ddcb9eaeaea377667b8 |

## Cas import-et-mariadb

| Étape | Résultat | Sortie |
|---|---|---|
| `import de l'export 8.4, sans composant` | ERREUR | ERROR 3763 (HY000) at line 25: Expression of generated column 'h' contains a disallowed function: `md5`. |
| `import de l'export 8.4, avec composant` | ERREUR | ERROR 3763 (HY000) at line 25: Expression of generated column 'h' contains a disallowed function: md5. |
| `temoin MariaDB : select md5('a')` | OK | 12.3.3-MariaDB-ubu2404	0cc175b9c0f1b6a831c399e269772661 |

## Verdicts, attendus écrits avant la série d'après le bogue MySQL 120948

| Cas | Étape | Attendu | Obtenu |
|---|---|---|---|
| requetes | temoin 8.4 | OK | OK |
| requetes | sans composant : select md5 | ERREUR | ERREUR |
| requetes | sans composant : update u | ERREUR | ERREUR |
| requetes | avec composant : select md5 | OK | OK |
| requetes | avec composant : insert | OK | OK |
| requetes | apres redemarrage | OK | OK |
| colonne-generee | demarrage | OK | OK |
| colonne-generee | sans composant : select id | ERREUR | ERREUR |
| colonne-generee | avec composant : select id | ERREUR | ERREUR |
| colonne-generee | avec composant : drop table | ERREUR | ERREUR |
| index-fonctionnel | demarrage | ERREUR | ERREUR |
| contrainte-check | demarrage | ERREUR | ERREUR |
| corrige-avant | demarrage | OK | OK |
| corrige-avant | sans composant : insert | OK | OK |
| import-et-mariadb | temoin MariaDB | OK | OK |

## Extensions de wordpress.org qui appellent MD5() ou SHA1() en SQL

300 extensions les plus installées, lues par l'analyseur de PHP le 2026-12-30 ; 10 concernées. Témoin positif attendu : translatepress-multilingual (trouvé).

| Extension | Version | Installations | Fichiers | Premier extrait |
|---|---|---|---|---|
| wp-optimize | 4.7.2 | 1 000 000 | class-wp-optimize-404-detector.php | `SELECT 'url', SUM(request_count) AS total_count, '' AS referrer, MIN(request_timestamp) AS first_access, MAX(r` |
| duplicator | 5.3.1 | 1 000 000 | class.ctrl.s3.funcs.php, class.db.functions.php | `'SET 'user_pass' = MD5("'` |
| elementskit-lite | 4.7.0 | 1 000 000 | nav-menu.php | `SET meta_value = %s WHERE post_id = %d AND meta_key = '_elementor_data' AND MD5(meta_value) = %s` |
| the-events-calendar | 6.18.7.1 | 600 000 | DB_Lock.php | `'SELECT IS_FREE_LOCK( SHA1( %s ) )'` |
| mailpoet | 5.48.0 | 500 000 | AbstractPlatform.php, SubscriberLinkTokens.php, UnsubscribeTokens.php | `SET link_token = MD5(CONCAT(:secret, id)) WHERE link_token IS NULL LIMIT :limit` |
| broken-link-checker | 2.4.15.3 | 400 000 | db-upgrade.php | `blc_links SET url_hash = MD5(url) WHERE url_hash = ''` |
| translatepress-multilingual | 3.4.5 | 400 000 | class-dictionary-tables-optimization.php, class-gettext-normalization.php, class-query.php | `, MD5(CONCAT(CONVERT(CONVERT(BINARY t1.original USING` |
| formidable | 7.3 | 300 000 | FrmEntryMeta.php | `'SELECT field_id, MD5(meta_value) AS meta_hash FROM %i WHERE item_id = %d AND field_id != 0'` |
| broken-link-checker-seo | 1.3.1 | 200 000 | AddLinkStatusCheckUrlColumns.php, MergeDuplicateLinkStatuses.php | `SET check_url = url, check_url_hash = SHA1( url ) WHERE check_url_hash IS NULL` |
| ultimate-member | 2.14.4 | 100 000 | class-member-directory.php | `WHERE SUBSTRING( MD5( ID ), 11, 5 ) = %s AND post_type='um_directory' AND post_status = 'publish'` |
