<?php
// Requêtes parallèles ; chaque requête : [port, chemin, id de session ou null, départ différé en ms]
function lot(array $reqs): array {
  $mh = curl_multi_init(); $h = []; $deb = microtime(true); $fin = []; $attente = $reqs; $actif = 0;
  $lance = function ($k) use (&$h, $mh, $reqs) { [$port, $url, $sid] = $reqs[$k]; $c = curl_init("http://127.0.0.1:$port/$url");
    curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 20, CURLOPT_COOKIE => $sid ? "PHPSESSID=$sid" : '']); curl_multi_add_handle($mh, $c); $h[$k] = $c; };
  do {
    foreach ($attente as $k => $r) if ((microtime(true) - $deb) * 1000 >= ($r[3] ?? 0)) { $lance($k); unset($attente[$k]); $dep[$k] = microtime(true); }
    curl_multi_exec($mh, $actif);
    while ($i = curl_multi_info_read($mh)) { $k = array_search($i['handle'], $h, true); $fin[$k] = ['ms' => (microtime(true) - $dep[$k]) * 1000, 'code' => curl_getinfo($i['handle'], CURLINFO_RESPONSE_CODE), 'corps' => curl_multi_getcontent($i['handle'])]; }
    if ($actif) curl_multi_select($mh, 0.002); else usleep(500);
  } while (count($fin) < count($reqs));
  ksort($fin); return $fin; }
$P = ['fichiers' => 8081, 'redis' => 8082, 'redis-verrou' => 8083]; $sid = fn() => bin2hex(random_bytes(16));
$sorties = []; $n = (int) ($argv[1] ?? 10);
$note = function ($cas, $f) use (&$sorties) { $sorties[] = ['cas' => $cas, 'req' => $f]; };
foreach (range(0, $n) as $passage) { $cas = [];
  foreach ($P as $nom => $port) {
    foreach (['verrou', 'rc', 'swc'] as $m) { $s = $sid(); lot([[$port, "s.php?m=verrou&ms=0", $s]]); $cas["4 meme session|$nom|$m"] = lot(array_fill(0, 4, [$port, "s.php?m=$m", $s])); }
    $cas["temoin 4 sessions|$nom|verrou"] = lot(array_map(fn() => [$port, 's.php?m=verrou', $sid()], range(1, 4)));
    $cas["temoin sans session|$nom|aucune"] = lot(array_fill(0, 4, [$port, 's.php?m=aucune', null]));
    $s = $sid(); $cas["pool occupe|$nom|verrou"] = lot(array_merge(array_fill(0, 10, [$port, 's.php?m=verrou', $s]), [[$port, 's.php?m=aucune&ms=0', null, 50]]));
    $s = $sid(); $cas["pool occupe|$nom|swc"] = lot(array_merge(array_fill(0, 10, [$port, 's.php?m=swc', $s]), [[$port, 's.php?m=aucune&ms=0', null, 50]]));
    $s = $sid(); lot([[$port, 'ecrit.php?vide=1', $s]]); lot([[$port, 'ecrit.php?k=a', $s], [$port, 'ecrit.php?k=b', $s, 20]]); $cas["ecritures|$nom|cles"] = lot([[$port, 'ecrit.php?lire=1', $s]]);
  }
  if ($passage) foreach ($cas as $c => $f) $note($c, $f);   // passage 0 : échauffement non enregistré
}
foreach (['fichiers', 'redis-verrou'] as $nom) { $s = $sid(); $note("verrou long|$nom|3s", lot([[$P[$nom], 's.php?m=verrou&ms=3000', $s], [$P[$nom], 's.php?m=verrou&ms=0', $s, 100]])); }
echo json_encode($sorties);
