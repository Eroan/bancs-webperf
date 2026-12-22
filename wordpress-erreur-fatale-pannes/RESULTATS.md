# Résultats : pannes WordPress provoquées

Série : `serie-2026-12-22.json` (2026-12-22). WordPress 7.2 en français, PHP 8.4.29 (mod_php), Apache/2.4.72 (Debian), WP-CLI 3.0.1, thème de blocs `ipsum` et thème classique Twenty Twenty-One.

`complet` : la page servie contient `</html>`. Journal : première ligne écrite par PHP ou, à défaut, par Apache.

| Panne | Adresse | Code | Octets | Complet | Texte affiché | Journal | Courriel |
|---|---|---|---|---|---|---|---|
| extension_fonction_absente | `/` | 500 | 2697 | oui | Il y a eu une erreur critique sur ce site. En apprendre plus sur le débogage de WordPress. | `PHP Fatal error:  Uncaught Error: Call to undefined function fonction_absente() in <racine>/wp-content/plugins/panne/panne.php:3` | 0 |
| extension_fonction_absente_connexion | `/wp-login.php` | 500 | 2917 | oui | Il y a eu une erreur critique sur ce site. Veuillez vérifier la boîte de réception de votre e-mail d’administration pour obtenir d | `PHP Fatal error:  Uncaught Error: Call to undefined function fonction_absente() in <racine>/wp-content/plugins/panne/panne.php:3` | 1 |
| extension_fonction_absente_connexion | `/wp-admin/` | 500 | 2917 | oui | Il y a eu une erreur critique sur ce site. Veuillez vérifier la boîte de réception de votre e-mail d’administration pour obtenir d |  |  |
| courriel_limite_un_par_jour | `/wp-login.php` | 500 | 2917 | oui | Il y a eu une erreur critique sur ce site. Veuillez vérifier la boîte de réception de votre e-mail d’administration pour obtenir d | `PHP Fatal error:  Uncaught Error: Call to undefined function fonction_absente() in <racine>/wp-content/plugins/panne/panne.php:3` | 0 |
| extension_syntaxe | `/` | 500 | 2697 | oui | Il y a eu une erreur critique sur ce site. En apprendre plus sur le débogage de WordPress. | `PHP Parse error:  Unclosed '(' in <racine>/wp-content/plugins/panne/panne.php on line 3` | 0 |
| memoire | `/` | 500 | 2697 | oui | Il y a eu une erreur critique sur ce site. En apprendre plus sur le débogage de WordPress. | `PHP Fatal error:  Allowed memory size of 67108864 bytes exhausted (tried to allocate 94375936 bytes) in <racine>/wp-content/plugins/panne/panne.php on line 3` | 0 |
| duree | `/` | 500 | 2697 | oui | Il y a eu une erreur critique sur ce site. En apprendre plus sur le débogage de WordPress. | `PHP Fatal error:  Maximum execution time of 1 second exceeded in <racine>/wp-content/plugins/panne/panne.php on line 3` | 0 |
| exit_silencieux | `/` | 200 | 0 | non | (vide) | aucune ligne | 0 |
| erreur_masquee | `/` | 500 | 2697 | oui | Il y a eu une erreur critique sur ce site. En apprendre plus sur le débogage de WordPress. | aucune ligne | 0 |
| fatale_en_pied_theme_blocs | `/` | 200 | 78848 | non | Aller au contenu Banc Sample Page Banc Sample Page Posts Hello world! décembre 22, 2026 · Uncategorized Welcome to WordPress. This | `PHP Fatal error:  Uncaught Error: Call to undefined function fonction_absente() in <racine>/wp-content/plugins/panne/panne.php:3` | 0 |
| fatale_en_pied_theme_classique | `/` | 500 | 14393 | oui | Skip to content Banc Hello world! Welcome to WordPress. This is your first post. Edit or delete it, then start writing! Published  | `PHP Fatal error:  Uncaught Error: Call to undefined function fonction_absente() in <racine>/wp-content/plugins/panne/panne.php:3` | 0 |
| theme_functions_syntaxe | `/` | 500 | 2697 | oui | Il y a eu une erreur critique sur ce site. En apprendre plus sur le débogage de WordPress. | `PHP Parse error:  Unclosed '(' on line 631 in <racine>/wp-content/themes/twentytwentyone/functions.php on line 632` | 0 |
| theme_functions_syntaxe | `/wp-login.php` | 500 | 2917 | oui | Il y a eu une erreur critique sur ce site. Veuillez vérifier la boîte de réception de votre e-mail d’administration pour obtenir d |  |  |
| theme_dossier_absent | `/` | 200 | 0 | non | (vide) | aucune ligne | 0 |
| wp_config_syntaxe | `/` | 500 | 0 | non | (vide) | `PHP Parse error:  syntax error, unexpected integer "1", expecting ")" in <racine>/wp-config.php on line 131` | 0 |
| wp_config_syntaxe | `/wp-login.php` | 500 | 0 | non | (vide) |  |  |
| htaccess_directive_inconnue | `/` | 500 | 650 | oui | Internal Server Error The server encountered an internal error or misconfiguration and was unable to complete your request. Please | `[core:alert] [pid 115:tid 115] [client 172.26.0.1:59982] <racine>/.htaccess: Invalid command 'DirectiveInconnue', perhaps misspelled or defined by a module not included i` | 0 |
| htaccess_directive_inconnue | `/wp-includes/images/blank.gif` | 500 | 650 | oui | Internal Server Error The server encountered an internal error or misconfiguration and was unable to complete your request. Please |  |  |
| fichier_illisible_opcache_chaud | `/` | 200 | 82980 | oui | Aller au contenu Banc Sample Page Banc Sample Page Posts Hello world! décembre 22, 2026 · Uncategorized Welcome to WordPress. This | aucune ligne | 0 |
| fichier_illisible_opcache_vide | `/` | 500 | 0 | non | (vide) | `PHP Warning:  require_once(<racine>/wp-includes/plugin.php): Failed to open stream: Permission denied in <racine>/wp-settings.php on line 53` | 0 |
| fichier_du_coeur_absent | `/` | 500 | 0 | non | (vide) | `PHP Warning:  require(<racine>/wp-includes/rest-api.php): Failed to open stream: No such file or directory in <racine>/wp-settings.php on line 330` | 0 |
| base_mot_de_passe_faux | `/` | 500 | 2482 | oui | Error establishing a database connection | aucune ligne | 0 |
| maintenance | `/` | 503 | 2500 | oui | Briefly unavailable for scheduled maintenance. Check back in a minute. | aucune ligne | 0 |
| maintenance | `/wp-admin/` | 503 | 2500 | oui | Briefly unavailable for scheduled maintenance. Check back in a minute. |  |  |
| maintenance_perimee | `/` | 200 | 82980 | oui | Aller au contenu Banc Sample Page Banc Sample Page Posts Hello world! décembre 22, 2026 · Uncategorized Welcome to WordPress. This | aucune ligne | 0 |
| sans_gestionnaire | `/` | 500 | 0 | non | (vide) | `PHP Fatal error:  Uncaught Error: Call to undefined function fonction_absente() in <racine>/wp-content/plugins/panne/panne.php:3` | 0 |
| debug_affiche | `/` | 200 | 839 | non | Fatal error: Uncaught Error: Call to undefined function fonction_absente() in /var/www/html/wp-content/plugins/panne/panne.php:3 S | `PHP Fatal error:  Uncaught Error: Call to undefined function fonction_absente() in <racine>/wp-content/plugins/panne/panne.php:3` | 0 |
| debug_journal_seul | `/` | 500 | 2697 | oui | Il y a eu une erreur critique sur ce site. En apprendre plus sur le débogage de WordPress. | aucune ligne | 0 |
| debug_journal_hors_racine | `/` | 500 | 2697 | oui | Il y a eu une erreur critique sur ce site. En apprendre plus sur le débogage de WordPress. | aucune ligne | 0 |
| debug_log_sans_debug | `/` | 500 | 2697 | oui | Il y a eu une erreur critique sur ce site. En apprendre plus sur le débogage de WordPress. | `PHP Fatal error:  Uncaught Error: Call to undefined function fonction_absente() in <racine>/wp-content/plugins/panne/panne.php:3` | 0 |

