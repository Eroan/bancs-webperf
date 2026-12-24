"""genere.py <dossier> : même page, même premier écran, 0 à 190 Ko (gzip) de HTML en plus, en fin de page ou dans le head."""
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

css = rempli("body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:34px;line-height:1.15}img{display:block;max-width:100%;height:auto}\n", 10 * 1024, regle); ecris('s.css', css); photo('hero.jpg', 780, 60)
haut = '<h1>Titre principal de la page</h1><img src="/hero.jpg" width="780" height="585" alt="" fetchpriority="high">' + ''.join(f'<p>{phrase(40)}</p>' for _ in range(10))
bloc = lambda: f'<div class="e-con e-flex {random.choice(mots)}"><div class="e-con-inner"><div class="widget {random.choice(mots)}-{random.randint(100, 999)}"><h3>{phrase(4)}</h3><p>{phrase(14)}</p></div></div></div>'
etat = lambda: json.dumps({'id': random.randint(1, 10**9), 'nom': phrase(5), 'prix': random.randint(1, 900), 'texte': phrase(12)}) + ','
page = lambda tete, fin: f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="/s.css">{tete}</head><body>{haut}{fin}</body></html>'
ecris('temoin.html', page('', rempli('', 4096, bloc)))
for k in (20, 50, 90, 190):
    ecris(f'balises-{k}.html', page('', rempli('', 4096 + k * 1024, bloc)))
    ecris(f'donnees-{k}.html', page('', rempli('', 4096, bloc) + '<script type="application/json">[' + rempli('', k * 1024, etat) + '0]</script>'))
    ecris(f'styles-tete-{k}.html', page('<style>' + rempli('', k * 1024, regle) + '</style>', rempli('', 4096, bloc)))
ecris('tailles.json', json.dumps({n: [len(gzip.compress(open(f'{d}/{n}', 'rb').read(), 6)), os.path.getsize(f'{d}/{n}')] for n in sorted(os.listdir(d)) if n[-4:] != 'json'}))
