# Résultats : caches de Drupal

Site neuf, profil standard, MariaDB 11.8, Apache (image Docker officielle). Relevés tels quels ; temps de réponse non publiés.

## Drupal 12

### Versions

```text
Username: admin
Password: <mdp>
entrée vendor/bin/drush : présente
chi-teck/drupal-code-generator     4.x-dev ee02eb9 Drupal code generat
drupal/core                        12.0.1          Drupal is an open s
drush/drush                        15.0.0-rc1      Drush is a command
PHP 8.5.14 (cli) (built: Dec 19 2026 02:24:07) (NTS)
commandes disponibles :
browse completion deploy generate-theme help install list quick-start server updatedb cache:clear cache:get cache:rebuild cache:set cache:tags cache:warm config:delete config:export config:get config:import config:set config:status content:export core:route deploy:hook deploy:hook-status deploy:mark-complete entity:delete entity:save ex:install ex:uninstall image:derive image:flush maint:disable maint:enable maint:status mk:docs php:eval php:script queue:delete queue:list queue:run recipe:apply recipe:info role:create role:delete role:list role:perm:add role:perm:remove sql:cli sql:connect sql:drop sql:dump sql:query sql:sanitize state:delete state:get state:set system:cron system:status updatedb:status user:block user:cancel user:create user:information user:login user:password user:role:add user:role:remove user:unblock watchdog:delete watchdog:list watchdog:show watchdog:show-one watchdog:tail why:config why:module
nœud créé : 1
```

### Réglages de sortie d'usine

```text
_core:
  default_config_hash: wGvJj14l_owd0ghDskKv-kXAVLZpga6dnGsPwBgxYBs
cache:
  page:
    max_age: 0
css:
  preprocess: true
  compress: true
fast_404:
  enabled: true
  paths: '/\.(?:txt|png|gif|jpe?g|css|js|ico|swf|flv|cgi|bat|pl|dll|exe|asp)$/i'
  exclude_paths: '/\/(?:styles|imagecache)\//'
  html: '<!DOCTYPE html><html><head><title>404 Not Found</title></head><body><h1>Not Found</h1><p>The requested URL "@path" was not found on this server.</p></body></html>'
js:
  preprocess: true
  compress: true
```

### Page anonyme, réglages d'usine

```text
1re lecture
HTTP/1.1 200 OK
Cache-Control: must-revalidate, no-cache, private
X-Drupal-Dynamic-Cache: MISS
Expires: Sun, 19 Nov 1978 05:00:00 GMT
X-Generator: Drupal 12 (https://www.drupal.org)
X-Drupal-Cache: MISS
Vary: Accept-Encoding
2e lecture
HTTP/1.1 200 OK
Cache-Control: must-revalidate, no-cache, private
X-Drupal-Dynamic-Cache: MISS
Expires: Sun, 19 Nov 1978 05:00:00 GMT
X-Generator: Drupal 12 (https://www.drupal.org)
X-Drupal-Cache: HIT
Vary: Accept-Encoding
autre URL (?utm_source=a) : X-Drupal-Cache: MISS
```

### Durée navigateur et proxy à 900 s

```text
$ dr config:set system.performance cache.page.max_age 900
code de sortie : 0
page déjà en cache :
Cache-Control: must-revalidate, no-cache, private
après cache:rebuild :
HTTP/1.1 200 OK
Cache-Control: max-age=900, public
X-Drupal-Dynamic-Cache: MISS
Expires: Sun, 19 Nov 1978 05:00:00 GMT
Last-Modified: Tue, 22 Dec 2026 12:06:42 GMT
ETag: "1797941202"
Vary: Cookie,Accept-Encoding
X-Generator: Drupal 12 (https://www.drupal.org)
X-Drupal-Cache: HIT
```

### Fraîcheur après modification d'un contenu

```text
après : X-Drupal-Cache: MISS ; lignes avec le nouveau titre : 2
```

### Commandes publiées dans la fiche

