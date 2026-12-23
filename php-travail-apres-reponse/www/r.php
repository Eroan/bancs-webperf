<?php
$m = $_GET['m'] ?? 'rien'; $id = $_GET['id'] ?? '';
$travail = function () use ($id) { usleep(500000); if ($id) file_put_contents("/tmp/marques/$id", 'fait'); };
$finir = fn() => function_exists('fastcgi_finish_request') ? fastcgi_finish_request() : (function_exists('litespeed_finish_request') ? litespeed_finish_request() : false);
if (!empty($_GET['s'])) { session_start(); $_SESSION['n'] = 1; if ($_GET['s'] === 'ferme') session_write_close(); }
$corps = '<!doctype html><title>banc-apres</title>' . str_repeat('<p>contenu de la page de banc</p>', 1900) . '<!-- fin -->';
if ($m === 'longueur') header('Content-Length: ' . strlen($corps));
if ($m === 'accel') header('X-Accel-Buffering: no');
if ($m === 'arret') register_shutdown_function($travail);
echo $corps;
if ($m === 'direct') $travail();
if ($m === 'flush' || $m === 'longueur') { while (ob_get_level()) ob_end_flush(); flush(); $travail(); }
if ($m === 'finish') { if ($finir() === false) { echo 'INDISPONIBLE'; exit; } $travail(); }
if ($m === 'finish-echo') { if ($finir() === false) { echo 'INDISPONIBLE'; exit; } echo 'suite'; flush(); $travail(); }
if ($m === 'finish-ignore') { ignore_user_abort(true); if ($finir() === false) { echo 'INDISPONIBLE'; exit; } echo 'suite'; flush(); $travail(); }
if ($m === 'finish-tampon') { if ($finir() === false) { echo 'INDISPONIBLE'; exit; } ob_start(); echo 'suite'; $travail(); ob_end_clean(); }
if ($m === 'accel') { while (ob_get_level()) ob_end_flush(); flush(); $travail(); }
