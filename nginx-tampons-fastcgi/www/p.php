<?php // p.php?ko=<taille> : une page toute faite, envoyée comme le ferait un gabarit
header('Content-Type: text/html; charset=utf-8'); foreach (str_split(file_get_contents('/www/c/' . (int) $_GET['ko'] . '.html'), 8192) as $m) echo $m;
