"""genere.py <dossier> <image.jpg> <police.woff2> <port de base> : page sur le port de base, tiers sur les suivants."""
import json, random, shutil, sys
d, image, police, port = sys.argv[1:]; port = int(port)
random.seed(7)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
O = lambda k: f'https://localhost:{port + k}'
shutil.copy(image, f'{d}/hero.jpg'); shutil.copy(police, f'{d}/p.woff2')
css = "body{font:400 18px/1.5 T,sans-serif;margin:0 16px}h1{font-size:40px;line-height:1.15}img,.fond{width:100%;height:auto;display:block;aspect-ratio:4/3}"
face = lambda k: f"@font-face{{font-family:T;font-display:swap;src:url({O(k)}/p.woff2) format('woff2')}}"
open(f'{d}/police-tiers.css', 'w').write(face(2)); open(f'{d}/police-maison.css', 'w').write(face(0)); open(f'{d}/fond.css', 'w').write(f'.fond{{background:url({O(1)}/hero.jpg) center/cover}}')
C = lambda k, x='': f'<link rel="preconnect" href="{O(k)}"{x}>'
img = lambda k: f'<img src="{O(k)}/hero.jpg" width="1200" height="900" fetchpriority="high" alt="">'
pre = f'<link rel="preload" as="image" href="{O(1)}/hero.jpg" fetchpriority="high">'
fond = '<link rel="stylesheet" href="/fond.css">'; div = '<div class="fond"></div>'
pol = f'<link rel="stylesheet" href="{O(1)}/police-tiers.css">'
V = {'img-maison': ('', img(0)), 'img-sans': ('', img(1)), 'img-preconnect': (C(1), img(1)), 'img-six': (''.join(C(k) for k in range(3, 9)), img(1)),
     'fond-sans': (fond, div), 'fond-preconnect': (C(1) + fond, div), 'fond-preload': (pre + fond, div),
     'police-maison': ('<link rel="stylesheet" href="/police-maison.css">', img(0)), 'police-sans': (pol, img(0)), 'police-preconnect': (C(1) + C(2, ' crossorigin') + pol, img(0)), 'police-oubli': (C(1) + C(2) + pol, img(0))}
for n, (t, c) in V.items():
    open(f'{d}/{n}.html', 'w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width"><style>{css}</style>{t}</head><body><h1>Titre principal</h1>{c}<p>{phrase(40)}</p></body></html>')
json.dump(list(V), open(f'{d}/variantes.json', 'w'))
