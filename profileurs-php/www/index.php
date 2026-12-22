<?php
// Une fonction rapide appelée souvent, une lente appelée une fois, une attente sans calcul.
function petite(int $n): int { return $n * 2; }
function calcule(): int { $s = 0; for ($i = 0; $i < 200000; $i++) $s += petite($i); return $s; }
function attend(): void { usleep(300000); }
calcule(); attend(); echo 'ok';
