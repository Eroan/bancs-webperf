<?php
// Page Elementor à deux conteneurs, enregistrée par l'API de documents d'Elementor (identifiants, CSS générés à l'enregistrement).
wp_set_current_user( 1 );
$id = wp_insert_post( [ 'post_title' => 'elementor', 'post_name' => 'page-elementor', 'post_type' => 'page', 'post_status' => 'publish' ] );
$doc = \Elementor\Plugin::$instance->documents->get( $id );
$w = fn( $t, $s ) => [ 'id' => substr( md5( $t ), 0, 7 ), 'elType' => 'widget', 'widgetType' => $t, 'settings' => $s, 'elements' => [] ];
$ok = $doc->save( [ 'elements' => [ [ 'id' => 'abc1234', 'elType' => 'container', 'settings' => [ 'padding' => [ 'unit' => 'px', 'top' => '40', 'right' => '40', 'bottom' => '40', 'left' => '40', 'isLinked' => true ] ], 'elements' => [
	$w( 'heading', [ 'title' => 'Titre Elementor' ] ), $w( 'text-editor', [ 'editor' => '<p>Texte.</p>' ] ), $w( 'button', [ 'text' => 'Bouton' ] ) ] ] ], 'settings' => [ 'post_status' => 'publish' ] ] );
update_post_meta( $id, '_elementor_edit_mode', 'builder' );
echo $ok && strlen( get_post_meta( $id, '_elementor_data', true ) ) > 100 ? "ELEMENTOR OK $id\n" : "ELEMENTOR KO\n";
