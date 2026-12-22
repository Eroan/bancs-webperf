<?php
// État d'un script dans OPcache : présent ou non, et nombre de lectures servies depuis le cache.
$f = __DIR__ . '/' . basename($_GET['f'] ?? 'etat.php');
$s = opcache_get_status(true)['scripts'][$f] ?? null;
echo json_encode(['en_cache' => opcache_is_script_cached($f), 'lectures_servies' => $s['hits'] ?? 0, 'protection' => ini_get('opcache.file_update_protection')]);
