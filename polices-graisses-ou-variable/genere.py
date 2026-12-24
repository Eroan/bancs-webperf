"""genere.py <dossier> : une famille en fichiers par graisse ou en police variable, pages qui emploient 1 à 6 graisses au premier écran."""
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

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
G = [400, 700, 600, 500, 300, 800]; T = {}
def garde(f, n): f.flavor = 'woff2'; f.save(f'{d}/{n}'); T[n] = os.path.getsize(f'{d}/{n}')
for g in G: garde(instancer.instantiateVariableFont(TTFont(os.environ['POLICE']), {'wght': g}), f'g{g}.woff2')
shutil.copy(os.environ['POLICE'], f'{d}/variable.woff2'); T['variable.woff2'] = os.path.getsize(f'{d}/variable.woff2')
garde(instancer.instantiateVariableFont(TTFont(os.environ['POLICE']), {'wght': (400, 700)}), 'variable-400-700.woff2')
T['caracteres'] = len(TTFont(os.environ['POLICE']).getBestCmap()); T['axe'] = [int(x) for x in (lambda a: (a.minValue, a.maxValue))(TTFont(os.environ['POLICE'])['fvar'].axes[0])]
photo('hero.jpg', 780, 60)
def page(n, k, mode):
    face = lambda f, w: f"@font-face{{font-family:Banc;src:url(/{f}) format('woff2');font-weight:{w};font-display:swap}}"
    F = [face(f'g{g}.woff2', g) for g in G[:k]] if mode in ('fichiers', 'precharges') else [face('variable.woff2', '200 800')] if mode == 'variable' else [face('variable-400-700.woff2', '400 700')]
    ecris(n + '.css', rempli(CSS + ''.join(F) + 'body{font-family:Banc,sans-serif}' + ''.join(f'.g{g}{{font-weight:{g}}}' for g in G), 15 * 1024, regle))
    pre = ''.join(f'<link rel="preload" as="font" type="font/woff2" crossorigin href="/{f}.woff2">' for f in ([f'g{g}' for g in G[:k]] if mode == 'precharges' else ['g400'] if mode == 'fichiers' else ['variable'] if mode == 'variable' else ['variable-400-700']))
    ecris(n + '.html', f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Titre</title><link rel="stylesheet" href="/{n}.css">{pre}</head><body><h1 class="g{G[min(k, 2) - 1]}">Titre principal de la page</h1>' + ''.join(f'<p class="g{g}">{phrase(9)}</p>' for g in G[:k]) + '<img src="/hero.jpg" width="780" height="585" alt="" fetchpriority="high">' + ''.join(f'<p class="g400">{phrase(40)}</p>' for _ in range(8)) + '</body></html>')
for k in (1, 2, 3, 4, 6): page(f'fichiers-{k}', k, 'fichiers'); page(f'variable-{k}', k, 'variable')
for k in (2, 4): page(f'reduite-{k}', k, 'reduite')
for k in (2, 3, 4): page(f'precharges-{k}', k, 'precharges')
json.dump(T, open(f'{d}/tailles.json', 'w'))
