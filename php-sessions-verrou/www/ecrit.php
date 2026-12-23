<?php
if (isset($_GET['lire'])) { session_start(['read_and_close' => true]); ksort($_SESSION); echo implode('+', array_keys($_SESSION)) ?: 'vide'; exit; }
if (isset($_GET['vide'])) { session_start(); $_SESSION = []; echo 'ok'; exit; }
session_start(); $_SESSION[$_GET['k']] = 1; usleep(200000); echo 'ok';
