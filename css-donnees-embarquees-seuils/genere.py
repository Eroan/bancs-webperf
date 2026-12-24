"""genere.py <dossier> : icônes et police du premier écran, dans la feuille en base64 ou en fichiers."""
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

def png(n, graine):  # image de n octets environ, incompressible
    r = random.Random(graine); w = max(4, round((n / 3) ** .5)); l = b''.join(b'\0' + r.randbytes(3 * w) for _ in range(w)); c = lambda t, x: struct.pack('>I', len(x)) + t + x + struct.pack('>I', zlib.crc32(t + x)); return b'\x89PNG\r\n\x1a\n' + c(b'IHDR', struct.pack('>IIBBBBB', w, w, 8, 2, 0, 0, 0)) + c(b'IDAT', zlib.compress(l, 0)) + c(b'IEND', b'')
base = rempli("body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:34px;line-height:1.15}img{display:block;max-width:100%;height:auto}\n.i{{width:40px;height:40px;display:inline-block;margin-right:12px;background-size:cover}}\n".replace('{{', '{').replace('}}', '}'), 15 * 1024, regle)
page = lambda css, tete='': f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width">{tete}<link rel="stylesheet" href="/{css}"></head><body><h1>Titre principal de la page</h1><p>' + ''.join(f'<span class="i i{k}"></span>' for k in range(5)) + '</p>' + texte + '</body></html>'
texte = ''.join(f'<p>{phrase(40)}</p>' for _ in range(12)); b64 = lambda o: base64.b64encode(o).decode()
ecris('temoin.css', base); ecris('temoin.html', page('temoin.css'))
for total, nombre in ((2, 1), (10, 5), (50, 5), (100, 5)):
    P = [png(total * 1024 / nombre, 100 * total + k) for k in range(nombre)]
    for k, o in enumerate(P): open(f'{d}/ic{total}-{k}.png', 'wb').write(o)
    ecris(f'dedans-{total}.css', base + ''.join(f'.i{k}{{background-image:url(data:image/png;base64,{b64(o)})}}\n' for k, o in enumerate(P))); ecris(f'dedans-{total}.html', page(f'dedans-{total}.css'))
    ecris(f'fichiers-{total}.css', base + ''.join(f'.i{k}{{background-image:url(/ic{total}-{k}.png)}}\n' for k in range(nombre))); ecris(f'fichiers-{total}.html', page(f'fichiers-{total}.css'))
shutil.copy(os.environ['POLICE'], f'{d}/f.woff2'); F = open(f'{d}/f.woff2', 'rb').read(); face = lambda s: "@font-face{font-family:Banc;src:url(" + s + ") format('woff2');font-display:swap;font-weight:100 900}body{font-family:Banc,sans-serif}\n"
ecris('police-dedans.css', base + face('data:font/woff2;base64,' + b64(F))); ecris('police-dedans.html', page('police-dedans.css'))
ecris('police-fichier.css', base + face('/f.woff2')); ecris('police-fichier.html', page('police-fichier.css')); ecris('police-prechargee.html', page('police-fichier.css', '<link rel="preload" as="font" type="font/woff2" crossorigin href="/f.woff2">'))
ecris('tailles.json', json.dumps({n: [len(gzip.compress(open(f'{d}/{n}', 'rb').read(), 6)), os.path.getsize(f'{d}/{n}')] for n in sorted(os.listdir(d)) if n[-4:] != 'json'}))
