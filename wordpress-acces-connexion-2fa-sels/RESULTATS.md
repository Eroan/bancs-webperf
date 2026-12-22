# Résultats : accès à un site WordPress

Série du 2026-12-22. Produit par `synthese.py` à partir de `brut/` ; protocole dans `PROTOCOLE.md`.

## Double authentification : formulaire, XML-RPC, API REST, déblocage

`cookie_session=0` : aucune session avant la saisie du code. `blogid` : connexion XML-RPC acceptée ; `faultString` : refusée.

```text
== témoin sans 2FA
  formulaire edit1 : HTTP302 cookie_session=1 champ=[] erreur=[]
  XML-RPC edit1 (mot de passe) : <name>blogid</name>
  XML-RPC edit1 (mot de passe d'application) : <name>blogid</name>
  REST edit1 (mot de passe d'application) : 200
== Two Factor 0.17.0
Success: Activated 1 of 1 plugins.
class	label
Two_Factor_Email	Email
Two_Factor_Totp	Authenticator App
Two_Factor_Backup_Codes	Recovery Codes
Success: Provider Two_Factor_Email enabled for user edit1.
Error: Provider Two_Factor_Totp requires a pre-shared secret and cannot be enabled from the CLI. Set it up via the user profile page.
user_id	user_login	using_2fa	primary_provider	enabled_providers	backup_codes_remaining
2	edit1	true	Two_Factor_Email	Two_Factor_Email	0
  formulaire edit1 : HTTP200 cookie_session=0 champ=[name="provider" name="two-factor-email-code" ] erreur=[]
  XML-RPC edit1 (mot de passe) : <name>faultString</name>
  XML-RPC edit1 (mot de passe d'application) : <name>blogid</name>
  REST edit1 (mot de passe d'application) : 200
Generated 2 backup codes for edit1. Store these somewhere safe — they will not be shown again:
  ########
  ########
Success: Backup codes generated and stored (existing codes replaced).
-- imposer aux rôles par filtre
  formulaire adm2 : HTTP200 cookie_session=0 champ=[name="provider" name="two-factor-email-code" ] erreur=[]
  formulaire edit2 : HTTP302 cookie_session=1 champ=[] erreur=[]
user_id	user_login	using_2fa	primary_provider	enabled_providers	backup_codes_remaining
4	adm2	true	Two_Factor_Email	Two_Factor_Email	0
-- déblocage
Success: All 2FA disabled for user edit1 (providers removed: Two_Factor_Email, Two_Factor_Backup_Codes).
  formulaire edit1 : HTTP302 cookie_session=1 champ=[] erreur=[]
Success: User edit1 was not rate-limited — no changes made.
Success: Deactivated 1 of 1 plugins.
== WP 2FA 4.4.0
Success: Activated 1 of 1 plugins.
  lignes de wp plugin list :        0, code 0 ; après effacement du marqueur :        6
1
{"enforcement-policy":"do-not-enforce","enforced_roles":[],"grace-period":3,"enable_rest":false}
2,wp_2fa_enabled_methods,email
2,wp_2fa_nominated_email_address,edit1@example.test
2,wp_2fa_enforcement_state,optional
2,wp_2fa_2fa_status,no_required_has_enabled
  formulaire edit1 : HTTP200 cookie_session=0 champ=[name="authcode" name="provider" ] erreur=[]
  XML-RPC edit1 (mot de passe) : <name>faultString</name>
  XML-RPC edit1 (mot de passe d'application) : <name>blogid</name>
  REST edit1 (mot de passe d'application) : 200
-- déblocage
Success: Deleted custom field.
Success: Deleted custom field.
Success: Deleted custom field.
Success: Deleted custom field.
Success: Deleted custom field.
Success: Deleted custom field.
  formulaire edit1 : HTTP302 cookie_session=1 champ=[] erreur=[]
-- DISABLE_2FA_LOGIN
  formulaire edit1 : HTTP200 cookie_session=0 champ=[name="authcode" name="provider" ] erreur=[]
  formulaire edit1 : HTTP302 cookie_session=1 champ=[] erreur=[]
  XML-RPC edit1 (mot de passe) : <name>blogid</name>
Success: Deactivated 1 of 1 plugins.
== Wordfence 9.2.1 : voir 12-2fa-wordfence.txt
```

## Double authentification : Wordfence 9.2.1