```text
$ dr system:status
 ---------------- ----------------------
  Drupal version   : 12.0.1
  Site URL         : http://localhost/
  PHP binary       : /usr/local/bin/php
  PHP version      : 8.5.14
  PHP OS           : Linux
code de sortie : 0
$ dr cache:tags node:1
 [OK] Invalidated tag(s): node:1.
code de sortie : 0
$ dr cache:rebuild
 [OK] All caches have been rebuilt.
code de sortie : 0
$ dr config:status
+------------------------------------------------------+------------+
| Name                                                 | State      |
+------------------------------------------------------+------------+
| announcements_feed.settings                          | Only in DB |
| automated_cron.settings                              | Only in DB |
| block.block.default_admin_breadcrumbs                | Only in DB |
code de sortie : 0
$ dr watchdog:show --severity-min=Error
 ! [NOTE] No log messages available.
code de sortie : 0
$ dr sql:dump --result-file=/tmp/base.sql
/tmp/base.sql
 [OK] Database dump saved to /tmp/base.sql
code de sortie : 0
2258739
$ dr updatedb
 [OK] No database updates required.
code de sortie : 0
$ dr config:export -y
 ------------ ------------------------------------------------------ -----------
  Collection   Config                                                 Operation
 ------------ ------------------------------------------------------ -----------
               block_content.type.basic                               Create
               core.date_format.fallback                              Create
               core.date_format.html_date                             Create
code de sortie : 0
$ dr config:status
 ! [NOTE] No differences between DB and sync directory.
code de sortie : 0
$ dr deploy
updatedb
--------
 [OK] No database updates required.
config:import
-------------
 [OK] There are no changes to import.
code de sortie : 0
$ dr maint:status
0
code de sortie : 0
$ dr core:requirements --severity=1
  Command "core:requirements" is not defined.
  Did you mean one of these?
      core:cron
      core:route
code de sortie : 1
$ dr pm:list --status=enabled
  Command "pm:list" is not defined.
  Did you mean one of these?
      pm:enable
      pm:install
      pm:uninstall
      pmu
code de sortie : 1
```

### Maintenance et pages en cache

```text
$ dr maint:enable
code de sortie : 0
page déjà en cache : HTTP/1.1 200 OK
page hors cache : HTTP/1.1 503 Service Unavailable
après cache:rebuild : HTTP/1.1 503 Service Unavailable
$ dr maint:disable
code de sortie : 0
maintenance levée, sans vidage : HTTP/1.1 200 OK
```

### Image d'un article

```text
format par défaut : <img loading="lazy" src="/sites/default/files/essai.jpg" width="800" height="600" alt="essai" />
```

## Drupal 11

### Versions

```text
drupal-version: 11.5.1
drush-version: 13.8.1.0
php-version: 8.4.29
```

### Réglages de sortie d'usine

```text
_core:
  default_config_hash: wGvJj14l_owd0ghDskKv-kXAVLZpga6dnGsPwBgxYBs
cache:
  page:
    max_age: 0
css:
  preprocess: true
  compress: true
fast_404:
  enabled: true
  paths: '/\.(?:txt|png|gif|jpe?g|css|js|ico|swf|flv|cgi|bat|pl|dll|exe|asp)$/i'
  exclude_paths: '/\/(?:styles|imagecache)\//'
  html: '<!DOCTYPE html><html><head><title>404 Not Found</title></head><body><h1>Not Found</h1><p>The requested URL "@path" was not found on this server.</p></body></html>'
js:
  preprocess: true
  compress: true

modules actifs parmi ceux du cache :
automated_cron
big_pipe
dynamic_page_cache
page_cache
nœud créé : 1
```

### Page anonyme, réglages d'usine

```text
[success] Cache rebuild complete.
1re lecture
HTTP/1.1 200 OK
Cache-Control: must-revalidate, no-cache, private
X-Drupal-Dynamic-Cache: MISS
Expires: Sun, 19 Nov 1978 05:00:00 GMT
X-Generator: Drupal 11 (https://www.drupal.org)
X-Drupal-Cache: MISS
Vary: Accept-Encoding
2e lecture
HTTP/1.1 200 OK
Cache-Control: must-revalidate, no-cache, private
X-Drupal-Dynamic-Cache: MISS
Expires: Sun, 19 Nov 1978 05:00:00 GMT
X-Generator: Drupal 11 (https://www.drupal.org)
X-Drupal-Cache: HIT
Vary: Accept-Encoding
autre URL (?utm_source=a)
X-Drupal-Cache: MISS
```

