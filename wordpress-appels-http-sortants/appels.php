<?php
/* wp eval-file appels.php <étiquette de délai> <longs|courts> : une ligne « délai, cas, ms, résultat » par appel */
use WpOrg\Requests\Requests;
[$d, $quoi] = $args; $o = array('sslverify' => false);
$t = function ($cas, $f, $n = 15) use ($d) { for ($i = 0; $i < $n; $i++) { $a = hrtime(true); $r = $f(); $ms = (hrtime(true) - $a) / 1e6;
  $res = is_wp_error($r) ? $r->get_error_message() : (is_array($r) && isset($r['response']['code']) ? $r['response']['code'] : (is_scalar($r) ? $r : 'vide')); printf("%s\t%s\t%.3f\t%s\n", $d, $cas, $ms, str_replace(array("\t", "\n"), ' ', (string) $res)); } };
if ($quoi === 'courts') {
  $t('HTTP, un appel', fn() => wp_remote_get('http://banc-api/', $o)); $t('HTTPS, un appel', fn() => wp_remote_get('https://banc-api/', $o));
  $t('HTTPS, cinq appels à la suite', function () use ($o) { $n = 0; for ($i = 0; $i < 5; $i++) $n += (int) (wp_remote_retrieve_response_code(wp_remote_get("https://banc-api/?$i", $o)) === 200); return $n; });
  $t('HTTPS, cinq appels en parallèle', function () { $q = array(); for ($i = 0; $i < 5; $i++) $q[] = array('url' => "https://banc-api/?$i"); $n = 0; $h = new WpOrg\Requests\Hooks(); $h->register('curl.before_multi_add', function (&$c) { curl_setopt($c, CURLOPT_SSL_VERIFYPEER, false); curl_setopt($c, CURLOPT_SSL_VERIFYHOST, 0); }); /* `verify` n'est pas lu par request_multiple() */
    foreach (Requests::request_multiple($q, array('hooks' => $h)) as $r) $n += (int) ($r instanceof WpOrg\Requests\Response && $r->status_code === 200); return $n; });
  set_transient('banc', array('ok' => true), 600); $t('transient lu en base', function () { wp_cache_flush(); return get_transient('banc') ? 1 : 0; });
} else {
  $l = 'http://banc-api/lent?ms=3000';
  $t('réponse en 3 s, réglages d\'usine', fn() => wp_remote_get($l), 3);
  $t('réponse en 3 s, blocking => false', fn() => wp_remote_get($l, array('blocking' => false)), 3);
  $t('réponse en 3 s, blocking => false, timeout => 0.01', fn() => wp_remote_get($l, array('blocking' => false, 'timeout' => 0.01)), 3);
  $t('réponse en 3 s, timeout => 0.5', fn() => wp_remote_get($l, array('timeout' => 0.5)), 3);
  $t('serveur qui accepte et ne répond pas, réglages d\'usine', fn() => wp_remote_get('http://banc-muet/'), 3);
  $t('serveur qui accepte et ne répond pas, timeout => 2', fn() => wp_remote_get('http://banc-muet/', array('timeout' => 2)), 3);
  $t('connexion sans réponse, réglages d\'usine', fn() => wp_remote_get('http://banc-trou/'), 3);
  $t('connexion refusée', fn() => wp_remote_get('http://banc-api:81/'), 3);
  $t('nom inconnu', fn() => wp_remote_get('http://inconnu.example.test/'), 3);
}
