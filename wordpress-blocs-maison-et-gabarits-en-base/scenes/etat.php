<?php // état d'un gabarit et des styles en base
$t = get_block_template('twentytwentyfive//page');
$n = fn($type) => count(get_posts(['post_type' => $type, 'post_status' => 'any', 'numberposts' => -1]));
printf("thème %s | gabarit page : source %s, fichier du thème %s | wp_template %d, wp_template_part %d, wp_global_styles %d\n",
    get_stylesheet(), $t->source ?? 'absent', var_export($t->has_theme_file ?? null, true), $n('wp_template'), $n('wp_template_part'), $n('wp_global_styles'));
