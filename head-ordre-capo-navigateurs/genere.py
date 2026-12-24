"""genere.py <dossier> : ordres complets, ordres avec un tiers lent, puis une page par blocage ; TIERS remplacé par run.sh."""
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

photo('hero.jpg', 780, 60); shutil.copy(os.environ['POLICE'], f'{d}/f.woff2')
CSS = ["body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:34px;line-height:1.15}img{display:block;max-width:100%;height:auto}\n@font-face{font-family:Banc;src:url(/f.woff2) format('woff2');font-display:swap;font-weight:100 900}body{font-family:Banc,sans-serif}\n", '', '']
for i, t in enumerate(CSS): ecris(f's{i}.css', rempli(t, 8 * 1024, regle))
js = lambda: f'function {random.choice(mots)}{random.randint(0, 9**6)}(a){{return a+{random.random()}}}\n'
for n, k in (('sync', 12), ('async', 25), ('d0', 25), ('d1', 25), ('d2', 25)): ecris(f'{n}.js', rempli('window.__js=(window.__js||0)+1;\n', k * 1024, js))
T = [(10, '<meta charset="utf-8">'), (10, '<meta name="viewport" content="width=device-width">'), (9, '<title>Titre de la page</title>'), (8, '<link rel="preload" as="image" href="/hero.jpg" fetchpriority="high">'), (7, '<script async src="/async.js"></script>'), (5, '<script>window.reglages={a:1}</script>'), (5, '<script src="/sync.js"></script>')]
T += [(4, f'<link rel="stylesheet" href="/s{i}.css">') for i in range(3)] + [(3, '<link rel="preload" as="font" type="font/woff2" crossorigin href="/f.woff2">')] + [(2, f'<script defer src="/d{i}.js"></script>') for i in range(3)]
froid = [(0, f'<meta property="og:{random.choice(mots)}" content="{phrase(10)}">') for _ in range(16)] + [(0, '<link rel="icon" href="data:,">')] + [(0, '<script type="application/ld+json">' + json.dumps({'a': [phrase(12) for _ in range(12)]}) + '</script>')]
gros = (0, '<script type="application/ld+json">[' + rempli('', 30 * 1024, lambda: json.dumps({'t': phrase(12)}) + ',') + '0]</script>')
g = lambda *p: [t for t in T if t[0] in p]
O = {'capo': T + froid, 'inverse': (T + froid)[::-1], 'cms': g(10) + froid[:8] + g(9) + froid[8:] + g(4) + g(5) + g(7) + g(2) + g(8, 3), 'styles-avant-script': g(10, 9, 8, 7) + g(4) + g(5) + g(3, 2) + froid,
     'capo-image-apres-css': g(10, 9, 7, 5, 4) + g(8) + g(3, 2) + froid, 'capo-image-async-apres-css': g(10, 9, 5, 4) + g(8, 7) + g(3, 2) + froid,
     'capo-gros-json-fin': T + froid + [gros], 'gros-json-devant': g(10) + [gros] + T[2:] + froid}
