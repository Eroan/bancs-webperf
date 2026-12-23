"""genere.py <dossier> : 24 Ko de CSS (gzip), livrés de sept façons."""
import gzip, os, random, shutil, subprocess, sys
d = sys.argv[1]; random.seed(7)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
gz = lambda t: len(gzip.compress(t.encode(), 6))
def rempli(t, cible, bout):
    while gz(t) < cible: t += ''.join(bout() for _ in range(8))
    return t
regle = lambda: f".{random.choice(mots)} .{random.choice(mots)}{{margin:{random.randint(0, 90)}px;color:#{random.randint(0, 0xffffff):06x}}}\n"
ecris = lambda n, t: open(f'{d}/{n}', 'w').write(t)
page = lambda tete, corps: f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width">{tete}</head><body>{corps}</body></html>'
base = "body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:40px;line-height:1.15}\n"
A, B, C = (rempli(base if i == 0 else '', 8 * 1024, regle) for i in range(3))
ecris('tout.css', A + B + C); ecris('a.css', A); ecris('b.css', B); ecris('c.css', C)
ecris('a-import.css', '@import url("/b.css");@import url("/c.css");\n' + A)
ecris('a-chaine.css', '@import url("/b-chaine.css");\n' + A); ecris('b-chaine.css', '@import url("/c.css");\n' + B)
ecris('ab.css', A + B); ecris('ab-tierce.css', '@import url("https://localhost:PORTB/c.css");\n' + A + B)
corps = '<h1>Titre principal de la page</h1>' + ''.join(f'<p>{phrase(40)}</p>' for _ in range(12))
l = lambda h: f'<link rel="stylesheet" href="{h}">'
T = {'une': l('/tout.css'), 'liens': l('/a.css') + l('/b.css') + l('/c.css'), 'import': l('/a-import.css'), 'chaine': l('/a-chaine.css'),
     'chaine-precharge': '<link rel="preload" as="style" href="/b-chaine.css"><link rel="preload" as="style" href="/c.css">' + l('/a-chaine.css')}
for n, t in T.items(): ecris(n + '.html', page(t, corps))
for r, pb in (('lent', 18572), ('rapide', 18573)):
    ecris(f'{r}-ab.css', open(f'{d}/ab-tierce.css').read().replace('PORTB', str(pb)))
    ecris(f'tierce-lien-{r}.html', page(l('/ab.css') + l(f'https://localhost:{pb}/c.css'), corps)); ecris(f'tierce-import-{r}.html', page(l(f'/{r}-ab.css'), corps))
print({n: len(gzip.compress(open(f'{d}/{n}', 'rb').read(), 6)) for n in ('tout.css', 'a.css', 'b.css', 'c.css')})
