# Heartbeat de WordPress : quel réglage tient, sur quel écran

Questions :

1. Combien de requêtes `action=heartbeat` part de chaque écran, sans réglage ?
2. Le filtre `heartbeat_settings` avec `interval` tient-il dans l'éditeur et la liste des articles, où le cœur pose son propre intervalle ?
3. Même question avec `minimalInterval`.
4. Que se passe-t-il quand le script `heartbeat` est retiré (`wp_deregister_script`) ?

Montage : conteneurs `wordpress:7.2-php8.4-apache` et `mariadb:11.4`, WordPress installé par WP-CLI, thème livré, aucune
extension. Un mu-plugin (`reglage.php`) applique le cas lu dans `wp-content/cas.txt`. Chrome du poste, sans interface, piloté
par Playwright.

Mesure : cinq pages ouvertes ensemble (tableau de bord, liste des articles, éditeur de blocs, accueil connecté, accueil
anonyme). Après le chargement et 3 s d'attente, décompte des requêtes `action=heartbeat` pendant 45 s, puis lecture de
`wp.heartbeat.interval()` et de `heartbeatSettings`. Témoin : `wp.heartbeat.hasFocus()`, car une page sans focus passe à
120 s. Les erreurs JavaScript de la page sont relevées.

Limites : un seul passage par cas ; site neuf, un seul utilisateur, aucune extension qui raccorde ses données au battement.
Sur 45 s, un intervalle de 60 s donne zéro ou une requête : l'intervalle lu dans la page tranche.
Lancement : `npm install`, puis `bash run.sh` ; conteneurs préfixés `edl-cache-perf-wordpress-hb-`, supprimés à la fin.
