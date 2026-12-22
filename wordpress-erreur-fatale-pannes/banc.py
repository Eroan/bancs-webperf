#!/usr/bin/env python3
"""Pannes WordPress provoquées exprès : code HTTP, texte affiché, journal, courriel. python3 banc.py brut/<série>.json"""
import json, os, re, subprocess, sys, time, secrets, urllib.request, http.cookiejar, urllib.parse
P, PORT = 'bwp500', 18977; U = f'http://127.0.0.1:{PORT}'; IMG = 'wordpress:7.2-php8.4-apache'; mdp = secrets.token_hex(12)
W = '/var/www/html'; EXT = W + '/wp-content/plugins/panne/panne.php'
def sh(*a, entree=None, ok=True):
    r = subprocess.run(a, input=entree, capture_output=True, text=True)
    if ok and r.returncode: sys.exit(f'ÉCHEC {a[:6]} : {(r.stderr or r.stdout)[:400]}')
    return r
def web(cmd, entree=None, user='www-data', ok=True): return sh('docker', 'exec', '-i', '-u', user, P + '-web', 'sh', '-c', cmd, entree=entree, ok=ok)
def wp(*a, ok=False):
    r = sh('docker', 'exec', '-u', 'www-data', '-e', 'HOME=/tmp', P + '-web', 'php', '-d', 'memory_limit=512M', '-d', 'display_errors=1', '-d', 'error_log=', '-d', 'log_errors=0', '/tmp/wp', *a, ok=ok)
    return dict(sortie=r.returncode, texte=(r.stdout + r.stderr).strip()[:700])
def ecrire(chemin, texte): web(f'mkdir -p "$(dirname {chemin})" && cat > {chemin}', texte)
def menage():
    for c in ('-web', '-db'): subprocess.run(['docker', 'rm', '-f', '-v', P + c], capture_output=True)
    subprocess.run(['docker', 'network', 'rm', P], capture_output=True)
def lire(chemin='/', ouvreur=None, data=None):
    o = ouvreur or urllib.request.build_opener()
    try: r = o.open(U + chemin if chemin[0] == '/' else chemin, data=data, timeout=40)
    except urllib.error.HTTPError as e: r = e
    except Exception as e: return dict(code=0, erreur=type(e).__name__)
    try: c = r.read().decode(errors='replace')
    except Exception as e: c = getattr(e, 'partial', b'').decode(errors='replace')
    corps = c.split('<body', 1)[-1]; t = re.sub(r'\s+', ' ', re.sub(r'<(script|style)\b.*?</\1>|<[^>]+>', ' ', corps, flags=re.S)).strip()
    return dict(code=r.status if hasattr(r, 'status') else r.code, octets=len(c.encode()), fini='</html>' in c, retry=r.headers.get('Retry-After'), texte=re.sub(r'^[^>]*> ', '', t)[:260], html=c)
def journal():
    t = web('cat /tmp/php.log 2>/dev/null; rm -f /tmp/php.log', user='root').stdout
    return [re.sub(r'^\[[^\]]+\] ', '', l).replace(W, '<racine>')[:230] for l in t.split('\n') if re.search(r'PHP (Fatal|Parse|Warning)', l)][:3]
def apache(depuis):
    t = sh('docker', 'logs', '--since', depuis, P + '-web').stderr
    return [re.sub(r'^\[[^\]]+\] ', '', l).replace(W, '<racine>')[:230] for l in t.split('\n') if re.search(r':(error|alert|crit)\]', l)][:2]
def courriels():
    t = web('cat /tmp/mails.log 2>/dev/null; rm -f /tmp/mails.log', user='root').stdout
    return [json.loads(l) for l in t.split('\n') if l]
R = {}
def cas(nom, prepare, defaire, chemins=('/',)):
    web('rm -f /tmp/php.log /tmp/mails.log', user='root'); d = str(int(time.time())); prepare()
    r = {}
    for c in chemins: r[c] = lire(c); r[c].pop('html', None)
    r['journal'] = journal(); r['apache'] = apache(d); r['courriels'] = [{k: m[k] for k in ('to', 'subject')} for m in courriels()]
    defaire(); t = lire('/'); r['retour'] = t['code'] == 200 and t['fini']; R[nom] = r
    print(nom, {c: (r[c].get('code'), r[c].get('octets'), r[c].get('fini'), r[c].get('texte', '')[:70]) for c in chemins}, r['journal'][:1], 'courriels', len(r['courriels']), 'retour', r['retour'], flush=True)
