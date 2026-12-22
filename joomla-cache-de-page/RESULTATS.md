# Résultats : cache de page de Joomla

Joomla! 6.2.2 (debug: No), PHP 8.4.29, MariaDB 11.8, Apache (image Docker officielle), site neuf, thème Cassiopeia.

## Réglages de sortie d'usine

| Réglage | Valeur |
|---|---|
| `caching` | 0 |
| `cachetime` | 15 |
| `cache_handler` | 'file' |
| `gzip` | false |
| `session_handler` | 'database' |
| `lifetime` | 15 |
| `debug` | false |
| `sef` | true |
| `sef_rewrite` | false |
| `api-authentication/basic` | 0 |
| `system/cache` | 0 |
| `system/httpheaders` | 1 |
| `system/sef` | 1 |
| `api-authentication/token` | 1 |
| `user/token` | 1 |

## En-têtes d'une page anonyme

| En-tête | Sans cache | Plugin « Page Cache » actif, page servie du cache |
|---|---|---|
| `Cache-Control` | no-store, no-cache, must-revalidate, post-check=0, pre-check=0 | no-cache |
| `Expires` | Wed, 17 Aug 2005 00:00:00 GMT | Wed, 17 Aug 2005 00:00:00 GMT |
| `Set-Cookie` | <session>=<valeur>; path=/; HttpOnly | <session>=<valeur>; path=/; HttpOnly |
| `ETag` | absent | "35948df5c930aeacc5e9146618ed743f" |

Réponse à `If-None-Match` :

- browsercache=0, If-None-Match : 200
- browsercache=1, If-None-Match tel que reçu : 200
- browsercache=1, If-None-Match sans guillemets : 304

## Fraîcheur après modification d'un article (plugin actif)

Nombre d'occurrences du nouveau titre dans la page servie (0 : ancienne version).

- même adresse, juste après la modification : 0
- même page, autre adresse (`?x=1`) : 5
- après `cache:clean expired` : 0
- après `cache:clean` : 5
- `cachetime=1`, sans vidage : à 0 s, 0 ; à 66 s, 5

## Fichiers de cache par paramètre d'URL

- après / : 1 fichier(s)
- après /?utm_source=a : 2 fichier(s)
- après /?utm_source=b : 3 fichier(s)
- après /?gclid=1 : 4 fichier(s)

## Réglage « Gzip Page Compression »

Encodage reçu, Apache compressant déjà : gzip sans le réglage, gzip avec.

## Ressources de la page d'accueil

Octets bruts et en gzip (`gzip -6`).

| Fichier | Brut | Gzip |
|---|---|---|
| `/media/mod_menu/css/mod-menu.min.css` | 426 | 277 |
| `/media/mod_menu/js/menu.min.js` | 5518 | 1871 |
| `/media/system/css/joomla-fontawesome.min.css` | 102652 | 27500 |
| `/media/system/js/core.min.js` | 7786 | 3235 |
| `/media/system/js/fields/passwordview.min.js` | 1237 | 596 |
| `/media/system/js/keepalive.min.js` | 741 | 431 |
| `/media/system/js/messages.min.js` | 5542 | 1815 |
| `/media/templates/site/cassiopeia/css/global/colors_standard.min.css` | 235 | 151 |
| `/media/templates/site/cassiopeia/css/template.min.css` | 253151 | 38977 |
| `/media/templates/site/cassiopeia/css/vendor/joomla-custom-elements/joomla-alert.min.css` | 6075 | 1631 |
| `/media/templates/site/cassiopeia/js/template.min.js` | 979 | 574 |

JavaScript, somme en gzip : 8522 octets.

`Cache-Control` ou `Expires` sur la feuille du thème : absent, sans `.htaccess` comme avec le `htaccess.txt` livré.

## Image principale d'un article

- article : `<img src="/images/essai.jpg" class="" width="800" height="600" loading="lazy">`
- avec surcharge : `<img src="/images/essai.jpg" class="" loading="eager" fetchpriority="high" width="800" height="600">`
