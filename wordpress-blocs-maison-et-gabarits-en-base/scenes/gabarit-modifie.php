<?php // modification par l'API, comme l'éditeur du site
wp_set_current_user(1); kses_remove_filters();
$t = get_block_template('twentytwentyfive//page');
$r = new WP_REST_Request('PUT', '/wp/v2/templates/twentytwentyfive//page');
$r->set_param('content', $t->content . "\n<!-- wp:paragraph --><p>GABARITBASE</p><!-- /wp:paragraph -->");
$x = rest_do_request($r); echo 'PUT ', $x->get_status(), ' source ', $x->get_data()['source'] ?? '', ' wp_id ', $x->get_data()['wp_id'] ?? '', "\n";
