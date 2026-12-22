#!/usr/bin/env python3
"""Imprime RESULTATS.md : python3 synthese.py brut/<série>.json ; refuse la série si un attendu échoue."""
import json, os, sys
D = json.load(open(sys.argv[1])); C = D['cas']; V = D['versions']; R = C['reprise']
def c(n, u='/'): return C[n][u]
# attendus déduits du code du cœur 7.2 (class-wp-fatal-error-handler.php, class-wp-recovery-mode.php, load.php)
for n, v in C.items():
    if n != 'reprise': assert v['retour'], f'{n} : le site n’est pas revenu'
for n in ('extension_fonction_absente', 'extension_syntaxe', 'memoire', 'duree', 'theme_functions_syntaxe'):
    assert c(n)['code'] == 500 and 'erreur critique' in c(n)['texte'] and C[n]['journal'], n
assert C['extension_fonction_absente']['courriels'] == [] and len(C['extension_fonction_absente_connexion']['courriels']) == 1 and C['courriel_limite_un_par_jour']['courriels'] == []
assert c('wp_config_syntaxe')['code'] == 500 and c('wp_config_syntaxe')['octets'] == 0
assert c('htaccess_directive_inconnue', '/wp-includes/images/blank.gif')['code'] == 500 and C['htaccess_directive_inconnue']['apache']
assert c('maintenance')['code'] == 503 and c('maintenance')['retry'] == '600' and c('maintenance_perimee')['code'] == 200
assert c('sans_gestionnaire')['octets'] == 0 and C['debug_journal_seul']['debug_log'] and not C['debug_log_sans_debug']['debug_log'] and C['debug_journal_hors_racine']['debug_log'] and not C['debug_journal_hors_racine']['debug_log_public']
assert R['plugin_list']['sortie'] == 1 and R['plugin_list_sans_extensions']['sortie'] == 0 and R['boucle'] == 'sans panne, WordPress se charge'
assert R['admin']['suspendue'] and R['facade_du_connecte'] == 200 and R['facade_visiteur'] == 500 and R['facade_corrigee'] == 200
for n in ('theme_casse', 'theme_absent', 'coeur_reecrit'): assert R[n]['sortie'] == 0 and R[n]['apres'] == 200 and R[n]['apres_fini'], n
assert R['theme_casse']['avant'] == 500 and R['theme_absent']['avant'] == 200 and not R['theme_absent']['avant_fini'] and R['coeur_reecrit']['avant'] == 500 and R['coeur_reecrit']['sommes'] == 0
def net(t): return t.replace('|', '\\|')
L = ['# Résultats : pannes WordPress provoquées', '', f"Série : `{os.path.basename(sys.argv[1])}` ({D['date']}). WordPress {V['wordpress']} en français, PHP {V['php']} (mod_php), {V['apache'].split(': ')[1]}, {V['wpcli']}, thème de blocs `{V['theme']}` et thème classique Twenty Twenty-One.", '',
     '`complet` : la page servie contient `</html>`. Journal : première ligne écrite par PHP ou, à défaut, par Apache.', '',
     '| Panne | Adresse | Code | Octets | Complet | Texte affiché | Journal | Courriel |', '|---|---|---|---|---|---|---|---|']
for n, v in C.items():
    if n == 'reprise': continue
    j = (v['journal'] or v['apache'] if 'opcache_chaud' not in n else []) or ['aucune ligne']
    for i, u in enumerate([k for k in v if k[0] == '/']):
        x = v[u]; L.append(f"| {n} | `{u}` | {x['code']} | {x['octets']} | {'oui' if x['fini'] else 'non'} | {net(x['texte'][:130]) or '(vide)'} | {'`' + net(j[0][:170]) + '`' if i == 0 and j[0] != 'aucune ligne' else (j[0] if i == 0 else '')} | {len(v['courriels']) if i == 0 else ''} |")
L += ['', '## Réglages de débogage', '', '| Réglage | Erreur dans `wp-content/debug.log` |', '|---|---|',
      f"| `WP_DEBUG` et `WP_DEBUG_LOG` à `true`, `WP_DEBUG_DISPLAY` à `false` | {'oui' if C['debug_journal_seul']['debug_log'] else 'non'} |",
      f"| `WP_DEBUG_LOG` à `true` sans `WP_DEBUG` | {'oui' if C['debug_log_sans_debug']['debug_log'] else 'non'} |",
      f"| `WP_DEBUG_LOG` à un chemin hors de la racine | {'oui' if C['debug_journal_hors_racine']['debug_log_public'] else 'non (dans le fichier désigné : oui)'} |",
      '', '## Reprise de la main', '', '| Geste | Résultat |', '|---|---|',
      f"| `wp plugin list` | sortie {R['plugin_list']['sortie']} |", f"| `wp plugin list --skip-plugins --skip-themes` | sortie {R['plugin_list_sans_extensions']['sortie']} |",
      f"| `pages/extension-fautive.sh` | {R['boucle']} |", f"| `wp core verify-checksums`, extension en panne | sortie {R['verify_checksums']['sortie']} |",
      f"| `wp plugin deactivate panne --skip-plugins --skip-themes` | sortie {R['desactive']['sortie']}, accueil {R['facade_apres']} |",
      f"| `functions.php` du thème actif en erreur, puis `wp theme activate <autre> --skip-plugins --skip-themes` | accueil {R['theme_casse']['avant']}, puis {R['theme_casse']['apres']} |",
      f"| Dossier du thème actif absent, puis même commande | accueil {R['theme_absent']['avant']} vide, puis {R['theme_absent']['apres']} complet |",
      f"| Fichier du cœur supprimé, puis `wp core download --force --skip-content --version=<version> --locale=fr_FR` | accueil {R['coeur_reecrit']['avant']}, puis {R['coeur_reecrit']['apres']} ; `wp core verify-checksums` : sortie {R['coeur_reecrit']['sommes']} |",
      f"| Dossier de l'extension renommé | accueil {R['dossier_renomme']}, option `active_plugins` : `{R['toujours_active']}` ; dossier remis : accueil {R['dossier_remis']} |",
      f"| Lien du courriel | {R['lien']['code']}, formulaire de connexion ; extension nommée dans le courriel : {'oui' if R['lien']['cause'] else 'non'} |",
      f"| Administration après connexion | {R['admin']['code']}, extension suspendue : {'oui' if R['admin']['suspendue'] else 'non'} |",
      f"| Accueil pendant le mode de récupération | administrateur connecté {R['facade_du_connecte']}, visiteur {R['facade_visiteur']} |"]
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('OK', len(L))
