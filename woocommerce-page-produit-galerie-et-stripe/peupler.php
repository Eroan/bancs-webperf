<?php
// Peuple la boutique du banc (wp eval-file) : réglages, quatre images synthétiques, un produit, clés Stripe factices.
WC_Install::install();
update_option('woocommerce_coming_soon', 'no');
update_option('woocommerce_currency', 'EUR');
update_option('woocommerce_default_country', 'FR');
require_once ABSPATH . 'wp-admin/includes/image.php';
$ids = [];
for ($n = 0; $n < 4; $n++) {
    $w = 1600;
    $im = imagecreatetruecolor($w, $w);
    mt_srand(7 + $n);
    for ($i = 0; $i < 2600; $i++) {
        imagefilledellipse($im, mt_rand(0, $w), mt_rand(0, $w), mt_rand(10, 160), mt_rand(10, 160), imagecolorallocate($im, mt_rand(0, 255), mt_rand(0, 255), mt_rand(0, 255)));
    }
    $f = wp_upload_dir()['path'] . "/banc-$n.jpg";
    imagejpeg($im, $f, 82);
    $id = wp_insert_attachment(['post_mime_type' => 'image/jpeg', 'post_title' => "banc $n", 'post_status' => 'inherit'], $f);
    wp_update_attachment_metadata($id, wp_generate_attachment_metadata($id, $f));
    $ids[] = $id;
}
$p = new WC_Product_Simple();
$p->set_name('Produit du banc');
$p->set_slug('produit-du-banc');
$p->set_regular_price('25');
$p->set_status('publish');
$p->set_image_id($ids[0]);
$p->set_gallery_image_ids(array_slice($ids, 1));
$id = $p->save();
wp_update_post(['ID' => wc_get_page_id('cart'), 'post_content' => '[woocommerce_cart]']);
wp_update_post(['ID' => wc_get_page_id('checkout'), 'post_content' => '[woocommerce_checkout]']);
update_option('woocommerce_stripe_settings', [
    'enabled' => 'yes', 'testmode' => 'yes', 'capture' => 'yes', 'express_checkout' => 'yes',
    'test_publishable_key' => 'pk_test_banc', 'test_secret_key' => 'sk_test_banc', 'test_webhook_secret' => 'whsec_banc',
    'upe_checkout_experience_enabled' => 'yes', 'upe_checkout_experience_accepted_payments' => ['card'],
]);
echo "produit $id\n";
