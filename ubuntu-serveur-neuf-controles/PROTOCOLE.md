# Protocole : deux contrôles d'un serveur Ubuntu ou Debian neuf

Question : dans quel fragment de `sshd_config.d` faut-il écrire `PasswordAuthentication no` pour qu'il l'emporte sur celui
que pose cloud-init, et que contiennent les mises à jour automatiques du paquet ?

Écrit avant la mesure (2026-12-22).

## Montage

`ubuntu:24.04` et `debian:trixie`, paquets `openssh-server` et `unattended-upgrades` de la distribution. Le fragment
`50-cloud-init.conf` est écrit par le scénario : l'image Docker n'a pas cloud-init. La valeur effective se lit par
`sshd -T`, sans connexion.

## Attendu

`sshd_config(5)` : la première valeur obtenue l'emporte. Un fragment `99-` arrive donc trop tard derrière un `50-`, un
fragment `10-` gagne, et une ligne ajoutée en fin de `sshd_config` perd, l'inclusion étant en tête du fichier.

## Ajout : relance par systemd

`unites-systemd.sh` télécharge les paquets de base de données, de PHP-FPM et des serveurs web, et lit `Restart=` dans leurs
unités. Aucun attendu écrit : simple relevé.

## Limites

Pas de vrai VPS : le contenu exact du fragment de cloud-init dépend de l'hébergeur et de l'image.

## Rejouer

```bash
bash run.sh
bash unites-systemd.sh
```
