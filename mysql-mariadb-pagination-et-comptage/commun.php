<?php mysqli_report(MYSQLI_REPORT_OFF);
function cnx($h) { $c = mysqli_init(); $c->options(MYSQLI_OPT_CONNECT_TIMEOUT, 5); if (!@$c->real_connect($h, 'root', 'banc', 'banc')) { fwrite(STDERR, "connexion $h : " . mysqli_connect_error() . "\n"); exit(1); } return $c; }
function q($c, $s) { $r = $c->query($s); if ($r === false) { fwrite(STDERR, $c->error . " : " . substr($s, 0, 120) . "\n"); exit(1); } return $r; }
