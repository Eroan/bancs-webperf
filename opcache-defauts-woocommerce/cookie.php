<?php /* wp eval-file : cookies d'administration du site du banc */
$e = time() + 86400; $t = WP_Session_Tokens::get_instance( 1 )->create( $e );
echo AUTH_COOKIE, '=', rawurlencode( wp_generate_auth_cookie( 1, $e, 'auth', $t ) ), '; ', LOGGED_IN_COOKIE, '=', rawurlencode( wp_generate_auth_cookie( 1, $e, 'logged_in', $t ) );
