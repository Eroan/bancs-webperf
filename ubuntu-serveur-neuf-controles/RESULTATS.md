# Résultats : deux contrôles d'un serveur Ubuntu ou Debian neuf

Passage du 22 décembre 2026, sortie brute dans `brut/sortie.txt`. Ubuntu 24.04.5 (OpenSSH 9.6p1), Debian 13
(OpenSSH 10.0p2) ; résultats identiques sur les deux.

## Fragments de `sshd_config.d` (valeur effective lue par `sshd -T`)

| Configuration | `passwordauthentication` | `permitrootlogin` |
|---|---|---|
| paquet seul | yes | without-password |
| `50-cloud-init.conf` dit yes, `99-durcissement.conf` dit no | **yes** | no (posé par le seul `99-`) |
| `50-cloud-init.conf` dit yes, `10-durcissement.conf` dit no | no | no |
| `50-cloud-init.conf` dit yes, no ajouté à la fin de `sshd_config` | **yes** | without-password |

`sshd -t` n'affiche aucune erreur dans les essais 2 et 3, où il est lancé. Conforme à l'attendu.

## Mises à jour automatiques

Les deux paquets écrivent `Update-Package-Lists "1"` et `Unattended-Upgrade "1"`. Origines retenues : celles de la
distribution et de sa branche de sécurité (plus ESM sur Ubuntu) ; aucun dépôt tiers. `Automatic-Reboot` n'apparaît pas
dans la configuration : la valeur par défaut s'applique.

La ligne « sortie de l'essai à blanc » donne le code de `tail`, pas celui de `unattended-upgrade` : ne rien en conclure.

## Relance automatique prévue par systemd (`Restart=` des paquets)

Relevé le 22 décembre 2026 par `unites-systemd.sh`, sortie dans `brut/unites-systemd.txt`. Lu dans les paquets, sans provoquer
d'arrêt.

| Service | Ubuntu 24.04 | Debian 13 |
|---|---|---|
| MySQL | `on-failure` (8.0.46) | absent |
| MariaDB | `on-abnormal`, après 5 s (10.11.14) | `on-abnormal`, après 5 s (11.8.9) |
| PHP-FPM | **aucune** (8.3.6) | `on-failure` (8.4.29) |
| nginx | aucune | aucune |
| Apache | `on-abort` | `on-abort` |
| Redis | `always` | `always` |

`on-failure` et `on-abnormal` couvrent un processus tué par SIGKILL, donc par le noyau à court de mémoire.
