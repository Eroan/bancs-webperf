"""genere.py <dossier> : une page d'arrivée, des pages dont une ressource est redirigée, deux redirections faites par la page."""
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
def page(n, css='/s.css', img='/hero.jpg', tete=''): ecris(n + '.html', f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Titre</title>{tete}<link rel="stylesheet" href="{css}"></head><body><h1>Titre principal de la page</h1><img src="{img}" width="780" height="585" alt="" fetchpriority="high">' + ''.join(f'<p>{phrase(40)}</p>' for _ in range(12)) + '</body></html>')
page('page'); page('css-redirigee', css='/vers/s.css'); page('css-autre-origine', css='https://a.banc.test:HTTPS_PORT/vers-www/s.css'); page('photo-redirigee', img='/vers/hero.jpg'); page('photo-autre-origine', img='https://a.banc.test:HTTPS_PORT/vers-www/hero.jpg')
A = 'https://www.a.banc.test:HTTPS_PORT/page.html'
ecris('js.html', f'<!doctype html><meta charset="utf-8"><title>x</title><script>location.replace("{A}")</script>'); ecris('meta.html', f'<!doctype html><meta charset="utf-8"><title>x</title><meta http-equiv="refresh" content="0;url={A}">')
