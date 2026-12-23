"""genere.py <dossier> <image.jpg> : une page ordinaire, feuille 14 Ko, deux scripts de 50 Ko, image principale et quatre autres images."""
import gzip, json, random, shutil, sys
d, image = sys.argv[1:]
random.seed(7)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
gz = lambda t: len(gzip.compress(t.encode(), 6))
def rempli(t, cible, bout):
    while gz(t) < cible: t += ''.join(bout() for _ in range(8))
    return t
css = rempli("body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:40px;line-height:1.15}img{width:100%;height:auto;display:block}\n", 14 * 1024, lambda: f".{random.choice(mots)} .{random.choice(mots)}{{margin:{random.randint(0, 90)}px;color:#{random.randint(0, 0xffffff):06x}}}\n")
open(f'{d}/s.css', 'w').write(css)
for i in (1, 2): open(f'{d}/a{i}.js', 'w').write(rempli('var t=[];\n', 50 * 1024, lambda: f't.push("{phrase(9)}");\n'))
for i in range(5): shutil.copy(image, f'{d}/i{i}.jpg')
h = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="/s.css"><script src="/a1.js" defer></script><script src="/a2.js" defer></script></head><body><h1>Titre principal de la page</h1><img src="/i0.jpg" width="1200" height="900" fetchpriority="high" alt=""><p>{phrase(20)}</p>' + ''.join(f'<h2>{phrase(5)}</h2><p>{phrase(120)}</p><img src="/i{i}.jpg" width="1200" height="900" alt="">' for i in range(1, 5)) + '</body></html>'
open(f'{d}/p.html', 'w').write(h)
