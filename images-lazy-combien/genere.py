"""genere.py <dossier> : une photo principale puis vingt-quatre vignettes sur deux colonnes, sept façons de les charger."""
import base64, gzip, json, os, random, shutil, struct, subprocess, sys, zlib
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

photo('hero.jpg', 780, 60); photo('v.jpg', 380, 40)
for i in range(24): shutil.copy(f'{d}/v.jpg', f'{d}/v{i}.jpg')
css = "body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:34px;line-height:1.15}img{display:block;max-width:100%;height:auto}\n.g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}"
page = lambda corps, fin='': f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="/s.css"></head><body><h1>Titre de la catégorie</h1>{corps}{fin}</body></html>'
ecris("s.css", rempli(css, 15 * 1024, regle))
JS = "const o=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting){e.target.src=e.target.dataset.src;o.unobserve(e.target)}}),{rootMargin:'300px'});document.querySelectorAll('[data-src]').forEach(i=>o.observe(i));\n"
ecris('lazy.js', rempli(JS, 6 * 1024, lambda: f'function {random.choice(mots)}{random.randint(0, 9**6)}(a){{return a+{random.random()}}}\n'))
VIDE = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 4 3'%3E%3C/svg%3E"
def img(src, mode, taille, prio=False): return (f'<img src="{VIDE}" data-src="{src}"' if mode == 'js' else f'<img src="{src}"' + (' loading="lazy"' if mode == 'lazy' else '')) + (' fetchpriority="high"' if prio else '') + f' {taille} alt="">'
H, V = 'width="780" height="585"', 'width="380" height="285"'
C = {'tout-direct': ('', 24, '', False), 'direct-high': ('', 24, '', True), 'tout-lazy': ('lazy', 0, 'lazy', False), 'principale-directe': ('', 0, 'lazy', True), 'quatre-directes': ('', 4, 'lazy', True), 'js-sauf-principale': ('', 0, 'js', True), 'tout-js': ('js', 0, 'js', False)}
for n, (h, directes, reste, prio) in C.items():
    ecris(n + '.html', page(img('/hero.jpg', h, H, prio) + f'<p>{phrase(12)}</p><div class="g">' + ''.join('<div>' + img(f'/v{i}.jpg', '' if i < directes else reste, V) + f'<p>{phrase(6)}</p></div>' for i in range(24)) + '</div>', '<script defer src="/lazy.js"></script>' if reste == 'js' else ''))
ecris('tailles.json', json.dumps({n: os.path.getsize(f'{d}/{n}') for n in ('hero.jpg', 'v0.jpg')}))
