<?php
// Profil par échantillonnage d'une requête sur demande ; chargé par auto_prepend_file du pool.
if (extension_loaded('excimer') && hash_equals('CLE_A_CHANGER', (string) ($_COOKIE['profil'] ?? ''))) {
    $profileur = new ExcimerProfiler();
    $profileur->setPeriod(0.001);            // une prise par milliseconde
    $profileur->setEventType(EXCIMER_REAL);  // temps écoulé, attentes comprises ; EXCIMER_CPU pour le calcul seul
    $profileur->start();
    register_shutdown_function(static function () use ($profileur) {
        $profileur->stop();
        file_put_contents('/var/tmp/profils/' . date('Ymd-His') . '-' . getmypid() . '.speedscope.json', json_encode($profileur->getLog()->getSpeedscopeData()));
    });
}
