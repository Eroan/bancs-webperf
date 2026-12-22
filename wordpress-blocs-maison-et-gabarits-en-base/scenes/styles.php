<?php // styles globaux de l'utilisateur
wp_set_current_user(1); kses_remove_filters();
$id = WP_Theme_JSON_Resolver::get_user_global_styles_post_id();
$r = new WP_REST_Request('POST', "/wp/v2/global-styles/$id"); $r->set_param('styles', ['color' => ['background' => '#fedcba']]); $r->set_param('settings', new stdClass());
$x = rest_do_request($r); echo 'POST ', $x->get_status(), ' ', get_post($id)->post_name, ' ', get_post($id)->post_content, "\n";
