<?php /* pages.php <étape> <passages> <cookie> : durées de pages, une requête à la fois, ordre tiré au sort */
[, $e, $n, $k] = $argv; $id = (int) file_get_contents('/tmp/id'); $P = ['accueil' => '/', 'article' => "/?p=$id", 'recherche' => '/?s=consectetur+1234', 'liste admin' => '/wp-admin/edit.php', 'éditeur' => "/wp-admin/post.php?post=$id&action=edit"]; $c = curl_init();
$f = function ($u) use ($c, $k) { curl_setopt_array($c, [CURLOPT_URL => "http://localhost$u", CURLOPT_HTTPHEADER => ['Host: banc'], CURLOPT_RETURNTRANSFER => true, CURLOPT_COOKIE => str_contains($u, 'wp-admin') ? $k : '']); $b = (string) curl_exec($c); return [curl_getinfo($c, CURLINFO_TOTAL_TIME) * 1000, curl_getinfo($c, CURLINFO_RESPONSE_CODE), strlen($b)]; };
for ($i = 0; $i < 5; $i++) foreach ($P as $u) $f($u);
for ($i = 0; $i < $n; $i++) { $l = array_keys($P); shuffle($l); foreach ($l as $p) { [$ms, $code, $o] = $f($P[$p]); printf("%s\t%s\t%.2f\t%d\t%d\n", $e, $p, $ms, $code, $o); } }
