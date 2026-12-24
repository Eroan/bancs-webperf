"""genere.py <dossier> : la même page, avec des scripts tiers de 50 Ko, un par domaine, placés de plusieurs façons."""
import base64, gzip, json, os, random, shutil, subprocess, sys
d = sys.argv[1]; random.seed(7)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
gz = lambda t: len(gzip.compress(t.encode(), 6))
def rempli(t, cible, bout):
    while gz(t) < cible: t += ''.join(bout() for _ in range(8))
    return t
regle = lambda: f".{random.choice(mots)} .{random.choice(mots)}{{margin:{random.randint(0, 90)}px;color:#{random.randint(0, 0xffffff):06x}}}\n"
ecris = lambda n, t: open(f'{d}/{n}', 'w').write(t)
def photo(nom, largeur, qualite): subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', str(qualite), '--resampleWidth', str(largeur), os.environ['IMAGE'], '--out', f'{d}/{nom}'], check=True, capture_output=True)
js = lambda: f'function {random.choice(mots)}{random.randint(0, 9**6)}(a){{return a+{random.random()}}}\n'
CSS = 'body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:34px;line-height:1.15}img{display:block;max-width:100%;height:auto}\n'

photo('hero.jpg', 780, 60); ecris('s.css', rempli(CSS, 15 * 1024, regle))
for i in range(2): ecris(f'd{i}.js', rempli('', 25 * 1024, js))
ecris('t.js', rempli('window.__n=(window.__n||0)+1;\n', 50 * 1024, js))
# gestionnaire de balises factice : le premier script insère les autres, dont la liste est dans la page
ecris('g.js', rempli('window.__n=(window.__n||0)+1;(window.__u||[]).forEach(function(u){var s=document.createElement("script");s.async=true;s.src=u;document.head.appendChild(s)});\n', 50 * 1024, js))
insere = 'forEach(function(u){var s=document.createElement("script");s.src=u;document.head.appendChild(s)})'
attendus = {}
def page(n, U, tete='', fin=''):
    attendus[n] = [len(U), len({u.split('/')[2] for u in U if u.startswith('https')})]
    ecris(n + '.html', f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Titre</title>{tete if n == "synchrone" else ""}<link rel="stylesheet" href="/s.css">{"" if n == "synchrone" else tete}<script defer src="/d0.js"></script><script defer src="/d1.js"></script></head><body><h1>Titre principal de la page</h1><img src="/hero.jpg" width="780" height="585" alt="" fetchpriority="high">' + ''.join(f'<p>{phrase(40)}</p>' for _ in range(12)) + fin + '</body></html>')
T = lambda k, f='t.js': [f'https://t{i}.banc.test:HTTPS_PORT/{f}' for i in range(k)]
balises = lambda U, a: ''.join(f'<script {a} src="{u}"></script>' for u in U)
for k in (0, 1, 2, 3, 4, 6, 8, 10): page(f'd{k}', T(k), balises(T(k), 'async'))
G = T(1, 'g.js') + T(10)[1:]; liste = '<script>window.__u=' + json.dumps(G[1:]) + '</script>'
page('gestionnaire', G, liste + balises(G[:1], 'async'))
page('gestionnaire-load', G, liste, '<script>addEventListener("load",function(){' + json.dumps(G[:1]) + '.' + insere + '})</script>')
page('low', T(10), balises(T(10), 'async fetchpriority="low"')); page('defer', T(10), balises(T(10), 'defer'))
un = [f'https://t0.banc.test:HTTPS_PORT/t.js?{i}' for i in range(10)]; page('un-domaine', un, balises(un, 'async'))
soi = [f'/t.js?{i}' for i in range(10)]; page('domaine-du-site', soi, balises(soi, 'async'))
page('synchrone', T(1), balises(T(1), ''))
ecris('attendus.json', json.dumps(attendus))