CORPS = '<body><h1>Titre principal de la page</h1><img src="hero.jpg" width="780" height="585" alt="" fetchpriority="high" style="max-width:100%;height:auto">' + ''.join(f'<p>{phrase(40)}</p>' for _ in range(12))
page = lambda n, tete, corps=CORPS: ecris(n + '.html', '<!doctype html><html lang="fr"><head>' + '\n'.join(tete).replace('="/', '="').replace('url(/', 'url(') + '</head>' + corps + '</body></html>')
del O['capo-image-apres-css'], O['styles-avant-script']
for n, o in O.items(): page(n, [t for _, t in o])
# Un tiers : script synchrone rendu après 600 ms, connexion annoncée ; pas de préchargement de photo.
U = [(p, t) for p, t in T if 'hero' not in t and 'sync.js"></script>' != t[-18:]]; U = [(p, t) for p, t in U if '/sync.js' not in t]
U += [(8, '<link rel="preconnect" href="TIERS">'), (5, '<script src="TIERS/tiers.js?ms=600"></script>')]; U.sort(key=lambda x: -x[0])
u = lambda *p: [t for t in U if t[0] in p]
for n, o in {'tiers-capo': U + froid, 'tiers-inverse': (U + froid)[::-1], 'tiers-cms': u(10) + froid[:8] + u(9) + froid[8:] + u(4, 5, 7, 2, 8, 3)}.items(): page(n, [t for _, t in (o if n != 'tiers-cms' else u(10) + froid[:8] + u(9) + froid[8:] + u(4) + u(5) + u(7) + u(2) + u(8, 3))])
PRE = '<link rel="preconnect" href="TIERS">'; HAUT = u(10) + froid[:8]
page('tiers-capo-sans-preconnect', [t for _, t in U + froid if t != PRE])
page('tiers-cms-preconnect-en-tete', [t for _, t in HAUT] + [PRE] + [t for _, t in u(9) + froid[8:] + u(4) + u(5) + u(7) + u(2) + u(8, 3) if t != PRE])
page('tiers-cms-sans-preconnect', [t for _, t in HAUT + u(9) + froid[8:] + u(4) + u(5) + u(7) + u(2) + u(3)])
# Une page par blocage : LENT est un script synchrone de la même origine, rendu après 1 000 ms.
M = ['<meta charset="utf-8">', '<meta name="viewport" content="width=device-width">']; TI = '<title>Titre accentué é</title>'; LENT = '<script src="lent/bloque.js?ms=1000"></script>'; F = '<link rel="stylesheet" href="s0.css">'
page('titre-avant', M + [TI, LENT, F]); page('titre-apres', M + [LENT, TI, F])
G = "<script>(function(d){var s=d.createElement('script');s.async=1;s.src='injecte.js';d.head.appendChild(s)})(document)</script>"; FL = '<link rel="stylesheet" href="lent/lente.css?ms=1000">'
page('injection-avant', M + [TI, G, FL]); page('injection-apres', M + [TI, FL, G]); ecris('injecte.js', 'window.__i=1;')
D = ['<link rel="preconnect" href="TIERS">', '<script async src="d-async.js"></script>', '<style>@import "d-import.css";</style>', F.replace('s0', 'd-feuille'), '<link rel="preload" as="font" type="font/woff2" crossorigin href="f.woff2">', '<link rel="preload" as="image" href="d-prechargee.jpg">', '<link rel="modulepreload" href="d-module.js">', '<script defer src="d-defer.js"></script>']
for n in ('d-async', 'd-module', 'd-defer'): ecris(n + '.js', 'window.__d=1;')
for n in ('d-import', 'd-feuille'): ecris(n + '.css', 'h1{color:#123}')
photo('d-prechargee.jpg', 200, 50); photo('petite.jpg', 390, 50); photo('moyenne.jpg', 980, 50)
APPEL = CORPS.replace('hero.jpg', 'd-corps.jpg') + '<script>new Image().src="TIERS/vu.gif"</script>'; photo('d-corps.jpg', 390, 50)
page('decouverte', M + [TI, LENT] + D, APPEL); page('decouverte-csp', M + ["<meta http-equiv=\"content-security-policy\" content=\"default-src * 'unsafe-inline' data:\">", TI, LENT] + D, APPEL)
page('decouverte-temoin', M + [TI] + D, APPEL)
froides = [f'<meta property="og:{random.choice(mots)}" content="{phrase(10)}">' for _ in range(40)]
page('codage-avant', M + [TI] + froides + [F]); page('codage-apres', froides + M + [TI, F])
P = '<link rel="preload" as="image" imagesrcset="petite.jpg 390w, moyenne.jpg 980w" imagesizes="50vw">'
page('viewport-avant', M + [P, TI, F]); page('viewport-apres', [M[0], P, M[1], TI, F])