Compte administrateur, 2FA en TOTP.

```text
Success: Activated 1 of 1 plugins.
-- compte sans 2FA, réglage par défaut des mots de passe d'application
  formulaire adm2 : HTTP302 cookie_session=1 champ=[] erreur=[]
  XML-RPC adm2 (mot de passe) : <name>blogid</name>
  XML-RPC adm2 (mot de passe d'application) : <name>faultString</name>
  REST adm2 (mot de passe d'application) : 401
-- mots de passe d'application autorisés
  formulaire adm2 : HTTP302 cookie_session=1 champ=[] erreur=[]
  XML-RPC adm2 (mot de passe) : <name>blogid</name>
  XML-RPC adm2 (mot de passe d'application) : <name>blogid</name>
  REST adm2 (mot de passe d'application) : 200
-- installation neuve : 2FA globale false
-- 2FA active sur le compte, mots de passe d'application autorisés
active: true
  formulaire adm2 : HTTP200 cookie_session=0 champ=[] erreur=[CODE REQUIRED: Please provide your 2FA code when prompted.]
  XML-RPC adm2 (mot de passe) : <name>faultString</name>
  XML-RPC adm2 (mot de passe d'application) : <name>blogid</name>
  REST adm2 (mot de passe d'application) : 200
-- réglage remis par défaut
  REST adm2 (mot de passe d'application) : 401
-- déblocage
active: false
  formulaire adm2 : HTTP302 cookie_session=1 champ=[] erreur=[]
Success: Deactivated 1 of 1 plugins.
```

## system.multicall : plusieurs mots de passe dans une requête

Couple (erreurs, succès) sur les appels d'une même requête.

```text
bon mot de passe seul : (0, 1)
9 faux puis le bon   : (10, 0)
le bon puis 1 faux   : (1, 1)
```

## Limiter les essais : extension, nginx, authentification HTTP

```text
== témoin : 12 essais faux sans rien
200 200 200 200 200 200 200 200 200 200 200 200
== Limit Login Attempts 3.4.13
Success: Activated 1 of 1 plugins.
  1: 200  ERROR : Incorrect username or password.
  2: 200  ERROR : Incorrect username or password.
  3: 200  ERROR : Incorrect username or password.
  4: 200  ERROR : Too many failed login attempts. Please try again in 20 minutes.
  5: 200  ERROR : Too many failed login attempts. Please try again in 20 minutes.
  6: 200  ERROR : Too many failed login attempts. Please try again in 20 minutes.
  bon mot de passe pendant le verrouillage : 200  ERROR : Too many failed login attempts. Please try again in 20 minutes.
  XML-RPC pendant le verrouillage :  faultCode 403 faultString ERROR: Too many failed login attempts. Please try again in 20 minutes.
option_name,option_value
limit_login_activation_timestamp,1797940610
limit_login_digest_daily,1
limit_login_digest_monthly,1
limit_login_digest_weekly,1
limit_login_lockouts,"a:1:{s:10:""172.28.0.1"";i:1797941812;}"
limit_login_lockouts_total,1
limit_login_logged,"a:1:{s:10:""172.28.0.1"";a:1:{s:5:""edit2"";a:3:{s:7:""counter"";i:1;s:4:""date"";i:1797940612;s:7:""gateway"";s:8:""wp_
limit_login_notice_enable_notify_timestamp,1795175810
limit_login_plugin_version,3.4.13
limit_login_retries,"a:1:{s:10:""172.28.0.1"";i:4;}"
limit_login_retries_stats,a:1:{i:1797937200;i:4;}
limit_login_retries_valid,"a:1:{s:10:""172.28.0.1"";i:1798027012;}"
-- déverrouiller
Success: Deleted 'limit_login_lockouts' option.
Success: Deleted 'limit_login_retries' option.
Success: Deleted 'limit_login_retries_valid' option.
  après : 302
Success: Deactivated 1 of 1 plugins.
== nginx 1.31.11 devant : limit_req sur wp-login.php, xmlrpc refusé, auth HTTP sur l'administration
nginx: configuration file /etc/nginx/nginx.conf test is successful
  12 POST : 200 200 200 200 200 429 429 429 429 429 429 429
  5 GET pendant la limite : 200 200 200 200 200
  POST 11 s plus tard : 200
  /xmlrpc.php : 403
  //xmlrpc.php : 403
  /XMLRPC.php : 403
  wp-admin sans identité : 401 ; avec : 302 ; admin-ajax.php sans identité : 400 ; admin-post.php : 200 ; load-styles.php : 401 ; css : 401
== mot de passe d'application à travers l'auth HTTP
  REST hors wp-admin : 200
== fail2ban
      28
```

