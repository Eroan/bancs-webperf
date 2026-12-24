"""genere.py <dossier> : trois pages par politique de cache, mêmes ressources ; l'adresse porte la politique, nginx pose l'en-tête."""
import gzip, os, random, subprocess, sys
d = sys.argv[1]; random.seed(7)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
gz = lambda t: len(gzip.compress(t.encode(), 6))
def rempli(t, cible, bout):
    while gz(t) < cible: t += ''.join(bout() for _ in range(8))
    return t
regle = lambda: f".{random.choice(mots)} .{random.choice(mots)}{{margin:{random.randint(0, 90)}px;color:#{random.randint(0, 0xffffff):06x}}}\n"
js = lambda: f'function {random.choice(mots)}{random.randint(0, 9**6)}(a){{return a+{random.random()}}}\n'
a = f'{d}/f'; os.makedirs(a)
def photo(nom, largeur, q): subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', str(q), '--resampleWidth', str(largeur), os.environ['IMAGE'], '--out', f'{a}/{nom}'], check=True, capture_output=True)
photo('hero.jpg', 780, 60)
for i in range(12): photo(f'v{i}.jpg', 100 + 4 * i, 60)
open(f'{a}/s.css', 'w').write(rempli('body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:34px;line-height:1.15}img{max-width:100%;height:auto}.g{display:grid;grid-template-columns:repeat(4,1fr);gap:4px}\n', 15 * 1024, regle))
for i in range(5): open(f'{a}/j{i}.js', 'w').write(rempli('', 10 * 1024, js))
V = ''.join(f'<img src="f/v{i}.jpg" width="100" height="75" alt="">' for i in range(12)); J = ''.join(f'<script defer src="f/j{i}.js"></script>' for i in range(5))
for n in 1, 2, 3: open(f'{d}/p{n}.html', 'w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Page {n}</title><link rel="stylesheet" href="f/s.css">{J}</head><body><h1>Titre principal de la page {n}</h1><img src="f/hero.jpg" width="780" height="585" alt="" fetchpriority="high"><div class="g">{V}</div>' + ''.join(f'<p>{phrase(40)}</p>' for _ in range(10)) + '</body></html>')
