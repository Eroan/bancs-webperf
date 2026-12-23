"""genere.py <dossier> <image.jpg> : trois pages par stratégie de CSS et par poids de feuille (Ko transmis en gzip)."""
import gzip, json, random, shutil, sys
d, image = sys.argv[1:]
random.seed(7)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
gz = lambda t: len(gzip.compress(t.encode(), 6))
regle = lambda i: f".{random.choice(mots)}-{i} .{random.choice(mots)}{{margin:{random.randint(0, 90)}px;color:#{random.randint(0, 0xffffff):06x};padding:{random.randint(0, 40)}px {random.randint(0, 40)}px;display:flex;border-radius:{random.randint(0, 20)}px}}\n"
base = "body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:40px;line-height:1.15}h2{font-size:26px}img{width:100%;height:auto;display:block}.bas{margin-top:900px}\n"
def jusqua(debut, cible):
    t, i = debut, 0
    while gz(t) < cible:
        t += ''.join(regle(i + k) for k in range(8)); i += 8
    return t
critique = jusqua(base, 7 * 1024)
open(f'{d}/app.js', 'w').write('var t=[];\n' + ''.join(f't.push("{phrase(9)}");\n' for _ in range(2200)))
corps = [(phrase(40), ''.join(f'<h2>{phrase(5)}</h2><p>{phrase(60)}</p>' for _ in range(8))) for _ in range(3)]
for i in (1, 2, 3): shutil.copy(image, f'{d}/hero{i}.jpg')
T = {'html': {}, 'feuilles': {}, 'visites': {}}
def page(nom, i, tete):
    t, c = corps[i - 1]
    h = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width">{tete}<script src="/app.js" defer></script></head><body><h1>Titre principal de la page</h1><img src="/hero{i}.jpg" width="1200" height="900" fetchpriority="high" alt=""><p>{t}</p><div class="bas">{c}</div></body></html>'
    open(f'{d}/{nom}-{i}.html', 'w').write(h); T['html'][f'{nom}-{i}'] = gz(h)
for k in (14, 50, 100):
    f = jusqua(critique, k * 1024); open(f'{d}/s{k}.css', 'w').write(f); T['feuilles'][k] = gz(f)
    for i in (1, 2, 3):
        page(f'{k}b', i, f'<link rel="stylesheet" href="/s{k}.css">')
        page(f'{k}c', i, f'<style>{critique}</style><link rel="stylesheet" href="/s{k}.css" media="print" onload="this.media=\'all\'">')
        if k == 14: page(f'{k}t', i, f'<style>{f}</style>')
    T['visites'][f'{k}-bloquante'] = [f'{k}b-{i}' for i in (1, 2, 3)]
    T['visites'][f'{k}-critique'] = [f'{k}c-{i}' for i in (1, 2, 3)]
    T['visites'][f'{k}-premiere'] = [f'{k}c-1', f'{k}b-2', f'{k}b-3']
    if k == 14: T['visites'][f'{k}-tout'] = [f'{k}t-{i}' for i in (1, 2, 3)]
json.dump(T, open(f'{d}/variantes.json', 'w'))