def ext(code): return lambda: ecrire(EXT, "<?php\n/* Plugin Name: Panne */\n" + code)
sain = ext('')
def config(a, b): web(f"cp {W}/wp-config.php /tmp/cfg.bak && php -r '$f=\"{W}/wp-config.php\"; $s=file_get_contents($f); $n=str_replace($argv[1],$argv[2],$s); if($n===$s) exit(3); file_put_contents($f,$n);' -- " + ' '.join("'" + x.replace("'", "'\\''") + "'" for x in (a, b)))
def config_retour(): web(f'cat /tmp/cfg.bak > {W}/wp-config.php')
def constantes(*c):
    def f(): config("/* That's all, stop editing!", ''.join(f"define('{k}', {v});\n" for k, v in c) + "/* That's all, stop editing!")
    return f

menage()
try:
    sh('docker', 'network', 'create', P)
    sh('docker', 'run', '-d', '--name', P + '-db', '--network', P, '--tmpfs', '/var/lib/mysql', '-e', 'MARIADB_ROOT_PASSWORD=' + mdp, '-e', 'MARIADB_DATABASE=wp', 'mariadb:11.4')
    sh('docker', 'run', '-d', '--name', P + '-web', '--network', P, '-p', f'127.0.0.1:{PORT}:80', '-e', f'WORDPRESS_DB_HOST={P}-db', '-e', 'WORDPRESS_DB_USER=root', '-e', 'WORDPRESS_DB_PASSWORD=' + mdp, '-e', 'WORDPRESS_DB_NAME=wp', IMG)
    # journal PHP lisible à part, fichiers relus à chaque requête
    web("printf 'error_log=/tmp/php.log\\nopcache.revalidate_freq=0\\nignore_repeated_errors=Off\\n' > /usr/local/etc/php/conf.d/zz-banc.ini", user='root')
    sh('docker', 'cp', '-q', os.environ.get('WPCLI', '/tmp/wp-cli.phar'), P + '-web:/tmp/wp'); web('chmod a+r /tmp/wp', user='root')
    for i in range(60):
        if web(f"test -f {W}/wp-config.php && php -r 'exit(@mysqli_connect(getenv(\"WORDPRESS_DB_HOST\"),\"root\",getenv(\"WORDPRESS_DB_PASSWORD\"),\"wp\")?0:1);'", ok=False).returncode == 0: break
        time.sleep(1)
    else: sys.exit('base injoignable')
    web('apache2ctl -k graceful', user='root'); time.sleep(2)
    print(wp('core', 'install', '--url=' + U, '--title=Banc', '--admin_user=banc', '--admin_password=' + mdp, '--admin_email=banc@example.com', '--skip-email', ok=True)['texte'])
    print(wp('language', 'core', 'install', 'fr_FR', '--activate', ok=True)['texte'][-90:])
    ecrire(W + '/wp-content/mu-plugins/courriels.php', "<?php add_filter('pre_wp_mail', function($x, $a){ file_put_contents('/tmp/mails.log', json_encode($a, JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES).\"\\n\", FILE_APPEND); return true; }, 10, 2);")
    sain(); wp('plugin', 'activate', 'panne', ok=True)
    print(wp('theme', 'install', 'twentytwentyone', ok=True)['texte'][-80:])
    M = dict(wordpress=wp('core', 'version')['texte'], php=web('php -r "echo PHP_VERSION;"').stdout, apache=web('apache2 -v').stdout.split('\n')[0], wpcli=wp('cli', 'version')['texte'], theme=wp('theme', 'list', '--status=active', '--field=name')['texte'])
    M['temoin'] = {k: v for k, v in lire('/').items() if k != 'html'}; print(M)
    assert M['temoin']['code'] == 200 and M['temoin']['fini']
    FRONT = "if (!is_admin() && !(defined('WP_CLI') && WP_CLI)) "
    trois = ('/', '/wp-login.php', '/wp-admin/')
    # Extension : erreur au chargement, partout puis en façade seulement
    cas('extension_fonction_absente', ext("add_action('init', function(){ fonction_absente(); });"), sain, ('/',))
    wp('option', 'delete', 'recovery_mode_email_last_sent')
    cas('extension_fonction_absente_connexion', ext("add_action('init', function(){ fonction_absente(); });"), sain, ('/wp-login.php', '/wp-admin/', '/wp-login.php'))
    cas('courriel_limite_un_par_jour', ext("add_action('init', function(){ fonction_absente(); });"), sain, ('/wp-login.php',))
    cas('extension_syntaxe', ext("function ("), sain, ('/',))
    cas('memoire', ext("ini_set('memory_limit','64M'); add_action('init', function(){ $x = str_repeat('a', 90*1024*1024); });"), sain)
    cas('duree', ext("add_action('init', function(){ set_time_limit(1); while (true) {} });"), sain)
    cas('exit_silencieux', ext("add_action('init', function(){ exit; });"), sain)
    cas('erreur_masquee', ext("add_action('init', function(){ ini_set('log_errors', 0); fonction_absente(); });"), sain)
    fin = ext("add_action('wp_footer', function(){ fonction_absente(); });")
    cas('fatale_en_pied_theme_blocs', fin, sain)
    wp('theme', 'activate', 'twentytwentyone', ok=True)
    cas('fatale_en_pied_theme_classique', fin, sain)
    F = W + '/wp-content/themes/twentytwentyone'
    cas('theme_functions_syntaxe', lambda: web(f'cp {F}/functions.php /tmp/f.bak; echo "function (" >> {F}/functions.php'), lambda: web(f'cat /tmp/f.bak > {F}/functions.php'), ('/', '/wp-login.php'))
    cas('theme_dossier_absent', lambda: web(f'mv {F} /tmp/theme-range'), lambda: web(f'mv /tmp/theme-range {F}'))
    wp('theme', 'activate', M['theme'], ok=True)
    # Avant WordPress
    cas('wp_config_syntaxe', lambda: config("/* That's all, stop editing!", "define('X' 1);\n/* That's all, stop editing!"), config_retour, ('/', '/wp-login.php'))
    H = W + '/.htaccess'
    cas('htaccess_directive_inconnue', lambda: web(f'cp {H} /tmp/h.bak; echo "DirectiveInconnue On" >> {H}'), lambda: web(f'cat /tmp/h.bak > {H}'), ('/', '/wp-includes/images/blank.gif'))
    cas('fichier_illisible_opcache_chaud', lambda: web(f'chmod 000 {W}/wp-includes/plugin.php', user='root'), lambda: web(f'chmod 644 {W}/wp-includes/plugin.php', user='root'))
    # même panne, OPcache vidé par le rechargement d'Apache
    cas('fichier_illisible_opcache_vide', lambda: (web(f'chmod 000 {W}/wp-includes/plugin.php; apache2ctl -k graceful', user='root'), time.sleep(2)), lambda: web(f'chmod 644 {W}/wp-includes/plugin.php', user='root'))
    cas('fichier_du_coeur_absent', lambda: web(f'mv {W}/wp-includes/rest-api.php /tmp/r.php'), lambda: web(f'mv /tmp/r.php {W}/wp-includes/rest-api.php'))
    cas('base_mot_de_passe_faux', lambda: config("getenv_docker('WORDPRESS_DB_PASSWORD'", "('faux') . getenv_docker('WORDPRESS_DB_PASSWORD'"), config_retour)
    cas('maintenance', lambda: web(f"echo '<?php $upgrading = time();' > {W}/.maintenance"), lambda: web(f'rm -f {W}/.maintenance'), ('/', '/wp-admin/'))
    cas('maintenance_perimee', lambda: web(f"echo '<?php $upgrading = time() - 601;' > {W}/.maintenance"), lambda: web(f'rm -f {W}/.maintenance'))
    # Réglages de débogage, extension en panne
    casse = ext("add_action('init', function(){ fonction_absente(); });")
    def avec(*c):
        def f(): constantes(*c)(); casse()
        return f
    def sans(): config_retour(); sain()
    C0 = "define( 'WP_DEBUG', !!getenv_docker('WORDPRESS_DEBUG', '') );"
    web(f"php -r '$f=\"{W}/wp-config.php\"; file_put_contents($f, str_replace($argv[1], \"\", file_get_contents($f)));' -- '" + C0.replace("'", "'\\''") + "'")
    def debuglog():
        t = web(f'cat {W}/wp-content/debug.log 2>/dev/null; rm -f {W}/wp-content/debug.log').stdout; return bool(re.search('PHP Fatal', t))
    cas('sans_gestionnaire', avec(('WP_DISABLE_FATAL_ERROR_HANDLER', 'true')), sans)
    cas('debug_affiche', avec(('WP_DEBUG', 'true')), sans)
    cas('debug_journal_seul', avec(('WP_DEBUG', 'true'), ('WP_DEBUG_LOG', 'true'), ('WP_DEBUG_DISPLAY', 'false')), sans); R['debug_journal_seul']['debug_log'] = debuglog()
    cas('debug_journal_hors_racine', avec(('WP_DEBUG', 'true'), ('WP_DEBUG_LOG', "'/tmp/wp-debug.log'"), ('WP_DEBUG_DISPLAY', 'false')), sans); R['debug_journal_hors_racine']['debug_log'] = 'PHP Fatal' in web('cat /tmp/wp-debug.log', ok=False).stdout; R['debug_journal_hors_racine']['debug_log_public'] = debuglog()
    cas('debug_log_sans_debug', avec(('WP_DEBUG_LOG', 'true')), sans); R['debug_log_sans_debug']['debug_log'] = debuglog()
    # Reprise de la main
    casse(); r = R['reprise'] = {}
    r['plugin_list'] = wp('plugin', 'list', '--field=name'); r['plugin_list_sans_extensions'] = wp('plugin', 'list', '--field=name', '--skip-plugins', '--skip-themes')
    boucle = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pages', 'extension-fautive.sh')).read()   # le texte publié, `wp` défini en fonction
    r['boucle'] = web("wp() { php -d memory_limit=512M -d log_errors=0 /tmp/wp \"$@\"; }\nexport HOME=/tmp; cd " + W + "\n" + boucle).stdout.strip()
    r['verify_checksums'] = wp('core', 'verify-checksums'); r['desactive'] = wp('plugin', 'deactivate', 'panne', '--skip-plugins', '--skip-themes'); r['facade_apres'] = lire('/')['code']
    wp('plugin', 'activate', 'panne', '--skip-plugins'); r['facade_panne'] = lire('/')['code']
    web(f'mv {W}/wp-content/plugins/panne {W}/wp-content/plugins/panne.off'); r['dossier_renomme'] = lire('/')['code']; r['toujours_active'] = wp('option', 'get', 'active_plugins', '--format=json')['texte']
    web(f'mv {W}/wp-content/plugins/panne.off {W}/wp-content/plugins/panne'); r['dossier_remis'] = lire('/')['code']
    # Thème : fatale dans functions.php, puis dossier absent ; fichier du cœur manquant
    sain(); T = ('--skip-plugins', '--skip-themes')
    for nom, casser, reparer in (('theme_casse', f'cp {F}/functions.php /tmp/f.bak; echo "function (" >> {F}/functions.php', f'cat /tmp/f.bak > {F}/functions.php'), ('theme_absent', f'mv {F} /tmp/theme-range', f'mv /tmp/theme-range {F}')):
        wp('theme', 'activate', 'twentytwentyone', ok=True); web(casser); a = lire('/'); x = wp('theme', 'activate', M['theme'], *T); b = lire('/'); web(reparer)
        r[nom] = dict(avant=a['code'], avant_fini=a['fini'], sortie=x['sortie'], apres=b['code'], apres_fini=b['fini'])
    web(f'rm {W}/wp-includes/rest-api.php'); a = lire('/'); x = wp('core', 'download', '--force', '--skip-content', '--version=' + M['wordpress'], '--locale=fr_FR'); b = lire('/')
    r['coeur_reecrit'] = dict(avant=a['code'], sortie=x['sortie'], apres=b['code'], apres_fini=b['fini'], sommes=wp('core', 'verify-checksums', *T)['sortie'])
    casse()
    # Mode de récupération : lien du courriel, connexion, administration
    wp('option', 'delete', 'recovery_mode_email_last_sent', '--skip-plugins'); courriels(); lire('/wp-login.php'); m = courriels()
    lien = re.search(r'http\S+rm_token\S+', m[0]['message'])[0]; ck = http.cookiejar.CookieJar(); o = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(ck))
    a = lire(lien, o); r['lien'] = dict(code=a['code'], formulaire='name="log"' in a['html'], cause=re.search(r'(extension|plugin)[^\n]{0,60}Panne[^\n]{0,30}', m[0]['message'], re.I) is not None)
    o.open(U + '/wp-login.php', data=urllib.parse.urlencode({'log': 'banc', 'pwd': mdp, 'testcookie': 1, 'redirect_to': U + '/wp-admin/'}).encode()).read() if False else None
    a = lire('/wp-login.php', o, urllib.parse.urlencode({'log': 'banc', 'pwd': mdp, 'redirect_to': U + '/wp-admin/plugins.php'}).encode())
    r['admin'] = dict(code=a['code'], suspendue='resume' in a['html'] and 'panne' in a['html'], avis=re.sub(r'<[^>]+>', '', (re.search(r'<div[^>]*recovery[^>]*>.*?</div>|<p>[^<]*mode de récupération.*?</p>', a['html'], re.S) or [''])[0]).strip()[:160])
    r['facade_du_connecte'] = lire('/', o)['code']; r['facade_visiteur'] = lire('/')['code']
    sain(); r['facade_corrigee'] = lire('/')['code']
    json.dump(dict(date=time.strftime('%Y-%m-%d'), versions=M, cas=R), open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
    for k, v in r.items(): print(k, str(v)[:300])
finally: menage()
