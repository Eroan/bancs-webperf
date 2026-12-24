"""synthese.py : brut/ -> RESULTATS.md (médianes)"""
import json, os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append; lire = lambda f: open('brut/' + f).read()
def tab(tete, lignes): w('| ' + ' | '.join(tete) + ' |'); w('|' + '---|' * len(tete)); [w('| ' + ' | '.join(l) + ' |') for l in lignes]; w('')
def series(cle='cas'):
    D = {}
    for r in ('lent', 'rapide'):
        D[r] = defaultdict(list)
        for l in lire(r + '.jsonl').splitlines(): x = json.loads(l); D[r][x[cle]].append(x)
    return D
med = lambda L, k: st.median(x[k] for x in L)

D = series(); w('# Résultats : le coût des ajouts par défaut de WordPress sur le front\n'); w(f"Médianes de {min(len(v) for d in D.values() for v in d.values())} visites par cas et par réseau. " + ', '.join(lire('versions.txt').split('\n')).strip(', ') + '\n')
N = {'defaut': 'WordPress par défaut', 'emojis': 'sans emojis', 'globaux': 'sans styles globaux', 'anciens': 'sans `classic-theme-styles`', 'migrate': 'sans jQuery Migrate', 'reponse': 'sans `comment-reply`', 'liens': 'sans flux secondaires, shortlink, RSD, generator', 'tout': 'les six retraits ensemble', 'fichiers': '`styles_inline_size_limit` à 0', 'entieres': 'feuille de blocs entière'}
for th, tt in (('classique', 'Thème classique (Twenty Twenty-One)'), ('blocs', 'Thème de blocs (Twenty Twenty-Five)')):
    w(f'## {tt}\n'); L = []; b = {r: D[r]['defaut-' + th] for r in D}; poids = lambda x: med(x, 'html') + med(x, 'cssOctets') + med(x, 'jsOctets')
    for v, l in N.items():
        x = {r: D[r].get(f'{v}-{th}') for r in D}
        if not x['lent']: continue
        L.append([l, n(med(x['lent'], 'html') / 1000, 1), n(med(x['lent'], 'css') + med(x['lent'], 'js')), n(poids(x['lent']) / 1000, 1), '' if v == 'defaut' else f"{(poids(x['lent']) - poids(b['lent'])) / 1000:+.1f}".replace('.', ',')] + [n(med(x[r], 'fcp')) + ('' if v == 'defaut' else f" ({(med(x[r], 'fcp') / med(b[r], 'fcp') - 1) * 100:+.0f} %)") for r in ('lent', 'rapide')] + [n(med(x['lent'], 'lcp')), n(st.median([y['script'] for r in D for y in x[r]]))])
    tab(['Variante', 'HTML (Ko)', 'Feuilles et scripts (requêtes)', 'HTML, CSS et JS (Ko)', 'Écart (Ko)', 'Premier affichage, lent (ms)', 'Premier affichage, rapide (ms)', 'LCP, lent (ms)', 'JavaScript, processeur ÷ 4 (ms)'], L)
F = [x['froid'] for d in D.values() for l in d.values() for x in l]; assert set(F) == {1}
w(f"HTML, feuilles, scripts et photo servis par le cache de nginx dans les {len(F)} visites. Une seule réponse par visite n’en vient pas : l’avatar Gravatar du commentaire d’exemple.")

open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
