# Protocole : installer et déclencher trois profileurs PHP sur une seule requête

Question : sur Debian 13 avec PHP-FPM, comment installer Excimer, Xdebug et SPX, et leur déclenchement à la demande
laisse-t-il les autres requêtes sans profil ?

Écrit avant la mesure (2026-12-22).

## Montage

- Image des bancs `erreurs-502-503-504-php-fpm` (Debian 13, nginx, PHP 8.4) ; Excimer et Xdebug par les paquets de la
  distribution, SPX compilé à l'étiquette v0.4.22.
- `www/index.php` : 200 000 appels d'une petite fonction, puis une attente de 0,3 s sans calcul.

## Attendu

- Sans cookie : aucun fichier de profil. Avec le bon cookie : un fichier.
- Excimer en temps réel (`EXCIMER_REAL`) attribue la plus grande part à `attend()`.

## Ajout au second passage

Au premier passage, Xdebug n'écrivait aucun fichier : ses réglages étaient dans le pool (`php_admin_value`). Le second garde
cet essai et le rejoue avec les réglages dans `mods-available/xdebug.ini`.

## Limites

- Aucun coût mesuré : la machine sert à d'autres bancs, une durée comparée n'aurait pas de valeur. Les durées imprimées
  ne servent pas de résultat.
- Une version de PHP ; Blackfire, Tideways et New Relic demandent un compte et ne sont pas essayés.

## Rejouer

```bash
bash run.sh
```
