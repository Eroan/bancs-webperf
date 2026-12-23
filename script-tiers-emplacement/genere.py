"""genere.py <dossier> <image.jpg> <port tiers> : la même page, un script tiers de 100 Ko transmis et 120 ms de travail, à huit places, puis servi par le domaine du site."""
import gzip, json, random, shutil, sys
d, image, port = sys.argv[1:]
random.seed(7)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
gz = lambda t: len(gzip.compress(t.encode(), 6))
base = "body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:40px;line-height:1.15}h2{font-size:26px}img{width:100%;height:auto;display:block}.bas{margin-top:900px}\n"
def rempli(debut, cible, bout):
    t = debut
    while gz(t) < cible: t += ''.join(bout() for _ in range(8))
    return t
css = rempli(base, 14 * 1024, lambda: f".{random.choice(mots)} .{random.choice(mots)}{{margin:{random.randint(0, 90)}px;color:#{random.randint(0, 0xffffff):06x}}}\n")
open(f'{d}/s.css', 'w').write(css); [shutil.copy(image, f'{d}/hero{i}.jpg') for i in (1, 2)]
open(f'{d}/app.js', 'w').write(rempli('var t=[];\n', 30 * 1024, lambda: f't.push("{phrase(9)}");\n'))
tiers = rempli('var u=[];\n', 100 * 1024, lambda: f'u.push("{phrase(9)}");\n') + "window.__debut=performance.now();var f=performance.now()+120;while(performance.now()<f);window.__envoi=performance.now();fetch(document.currentScript?document.currentScript.src.replace('tiers.js','hit'):window.__tiers.replace('tiers.js','hit'),{mode:'no-cors',keepalive:true});\n"
open(f'{d}/tiers.js', 'w').write(tiers)
corps = rempli('', 25 * 1024, lambda: f'<h2>{phrase(5)}</h2><p>{phrase(60)}</p>')
U = f'https://localhost:{port}/tiers.js'; feuille = '<link rel="stylesheet" href="/s.css">'
ins = f"var s=document.createElement('script');s.src='{U}';document.head.append(s)"
V = {'aucun': ('', '', ''), 'async-avant-css': (f'<script src="{U}" async></script>', '', ''), 'async-apres-css': ('', f'<script src="{U}" async></script>', ''), 'async-low': ('', f'<script src="{U}" async fetchpriority="low"></script>', ''),
     'defer': ('', f'<script src="{U}" defer></script>', ''), 'fin-async': ('', '', f'<script src="{U}" async></script>'), 'apres-load': ('', f'<script>addEventListener("load",function(){{{ins}}})</script>', ''),
     'repos': ('', f'<script>addEventListener("load",function(){{requestIdleCallback(function(){{{ins}}})}})</script>', ''),
     'maison-async': ('', '<script src="/tiers.js" async></script>', ''), 'maison-defer': ('', '<script src="/tiers.js" defer></script>', '')}
T = {'variantes': list(V), 'poids': {'tiers': gz(tiers), 'css': gz(css)}}
for n, (a, b, c) in V.items():
  for i in (1, 2):
    h = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width">{a}{feuille}{b}<script src="/app.js" defer></script></head><body><h1>Titre principal de la page</h1><img src="/hero{i}.jpg" width="1200" height="900" fetchpriority="high" alt=""><p>{phrase(40)}</p><div class="bas">{corps}</div>{c}</body></html>'
    open(f'{d}/{n}-{i}.html', 'w').write(h); T['poids']['html'] = gz(h)
json.dump(T, open(f'{d}/variantes.json', 'w'))
