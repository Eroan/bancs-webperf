<?php // extension tierce simulée : un réglage qui enregistre un script de mesure
add_action('wp_ajax_banc_reglage', function(){ update_option('banc_code', wp_unslash($_POST['code'] ?? '')); wp_send_json_success(strlen(get_option('banc_code'))); });
