<?php
/* wp eval-file configurer.php <extension> : seconde langue (français), traductions du banc, sélecteur de langue. */
$ext = $args[0]; $accueil = (int) get_option( 'page_on_front' );
$fr = [ 'Our agency makes websites faster.' => 'Notre agence accélère les sites.', 'Read our latest articles below.' => 'Lisez nos derniers articles ci-dessous.' ];
$trad = function ( $t ) use ( $fr ) { $t = strtr( $t, $fr ); return preg_replace( '/Article (\d+), paragraph (\d+): a sentence written for the bench\./', 'Article $1, paragraphe $2 : une phrase écrite pour le banc.', $t ); };
if ( $ext === 'polylang' ) {
	foreach ( [ [ 'English', 'en', 'en_US', 'us' ], [ 'Français', 'fr', 'fr_FR', 'fr' ] ] as $i => [ $n, $s, $l, $f ] ) {
		$r = PLL()->model->languages->add( [ 'name' => $n, 'slug' => $s, 'locale' => $l, 'rtl' => 0, 'flag' => $f, 'term_group' => $i, 'no_default_cat' => false ] );
		if ( is_wp_error( $r ) ) echo $r->get_error_message(), "\n";
	}
	PLL()->model->clean_languages_cache();
	$carte = [];
	foreach ( get_posts( [ 'post_type' => [ 'page', 'post' ], 'numberposts' => -1, 'lang' => '' ] ) as $p ) {
		pll_set_post_language( $p->ID, 'en' );
		$id = wp_insert_post( wp_slash( [ 'post_type' => $p->post_type, 'post_status' => 'publish', 'post_title' => $p->post_title . ' (fr)', 'post_name' => $p->post_name . '-fr', 'post_content' => $trad( $p->post_content ) ] ) );
		pll_set_post_language( $id, 'fr' ); pll_save_post_translations( [ 'en' => $p->ID, 'fr' => $id ] ); $carte[ $p->ID ] = $id;
	}
	$menus = [];
	foreach ( [ 'en' => $accueil, 'fr' => $carte[ $accueil ] ] as $l => $id ) {
		$m = $l === 'en' ? wp_get_nav_menu_object( 'Main' )->term_id : wp_create_nav_menu( 'Principal' );
		if ( $l === 'fr' ) wp_update_nav_menu_item( $m, 0, [ 'menu-item-object' => 'page', 'menu-item-object-id' => $id, 'menu-item-type' => 'post_type', 'menu-item-status' => 'publish' ] );
		$e = wp_update_nav_menu_item( $m, 0, [ 'menu-item-title' => 'Languages', 'menu-item-url' => '#pll_switcher', 'menu-item-status' => 'publish' ] );
		update_post_meta( $e, '_pll_menu_item', [ 'hide_if_no_translation' => 0, 'hide_current' => 0, 'force_home' => 0, 'show_flags' => 1, 'show_names' => 1, 'dropdown' => 0 ] );
		$menus[ $l ] = $m;
	}
	PLL()->options->set( 'nav_menus', [ get_stylesheet() => [ 'primary' => $menus ] ] ); PLL()->options->save();
	flush_rewrite_rules();
} elseif ( $ext === 'translatepress-multilingual' ) {
	$s = get_option( 'trp_settings' );
	$s['translation-languages'] = $s['publish-languages'] = [ 'en_US', 'fr_FR' ]; $s['default-language'] = 'en_US'; $s['url-slugs'] = [ 'en_US' => 'en', 'fr_FR' => 'fr' ];
	$c = TRP_Translate_Press::get_trp_instance()->get_component( 'settings' );
	update_option( 'trp_settings', $c->sanitize_settings( $s ) ); flush_rewrite_rules();
} elseif ( $ext === 'trp-traduire' ) {
	/* après une première visite en français : les chaînes sont dans le dictionnaire, on y écrit la traduction */
	global $wpdb; $t = $wpdb->prefix . 'trp_dictionary_en_us_fr_fr'; $n = 0;
	foreach ( $wpdb->get_results( "SELECT id, original FROM $t" ) as $l ) { $x = $trad( $l->original ); if ( $x !== $l->original ) $n += $wpdb->update( $t, [ 'translated' => $x, 'status' => 2 ], [ 'id' => $l->id ] ); }
	echo "chaînes au dictionnaire : ", $wpdb->get_var( "SELECT COUNT(*) FROM $t" ), ", traduites : $n\n";
} elseif ( $ext === 'gtranslate' ) {
	$o = get_option( 'GTranslate' ) ?: []; GTranslate::load_defaults( $o ); echo json_encode( array_intersect_key( $o, array_flip( [ 'widget_look', 'floating_language_selector', 'default_language', 'pro_version', 'enterprise_version', 'native_language_names', 'enable_cdn' ] ) ) ), "\n";
	$o['floating_language_selector'] = 'bottom_right'; update_option( 'GTranslate', $o );
}
