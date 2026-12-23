<?php /* chaque page dit quel processus la sert et combien de requêtes il a déjà servies */
add_action('send_headers', function () { static $x; header('X-Pid: ' . getmypid()); header('X-Ms: ' . round((microtime(true) - $_SERVER['REQUEST_TIME_FLOAT']) * 1000, 2)); });
if (isset($_GET['lent'])) usleep(500000);
