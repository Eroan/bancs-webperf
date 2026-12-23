<?php /* bloc coûteux (environ 400 ms de processeur) gardé 3 s, selon quatre écritures ; ?m=<mode> */
require __DIR__ . '/banc/valeur-tenue.php';
function banc_calcul() { $GLOBALS['banc_recalcul'] = 1; error_log('recalcul ' . ($_GET['m'] ?? ''), 3, '/tmp/recalculs.log'); file_put_contents('/tmp/recalculs.txt', ($_GET['m'] ?? '') . "\n", FILE_APPEND | LOCK_EX); $h = 'x'; $fin = (getrusage()['ru_utime.tv_sec'] * 1000 + getrusage()['ru_utime.tv_usec'] / 1000) + 400; do { for ($i = 0; $i < 2000; $i++) $h = md5($h . $i); $u = getrusage(); } while ($u['ru_utime.tv_sec'] * 1000 + $u['ru_utime.tv_usec'] / 1000 < $fin); return array('h' => $h, 't' => microtime(true)); }
function banc_verrou($cle, $s) { global $wpdb; /* add_option() n'est pas atomique entre deux requêtes : INSERT IGNORE sur la clé unique option_name */
  $t = time(); $n = $wpdb->query($wpdb->prepare("INSERT IGNORE INTO $wpdb->options (option_name, option_value, autoload) VALUES (%s, %d, 'off')", $cle, $t + $s)); if ($n) return true;
  return (bool) $wpdb->query($wpdb->prepare("UPDATE $wpdb->options SET option_value = %d WHERE option_name = %s AND CAST(option_value AS UNSIGNED) < %d", $t + $s, $cle, $t)); }
function banc_libere($cle) { global $wpdb; $wpdb->delete($wpdb->options, array('option_name' => $cle)); }
add_action('init', function () { $m = $_GET['m'] ?? ''; if (!$m) return; $d = 3;
  if ($m === 'simple') { $v = get_transient('b_simple'); if ($v === false) { $v = banc_calcul(); set_transient('b_simple', $v, $d); } }
  elseif ($m === 'attente') { $v = get_transient('b_attente'); for ($i = 0; $v === false; $i++) { if (banc_verrou('b_attente_verrou', 10)) { $v = banc_calcul(); set_transient('b_attente', $v, $d); banc_libere('b_attente_verrou'); break; } usleep(50000); $GLOBALS['wpdb']->flush(); wp_cache_delete('_transient_timeout_b_attente', 'options'); wp_cache_delete('_transient_b_attente', 'options'); wp_cache_delete('notoptions', 'options'); $v = get_transient('b_attente'); if ($i > 200) break; } }
  elseif ($m === 'ancien') { $e = get_option('b_ancien'); if (!is_array($e) || $e['frais'] < time()) { if (banc_verrou('b_ancien_verrou', 10)) { if (is_array($e)) { $c = $e; register_shutdown_function(function () use ($d) { ignore_user_abort(true); update_option('b_ancien', array('frais' => time() + $d, 'v' => banc_calcul()), false); banc_libere('b_ancien_verrou'); }); } else { $e = array('frais' => time() + $d, 'v' => banc_calcul()); update_option('b_ancien', $e, false); banc_libere('b_ancien_verrou'); } } } $v = is_array($e) ? $e['v'] : array('t' => 0); }
  elseif ($m === 'tache') { $e = get_option('b_tache'); $v = is_array($e) ? $e : array('t' => 0); }
  elseif ($m === 'rafraichir') { update_option('b_tache', banc_calcul(), false); $v = array('t' => microtime(true)); }
  elseif ($m === 'fonction' || $m === 'froid') { $v = awp_valeur_tenue("b_$m", $d, 'banc_calcul'); }
  else $v = array('t' => microtime(true));
  header('Cache-Control: no-store'); printf('%.2f', $v['t'] ? microtime(true) - $v['t'] : -1);
  if ($m === 'ancien' && function_exists('fastcgi_finish_request')) fastcgi_finish_request(); exit; }, 0);
