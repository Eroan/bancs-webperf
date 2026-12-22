# Protocole : un cache FastCGI de nginx pour WordPress, règle par règle

Question : la configuration `conf/cache-zone.conf` et `conf/cache-php.conf` met-elle en cache les pages publiques et elles
seules, et que fait-elle quand PHP-FPM s'arrête ?

Écrit avant la mesure (2026-12-22).

## Montage

Image des bancs `erreurs-502-503-504-php-fpm` (Debian 13, nginx, PHP-FPM 8.4). `www/index.php` imite WordPress : il
imprime un numéro d'exécution, qui ne change que si PHP a travaillé, et pose selon l'adresse un cookie, un
`Cache-Control` privé, un 404 ou une erreur 500.

## Attendu

Imprimé par `scenario.sh` à côté de chaque résultat (`attendu …`) : valeur de `$upstream_cache_status`. Sans attendu :
l'essai de la clé sans `$request_method`, dont la question est de savoir si un `HEAD` laisse une page vide en cache.

## Limites

- Pas de vrai WordPress : cookies et en-têtes sont imités d'après les noms connus.
- Une version de nginx (celle de Debian 13) ; aucune mesure de performance.

## Rejouer

```bash
bash run.sh
```
