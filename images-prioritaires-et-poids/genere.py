"""genere.py <dossier> <image.jpg> : images de poids exact (octets ajoutés après la fin du JPEG), pages par nombre d'images en priorité haute et par poids."""
import json, os, random, sys
from PIL import Image
d, source = sys.argv[1:]
random.seed(5); im = Image.open(source).convert('RGB')
def fichier(nom, large, haut, ko):
    p = f'{d}/{nom}.jpg'; im.resize((large, haut)).save(p, quality=30); n = os.path.getsize(p)
    assert n < ko * 1024, (nom, n)
    open(p, 'ab').write(random.randbytes(ko * 1024 - n))
POIDS = (50, 100, 200, 300, 500, 1000)
for k in POIDS: fichier(f'hero{k}', 780, 585, k)
for i in range(3): fichier(f'menu{i}', 300, 225, 30)
for i in range(4): fichier(f'carte{i}', 360, 270, 60)
css = "body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:28px;line-height:1.15;margin:8px 0}img{width:100%;height:auto;display:block}.menu{display:none}.cartes{display:grid;grid-template-columns:1fr 1fr;gap:8px}"
def page(nom, poids, hautes=0, hero=None, menu=''):
    p = lambda v: f' fetchpriority="{v}"' if v else ''
    m = ''.join(f'<img src="/menu{i}.jpg" width="300" height="225" alt=""{p(menu)}>' for i in range(3))
    c = ''.join(f'<img src="/carte{i}.jpg" width="360" height="270" alt=""{p("high" if i < hautes else "")}>' for i in range(4))
    open(f'{d}/{nom}.html', 'w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="/style.css"><script src="/app.js" defer></script></head><body><div class="menu">{m}</div><h1>Titre de la page</h1><img src="/hero{poids}.jpg" width="1200" height="900" alt=""{p(hero)}><div class="cartes">{c}</div><p>Texte.</p></body></html>')
    V.append(nom)
V = []
open(f'{d}/style.css', 'w').write(css)
open(f'{d}/app.js', 'w').write('var t=[' + ','.join(str(random.random()) for _ in range(11000)) + '];')
page('p-aucune', 200)
page('p-hero', 200, hero='high')
page('p-hero-menu-low', 200, hero='high', menu='low')
page('p-menu-high', 200, hero='high', menu='high')
page('p-plus1', 200, 1, 'high'); page('p-plus2', 200, 2, 'high'); page('p-plus4', 200, 4, 'high')
for k in POIDS:
    if k != 200: page(f'w-{k}', k, hero='high')
json.dump({'variantes': V}, open(f'{d}/variantes.json', 'w'))