## Authentification HTTP sur /wp-admin/ : trois écritures nginx devant PHP-FPM

```text
nginx: configuration file /etc/nginx/nginx.conf test is successful
== 81 : A. imbriquée, exceptions en égalité (forme publiée)
  /wp-login.php : sans identité 200 ; avec PHP wp-login 200
  /wp-admin/index.php : sans identité 401 ; avec PHP wp-admin/index 200
  /wp-admin/ : sans identité 401 ; avec PHP wp-admin/index 200
  /wp-admin/admin-ajax.php : sans identité 200 ; avec PHP wp-admin/admin-ajax 200
  /wp-admin/admin-post.php : sans identité 200 ; avec PHP wp-admin/admin-post 200
  /wp-admin/css/a.css : sans identité 401 ; avec a{}  200
== 82 : B. sans location PHP imbriquée
  /wp-login.php : sans identité 200 ; avec PHP wp-login 200
  /wp-admin/index.php : sans identité 200 ; avec PHP wp-admin/index 200
  /wp-admin/ : sans identité 401 ; avec PHP wp-admin/index 200
  /wp-admin/admin-ajax.php : sans identité 200 ; avec PHP wp-admin/admin-ajax 200
  /wp-admin/admin-post.php : sans identité 200 ; avec PHP wp-admin/admin-post 200
  /wp-admin/css/a.css : sans identité 401 ; avec a{}  200
== 83 : C. exceptions en expression régulière au niveau server
  /wp-login.php : sans identité 200 ; avec PHP wp-login 200
  /wp-admin/index.php : sans identité 401 ; avec PHP wp-admin/index 200
  /wp-admin/ : sans identité 401 ; avec PHP wp-admin/index 200
  /wp-admin/admin-ajax.php : sans identité 401 ; avec PHP wp-admin/admin-ajax 200
  /wp-admin/admin-post.php : sans identité 401 ; avec PHP wp-admin/admin-post 200
  /wp-admin/css/a.css : sans identité 401 ; avec a{}  200
```

## fail2ban : filtre sur le journal d'accès

Journal fabriqué, six lignes par adresse : .10 formulaire en échec, .11 affichage de la page, .12 connexion réussie, .13 XML-RPC, .14 réponses 429, .15 demandes de mot de passe (trois lignes). `maxretry` 5.