## Réglages de débogage

| Réglage | Erreur dans `wp-content/debug.log` |
|---|---|
| `WP_DEBUG` et `WP_DEBUG_LOG` à `true`, `WP_DEBUG_DISPLAY` à `false` | oui |
| `WP_DEBUG_LOG` à `true` sans `WP_DEBUG` | non |
| `WP_DEBUG_LOG` à un chemin hors de la racine | non (dans le fichier désigné : oui) |

## Reprise de la main

| Geste | Résultat |
|---|---|
| `wp plugin list` | sortie 1 |
| `wp plugin list --skip-plugins --skip-themes` | sortie 0 |
| `pages/extension-fautive.sh` | sans panne, WordPress se charge |
| `wp core verify-checksums`, extension en panne | sortie 0 |
| `wp plugin deactivate panne --skip-plugins --skip-themes` | sortie 0, accueil 200 |
| `functions.php` du thème actif en erreur, puis `wp theme activate <autre> --skip-plugins --skip-themes` | accueil 500, puis 200 |
| Dossier du thème actif absent, puis même commande | accueil 200 vide, puis 200 complet |
| Fichier du cœur supprimé, puis `wp core download --force --skip-content --version=<version> --locale=fr_FR` | accueil 500, puis 200 ; `wp core verify-checksums` : sortie 0 |
| Dossier de l'extension renommé | accueil 200, option `active_plugins` : `["panne\/panne.php"]` ; dossier remis : accueil 500 |
| Lien du courriel | 200, formulaire de connexion ; extension nommée dans le courriel : oui |
| Administration après connexion | 200, extension suspendue : oui |
| Accueil pendant le mode de récupération | administrateur connecté 200, visiteur 500 |
