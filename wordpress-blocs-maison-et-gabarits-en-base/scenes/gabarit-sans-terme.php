<?php // piège : wp_template inséré sans terme wp_theme, puis avec
$t = get_block_file_template('twentytwentyfive//page');
$id = wp_insert_post(wp_slash(['post_type' => 'wp_template', 'post_status' => 'publish', 'post_name' => 'page', 'post_title' => 'Page', 'post_content' => $t->content . "\n<!-- wp:paragraph --><p>GABARITINSERE</p><!-- /wp:paragraph -->"]));
echo 'inséré ', $id ? 'oui' : 'non', ', source sans terme : ', get_block_template('twentytwentyfive//page')->source, "\n";
wp_set_object_terms($id, 'twentytwentyfive', 'wp_theme'); clean_post_cache($id);
echo 'source avec terme : ', get_block_template('twentytwentyfive//page')->source, "\n";
wp_delete_post($id, true);
