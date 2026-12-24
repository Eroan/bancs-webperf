"""prepare.py <dossier> : photos du jeu Kodak (sans perte), encodées au même niveau perçu (SSIMULACRA2 le plus proche de 70).
Une grande image de 1536 x 1024 assemblée de quatre photos, et douze photos de 768 x 512 pour la galerie."""
import json, os, re, subprocess, sys, urllib.request
from PIL import Image

d = sys.argv[1]
os.makedirs(d, exist_ok=True)
C = os.path.expanduser('~/.cache/banc-kodak')
os.makedirs(C, exist_ok=True)


def kodak(i):
    f = f'{C}/kodim{i:02d}.png'
    if not os.path.exists(f):
        urllib.request.urlretrieve(f'https://r0k.us/graphics/kodak/kodak/kodim{i:02d}.png', f)
    return Image.open(f).convert('RGB')


def ex(*a):
    r = subprocess.run([str(x) for x in a], capture_output=True)
    assert r.returncode == 0, (a, r.stderr[-300:])
    return r.stdout.decode(errors='replace')


# nom : (extension, qualité mini, maxi, encodage, décodage en PNG)
ENC = {
    'jpeg': ('jpg', 30, 95, lambda s, q, f: ex('cjpeg', '-quality', q, '-baseline', '-optimize', '-outfile', f, s + '.ppm'), lambda f, o: Image.open(f).save(o)),
    'jpeg-progressif': ('jpg', 30, 95, lambda s, q, f: ex('cjpeg', '-quality', q, '-progressive', '-outfile', f, s + '.ppm'), lambda f, o: Image.open(f).save(o)),
    'webp': ('webp', 30, 95, lambda s, q, f: ex('cwebp', '-quiet', '-m', 6, '-q', q, s + '.png', '-o', f), lambda f, o: ex('dwebp', '-quiet', f, '-o', o)),
    'avif': ('avif', 30, 90, lambda s, q, f: ex('avifenc', '-q', q, '-s', 6, '-y', '420', '-d', 8, s + '.png', f), lambda f, o: ex('avifdec', f, o)),
    'avif-10-bits': ('avif', 30, 90, lambda s, q, f: ex('avifenc', '-q', q, '-s', 6, '-y', '420', '-d', 10, s + '.png', f), lambda f, o: ex('avifdec', '-d', 8, f, o)),
    'jxl': ('jxl', 40, 95, lambda s, q, f: ex('cjxl', '-q', q, s + '.png', f), lambda f, o: ex('djxl', f, o)),
}


def note(s, f, dec):
    dec(f, f'{d}/t.png')
    return float(re.findall(r'-?[\d.]+', ex('ssimulacra2', s + '.png', f'{d}/t.png'))[0])


def encode(nom, src, cible=70):
    ext, a, b, enc, dec = ENC[nom]
    f = f'{src}-{nom}.{ext}'
    vus = {}
    while a <= b:
        q = (a + b) // 2
        enc(src, q, f)
        vus[q] = note(src, f, dec)
        if vus[q] < cible:
            a = q + 1
        else:
            b = q - 1
    q = min(vus, key=lambda q: abs(vus[q] - cible))
    enc(src, q, f)
    return {'q': q, 'note': round(vus[q], 1), 'octets': os.path.getsize(f)}


R = {}
im = Image.new('RGB', (1536, 1024))
for k, i in enumerate((3, 7, 13, 23)):
    im.paste(kodak(i), (768 * (k % 2), 512 * (k // 2)))
im.save(f'{d}/grande.png')
im.save(f'{d}/grande.ppm')
R['grande'] = {e: encode(e, f'{d}/grande') for e in ENC}
for i in (1, 2, 3, 5, 7, 8, 12, 13, 15, 16, 20, 23):
    im = kodak(i)
    im.save(f'{d}/k{i}.png')
    im.save(f'{d}/k{i}.ppm')
    R[f'k{i}'] = {e: encode(e, f'{d}/k{i}') for e in ENC if e not in ('jpeg-progressif', 'avif-10-bits')}
json.dump(R, open(f'{d}/encodages.json', 'w'), indent=1)
for e in ('jpeg', 'webp', 'avif', 'jxl'):
    print(e, R['grande'][e], 'galerie', sum(R[k][e]['octets'] for k in R if k != 'grande'), [R[k][e]['note'] for k in R if k != 'grande'])
