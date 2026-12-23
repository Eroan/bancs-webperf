<?php /* mesure.php <passages> : trois réglages servis par trois conteneurs, une requête à la fois, réglage tiré au sort */
$V = ['f0', 'f2', 'v0']; $P = ['accueil' => '/', 'boutique' => '/?post_type=product']; $c = [];
$f = function ($v, $u) use (&$c) { $c[$v] ??= curl_init(); curl_setopt_array($c[$v], [CURLOPT_URL => "http://ocreval-web-$v$u", CURLOPT_HTTPHEADER => ['Host: banc'], CURLOPT_RETURNTRANSFER => true]); $b = (string) curl_exec($c[$v]); return [curl_getinfo($c[$v], CURLINFO_TOTAL_TIME) * 1000, curl_getinfo($c[$v], CURLINFO_RESPONSE_CODE), $b]; };
foreach ($V as $v) for ($i = 0; $i < 15; $i++) foreach ($P as $u) $f($v, $u);
for ($i = 0; $i < (int) $argv[1]; $i++) foreach ($P as $p => $u) { shuffle($V); foreach ($V as $v) { [$ms, $k, $b] = $f($v, $u); printf("%s\t%s\t%.3f\t%d\t%d\n", $v, $p, $ms, $k, (int) str_contains($b, '</html>')); } }
sort($V); foreach ($V as $v) fwrite(STDERR, $v . "\t" . $f($v, '/?etat=1')[2] . "\n");