```text
Fail2Ban v1.1.0
Failregex: 18 total
Lines: 28 lines, 0 ignored, 18 matched, 10 missed
Status for the jail: wp-connexion
|- Filter
|  |- Currently failed:	3
|  |- Total failed:	18
|  `- File list:	/var/log/nginx/access.log
`- Actions
   |- Currently banned:	3
   |- Total banned:	3
   `- Banned IP list:	203.0.113.10 203.0.113.13 203.0.113.14
	set addr-set-wp-connexion {
		type ipv4_addr
		elements = { 203.0.113.10, 203.0.113.13,
			     203.0.113.14 }
	}
	chain f2b-chain {
		type filter hook input priority filter - 1; policy accept;
		tcp dport { 80, 443 } ip saddr @addr-set-wp-connexion reject with icmp port-unreachable
1
   `- Banned IP list:	203.0.113.13 203.0.113.14
```

## Sels, sessions, mots de passe d'application

La session encore valide juste après la rotation vient du délai de relecture d'OPcache : voir la fin de la section « Code d'extension ».

```text
avant : adm2 200, edit2 200, jetons adm2 : 1, application 200
9
define( 'AUTH_KEY',         getenv_docker('WORDPRESS_AUTH_KEY',         '<valeur>') );
define( 'SECURE_AUTH_KEY',  getenv_docker('WORDPRESS_SECURE_AUTH_KEY',  '<valeur>') );
0307a495333b0924817f452b8d616e4e  wp-config.php
-- shuffle-salts
Success: Shuffled the salt keys.
023fe3cb90633e4a2424125998a767b4  wp-config.php
No syntax errors detected in wp-config.php
0
après sels : adm2 200, edit2 200, jetons adm2 : 1, application 200
reconnexion : 200 200
-- fermer toutes les sessions
Success: Destroyed all sessions.
Success: Destroyed all sessions.
Success: Destroyed all sessions.
Success: Destroyed all sessions.
après fermeture : 302 302 ; jetons restants : 0 ; application 200
-- mots de passe d'application
2Success: Deleted all application passwords.
application 401
-- changer le mot de passe seul ; session avant 200
Reset password for adm2.
Success: Password reset for 1 user.
session après : 302, jetons : 1
-- lien de réinitialisation demandé avant le changement de sels
refusé
accepté
```

## Retrait de Wordfence, première série

La page a été demandée aussitôt après la suppression du fichier : OPcache servait encore sa copie. Le cas « waf supprimé » se lit dans la section « wordfence-waf.php absent ».

```text
[22-Dec-2026 12:08:01 UTC] Wordfence WAF file read failed: include [/var/www/html/wp-content/wflogs/rules.php]: include(/var/www/html/wp-content/wflogs/rules.php): Failed to open stream: No such file or directory (wfWAFFileReadWarning at /var/www/html/wp-content/plugins/wordfence/vendor/wordfence/wf-waf/src/lib/waf.php:511).
Success: Activated 1 of 1 plugins.
-- protection étendue posée par l'extension elle-même
ok
# Wordfence WAF
<IfModule mod_php5.c>
	php_value auto_prepend_file '/var/www/html/wordfence-waf.php'
</IfModule>
<IfModule mod_php7.c>
	php_value auto_prepend_file '/var/www/html/wordfence-waf.php'
</IfModule>
<IfModule mod_php.c>
	php_value auto_prepend_file '/var/www/html/wordfence-waf.php'
</IfModule>
<Files ".user.ini">
<IfModule mod_authz_core.c>
	Require all denied
</IfModule>
<IfModule !mod_authz_core.c>
	Order deny,allow
	Deny from all
</IfModule>
</Files>
# END Wordfence WAF
<?php
// Before removing this file, please verify the PHP ini setting `auto_prepend_file` does not point to this.
if (file_exists(__DIR__.'/wp-content/plugins/wordfence/waf/bootstrap.php')) {
	define("WFWAF_LOG_PATH", __DIR__.'/wp-content/wflogs/');
	include_once __DIR__.'/wp-content/plugins/wordfence/waf/bootstrap.php';
}  [installé, protection étendue] accueil 200 ; tables wf* : 26 ; options : 7 ; usermeta : 0 ; crons : 5 ; wflogs : 9 ; wordfence-waf.php : wordfence-waf.php ; prepend : 3
Error: The mysqldump or mariadb-dump binary is not available.
-- A. dossier de l'extension supprimé à la main
  [dossier supprimé] accueil 200 ; tables wf* : 26 ; options : 7 ; usermeta : 0 ; crons : 5 ; wflogs : 9 ; wordfence-waf.php : wordfence-waf.php ; prepend : 3
-- B. puis wordfence-waf.php supprimé
  [waf supprimé] accueil 200 ; tables wf* : 26 ; options : 7 ; usermeta : 0 ; crons : 5 ; wflogs : 9 ; wordfence-waf.php : non ; prepend : 3
-- retour
Error: Import file missing or not readable: /tmp/sv.sql
  [restauré] accueil 200 ; tables wf* : 26 ; options : 7 ; usermeta : 0 ; crons : 5 ; wflogs : 9 ; wordfence-waf.php : wordfence-waf.php ; prepend : 3
-- C. désactivation simple
Success: Deactivated 1 of 1 plugins.
  [désactivé, réglage par défaut] accueil 200 ; tables wf* : 26 ; options : 6 ; usermeta : 0 ; crons : 1 ; wflogs : 9 ; wordfence-waf.php : wordfence-waf.php ; prepend : 3
Success: Activated 1 of 1 plugins.
-- D. suppression des données demandée puis désactivation
réglé
Plugin 'wordfence' deactivated.
Success: Deactivated 1 of 1 plugins.
  [désactivé avec suppression] accueil 200 ; tables wf* : 0 ; options : 3 ; usermeta : 0 ; crons : 1 ; wflogs : 7 ; wordfence-waf.php : wordfence-waf.php ; prepend : 3
Success: Deleted 1 of 1 plugins.
  [extension supprimée] accueil 200 ; tables wf* : 0 ; options : 3 ; usermeta : 0 ; crons : 1 ; wflogs : 7 ; wordfence-waf.php : wordfence-waf.php ; prepend : 3
wf_plugin_act_error
wfls_last_role_change
wordfence_installed
total 72
drwxrwxr-x 2 www-data www-data  4096 Dec 22 12:11 .
drwxr-xr-x 9 www-data www-data  4096 Dec 22 12:11 ..
-rw-rw-r-- 1 www-data www-data   133 Dec 22 12:11 .htaccess
-rw-rw---- 1 www-data www-data 40083 Dec 22 12:11 attack-data.php
-rw-rw---- 1 www-data www-data   618 Dec 22 12:11 config-livewaf.php
-rw-rw---- 1 www-data www-data   765 Dec 22 12:11 config-synced.php
-rw-rw---- 1 www-data www-data   661 Dec 22 12:11 config-transient.php
-rw-rw---- 1 www-data www-data   560 Dec 22 12:11 config.php
-rw-rw---- 1 www-data www-data    51 Dec 22 12:11 ips.php
```

## Retrait de Wordfence, seconde série : administration contre WP-CLI

Même réserve pour « panne » : demandée aussitôt, voir la section suivante.

```text
display_errors du serveur : display_errors = Off
== 1. désactivation depuis l'administration
[22-Dec-2026 12:32:46 UTC] Wordfence WAF file read failed: include [/var/www/html/wp-content/wflogs/rules.php]: include(/var/www/html/wp-content/wflogs/rules.php): Failed to open stream: No such file or directory (wfWAFFileReadWarning at /var/www/html/wp-content/plugins/wordfence/vendor/wordfence/wf-waf/src/lib/waf.php:511).
Success: Activated 1 of 1 plugins.
  [avant] accueil 200 82892 octets, 1 </html> ; wordfence-waf.php wordfence-waf.php ; bloc .htaccess 3 ; wflogs 8 fichiers ; tables 26 ; options wf_plugin_act_error,wfls_last_role_change,wordfence_case,wordfence_installed,wordfence_ls_version,wordfence_version,wordfenceActivated ; crons wordfence_version_check wordfence_ls_ntp_cron wordfence_daily_cron wordfence_hourly_cron wordfence_email_activity_report
  lien trouvé : oui ; réponse 302
  [après] accueil 200 82892 octets, 1 </html> ; wordfence-waf.php absent ; bloc .htaccess 0 ; wflogs 0 fichiers ; tables 0 ; options wf_plugin_act_error,wfls_last_role_change,wordfence_installed ; crons wordfence_version_check
== 2. désactivation en WP-CLI
[22-Dec-2026 12:35:31 UTC] Wordfence WAF file read failed: include [/var/www/html/wp-content/wflogs/rules.php]: include(/var/www/html/wp-content/wflogs/rules.php): Failed to open stream: No such file or directory (wfWAFFileReadWarning at /var/www/html/wp-content/plugins/wordfence/vendor/wordfence/wf-waf/src/lib/waf.php:511).
Success: Activated 1 of 1 plugins.
  [avant] accueil 200 82892 octets, 1 </html> ; wordfence-waf.php wordfence-waf.php ; bloc .htaccess 3 ; wflogs 9 fichiers ; tables 26 ; options wf_plugin_act_error,wfls_last_role_change,wordfence_case,wordfence_installed,wordfence_ls_version,wordfence_version,wordfenceActivated ; crons wordfence_version_check wordfence_ls_ntp_cron wordfence_daily_cron wordfence_hourly_cron wordfence_email_activity_report
Success: Deactivated 1 of 1 plugins.
Success: Deleted 1 of 1 plugins.
  [après] accueil 200 82892 octets, 1 </html> ; wordfence-waf.php wordfence-waf.php ; bloc .htaccess 3 ; wflogs 0 fichiers ; tables 0 ; options wf_plugin_act_error,wfls_last_role_change,wordfence_installed ; crons wordfence_version_check
== 3. le fichier retiré, le bloc resté
  [panne] accueil 200 82892 octets, 1 </html> ; wordfence-waf.php absent ; bloc .htaccess 3 ; wflogs 0 fichiers ; tables 0 ; options wf_plugin_act_error,wfls_last_role_change,wordfence_installed ; crons wordfence_version_check
  [fichier vide recréé] accueil 200 82892 octets, 1 </html> ; wordfence-waf.php wordfence-waf.php ; bloc .htaccess 3 ; wflogs 0 fichiers ; tables 0 ; options wf_plugin_act_error,wfls_last_role_change,wordfence_installed ; crons wordfence_version_check
  [bloc puis fichier retirés] accueil 200 82892 octets, 1 </html> ; wordfence-waf.php absent ; bloc .htaccess 0 ; wflogs 0 fichiers ; tables 0 ; options wf_plugin_act_error,wfls_last_role_change,wordfence_installed ; crons wordfence_version_check
Success: Deleted 'wf_plugin_act_error' option.
Success: Deleted 'wfls_last_role_change' option.
Success: Deleted 'wordfence_installed' option.
wordfence_version_check
  [restes retirés] accueil 200 82892 octets, 1 </html> ; wordfence-waf.php absent ; bloc .htaccess 0 ; wflogs 0 fichiers ; tables 0 ; options NULL ; crons wordfence_version_check
```

## wordfence-waf.php absent, bloc de configuration resté, sous Apache

```text
bloc et fichier en place : 200 82892 octets, 1 </html>
fichier retiré, +0s : 200 82892 octets, 1 </html>
fichier retiré, +1s : 200 82892 octets, 1 </html>
fichier retiré, +2s : 500 0 octets, 0 </html>
fichier retiré, +3s : 500 0 octets, 0 </html>
fichier retiré, +4s : 500 0 octets, 0 </html>
fichier retiré, +5s : 500 0 octets, 0 </html>
PHP Fatal error:  Failed opening required '/var/www/html/wordfence-waf.php' (include_path='.:/usr/local/lib/php') in Unknown on line 0
fichier vide recréé : 200 82892 octets, 1 </html>
bloc puis fichier retirés : 200 82892 octets, 1 </html>
```

## auto_prepend_file : retard de lecture de .user.ini (plusieurs processus PHP)

`user_ini.cache_ttl` ramené à 20 s.

```text
PHP 8.4.29 (cli) (built: Dec 17 2026 14:54:13) (NTS)
valeur par défaut user_ini.cache_ttl : 300
user_ini.cache_ttl => 300 => 300
user_ini.filename => .user.ini => .user.ini
avant : prepend
suppression des deux, +0s : sans prepend
suppression des deux, +5s : Failed opening required
suppression des deux, +10s : sans prepend
suppression des deux, +15s : Failed opening required
suppression des deux, +20s : sans prepend
suppression des deux, +25s : sans prepend
remis : prepend
ligne retirée seule, tout de suite : prepend
ligne retirée seule, délai passé : sans prepend
puis fichier supprimé : sans prepend
```

## Même essai, un seul processus PHP

```text
PHP 8.4.29 (cli) (built: Dec 17 2026 14:54:13) (NTS)
valeur par défaut user_ini.cache_ttl : 300
user_ini.cache_ttl => 300 => 300
user_ini.filename => .user.ini => .user.ini
avant : prepend
suppression des deux, +0s : Failed opening required
suppression des deux, +5s : Failed opening required
suppression des deux, +10s : Failed opening required
suppression des deux, +15s : Failed opening required
suppression des deux, +20s : Failed opening required
suppression des deux, +25s : sans prepend
remis : prepend
ligne retirée seule, tout de suite : prepend
ligne retirée seule, délai passé : sans prepend
puis fichier supprimé : sans prepend
```

## Code d'extension, refus de xmlrpc.php sous Apache, délai de prise en compte des sels

```text
sans connexion : 400 <body id="error-page"> <div class="wp-die-message"></div></body> </html>
abonné, nonce valable : 403 <body id="error-page"> <div class="wp-die-message">Action non autorisée.</div></body> </html>
éditeur sans nonce : 403 <body id="error-page"> <div class="wp-die-message">The link you followed has expired.</div></body> </html>
éditeur avec nonce : 200 <p>L&#039;été &amp; co gras</p>
pdf : 200 <p>ok</p>
php : 400 <body id="error-page"> <div class="wp-die-message">Sorry, you are not allowed to upload this file type.</div></body> </html>
php renommé en .pdf : 400 <body id="error-page"> <div class="wp-die-message">Sorry, you are not allowed to upload this file type.</div></body> </html>
php renommé en .jpg : 400 <body id="error-page"> <div class="wp-die-message">Sorry, you are not allowed to upload this file type.</div></body> </html>
SELECT ID FROM `wp_posts` WHERE ID = 3 OR post_title = 'L\'été'
== Apache : xmlrpc.php refusé par <Files>
Server version: Apache/2.4.72 (Debian)
  /xmlrpc.php : 403
  //xmlrpc.php : 403
  /wp-login.php : 200
== Apache : xmlrpc.php refusé par RewriteRule (forme lue aussi par OpenLiteSpeed)
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteRule ^xmlrpc\.php$ - [F,L]
</IfModule>
  /xmlrpc.php : 403
  //xmlrpc.php : 403
  /wp-login.php : 200
== sels : délai avant que la rotation soit vue par le serveur
opcache.memory_consumption=128
opcache.interned_strings_buffer=8
opcache.max_accelerated_files=4000
opcache.revalidate_freq=2
  session avant : 200
Success: Shuffled the salt keys.
  +0 : 200
  +1 : 302
  +2 : 302
  +3 : 302
  +4 : 302
  +6 : 302
  reconnexion : 200
  rotation puis rechargement du serveur : 302
```

## ClamAV et maldet, première série

```text
ClamAV 1.4.6
ERROR: Tue Dec 22 11:49:03 2026 -> NotifyClamd: Can't find or parse configuration file /etc/clamav/clamd.conf
ClamAV 1.4.6/28219/Tue Dec 22 06:27:30 2026
68 wp-content/uploads/temoin.php
== clamscan
/srv/site/wp-content/uploads/temoin.php: Eicar-Test-Signature FOUND
----------- SCAN SUMMARY -----------
Known viruses: 3628217
Engine version: 1.4.6
Scanned directories: 3
Scanned files: 2
Infected files: 1
Data scanned: 0.00 MB
Data read: 0.00 MB (ratio 0.00:1)
Time: 4.727 sec (0 m 4 s)
Start Date: 2026:12:22 11:49:03
End Date:   2026:12:22 11:49:08
code 1
== clamscan --move
/srv/site2/wp-content/uploads/temoin.php: Eicar-Test-Signature FOUND
/srv/site2/wp-content/uploads/temoin.php: moved to '/root/quarantaine/temoin.php'
total 4
-rw-r--r-- 1 root root 68 Dec 22 11:49 temoin.php
== maldet
Note: switching to '88dd694891ac52a11a6e6ac45546545d5b1c813f'.
  Exec link:           /usr/local/sbin/maldet
  Exec link:           /usr/local/sbin/lmd
  Cron.daily:          /etc/cron.daily/maldet
  Linux Malware Detect 2.0.1 installation complete
Linux Malware Detect v2.0.1
            (C) 2002-2026, R-fx Networks <proj@rfxn.com>
Linux Malware Detect v2.0.1
            (C) 2002-2026, R-fx Networks <proj@rfxn.com>
            (C) 2026, Ryan MacDonald <ryan@rfxn.com>
This program may be freely redistributed under the terms of the GNU GPL v2
maldet(5058): {scan} compiling 48,799 signatures (hash hex csig yara)...
maldet(5058): {scan} signatures ready in 0s: 48,799 (42,634 SHA | 2,373 HEX | 86 CSIG | 3,706 YARA(cav) | 0 USER)
maldet(5058): {scan} building file list for /srv/site, this might take awhile...
maldet(5058): {scan} setting nice scheduler priorities for all operations: cpunice 19 , ionice 6
maldet(5058): {scan} scan returned empty file list; check that path exists and contains files in scope of configuration.
code 0
email_alert="0"
autoupdate_signatures="1"
scan_ignore_root="1"
quarantine_hits="0"
quarantine_clean="0"
maldet-sigup
maldet_pub
maldet
total 4
-rw-r--r-- 1 www-data root 68 Dec 22 11:49 temoin.php
```

## maldet selon le propriétaire des fichiers

Les fichiers `/tmp/linux-malware-detect/…` sont ceux des tests livrés avec l'outil.

```text
maldet(4992): {sigup} latest signature set already installed
root:root 43 /srv/site/sain.php
== root:root, defaut
maldet(5082): {scan} scan returned empty file list; check that path exists and contains files in scope of configuration.
code 0
== www-data:root, defaut
maldet(5307): {scan} scan returned empty file list; check that path exists and contains files in scope of configuration.
code 0
== www-data:www-data, defaut
maldet(5532): {scan} [clamav] 2 files | elapsed 4s | 0 hits 0 cleaned
maldet(5532): {scan} [clamav] processing hits | 0 hits 0 cleaned
maldet(5532): {hit} 1 malware hits recorded [clamav]
maldet(5532): {scan} scan completed on /srv/site: files 2, malware hits 1, cleaned hits 0, time 5s
maldet(5532): {scan} quarantine is disabled! set quarantine_hits=1 in conf.maldet or to quarantine results run: maldet -q 261222-1200.5532
code 2
== root:root, scan_ignore_root=0
maldet(5838): {scan} [clamav] 249 files | elapsed 6s | 0 hits 0 cleaned
maldet(5838): {scan} [clamav] processing hits | 0 hits 0 cleaned
maldet(5838): {hit} 11 malware hits recorded [clamav]
maldet(5838): {scan} scan completed on /srv/site: files 249, malware hits 11, cleaned hits 0, time 7s
maldet(5838): {scan} quarantine is disabled! set quarantine_hits=1 in conf.maldet or to quarantine results run: maldet -q 261222-1200.5838
code 2
BY TYPE:     HEX(11)
WARNING: Automatic quarantine is currently disabled, detected threats are still accessible to users!
To enable, set quarantine_hits=1 and/or to quarantine hits from this scan run:
/usr/local/sbin/maldet -q 261222-1200.5838
FILE HIT LIST:
{HEX}test.test.eicar.1040 : /srv/site/wp-content/uploads/temoin.php
{HEX}php.inject.generic.565 : /tmp/linux-malware-detect/files/clean/gzbase64.inject.unclassed
{HEX}php.inject.generic.563 : /tmp/linux-malware-detect/tests/uat/10-clamav-integration.bats
{HEX}php.inject.generic.563 : /tmp/linux-malware-detect/tests/uat/12-signature-management.bats
{HEX}test.test.eicar.1040 : /tmp/linux-malware-detect/tests/uat/05-monitor-mode.bats
{HEX}test.test.eicar.1040 : /tmp/linux-malware-detect/tests/27-elog-event.bats
{HEX}php.include.remote.526 : /tmp/linux-malware-detect/tests/30-monitor-utils.bats
{HEX}php.inject.generic.564 : /tmp/linux-malware-detect/tests/samples/infected-base64.php
{HEX}test.test.eicar.1040 : /tmp/linux-malware-detect/tests/samples/eicar.com
{HEX}test.test.eicar.1040 : /tmp/linux-malware-detect/tests/helpers/uat-lmd.bash
{HEX}php.inject.generic.563 : /tmp/linux-malware-detect/tests/38-scan-scoped-sigs.bats
===============================================
Linux Malware Detect v2.0.1 < proj@rfxn.com >
total 4
-rw-r--r-- 1 root root 68 Dec 22 12:00 temoin.php
== quarantaine demandee
maldet(6234): {scan} [clamav] 249 files | elapsed 6s | 0 hits 0 cleaned
maldet(6234): {scan} [clamav] processing hits | 0 hits 0 cleaned
maldet(6234): {hit} 11 malware hits recorded [clamav]
maldet(6234): {quar} 11 files quarantined [clamav]
maldet(6234): {scan} scan completed on /srv/site: files 249, malware hits 11, cleaned hits 0, time 7s
code 2
----------  1 root root   594 Dec 22 12:00 gzbase64.inject.unclassed.1858302
-rw-r--r--  1 root root   230 Dec 22 12:00 gzbase64.inject.unclassed.1858302.info
----------  1 root root    98 Dec 22 12:00 infected-base64.php.1884305
-rw-r--r--  1 root root   225 Dec 22 12:00 infected-base64.php.1884305.info
----------  1 root root    68 Dec 22 12:00 temoin.php.1543767
-rw-r--r--  1 root root   205 Dec 22 12:00 temoin.php.1543767.info
----------  1 root root  6370 Dec 22 12:00 uat-lmd.bash.1884299
-rw-r--r--  1 root root   220 Dec 22 12:00 uat-lmd.bash.1884299.info
```
