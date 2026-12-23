<?php /* page d'accueil qui interroge un service muet à chaque affichage, ou en gardant l'échec cinq minutes */
add_action('template_redirect', function () { $m = $_GET['m'] ?? ''; if (!$m) return; $v = $m === 'echec-garde' ? get_transient('banc_avis') : false;
  if ($v === false) { $r = wp_remote_get('http://banc-muet/'); $v = is_wp_error($r) ? 'indisponible' : 'ok'; if ($m === 'echec-garde') set_transient('banc_avis', $v, 300); } echo $v; exit; });
