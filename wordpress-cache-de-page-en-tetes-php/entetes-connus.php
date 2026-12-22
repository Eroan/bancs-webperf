<?php
// Banc : déclare l'en-tête maison à WP Super Cache.
add_filter('wpsc_known_headers', fn($h) => array_merge($h, ['X-Banc-Php']));
