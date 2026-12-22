# Résultats

Série `brut/serie-2026-12-22T19-39.txt`. TÉMOIN : WordPress 7.2, WP Staging 4.25.0, Duplicator 5.3.1, 11.4.14-MariaDB-ubu2404.

## WP Staging

- Extraction : entrées 2597 ; écrites 2597 ; octets 45713316 ; erreurs 0 ; code 0.
- Comparaison : source 7772 ; extraits 2597 ; communs 2596 ; identiques 2596. DIFFÉRENTS [].
- Absents de l'archive (nombre de fichiers) : `.htaccess (1)`, `index.php (1)`, `license.txt (1)`, `preprod/ (2)`, `readme.html (1)`, `robots.txt (1)`, `wp-activate.php (1)`, `wp-admin/ (599)`, `wp-blog-header.php (1)`, `wp-comments-post.php (1)`, `wp-config-docker.php (1)`, `wp-config-sample.php (1)`, `wp-config.php (1)`, `wp-content/duplicator-backups/20261222_banc_84400450a589de9b6152_20261222194017_archive.daf/ (1)`, `wp-content/duplicator-backups/20261222_banc_84400450a589de9b6152_20261222194017_installer.php.bak/ (1)`, `wp-content/duplicator-backups/logs/ (1)`, `wp-content/mu-plugins/wp-staging-optimizer.php/ (1)`, `wp-content/plugins/wp-staging/ (1599)`, `wp-content/uploads/archive.gz (1)`, `wp-content/uploads/gros-201mo.mp4 (1)`, `wp-content/uploads/gros-51mo.zip (1)`, `wp-content/uploads/reste.tmp (1)`, `wp-content/uploads/wp-staging/ (20)`, `wp-content/wp-staging/sse/ (5)`, `wp-cron.php (1)`, `wp-includes/ (2923)`, `wp-links-opml.php (1)`, `wp-load.php (1)`, `wp-login.php (1)`, `wp-mail.php (1)`, `wp-settings.php (1)`, `wp-signup.php (1)`, `wp-trackback.php (1)`, `xmlrpc.php (1)`.
- Base : tables 16 ; NULL 4 ; binaires 3 ; marqueurs restants 0 ; import 0. Tables identiques : 12 sur 18.
- Tables en écart : ABSENTE wpstg0_options ; ÉCART wp_duplicator_activity_logs source 7 restaurée 0 communes 0 ; ÉCART wp_duplicator_backups source 1 restaurée 0 communes 0 ; ÉCART wp_duplicator_entities source 10 restaurée 9 communes 6 ; ÉCART wp_options source 189 restaurée 155 communes 153 ; ABSENTE wp_wpstg_transfer_sessions.
- options absentes hors transients : wpstg_analytics_event_7abe7906d15c9ab92edf5c04f101892a wpstg_analytics_event_generic_6b2ad2124f9e03.27591094 wpstg_analytics_event_generic_6b2ad212dff073.13539809 wpstg_last_backup_info.

## Duplicator

- Extraction : DupArchive 5.0.1 ; fichiers 8450 ; octets 501385464 ; erreurs 0 ; code 0.
- Comparaison : source 7772 ; extraits 8450 ; communs 7759 ; identiques 7759. DIFFÉRENTS [].
- Absents de l'archive (nombre de fichiers) : `.htaccess (1)`, `wp-config.php (1)`, `wp-content/duplicator-backups/.htaccess/ (1)`, `wp-content/duplicator-backups/20261222_banc_84400450a589de9b6152_20261222194017_archive.daf/ (1)`, `wp-content/duplicator-backups/20261222_banc_84400450a589de9b6152_20261222194017_installer.php.bak/ (1)`, `wp-content/duplicator-backups/building_lock_4cbd3fd6.txt/ (1)`, `wp-content/duplicator-backups/imports/ (1)`, `wp-content/duplicator-backups/index.php/ (1)`, `wp-content/duplicator-backups/logs/ (2)`, `wp-content/duplicator-backups/robots.txt/ (1)`, `wp-content/duplicator-backups/tmp/ (2)`.
- Base : tables 18 ; lignes 236 ; erreurs 0 ; import 0. Tables identiques : 14 sur 18.
- Tables en écart : ÉCART wp_duplicator_activity_logs source 7 restaurée 4 communes 2 ; ÉCART wp_duplicator_backups source 1 restaurée 1 communes 0 ; ÉCART wp_duplicator_entities source 10 restaurée 9 communes 8 ; ÉCART wp_options source 189 restaurée 188 communes 187.
- constantes DB_ vides dans orig_files/source_site_wpconfig : 4 sur 4.

## Entrées abîmées

- chemin-remontant.daf : code 1 ; CHEMIN HORS DOSSIER ../../racine/note123.txt
- chemin-remontant.wpstg : code 1 ; CHEMIN HORS DOSSIER ../../racine/note12.txt
- isEncrypted.wpstg : code 1 ; ÉCHEC : sauvegarde chiffrée ou compressée, non gérée
- isZlibCompressed.wpstg : code 1 ; ÉCHEC : sauvegarde chiffrée ou compressée, non gérée
- octet-change.daf : code 1 ; TAILLE OU CRC wp-content/uploads/binaire-3mo.pdf
- octet-change.wpstg : code 1 ; TAILLE OU CRC wp-content/uploads/2026/été/L’affiche d’août.txt
- prefixe-inconnu.wpstg : code 1 ; PRÉFIXE INCONNU wpstg_z_un-octet.bin
- tronquee.daf : code 1 ; ÉCHEC : fin de fichier inattendue
- tronquee.wpstg : code 1 ; ÉCHEC : métadonnées illisibles en fin d'archive (tronquée, multisite ou autre format)
- fichiers écrits hors du dossier : 0
- marqueur SQL inconnu : code 1

## Restauration (cœur téléchargé pour WP Staging, `dup-installer/` sorti de la racine pour Duplicator)

- w checksums : Success: WordPress installation verifies against checksums.
- w extensions : akismet,inactive duplicator,active hello,inactive
- w options wpstg : 15 ; tables duplicator : 3
- w accueil : 200 ; fin du document : 1 ; titre : <title>Banc
- d checksums : Success: WordPress installation verifies against checksums.
- d extensions : akismet,inactive duplicator,active hello,inactive wp-staging,active wp-staging-optimizer,must-use
- d options wpstg : 19 ; tables duplicator : 3
- d accueil : 200 ; fin du document : 1 ; titre : <title>Banc

## Dernier cas

- ligne SQL perdue : code 1
