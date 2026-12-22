<?php
/* Plugin Name: Blocs du banc
 * Version: 1.0 */
add_action('init', function () {
    register_block_type(__DIR__ . '/dynamique');
    register_block_type(__DIR__ . '/carte');
    register_block_type('banc/php-seul', [
        'title'           => 'Horaires',
        'category'        => 'widgets',
        'attributes'      => ['titre' => ['type' => 'string', 'default' => 'Horaires', 'label' => 'Titre']],
        'supports'        => ['autoRegister' => true],
        'render_callback' => fn($a) => sprintf('<p %s>PHPSEUL %s</p>', get_block_wrapper_attributes(), esc_html($a['titre'])),
    ]);
});
add_action('acf/init', function () {
    acf_add_local_field_group(['key' => 'group_banc', 'title' => 'Carte',
        'fields' => [['key' => 'field_banc_texte', 'name' => 'texte', 'label' => 'Texte', 'type' => 'text']],
        'location' => [[['param' => 'block', 'operator' => '==', 'value' => 'acf/carte']]]]);
});
