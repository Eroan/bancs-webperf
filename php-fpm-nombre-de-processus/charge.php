<?php /* charge.php <hôte> <étiquette> <visiteurs> <secondes> <chemin> [requêtes lentes simultanées] [chemin lent] : boucle fermée, une ligne JSON */
[, $h, $e, $v, $s, $p] = $argv; $nl = (int) ($argv[6] ?? 0); $pl = $argv[7] ?? '/';
$m = curl_multi_init(); $R = []; $K = []; $lent = 0; $fin = microtime(true) + $s;
$neuf = function ($l) use ($h, $p, $pl, $m) { $c = curl_init("http://$h" . ($l ? $pl : $p)); curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_HTTPHEADER => ['Host: banc'], CURLOPT_PRIVATE => $l ? 'lent' : 'visiteur', CURLOPT_TIMEOUT => 60]); curl_multi_add_handle($m, $c); };
for ($i = 0; $i < $nl; $i++) $neuf(true); if ($nl) { $t = microtime(true) + .3; while (microtime(true) < $t) { curl_multi_exec($m, $a); usleep(5000); } }
$t0 = microtime(true); $fin = $t0 + $s; for ($i = 0; $i < $v; $i++) $neuf(false); $reste = $v;
do { curl_multi_exec($m, $a); while ($x = curl_multi_info_read($m)) { $c = $x['handle']; $l = curl_getinfo($c, CURLINFO_PRIVATE) === 'lent'; $k = curl_getinfo($c, CURLINFO_RESPONSE_CODE); $ok = $l || str_contains((string) curl_multi_getcontent($c), '</html>');
    if (!$l) { $R[] = curl_getinfo($c, CURLINFO_TOTAL_TIME) * 1000; $K[$ok ? $k : "incomplet $k"] = ($K[$ok ? $k : "incomplet $k"] ?? 0) + 1; $reste--; } else $lent++;
    curl_multi_remove_handle($m, $c); if (microtime(true) < $fin) { $neuf($l); if (!$l) $reste++; } } curl_multi_select($m, .02); } while ($reste > 0);
$d = microtime(true) - $t0; sort($R); $q = fn($x) => round($R[(int) min(count($R) - 1, floor($x * count($R)))], 1);
echo json_encode(['e' => $e, 'visiteurs' => (int) $v, 'pages' => count($R), 's' => round($d, 2), 'debit' => round(count($R) / $d, 1), 'mediane' => $q(.5), 'p95' => $q(.95), 'max' => $q(1), 'codes' => $K, 'lentes_finies' => $lent]), "\n";
