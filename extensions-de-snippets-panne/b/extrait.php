<?php
// Crée un extrait actif par les classes de l'extension, comme son écran d'administration : wp eval-file extrait.php <extension> <sain|front|etat|autonome>
[ $ext, $geste ] = $args;
$codes = [
	'sain'  => "add_action( 'wp_footer', function () { echo '<!-- TEMOIN-EXTRAIT -->'; } );",
	'front' => "add_action( 'wp_head', function () { fonction_absente_du_banc(); } );",
];
$code = $codes[ $geste ] ?? '';
switch ( $ext ) {
	case 'insert-headers-and-footers':
		if ( 'etat' === $geste ) {
			foreach ( get_posts( [ 'post_type' => 'wpcode', 'post_status' => 'any', 'numberposts' => -1 ] ) as $p ) { echo "$p->post_title=$p->post_status "; }
			break;
		}
		$s = new WPCode_Snippet( [ 'title' => $geste, 'code' => $code, 'code_type' => 'php', 'location' => 'everywhere', 'auto_insert' => 1, 'active' => true ] );
		echo 'extrait ', $s->save(), ' enregistré';
		break;
	case 'code-snippets':
		if ( 'etat' === $geste ) {
			foreach ( Code_Snippets\get_snippets() as $s ) { echo $s->name, '=', $s->active ? 'actif' : 'inactif', ' '; }
			break;
		}
		$s = Code_Snippets\save_snippet( new Code_Snippets\Model\Snippet( [ 'name' => $geste, 'code' => $code, 'scope' => 'global', 'active' => true ] ) );
		echo 'extrait ', $s ? $s->id : 'refusé', ' enregistré, ', $s && $s->active ? 'actif' : 'inactif';
		break;
	case 'easy-code-manager':
		$h = 'FluentSnippets\\App\\Helpers\\Helper';
		if ( 'etat' === $geste ) {
			$c = $h::getIndexedConfig( false );
			echo 'publiés : ', implode( ', ', array_keys( $c['published'] ?? [] ) ), ' ; mis en quarantaine : ', implode( ', ', array_keys( $c['error_files'] ?? [] ) );
			break;
		}
		if ( 'autonome' === $geste ) {
			$c = $h::getIndexedConfig( false ); $c['error_files'] = []; $h::saveIndexedConfig( $c );
			echo is_wp_error( $r = $h::enableStandAlone() ) ? $r->get_error_message() : 'mode autonome activé, quarantaine vidée';
			break;
		}
		$r = ( new FluentSnippets\App\Model\Snippet() )->createSnippet( "<?php\n" . $code, [ 'name' => $geste, 'type' => 'PHP', 'status' => 'published', 'run_at' => 'all' ] );
		$h::cacheSnippetIndex();
		echo 'extrait ', is_wp_error( $r ) ? $r->get_error_message() : $r, ' enregistré';
		break;
}
echo "\n";
