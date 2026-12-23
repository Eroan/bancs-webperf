<?php /* sonde.php <hôte> <lecture|ecriture> : une requête toutes les 10 ms, « début, durée » en ms */
require '/b/commun.php'; $c = cnx($argv[1]); $i = 0; while (!file_exists('/r/fin')) { $a = microtime(true);
  $ok = $argv[2] === 'lecture' ? $c->query('SELECT meta_value FROM meta WHERE meta_id = ' . random_int(1, 1000000)) : $c->query("INSERT INTO meta (post_id, meta_key, meta_value) VALUES (99999999, '_sonde', 'x')");
  printf("%.3f\t%.3f\t%s\n", $a * 1000, (microtime(true) - $a) * 1000, $ok === false ? $c->errno : 0); usleep(10000); }