### Durée navigateur et proxy à 900 s

```text
valeur en base :
page déjà en cache :
HTTP/1.1 200 OK
Cache-Control: must-revalidate, no-cache, private
X-Drupal-Dynamic-Cache: MISS
Expires: Sun, 19 Nov 1978 05:00:00 GMT
X-Generator: Drupal 11 (https://www.drupal.org)
X-Drupal-Cache: HIT
Vary: Accept-Encoding
après cache:rebuild :
HTTP/1.1 200 OK
Cache-Control: max-age=900, public
X-Drupal-Dynamic-Cache: MISS
Expires: Sun, 19 Nov 1978 05:00:00 GMT
Last-Modified: Tue, 22 Dec 2026 12:06:16 GMT
ETag: "1797941176"
Vary: Cookie,Accept-Encoding
X-Generator: Drupal 11 (https://www.drupal.org)
X-Drupal-Cache: HIT
If-None-Match :
HTTP/1.1 200 OK
```

### Fraîcheur après modification d'un contenu

```text
liste /node : HTTP 404, titre d'origine 0
avant :
X-Drupal-Cache: HIT
X-Drupal-Cache: HIT
après :
X-Drupal-Cache: MISS
lignes avec le nouveau titre : page 2, liste 0
écriture directe en base :
nouveau titre : 0
 [success] Invalidated tag(s): node:1.
après cache:tags node:1 : 0
 [success] Cache rebuild complete.
après cache:rebuild : 2
```

### Visiteur connecté

```text
HTTP/1.1 200 OK
Cache-Control: must-revalidate, no-cache, private
X-Drupal-Dynamic-Cache: HIT
Expires: Sun, 19 Nov 1978 05:00:00 GMT
X-Generator: Drupal 11 (https://www.drupal.org)
X-Drupal-Cache: UNCACHEABLE (request policy)
Vary: Accept-Encoding
```

### Agrégation des CSS et des JavaScript

```text
activée :
css : 5 fichier(s), 185094 octets, 39582 en gzip -6
js : 9 fichier(s), 100455 octets, 35482 en gzip -6
/core/themes/default_admin/css/components/dropbutton-noscript.css?tqg4ak
HTTP/1.1 200 OK
Last-Modified: Wed, 16 Dec 2026 09:12:38 GMT
ETag: "1ac-662bcad1d0d80-gzip"
Cache-Control: max-age=31536000
Expires: Wed, 22 Dec 2027 12:06:22 GMT
Vary: Accept-Encoding
Content-Encoding: gzip


désactivée :
css : 73 fichier(s), 255764 octets, 79688 en gzip -6
js : 14 fichier(s), 136564 octets, 47099 en gzip -6
```

### Commandes d'exploitation

```text
$ drush updatedb:status
 [success] No database updates required.
$ drush updatedb --no-cache-clear
 [success] No pending updates.
$ drush config:status
 --------------------------------------- ------------
  Name                                    State
 --------------------------------------- ------------
  announcements_feed.settings             Only in DB
  automated_cron.settings                 Only in DB
  block.block.default_admin_breadcrumbs   Only in DB
  block.block.default_admin_content       Only in DB
  block.block.default_admin_help          Only in DB
  block.block.default_admin_local_actio   Only in DB
  ns
  block.block.default_admin_login         Only in DB
  block.block.default_admin_messages      Only in DB
$ drush core:cron
$ drush watchdog:show --count=3
 ---- -------------- ------ ---------- ---------------------------------------
  ID   Date           Type   Severity   Message
 ---- -------------- ------ ---------- ---------------------------------------
  65   22/Dec 12:06   cron   Info       Cron run completed.
  64   22/Dec 12:06   cron   Info       Execution of update_cron() took 70ms.
  63   22/Dec 12:06   cron   Info       Starting execution of update_cron(),
                                        execution of system_cron() took
                                        4.47ms.
 ---- -------------- ------ ---------- ---------------------------------------
$ drush core:requirements --severity=1 --fields=title,severity,value
 ------------------ ---------- -------------
  Title              Severity   Summary
 ------------------ ---------- -------------
  HTML5 validation   Warning    Enabled

  Trusted Host       Error      Not enabled
  Settings
 ------------------ ---------- -------------
$ drush pm:list --status=enabled --type=theme --format=list
default_admin
$ drush maint:status
$ drush maint:set 1
maintenance active, page déjà en cache : HTTP/1.1 200 OK
maintenance active, page hors cache : HTTP/1.1 503 Service Unavailable
après cache:rebuild : HTTP/1.1 503 Service Unavailable
maintenance levée, sans vidage : HTTP/1.1 200 OK
 [success] Database dump saved to /tmp/s.sql.gz
-rw-r--r-- 1 www-data www-data 425914 Dec 22 12:06 /tmp/s.sql.gz
$ composer audit
Found 5 security vulnerability advisories affecting 2 packages:
+-------------------+----------------------------------------------------------------------------------+
| Package           | guzzlehttp/guzzle                                                                |
| Severity          | high                                                                             |
| Advisory ID       | PKSA-m2sm-vwsc-j9wy                                                              |
$ composer outdated drupal/*
Legend:
! patch or minor release available - update recommended
~ major release available - update possible

Direct dependencies required in composer.json:
drupal/core-composer-scaffold 11.5.1 ~ 12.0.1 A flexible Composer project sc...
Transitive dependencies not required in composer.json:
Everything up to date
```

