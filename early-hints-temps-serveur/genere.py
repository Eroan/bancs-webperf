"""genere.py <dossier> : page avec feuille bloquante de 20 Ko, police du titre, image principale ; HTML rendu par serveur.mjs."""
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
ecris('s.css', rempli("@font-face{font-family:B;src:url(/t.woff2) format('woff2');font-display:swap}body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font:700 40px/1.15 B,sans-serif}img{width:100%;height:auto;display:block}\n", 20 * 1024, regle))
shutil.copy(os.environ['IMAGE'], f'{d}/i0.jpg'); shutil.copy(os.environ['POLICE'], f'{d}/t.woff2')
ecris('page.html', page('<link rel="stylesheet" href="/s.css">', '<h1>Titre principal de la page</h1><img src="/i0.jpg" width="1200" height="900" fetchpriority="high" alt=""><p>' + phrase(20) + '</p>'))
print({n: os.path.getsize(f'{d}/{n}') for n in ('s.css', 'i0.jpg', 't.woff2', 'page.html')})
