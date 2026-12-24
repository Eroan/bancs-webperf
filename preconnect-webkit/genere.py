"""genere.py <dossier> : un script tiers synchrone du head, sans indice, avec preconnect, avec preconnect crossorigin ; le tiers en clair, en TLS HTTP/1.1 ou en TLS HTTP/2."""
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
for k in ('clair', 'h1', 'h2'):
    o = {'clair': 'http://127.0.0.1:PORT_CLAIR', 'h1': 'https://127.0.0.1:PORT_H1', 'h2': 'https://127.0.0.1:PORT_H2'}[k]
    for n, l in (('sans', ''), ('avec', f'<link rel="preconnect" href="{o}">'), ('crossorigin', f'<link rel="preconnect" href="{o}" crossorigin>')):
        if n != 'crossorigin': ecris(f'{k}-{n}-tard.html', f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Titre</title>{l}<link rel="stylesheet" href="/s.css"></head><body><h1>Titre principal de la page</h1><script>setTimeout(function(){{var s=document.createElement("script");s.src="{o}/tiers.js?ms=0";document.head.appendChild(s)}},2500)</script></body></html>')
        for ms in (0, 600): ecris(f'{k}-{n}-{ms}.html', f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Titre</title>{l}<script src="{o}/tiers.js?ms={ms}"></script><link rel="stylesheet" href="/s.css"></head><body><h1>Titre principal de la page</h1><img src="/hero.jpg" width="780" height="585" alt="" fetchpriority="high">' + ''.join(f'<p>{phrase(40)}</p>' for _ in range(12)) + '</body></html>')
