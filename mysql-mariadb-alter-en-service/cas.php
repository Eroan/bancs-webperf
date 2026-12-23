<?php /* cas.php <hôte> <mysql|mariadb> : joue chaque modification, « cas, début, fin, erreur » */
require '/b/commun.php'; [, $h, $f] = $argv; $c = cnx($h); sleep(2);
$j = function ($nom, $sql, $apres = null, $session = null) use ($c) { if ($session) q($c, $session); $a = microtime(true); $ok = $c->query($sql); printf("%s\t%.3f\t%.3f\t%s\n", $nom, $a * 1000, microtime(true) * 1000, $ok === false ? $c->errno . ' ' . $c->error : ''); if ($session) q($c, 'SET SESSION lock_wait_timeout = 600'); if ($apres) q($c, $apres); usleep(600000); };
$j('ajouter un index', 'ALTER TABLE meta ADD INDEX i1 (meta_key(40), quantite)');
$j('supprimer un index', 'ALTER TABLE meta DROP INDEX i1');
$j('ajouter un index, `ALGORITHM=COPY`', 'ALTER TABLE meta ADD INDEX i1 (meta_key(40), quantite), ALGORITHM=COPY', 'ALTER TABLE meta DROP INDEX i1');
$j('ajouter une colonne', 'ALTER TABLE meta ADD COLUMN note varchar(50) NOT NULL DEFAULT ""');
$j('allonger un `varchar` (50 à 60)', 'ALTER TABLE meta MODIFY note varchar(60) NOT NULL DEFAULT ""');
$j('changer un type (`varchar` en `int`)', 'ALTER TABLE meta MODIFY quantite int NOT NULL DEFAULT 0');
$j('ajouter un index `FULLTEXT`', 'ALTER TABLE meta ADD FULLTEXT ft (meta_value)', 'ALTER TABLE meta DROP INDEX ft');
$j('`OPTIMIZE TABLE`', 'OPTIMIZE TABLE meta'); while ($c->more_results()) $c->next_result();
$j('témoin : `SELECT SLEEP(1)`', 'DO SLEEP(1)');
/* une transaction restée ouverte cinq secondes après une simple lecture */
$o = cnx($h); $tx = function () use ($o) { q($o, 'START TRANSACTION'); q($o, 'SELECT * FROM meta LIMIT 1')->fetch_all(); $o->query('DO SLEEP(5)', MYSQLI_ASYNC); }; $fin = function () use ($o) { $o->reap_async_query(); q($o, 'COMMIT'); };
$bloque = function ($nom, $sql, $s) use ($c, $h, $tx, $fin) { $tx(); if ($s) q($c, $s); $a = microtime(true); $c->query($sql, MYSQLI_ASYNC); $fini = null; $e = '';
  while ($fini === null) { $r = [$c]; $x = $y = []; if (mysqli_poll($r, $x, $y, 0, 20000)) { $ok = $c->reap_async_query(); $fini = microtime(true); if ($c->errno) $e = $c->errno . ' ' . $c->error; } if ($fini === null && microtime(true) - $a > 5.2 && empty($t)) { $fin(); $t = 1; } } if (empty($t)) { $GLOBALS['att'] = 1; usleep((int) max(0, 5.3 - (microtime(true) - $a)) * 1000000); $fin(); }
  printf("%s\t%.3f\t%.3f\t%s\n", $nom, $a * 1000, $fini * 1000, $e); usleep(800000); };
$bloque('ajouter une colonne pendant une transaction ouverte 5 s', 'ALTER TABLE meta ADD COLUMN n2 int NOT NULL DEFAULT 0', null);
$bloque('le même, `lock_wait_timeout = 1`', 'ALTER TABLE meta ADD COLUMN n3 int NOT NULL DEFAULT 0', 'SET SESSION lock_wait_timeout = 1');
