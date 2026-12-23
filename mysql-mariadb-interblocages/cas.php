<?php /* attentes de verrou à deux connexions */
require '/b/commun.php'; $h = $argv[1]; $a = cnx($h); $b = cnx($h); $v = fn($c, $s) => q($c, $s)->fetch_row()[0];
$dit = fn($n, $r) => printf("%s\t%s\n", $n, $r);
$dit('version', $v($a, 'SELECT VERSION()')); $dit('innodb_lock_wait_timeout d\'usine', $v($a, 'SELECT @@global.innodb_lock_wait_timeout')); $dit('innodb_rollback_on_timeout d\'usine', $v($a, 'SELECT @@global.innodb_rollback_on_timeout')); $dit('innodb_print_all_deadlocks d\'usine', $v($a, 'SELECT @@global.innodb_print_all_deadlocks'));
q($b, 'SET SESSION innodb_lock_wait_timeout = 2');
$t = function ($sql) use ($b) { $x = microtime(true); $r = $b->query($sql); return sprintf('%s en %d ms', $r === false ? "erreur {$b->errno}" : 'réussi', (microtime(true) - $x) * 1000); };
q($a, 'START TRANSACTION'); q($a, 'UPDATE stock SET qte = 100 WHERE id = 1');
$dit('même ligne, écriture', $t('UPDATE stock SET qte = 99 WHERE id = 1')); $dit('même ligne, lecture simple', $t('SELECT qte FROM stock WHERE id = 1')); $dit('même ligne, `SELECT … FOR UPDATE`', $t('SELECT qte FROM stock WHERE id = 1 FOR UPDATE')); $dit('même ligne, `FOR UPDATE NOWAIT`', $t('SELECT qte FROM stock WHERE id = 1 FOR UPDATE NOWAIT')); $dit('dix lignes, `FOR UPDATE SKIP LOCKED`', $t('SELECT COUNT(*) FROM (SELECT id FROM stock WHERE id <= 10 FOR UPDATE SKIP LOCKED) x')); $dit('autre ligne, écriture', $t('UPDATE stock SET qte = 99 WHERE id = 2')); q($a, 'ROLLBACK'); q($b, 'ROLLBACK');
/* après une attente dépassée, la transaction reste ouverte */
q($a, 'START TRANSACTION'); q($a, 'UPDATE stock SET qte = 100 WHERE id = 1'); q($b, 'START TRANSACTION'); q($b, "INSERT INTO journal (texte) VALUES ('commande')"); $b->query('UPDATE stock SET qte = 99 WHERE id = 1'); $e = $b->errno; q($b, 'COMMIT'); q($a, 'ROLLBACK'); $dit("après l'erreur $e, `COMMIT` : lignes gardées de la première requête", $v($a, 'SELECT COUNT(*) FROM journal'));
/* écriture filtrée sur une colonne sans index, puis avec */
foreach (['sans index' => null, 'avec index' => 'ALTER TABLE stock ADD UNIQUE INDEX ref (ref)'] as $n => $s) { if ($s) q($a, $s); q($a, 'START TRANSACTION'); q($a, "UPDATE stock SET qte = 5 WHERE ref = 'R1'"); $dit("filtre $n, écriture sur une autre ligne", $t('UPDATE stock SET qte = 6 WHERE id = 900')); q($a, 'ROLLBACK'); }
