<?php
// ?m=verrou|rc|swc|aucune & ms=attente
$m = $_GET['m'] ?? 'verrou'; $t = microtime(true); $ok = null;
if ($m === 'verrou') { $ok = session_start(); }
if ($m === 'rc') { $ok = session_start(['read_and_close' => true]); }
if ($m === 'swc') { $ok = session_start(); session_write_close(); }
if ($m === 'sanscache') { session_cache_limiter(''); $ok = session_start(); }
$attente = (microtime(true) - $t) * 1000;
usleep(1000 * (int) ($_GET['ms'] ?? 300));
printf("marque=%s ouverte=%s verrou_ms=%.0f handler=%s erreur=%s", $m, var_export($ok, true), $attente, ini_get('session.save_handler'), error_get_last()['message'] ?? '');
