# Protocole : deux déclenchements du cron de WordPress qui se chevauchent

## Question

Une tâche longue fait déborder un passage du cron sur le suivant. Les tâches encore en attente sont-elles jouées deux fois, selon que le cron du serveur appelle `wp-cron.php` ou `wp cron event run --due-now` ?

## Montage

- WordPress 7.2 sans extension, cron déclenché par les visites coupé (`DISABLE_WP_CRON`), événements du cœur retirés.
- Six tâches uniques en retard, 0,7 s d'attente chacune ; chaque exécution écrit son numéro et son processus.
- Premier déclenchement, puis un second une seconde après, dans le même conteneur : `php wp-cron.php` ou WP-CLI (2.12 et 3.0), seuls, mêlés, ou sous `flock -n`.
- Passage plus long que le verrou : `WP_CRON_LOCK_TIMEOUT` ramené de 60 s à 1 s, second déclenchement après 2,2 s.

## Attendus écrits avant la série

`wp-cron.php` pose un verrou (`doing_cron`, 60 s) : aucun doublon. WP-CLI : doublons s'il ne lit pas le verrou, aucun sous `flock`. Verrou expiré : `wp-cron.php` relit le verrou après chaque tâche et s'arrête, WP-CLI 3 non d'après son code.
Témoin : WP-CLI seul, six tâches, six exécutions, un processus.

## Limites

Action Scheduler a sa propre file et son propre verrou : hors du banc.

## Rejouer

`bash run.sh 5 && python3 synthese.py`