### Commandes publiées dans la fiche

```text
$ vendor/bin/drush --uri=http://<hote> core:status
Drupal version   : 11.5.1
Site URI         : http://<hote>
DB driver        : mysql
DB hostname      : edl-cms-frameworks-drupal-11-db
DB port          : 3306
DB username      : root
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> core:requirements --severity=1
 ------------------ ---------- -------------
  Title              Severity   Summary
 ------------------ ---------- -------------
  HTML5 validation   Warning    Enabled
  Trusted Host       Error      Not enabled
  Settings
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> pm:list --status=enabled
 ------------- --------------------------------------- --------- ---------
  Package       Name                                    Status    Version
 ------------- --------------------------------------- --------- ---------
  Core          Announcements (announcements_feed)      Enabled   11.5.1
  Core          Automated Cron (automated_cron)         Enabled   11.5.1
  Core          BigPipe (big_pipe)                      Enabled   11.5.1
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> cache:tags node:1
 [success] Invalidated tag(s): node:1.
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> cache:rebuild
 [success] Cache rebuild complete.
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> config:status
 --------------------------------------- ------------
  Name                                    State
 --------------------------------------- ------------
  announcements_feed.settings             Only in DB
  automated_cron.settings                 Only in DB
  block.block.default_admin_breadcrumbs   Only in DB
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> watchdog:show --severity-min=Error
 [notice] No log messages available.
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> sql:dump --result-file=/tmp/base.sql
 [success] Database dump saved to /tmp/base.sql
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> -y config:export
 [notice] Differences of the active config to the export directory:
+------------+------------------------------------------------------+-----------+
| Collection | Config                                               | Operation |
+------------+------------------------------------------------------+-----------+
|            | block_content.type.basic                             | Create    |
|            | core.date_format.fallback                            | Create    |
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> config:status
 [notice] No differences between DB and sync directory.
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> -y deploy
 [notice] Database updates start.
>  [success] No pending updates.
 [success] Config import start.
>  [notice] There are no changes to import.
 [success] Cache rebuild start.
>  [success] Cache rebuild complete.
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> maint:set 1
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> maint:set 0
code de sortie : 0
$ composer update drupal/core-*
Generating autoload files
50 packages you are using are looking for funding.
Use the `composer fund` command to find out more!
No security vulnerability advisories found.
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> -y updatedb
 [success] No pending updates.
code de sortie : 0
$ vendor/bin/drush --uri=http://<hote> cache:rebuild
 [success] Cache rebuild complete.
code de sortie : 0
page après mise à jour :
HTTP/1.1 200 OK
```

### Image d'un article

```text
format par défaut : <img loading="lazy" src="/sites/default/files/essai.jpg" width="800" height="600" alt="essai" />
réglé sur Eager : <img loading="eager" src="/sites/default/files/essai.jpg" width="800" height="600" alt="essai" />
```

### robots.txt, .htaccess et modules Apache

