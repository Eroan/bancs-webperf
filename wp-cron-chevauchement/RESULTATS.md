# Résultats : deux déclenchements du cron de WordPress qui se chevauchent

Fichier produit par `synthese.py`. WordPress 7.2 ; WP-CLI 2.12.0 ; WP-CLI 3.0.1 ; PHP 8.4.28.

Six tâches de 0,7 s en retard ; second déclenchement une seconde après le premier (2,2 s pour « verrou expiré », où le verrou dure 1 s au lieu de 60).

| Déclenchement | Tours | Tâches prévues | Tâches jouées au moins une fois | Exécutions | Jouées deux fois | Processus par tour |
|---|---|---|---|---|---|---|
| WP-CLI 2 seul | 5 | 30 | 30 | 30 | 0 | 1 |
| wp-cron.php deux fois | 5 | 30 | 30 | 30 | 0 | 1 |
| WP-CLI 2 deux fois | 5 | 30 | 30 | 50 | 20 | 2 |
| WP-CLI 3 deux fois | 5 | 30 | 30 | 30 | 0 | 1 |
| WP-CLI 2 puis wp-cron.php | 5 | 30 | 30 | 51 | 21 | 2 |
| wp-cron.php puis WP-CLI 2 | 5 | 30 | 30 | 50 | 20 | 2 |
| WP-CLI 3 puis wp-cron.php | 5 | 30 | 30 | 30 | 0 | 1 |
| wp-cron.php puis WP-CLI 3 | 5 | 30 | 30 | 30 | 0 | 1 |
| WP-CLI 2 deux fois avec flock | 5 | 30 | 30 | 30 | 0 | 1 |
| wp-cron.php deux fois, verrou expiré | 5 | 30 | 30 | 30 | 0 | 2 |
| WP-CLI 3 deux fois, verrou expiré | 5 | 30 | 30 | 40 | 10 | 2 |
| WP-CLI 3 deux fois avec flock, verrou expiré | 5 | 30 | 30 | 30 | 0 | 1 |
