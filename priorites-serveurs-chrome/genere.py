"""genere.py <dossier> <image.jpg> : même image principale, quatre concurrences sur la même connexion."""
import gzip, random, shutil, sys
d, image = sys.argv[1:]
random.seed(7)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
gz = lambda t: len(gzip.compress(t.encode(), 6))
def rempli(t, cible, bout):
    while gz(t) < cible: t += ''.join(bout() for _ in range(8))
    return t
css = rempli("body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:40px;line-height:1.15}img{width:100%;height:auto;display:block}.g{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}\n", 14 * 1024, lambda: f".{random.choice(mots)} .{random.choice(mots)}{{margin:{random.randint(0, 90)}px;color:#{random.randint(0, 0xffffff):06x}}}\n")
open(f'{d}/s.css', 'w').write(css)
open(f'{d}/a.js', 'w').write(rempli('var t=[];\n', 100 * 1024, lambda: f't.push("{phrase(9)}");\n'))
for i in range(9): shutil.copy(image, f'{d}/i{i}.jpg')
V = {'seule': ('', ''), 'script': ('<script src="/a.js" async></script>', ''), 'images': ('', '<div class="g">' + ''.join(f'<img src="/i{i}.jpg" width="1200" height="900" alt="">' for i in range(1, 9)) + '</div>'),
     'images-hautes': ('', '<div class="g">' + ''.join(f'<img src="/i{i}.jpg" width="1200" height="900" fetchpriority="high" alt="">' for i in range(1, 9)) + '</div>')}
for n, (t, c) in V.items():
    open(f'{d}/{n}.html', 'w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="/s.css">{t}</head><body><h1>Titre principal de la page</h1><img src="/i0.jpg" width="1200" height="900" fetchpriority="high" alt="">{c}<p>{phrase(20)}</p></body></html>')
