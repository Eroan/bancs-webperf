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

D = defaultdict(list)
for l in lire('mesures.jsonl').splitlines(): x = json.loads(l); D[x['cas']].append(x)
w('# Résultats : `preconnect` devant un script du même tiers, WebKit\n'); w(f"Médianes de {min(len(v) for v in D.values())} visites par cas. " + ' '.join(lire('versions.txt').split('\n')).strip() + '\n')
K = {'clair': 'HTTP/1.1 en clair', 'h1': 'HTTP/1.1 sur TLS', 'h2': 'HTTP/2 sur TLS'}; duree = lambda L: st.median(x['fin'] - x['debut'] for x in L)
w('## Script synchrone juste après l’indice\n')
tab(['Tiers', 'Réponse du tiers', 'Premier affichage sans indice (ms)', 'Avec `preconnect` (ms)', 'Écart (ms)', 'Avec `preconnect crossorigin` (ms)', 'Écart (ms)'], [[K[k], 'immédiate' if m == 0 else 'après 600 ms', n(a), n(b), f'{b - a:+.0f}', n(c), f'{c - a:+.0f}'] for k in K for m in (0, 600) for a, b, c in [[med(D[f'{k}-{i}-{m}'], 'fcp') for i in ('sans', 'avec', 'crossorigin')]]])
w('## Script demandé 2,5 s après l’indice\n')
tab(['Tiers', 'Durée de la requête sans indice (ms)', 'Avec `preconnect` (ms)', 'Écart (ms)'], [[K[k], n(a), n(b), f'{b - a:+.0f}'] for k in K for a, b in [[duree(D[f'{k}-{i}-tard']) for i in ('sans', 'avec')]]])

open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
