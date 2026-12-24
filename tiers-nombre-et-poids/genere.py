"""genere.py <dossier> : la même page, avec des scripts tiers async de poids et de nombre de domaines variables."""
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
tiers = {}
def fichier(ko, calcul=False):
    if calcul: ecris(f'tc{ko}.js', rempli('window.__n=(window.__n||0)+1;(function(){var f=performance.now()+100;while(performance.now()<f);})();\n', ko * 1024, js)); return f'tc{ko}.js'
    if ko not in tiers: tiers[ko] = 1; ecris(f't{ko}.js', rempli('window.__n=(window.__n||0)+1;\n', ko * 1024, js))
    return f't{ko}.js'
def page(n, ko, dom, mode='async', tard=False):
    f = fichier(round(ko / dom), n.endswith('calcul')) if ko else ''; U = [f'https://t{i}.banc.test:HTTPS_PORT/{f}' for i in range(dom)] if ko else []
    tete = ''.join(f'<script async src="{u}"></script>' for u in U) if mode == 'async' else ''
    fin = '<script>addEventListener("load",function(){' + json.dumps(U) + '.forEach(function(u){var s=document.createElement("script");s.src=u;document.head.appendChild(s)})})</script>' if mode == 'load' else ''.join(f'<script async src="{u}"></script>' for u in U) if mode == 'corps' else ''
    ecris(n + '.html', f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Titre</title><link rel="stylesheet" href="/s.css">{tete}<script defer src="/d0.js"></script><script defer src="/d{"-photo" if tard else "1"}.js"></script></head><body><h1>Titre principal de la page</h1>' + ('<div id="c" style="aspect-ratio:4/3"></div>' if tard else '<img src="/hero.jpg" width="780" height="585" alt="" fetchpriority="high">') + ''.join(f'<p>{phrase(40)}</p>' for _ in range(12)) + fin + '</body></html>')
ecris('d-photo.js', rempli('document.getElementById("c").innerHTML=\'<img src="/hero.jpg" width="780" height="585" alt="">\';\n', 25 * 1024, js))
page('0-0', 0, 0); page('0-0-tard', 0, 0, tard=True); page('500-10-tard', 500, 10, tard=True); page('2000-10-tard', 2000, 10, tard=True); page('2000-10-load-tard', 2000, 10, 'load', True)
for ko in (250, 500, 1000, 2000): page(f'{ko}-10', ko, 10)
for dom in (1, 5, 15, 30): page(f'500-{dom}', 500, dom)
page('500-10-calcul', 500, 10); page('500-10-tard-calcul', 500, 10, tard=True); page('500-10-load-tard-calcul', 500, 10, 'load', True); page('1000-10-corps', 1000, 10, 'corps'); page('1000-10-load', 1000, 10, 'load')
