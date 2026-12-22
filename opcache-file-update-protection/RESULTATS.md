# Résultats : `opcache.file_update_protection` et sonde OPcache gardée

PHP 8.4.29, image officielle `php:8.4-apache` (mod_php).

## Fichier tout juste écrit

| `file_update_protection` | Cas | En cache | Lectures servies par le cache |
|---|---|---|---|
| 2 s | fichier de moins de 2 s, après 5 requêtes | non | 0 |
| 2 s | même fichier, 3 s plus tard, après 5 autres requêtes | oui | 4 |
| 2 s | fichier neuf à date de modification ancienne (rsync -t, archive), après 5 requêtes | oui | 4 |
| 0 s | fichier de moins de 2 s, après 5 requêtes | oui | 4 |
| 0 s | même fichier, 3 s plus tard, après 5 autres requêtes | oui | 9 |
| 0 s | fichier neuf à date de modification ancienne (rsync -t, archive), après 5 requêtes | oui | 4 |

## Sonde gardée (`sonde.php`), seconde lecture

```
### ordinaire
opcache.enable             : 1
mémoire utilisée           : 8.6 Mo
scripts / hits / misses    : 1 / 1 / 1

### fonctions d'état interdites
opcache.enable             : 1
extension chargée          : oui
disable_functions          : opcache_get_status, opcache_get_configuration
mémoire / fichiers réglés  : 128 / 10000
cette sonde est en cache   : oui (OPcache tourne)

### OPcache éteint
opcache.enable             : 0
OPcache ne tourne pas dans ce PHP
```
