<?php
// Banc : en-têtes, redirection et instant de génération posés en PHP.
add_action('send_headers', function () {
    header('X-Banc-Php: present');
    header('Cache-Control: ' . (is_file(__DIR__ . '/max-age-0') ? 'max-age=0, no-transform' : 'no-transform'));
});
add_action('template_redirect', function () {
    if (isset($_COOKIE['banc_redirige']) && !str_contains($_SERVER['REQUEST_URI'], 'redirige')) {
        wp_redirect(home_url('/redirige/'), 302);
        exit;
    }
});
add_action('wp_footer', function () {
    echo "\n<!-- genere:" . number_format(microtime(true), 6, '.', '') . " -->\n";
}, 999);

// Feuille d'essai, avec ou sans donnée « path », retirée ou non par un filtre de thème.
add_action('wp_enqueue_scripts', function () {
    if (!isset($_GET['feuille'])) {
        return;
    }
    wp_enqueue_style('banc-feuille', content_url('mu-plugins/feuille.css'), [], '1');
    if ($_GET['feuille'] === 'path') {
        wp_style_add_data('banc-feuille', 'path', WPMU_PLUGIN_DIR . '/feuille.css');
    }
});
if (isset($_GET['retire'])) {
    add_filter('style_loader_src', fn($s, $h) => $h === 'banc-feuille' ? false : $s, 10, 2);
}
add_filter('style_loader_src', function ($s, $h) {
    if ($h === 'banc-feuille') {
        $GLOBALS['banc_src'] = 1;
    }
    return $s;
}, 99, 2);
add_filter('style_loader_tag', function ($t, $h) {
    if ($h === 'banc-feuille') {
        $GLOBALS['banc_tag'] = 1;
    }
    return $t;
}, 99, 2);
add_action('wp_footer', function () {
    if (isset($_GET['feuille'])) {
        echo '<!-- filtres src:' . (int) isset($GLOBALS['banc_src']) . ' tag:' . (int) isset($GLOBALS['banc_tag']) . ' -->';
    }
}, 998);
