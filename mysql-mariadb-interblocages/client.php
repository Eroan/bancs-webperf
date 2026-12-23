<?php /* client.php <hôte> <mode> <n> : paniers de trois produits sur dix, une transaction par panier */
require '/b/commun.php'; [, $h, $mode, $k] = $argv; mt_srand((int) $k); $c = cnx($h); $ok = $dl = $perdus = $re = 0; $max = 0;
while (!file_exists('/r/go')) usleep(2000);
for ($i = 0; $i < 60; $i++) { $p = array_rand(array_flip(range(1, 10)), 3); shuffle($p); if ($mode !== 'desordre' && $mode !== 'reprise') sort($p); $a = microtime(true);
  for ($essai = 0; $essai < 6; $essai++) { $c->query('START TRANSACTION'); $err = 0;
    foreach ($p as $id) { if (!$c->query("UPDATE stock SET qte = qte - 1 WHERE id = $id")) { $err = $c->errno; break; } usleep(1000); }
    if (!$err) { $c->query('COMMIT'); $ok++; break; }
    $dl += (int) ($err === 1213); $c->query('ROLLBACK'); if ($mode !== 'reprise') { $perdus++; break; } $re++; usleep(random_int(1000, 10000) * ($essai + 1)); }
  if ($essai === 6) $perdus++; $max = max($max, (microtime(true) - $a) * 1000); }
echo "$mode\t$ok\t$dl\t$perdus\t$re\t", round($max), "\n";
