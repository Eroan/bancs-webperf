<?php // retour au fichier du thème : même appel que « Réinitialiser »
wp_set_current_user(1);
$r = new WP_REST_Request('DELETE', '/wp/v2/templates/twentytwentyfive//page'); $r->set_param('force', true);
$x = rest_do_request($r); echo 'DELETE ', $x->get_status(), "\n";
$x = rest_do_request($r); echo 'DELETE sur un gabarit de fichier : ', $x->get_status(), ' ', $x->get_data()['code'] ?? '', "\n";
