<?php
// mu-plugin d'essai : tout wp_mail() part vers Mailpit, sauf en production.
// À n'installer que sur une copie : ce fichier détourne tous les courriels du site.
if ( 'production' !== wp_get_environment_type() ) {
	add_action( 'phpmailer_init', function ( $phpmailer ) {
		$phpmailer->isSMTP();
		$phpmailer->Host        = defined( 'MAILPIT_HOTE' ) ? MAILPIT_HOTE : '127.0.0.1';
		$phpmailer->Port        = 1025;
		$phpmailer->SMTPAuth    = false;
		$phpmailer->SMTPSecure  = '';
		$phpmailer->SMTPAutoTLS = false;
	}, 1000 );
}
