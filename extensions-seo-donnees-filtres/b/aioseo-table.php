<?php
// Écriture par le modèle de l'extension (table {préfixe}aioseo_posts) : un tableau partiel suffit-il ?
$classe = 'AIOSEO\\Plugin\\Common\\Models\\Post';
$classe::savePost( (int) $args[0], [ 'title' => 'Titre par table', 'description' => 'Description par table', 'canonicalUrl' => 'https://example.org/canonique/', 'canonical_url' => 'https://example.org/canonique/' ] );
$classe::savePost( (int) $args[1], [ 'default' => false, 'noindex' => true, 'robots_default' => false, 'robots_noindex' => true ] );
echo wp_json_encode( $GLOBALS['wpdb']->get_results( "select post_id,title,description,canonical_url,robots_default,robots_noindex from {$GLOBALS['wpdb']->prefix}aioseo_posts order by post_id" ), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ), "\n";
