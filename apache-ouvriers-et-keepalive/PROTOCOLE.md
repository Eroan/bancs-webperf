# Protocole : un Apache à court de places, prefork et event

Question : avec quatre places (`MaxRequestWorkers 4`), que coûtent quatre connexions keep-alive oisives, puis quatre
scripts PHP lents, à un cinquième visiteur, sous prefork avec mod_php et sous event avec PHP-FPM ? Que dit le journal ?

Écrit avant la mesure (2026-12-22).

## Montage

Image des bancs `erreurs-502-503-504-php-fpm` (Debian 13, Apache 2.4). `KeepAliveTimeout 5`. Quatre places : la limite
s'atteint sans charge, ce qui isole le mécanisme du volume.

## Attendu, écrit avant le passage

- prefork : le cinquième visiteur attend l'expiration du keep-alive (environ 4 s, la mesure partant 1 s après
  l'ouverture), puis la fin d'un script ; `AH00161` au journal.
- event : aucune attente derrière les connexions oisives ; les scripts PHP, eux, occupent une place chacun.

## Limites

Quatre places au lieu de plusieurs centaines ; une seule version ; durées à la dizaine de millisecondes près.

## Rejouer

```bash
bash run.sh
```
