<?php // Banc seulement : langue et format de traduction choisis par variable d'environnement, connexion par en-tête, mesures en fin de page.
add_filter( 'pre_wp_mail', '__return_true' );
add_filter( 'pre_option_WPLANG', fn() => getenv( 'BANC_LANGUE' ) ?: '' );
if ( getenv( 'BANC_FORMAT' ) ) { add_filter( 'translation_file_format', fn() => getenv( 'BANC_FORMAT' ) ); }
if ( isset( $_SERVER['HTTP_X_BANC'] ) ) {
	function auth_redirect() { if ( ! (int) $_SERVER['HTTP_X_BANC'] ) { status_header( 403 ); exit; } }
	add_filter( 'determine_current_user', fn( $u ) => (int) $_SERVER['HTTP_X_BANC'] ?: $u, 99 );
	add_action( 'shutdown', function () {
		$f = get_included_files(); $m = array_filter( $f, fn( $x ) => str_ends_with( $x, '.l10n.php' ) );
		printf( "\n<!-- banc %.2f ms %.2f mo %d fichiers %d l10n -->", ( microtime( true ) - $_SERVER['REQUEST_TIME_FLOAT'] ) * 1000, memory_get_peak_usage() / 1048576, count( $f ), count( $m ) );
	}, 9999 );
}
if ( isset( $_GET['etat'] ) ) {
	$s = opcache_get_status( true ); $l = 0; $n = 0;
	foreach ( $s['scripts'] as $f => $x ) { if ( str_ends_with( $f, '.l10n.php' ) ) { $n++; $l += $x['memory_consumption']; } }
	$i = $s['interned_strings_usage'];
	echo json_encode( array( 'langue' => get_locale(), 'memoire' => $s['memory_usage']['used_memory'], 'tampon' => $i['buffer_size'], 'chaines' => $i['used_memory'], 'libre' => $i['free_memory'], 'scripts' => $s['opcache_statistics']['num_cached_scripts'], 'l10n' => $n, 'memoire_l10n' => $l ) );
	exit;
}