```text
35
39:# Requires mod_expires to be enabled.
40:<IfModule mod_expires.c>
42:  ExpiresActive On
45:  ExpiresDefault "access plus 1 year"
50:    # headers set by mod_expires if they want another caching behavior. This may
53:    ExpiresActive Off
154:    # Serve brotli compressed CSS files if they exist and the client accepts brotli.
164:    # Serve brotli compressed JS files if they exist and the client accepts brotli.
175:    RewriteRule \.css\.gz$ - [T=text/css,E=no-gzip:1,E=no-brotli:1]
176:    RewriteRule \.js\.gz$ - [T=text/javascript,E=no-gzip:1,E=no-brotli:1]
177:    RewriteRule \.css\.br$ - [T=text/css,E=no-gzip:1,E=no-brotli:1]
178:    RewriteRule \.js\.br$ - [T=text/javascript,E=no-gzip:1,E=no-brotli:1]
access_compat.load alias.conf alias.load auth_basic.load authn_core.load authn_file.load authz_core.load authz_host.load authz_user.load autoindex.conf autoindex.load deflate.conf deflate.load dir.conf dir.load env.load expires.load filter.load mime.conf mime.load mpm_prefork.conf mpm_prefork.load negotiation.conf negotiation.load php.load reqtimeout.conf reqtimeout.load rewrite.load setenvif.conf setenvif.load status.conf status.load
```

## Complément, Drupal 12 et Drush 15

### composer require drush/drush:15.0.0-rc1 -W --dry-run

```text
Running composer update drush/drush --with-all-dependencies
  Problem 1
    - Root composer.json requires drush/drush 15.0.0-rc1 -> satisfiable by drush/drush[15.0.0-rc1].
    - chi-teck/drupal-code-generator[3.6.0, ..., 3.6.1] require symfony/console ^6.3 -> found symfony/console[v6.3.0, ..., v6.4.51] but these were not loaded, likely beca
    - chi-teck/drupal-code-generator[4.0.0, ..., 4.2.0] require symfony/console ^7.1 -> found symfony/console[v7.1.0, ..., v7.4.27] but these were not loaded, likely beca
    - drush/drush 15.0.0-rc1 requires chi-teck/drupal-code-generator ^3.6 || ^4@dev -> satisfiable by chi-teck/drupal-code-generator[3.6.0, 3.6.1, 4.0.0, 4.1.0, 4.2.0].
code de sortie : 2
```

### composer require drush/drush:15.0.0-rc1 chi-teck/drupal-code-generator:4.x-dev

```text
code de sortie : 0
```

### vendor/bin/drush core:status

```text
Instead of calling drush, call dr. See https://weitzman.github.io/blog/drush-15
code de sortie : 1
```

### module JSON:API actif ou non, sans pm:list

```text
_core:
  default_config_hash: 4GIX5Esnc_umpXUBj4IIocRX7Mt5fPhm4AgXfE3E56E
module:
  announcements_feed: 0
-- site neuf
config:get core.extension : code 0, lignes avec json : []
php:eval moduleExists : [inactif]
GET /jsonapi : HTTP 404
ex:install jsonapi -y : The following module will be installed:
 * JSON:API (jsonapi)
The following additional module will be installed as a dependency:
-- après ex:install jsonapi
config:get core.extension : code 0, lignes avec json : [  jsonapi: 0]
php:eval moduleExists : [actif]
GET /jsonapi : HTTP 200
ex:uninstall jsonapi -y : The following module will be uninstalled:
 * JSON:API (jsonapi)
 [OK] Successfully uninstalled 1 module.                                        
-- après ex:uninstall jsonapi
config:get core.extension : code 0, lignes avec json : []
php:eval moduleExists : [inactif]
GET /jsonapi : HTTP 404
```

### durée à 900 s puis étiquette http_response

```text
avant : Cache-Control: must-revalidate, no-cache, private
réglage changé : Cache-Control: must-revalidate, no-cache, private
après cache:tags http_response : Cache-Control: max-age=900, public
```

### composer install --no-dev

```text
* Support:
    * docs: https://www.drupal.org/docs/user_guide/en/index.html
    * chat: https://www.drupal.org/node/314178
code de sortie : 0
```
