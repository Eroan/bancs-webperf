<?php
// Extension obligatoire du banc : état choisi par l'option banc_etat ou le paramètre banc, sans effet hors du banc.
if (get_option('banc_etat', '') === 'filtres') {
    add_filter('wc_stripe_load_scripts_on_product_page_when_prbs_disabled', '__return_false');
    add_filter('wc_stripe_load_scripts_on_cart_page_when_prbs_disabled', '__return_false');
}
$banc = $_GET['banc'] ?? '';
if ($banc === 'css') {
    add_action('wp_head', function () { echo '<style>.woocommerce-product-gallery{opacity:1!important}</style>'; });
} elseif ($banc === 'sans-opacite') {
    add_action('template_redirect', function () {
        ob_start(function ($h) { return preg_replace('/ style="opacity: 0;[^"]*"/', '', $h, 1); });
    });
}
if ($banc === 'css2') {
    add_action('wp_head', function () { echo '<style>.woocommerce-product-gallery{opacity:1!important}.woocommerce-product-gallery>.woocommerce-product-gallery__wrapper>.woocommerce-product-gallery__image~.woocommerce-product-gallery__image{display:none}</style>'; });
} elseif ($banc === 'priorite') { // l'image reçoit d'abord loading=lazy, comme le ferait un thème ; le filtre publié doit l'emporter
    add_filter('woocommerce_gallery_image_html_attachment_image_params', function ($a) { return ['loading' => 'lazy'] + $a; }, 5);
    add_filter('woocommerce_gallery_image_html_attachment_image_params', function ($attrs, $id, $taille, $principale) {
        if ($principale) { $attrs['fetchpriority'] = 'high'; $attrs['loading'] = 'eager'; }
        return $attrs;
    }, 10, 4);
} elseif ($banc === 'sans-options') {
    add_action('after_setup_theme', function () {
        remove_theme_support('wc-product-gallery-zoom');
        remove_theme_support('wc-product-gallery-slider');
        remove_theme_support('wc-product-gallery-lightbox');
    }, 100);
}
