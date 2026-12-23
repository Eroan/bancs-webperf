"""genere.py <dossier> <image.jpg> : une page par poids de feuille (Ko transmis en gzip), bloquante ou avec CSS critique en ligne."""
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
corps = ''.join(f'<h2>{phrase(5)}</h2><p>{phrase(60)}</p>' for _ in range(8))
texte = phrase(40)
open(f'{d}/app.js', 'w').write('var t=[];\n' + ''.join(f't.push("{phrase(9)}");\n' for _ in range(2200)))
shutil.copy(image, f'{d}/hero.jpg')
def page(nom, tete):
    h = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width">{tete}<script src="/app.js" defer></script></head><body><h1>Titre principal de la page</h1><img src="/hero.jpg" width="1200" height="900" fetchpriority="high" alt=""><p>{texte}</p><div class="bas">{corps}</div></body></html>'
    open(f'{d}/{nom}.html', 'w').write(h); return gz(h)
T = {'variantes': [], 'feuilles': {}, 'html': {}}
T['html']['0-aucune'] = page('0-aucune', f'<style>{base}</style>'); T['variantes'].append('0-aucune')
for k in (7, 14, 30, 50, 100, 200):
    f = jusqua(critique, k * 1024) if k > 7 else critique
    open(f'{d}/s{k}.css', 'w').write(f); T['feuilles'][k] = [gz(f), len(f)]
    n = f'{k}-bloquante'; T['html'][n] = page(n, f'<link rel="stylesheet" href="/s{k}.css">'); T['variantes'].append(n)
    if k >= 14:
        n = f'{k}-critique'; T['html'][n] = page(n, f'<style>{critique}</style><link rel="stylesheet" href="/s{k}.css" media="print" onload="this.media=\'all\'">'); T['variantes'].append(n)
json.dump(T, open(f'{d}/variantes.json', 'w'))
