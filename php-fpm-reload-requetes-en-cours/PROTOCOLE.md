# Protocole : ce qu'un reload de PHP-FPM fait aux requêtes en cours

Question : `systemctl reload php8.4-fpm` (signal USR2 au maître) laisse-t-il finir les requêtes en cours, vide-t-il
OPcache, et que change `process_control_timeout` ?

Protocole rédigé le 2026-12-22 après la mesure, à partir du scénario.

## Montage

- `debian:trixie`, paquets `php8.4-fpm`, `php8.4-opcache` et `libfcgi-bin` de la distribution ; pas de systemd dans le
  conteneur : le signal du `ExecReload` de l'unité, lue par le scénario, est envoyé au maître par `kill -USR2`.
- `longue.php` tourne 6 s (boucle `usleep`, un `sleep()` serait interrompu par le signal) ; `etat.php` rend le nombre de
  scripts en cache, l'heure de démarrage d'OPcache et le PID du worker.

## Variantes

1. Réglage du paquet : `process_control_timeout = 0`.
2. `process_control_timeout = 10s`, dans la section `[global]`.

## Mesure

Témoin : la requête de 6 s sans reload doit finir. Puis la même requête, reload à 1,5 s ; réponse et durée de la requête
longue, état d'OPcache avant et après, délai de la première réponse après le reload (à la seconde près).

## Limites

- Une version de PHP, un seul script en cours, pas de serveur web devant.
- Le délai de première réponse est arrondi à la seconde.

## Rejouer

```bash
bash run.sh
```
