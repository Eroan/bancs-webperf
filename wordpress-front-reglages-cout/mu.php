<?php // Banc seulement : variante et thème lus dans le nom d'hôte (<variante>-<thème>.banc.test), jQuery demandé dans l'en-tête comme le font beaucoup d'extensions.
define( 'BANC_V', preg_match( '/^([a-z]+)-(classique|blocs)\\./', $_SERVER['HTTP_HOST'] ?? '', $m ) ? $m[1] : 'defaut' );
$t = 'blocs' === ( $m[2] ?? '' ) ? 'twentytwentyfive' : 'twentytwentyone';
add_filter( 'pre_option_template', fn() => $t ); add_filter( 'pre_option_stylesheet', fn() => $t );
add_action( 'wp_enqueue_scripts', fn() => wp_enqueue_script( 'jquery' ) );
$v = fn( ...$x ) => in_array( BANC_V, array( ...$x, 'tout' ), true );
if ( $v( 'emojis' ) ) { remove_action( 'wp_head', 'print_emoji_detection_script', 7 ); remove_action( 'wp_enqueue_scripts', 'wp_enqueue_emoji_styles' ); remove_action( 'wp_print_styles', 'print_emoji_styles' ); }
if ( $v( 'globaux' ) ) { remove_action( 'wp_enqueue_scripts', 'wp_enqueue_global_styles' ); remove_action( 'wp_footer', 'wp_enqueue_global_styles', 1 ); }
if ( $v( 'anciens' ) ) { add_action( 'wp_enqueue_scripts', function () { wp_dequeue_style( 'classic-theme-styles' ); wp_deregister_style( 'classic-theme-styles' ); }, PHP_INT_MAX ); }
if ( $v( 'migrate' ) ) { add_action( 'wp_default_scripts', function ( $s ) { if ( ! is_admin() && isset( $s->registered['jquery'] ) ) { $s->registered['jquery']->deps = array_diff( $s->registered['jquery']->deps, array( 'jquery-migrate' ) ); } } ); }
if ( $v( 'reponse' ) ) { add_action( 'wp_enqueue_scripts', function () { wp_dequeue_script( 'comment-reply' ); wp_deregister_script( 'comment-reply' ); }, PHP_INT_MAX ); }
if ( $v( 'liens' ) ) { add_filter( 'feed_links_show_comments_feed', '__return_false' ); remove_action( 'wp_head', 'feed_links_extra', 3 ); remove_action( 'wp_head', 'wp_shortlink_wp_head', 10 ); remove_action( 'wp_head', 'rsd_link' ); remove_action( 'wp_head', 'wp_generator' ); }
if ( 'fichiers' === BANC_V ) { add_filter( 'styles_inline_size_limit', '__return_zero' ); }
if ( 'entieres' === BANC_V ) { add_filter( 'should_load_separate_core_block_assets', '__return_false', PHP_INT_MAX ); add_filter( 'should_load_block_assets_on_demand', '__return_false', PHP_INT_MAX ); }
