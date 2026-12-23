"""genere.py <dossier> : grille de douze cartes, mêmes photos en six largeurs, quatre façons d'écrire sizes."""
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
W = (300, 600, 900, 1200, 1600, 2048)
for w in W: subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '75', '--resampleWidth', str(w), os.environ['IMAGE'], '--out', f'{d}/w{w}.jpg'], check=True, capture_output=True)
for i in range(12):
    for w in W: shutil.copy(f'{d}/w{w}.jpg', f'{d}/p{i}-{w}.jpg')
css = '<style>body{margin:0;font:400 16px/1.4 sans-serif}.g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;padding:12px;max-width:1200px;margin:auto}@media(min-width:768px){.g{grid-template-columns:repeat(4,minmax(0,1fr))}}img{width:100%;height:auto;display:block}</style>'
JUSTE, WP = '(min-width: 1224px) 291px, (min-width: 768px) 25vw, 50vw', '(max-width: 2048px) 100vw, 2048px'
S = {'juste': (JUSTE, JUSTE), 'absent': (None, None), 'wordpress-sans-auto': (WP, WP), 'wordpress-auto': (WP, 'auto, ' + WP)}
for n, (haut, bas) in S.items():
    o = ''
    for i in range(12):
        s = haut if i < 4 else bas; o += f'<div><img src="/p{i}-1200.jpg" srcset="' + ', '.join(f'/p{i}-{w}.jpg {w}w' for w in W) + '"' + (f' sizes="{s}"' if s else '') + (' loading="lazy"' if i > 3 else (' fetchpriority="high"' if i == 0 else '')) + f' width="2048" height="1365" alt=""><p>{phrase(3)}</p></div>'
    ecris(n + '.html', page(css, f'<div class="g">{o}</div>'))
print({w: os.path.getsize(f'{d}/w{w}.jpg') for w in W})
