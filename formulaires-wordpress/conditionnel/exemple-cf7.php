<?php
/* mu-plugin : Contact Form 7 et ses captchas seulement sur les pages qui portent un formulaire. */
function exemple_page_avec_formulaire_cf7(): bool {
	if ( ! is_singular() ) return false;
	$p = get_queried_object();
	return has_shortcode( $p->post_content, 'contact-form-7' ) || has_block( 'contact-form-7/contact-form-selector', $p );
}
add_action( 'wp_enqueue_scripts', function () {
	if ( exemple_page_avec_formulaire_cf7() ) return;
	add_filter( 'wpcf7_load_js', '__return_false' );
	add_filter( 'wpcf7_load_css', '__return_false' );
	remove_action( 'wp_enqueue_scripts', 'wpcf7_recaptcha_enqueue_scripts', 20 );
	remove_action( 'wp_enqueue_scripts', 'wpcf7_turnstile_enqueue_scripts', 10 );
}, 0 ); // avant les priorités 10 et 20 de l'extension
