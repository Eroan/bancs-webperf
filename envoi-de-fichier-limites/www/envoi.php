<?php
header('Content-Type: text/plain');
$e = $_FILES['f']['error'] ?? 'aucun fichier';
echo "champs POST : ", count($_POST), " ; fichier : ", is_int($e) ? "code $e" : $e, " ; Content-Length : ", $_SERVER['CONTENT_LENGTH'];
