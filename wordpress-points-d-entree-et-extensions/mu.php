<?php /* même réponse (une option lue en base) par cinq points d'entrée */
function banc_reponse() { return array('v' => get_option('banc_valeur')); }
add_action('wp_ajax_nopriv_banc', function () { wp_send_json(banc_reponse()); });
add_action('rest_api_init', function () { register_rest_route('banc/v1', '/valeur', array('methods' => 'GET', 'callback' => 'banc_reponse', 'permission_callback' => '__return_true')); });
add_action('template_redirect', function () { if (isset($_GET['banc'])) wp_send_json(banc_reponse()); });
/* extensions fabriquées, chargées à la place de WP_PLUGIN_DIR : ?ext=<genre>-<nombre> */
if (isset($_GET['ext']) && preg_match('/^(vide|crochets|options|classes)-(\d+)$/', $_GET['ext'], $m)) for ($i = 1; $i <= (int) $m[2]; $i++) require "/var/www/html/fausses/$m[1]/ext$i/ext$i.php";
