<?php
/* wp eval-file creer-formulaire.php <slug> : crée ou retrouve le formulaire de contact, imprime son code court. */
global $wpdb;
$s = $args[0];
wp_set_current_user( 1 );
switch ( $s ) {
	case 'contact-form-7':
		$f = WPCF7_ContactForm::find( [ 'posts_per_page' => 1 ] );
		echo $f ? $f[0]->shortcode() : 'ABSENT';
		break;
	case 'wpforms-lite':
		$id = wpforms()->obj( 'form' )->add( 'Contact', [], [ 'template' => 'simple-contact-form-template' ] );
		// l'éditeur écrit l'identifiant dans le contenu à l'enregistrement ; sans lui, l'envoi part avec id=0 et il est refusé
		$d = json_decode( get_post( $id )->post_content, true ); $d['id'] = $id;
		$wpdb->update( $wpdb->posts, [ 'post_content' => wp_json_encode( $d ) ], [ 'ID' => $id ] ); clean_post_cache( $id );
		echo '[wpforms id="' . $id . '"]';
		break;
	case 'fluentform':
		$id = $wpdb->get_var( "SELECT id FROM {$wpdb->prefix}fluentform_forms ORDER BY id LIMIT 1" );
		// notification à l'administrateur, livrée inactive avec le formulaire de démonstration
		foreach ( $wpdb->get_results( $wpdb->prepare( "SELECT id, value FROM {$wpdb->prefix}fluentform_form_meta WHERE form_id = %d AND meta_key = 'notifications'", $id ) ) as $m ) {
			$v = json_decode( $m->value, true ); $v['enabled'] = true;
			$wpdb->update( "{$wpdb->prefix}fluentform_form_meta", [ 'value' => wp_json_encode( $v ) ], [ 'id' => $m->id ] );
		}
		echo $id ? "[fluentform id=\"$id\"]" : 'ABSENT';
		break;
	case 'ninja-forms':
		$id = $wpdb->get_var( "SELECT id FROM {$wpdb->prefix}nf3_forms ORDER BY id LIMIT 1" );
		echo $id ? "[ninja_form id=$id]" : 'ABSENT';
		break;
	case 'formidable':
		( new FrmMigrate() )->upgrade(); // tables créées à la première visite de l'administration, absente ici
		$id = $wpdb->get_var( "SELECT id FROM {$wpdb->prefix}frm_forms WHERE is_template = 0 AND status = 'published' ORDER BY id LIMIT 1" );
		if ( ! $id ) {
			$id = FrmForm::create( [ 'name' => 'Contact', 'form_key' => 'contact-banc', 'status' => 'published', 'options' => [ 'ajax_submit' => 0 ] ] );
			foreach ( [ [ 'text', 'Nom' ], [ 'email', 'Adresse' ], [ 'textarea', 'Message' ] ] as $i => $c ) {
				$v = FrmFieldsHelper::setup_new_vars( $c[0], $id );
				$v['name'] = $c[1]; $v['required'] = 1; $v['field_order'] = $i + 1;
				FrmField::create( $v );
			}
		}
		echo "[formidable id=\"$id\"]";
		break;
	case 'forminator':
		$t  = new Forminator_Template_Contact_Form();
		$id = Forminator_API::add_form( 'Contact', $t->fields(), array_merge( $t->settings(), [ 'formName' => 'Contact' ] ) );
		echo is_wp_error( $id ) ? $id->get_error_message() : "[forminator_form id=\"$id\"]";
		break;
	case 'sureforms':
		$p  = get_posts( [ 'post_type' => 'sureforms_form', 'numberposts' => 1, 'post_status' => 'publish' ] );
		$id = $p ? $p[0]->ID : 0;
		if ( ! $id ) {
			$r  = ( new \SRFM\Inc\Abilities\Forms\Create_Form() )->execute( [ 'formTitle' => 'Contact', 'formStatus' => 'publish', 'formFields' => [ [ 'label' => 'Nom', 'fieldType' => 'input', 'required' => true ], [ 'label' => 'Adresse', 'fieldType' => 'email', 'required' => true ], [ 'label' => 'Message', 'fieldType' => 'textarea', 'required' => true ] ] ] );
			$id = is_wp_error( $r ) ? 0 : $r['form_id'];
		}
		echo $id ? "[sureforms id='$id']" : 'ABSENT';
		break;
}
