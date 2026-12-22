<?php
// Imite WordPress : le numéro d'exécution change à chaque passage par PHP.
$n = (int) @file_get_contents('/tmp/n') + 1; file_put_contents('/tmp/n', $n);
$p = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
if ($p === '/cookie/') setcookie('langue', 'fr');
if ($p === '/prive/') header('Cache-Control: no-cache, must-revalidate, max-age=0, no-store, private');
if ($p === '/perdu/') http_response_code(404);
if ($p === '/lent/') usleep(500000);
if ($p === '/panne/' && is_file('/tmp/panne')) http_response_code(500);
echo "exécution $n";
