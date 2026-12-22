<?php
// Un script, un comportement par ?cas=
switch ($_GET['cas'] ?? '') {
  case 'lent':    $f = microtime(true) + (float) ($_GET['s'] ?? 5); while (microtime(true) < $f) usleep(20000); break;
  case 'tue':     exec('kill -9 ' . getmypid()); sleep(1); break;
  case 'entetes': for ($i = 0; $i < 12; $i++) header("X-Gros-$i: " . str_repeat('a', 1000)); break;
  case 'memoire': $a = []; while (true) $a[] = str_repeat('x', 1 << 20); break;
  case 'cpu':     ini_set('max_execution_time', 1); while (true) $x = 1; break;
}
echo 'ok';
