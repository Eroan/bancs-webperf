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

D = defaultdict(list); E = {}; P = []
for l in lire('mesures.tsv').splitlines():
    x = l.split('\t')
    if x[1].startswith('debit'): D[x[0], x[1], x[2]].append((float(x[3]), int(x[4]), float(x[5]))); continue
    assert x[6] == '200', l
    assert (x[1] == 'sans') == (x[5] == '0'), l
    D[x[0], x[1], x[2]].append((float(x[3]), int(x[4]), int(x[9]))); P += [x[2]] if x[2] not in P else []
m = lambda c, e, p, i=0: st.median(x[i] for x in D[c, e, p]); w('# Résultats : cache objet Redis, page par page\n'); w(', '.join(lire('versions.txt').split('\n')).strip(', ') + f". Médianes de {len(D['200', 'sans', P[0]])} lectures par page et par état ({len(D['200', 'vide', P[0]])} pour le cache vide). Aucun cache de page.\n")
for c, t in (('200', '200 produits, base locale'), ('10000', '10 000 produits, base locale'), ('10000-distante', '10 000 produits, base à 1 ms, Redis local')):
    w(f'## {t}\n')
    tab(['Page', 'SQL sans', 'SQL avec', 'Commandes Redis', 'Durée sans (ms)', 'Durée avec (ms)', 'Écart', 'Durée, cache vide (ms)', 'Écart, cache vide'], [[p, n(m(c, 'sans', p, 1)), n(m(c, 'avec', p, 1)), n(m(c, 'avec', p, 2)), n(m(c, 'sans', p)), n(m(c, 'avec', p)), f"{(m(c, 'avec', p) / m(c, 'sans', p) - 1) * 100:+.0f} %"] + ([n(m(c, 'vide', p)), f"{(m(c, 'vide', p) / m(c, 'sans', p) - 1) * 100:+.0f} %"] if (c, 'vide', p) in D else ['non joué', '']) for p in P])
w('## Débit, huit requêtes de front\n'); q = lambda c, e, p: ' et '.join(n(x[0], 0) for x in D[c, 'debit-' + e, p])
tab(['Base', 'Page', 'Sans cache objet (pages/s, deux passages)', 'Avec (pages/s)', 'Écart des moyennes', 'Échecs'], [[c.replace('10000', '10 000').replace('-distante', ' produits, base à 1 ms') if 'dist' in c else c.replace('10000', '10 000') + ' produits', p, q(c, 'sans', p), q(c, 'avec', p), f"{(st.mean(x[0] for x in D[c, 'debit-avec', p]) / st.mean(x[0] for x in D[c, 'debit-sans', p]) - 1) * 100:+.0f} %", str(sum(x[1] for e in ('sans', 'avec') for x in D[c, 'debit-' + e, p]))] for c in ('200', '10000', '10000-distante') for p in P if (c, 'debit-sans', p) in D])
w('Mémoire de Redis après chaque série : ' + ', '.join(l.replace('used_memory_human:', '').strip() for l in lire('catalogue.txt').splitlines() if 'used_memory' in l) + '.')

open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
