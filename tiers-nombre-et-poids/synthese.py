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

D = series(); w('# Résultats : scripts tiers, poids, domaines ou calcul\n'); w(f"Médianes de {min(len(v) for d in D.values() for v in d.values())} visites par cas et par réseau. " + ' '.join(lire('versions.txt').split('\n')).strip() + '\n')
G = [('Photo dans le HTML : poids, sur dix domaines', ['0-0', '250-10', '500-10', '1000-10', '2000-10']), ('Photo dans le HTML : nombre de domaines, à 500 Ko', ['500-1', '500-5', '500-10', '500-15', '500-30']), ('Photo dans le HTML : moment et calcul', ['1000-10', '1000-10-corps', '1000-10-load', '500-10', '500-10-calcul']), ('Photo insérée par un script maison', ['0-0-tard', '500-10-tard', '2000-10-tard', '2000-10-load-tard', '500-10-tard-calcul', '500-10-load-tard-calcul'])]
def nom(c):
    p = c.split('-'); s = {'corps': 'en fin de corps', 'load': 'après `load`', 'tard': '', 'calcul': '100 ms de calcul par script'}
    return 'aucun tiers' if p[0] == '0' else ', '.join([f'{n(int(p[0]))} Ko, {p[1]} domaine' + ('s' if int(p[1]) > 1 else '')] + [s[x] for x in p[2:] if s[x]])
for r, t in (('lent', 'Réseau lent (1,6 Mbit/s, 150 ms)'), ('rapide', 'Réseau rapide (9 Mbit/s, 60 ms)')):
    w(f'## {t}\n')
    for g, C in G:
        w(f'### {g}\n'); b = med(D[r]['0-0-tard' if 'insérée' in g else '0-0'], 'lcp')
        tab(['Tiers', 'Premier affichage (ms)', 'LCP (ms)', 'Écart de LCP', 'Scripts maison exécutés (ms)', '`load` (ms)', 'Tâches longues, au-delà de 50 ms (ms)', 'Visites au LCP retardé de plus de 10 %'], [[nom(c), n(med(L, 'fcp')), n(med(L, 'lcp')), f"{(med(L, 'lcp') / b - 1) * 100:+.0f} %", n(med(L, 'dcl')), n(med(L, 'load')), n(med(L, 'longues')), f"{sum(x['lcp'] > b * 1.1 for x in L)} sur {len(L)}"] for c, L in ((c, D[r][c]) for c in C)])
w('## Les trois moteurs, chacun face à sa page sans tiers\n'); M = defaultdict(list)
for r in ('lent', 'rapide'):
    for l in lire(f'moteurs-{r}.jsonl').splitlines(): x = json.loads(l); M[r, x['moteur'], x['cas']].append(x)
for r in ('lent', 'rapide'):
    w(f'### Réseau {r}\n'); L = []
    for s in ('', '-tard'):
        for m in ('chrome', 'firefox', 'webkit'):
            z = med(M[r, m, '0-0' + s], 'photo'); a, b = M[r, m, '500-10' + s], M[r, m, '2000-10' + s]; L.append([m.capitalize().replace('Webkit', 'WebKit'), 'insérée par script' if s else 'dans le HTML', n(z), f"{n(med(a, 'photo'))} ({med(a, 'photo') - z:+.0f})", f"{n(med(b, 'photo'))} ({med(b, 'photo') - z:+.0f})", n(med(b, 'photoDemandee')), n(st.median(x['tiersDemandes'][0] for x in b)), n(st.median(x['tiersPremierOctet'][1] for x in b))])
    tab(['Moteur', 'Photo', 'Photo reçue, sans tiers (ms)', '500 Ko de tiers', '2 000 Ko de tiers', 'Photo demandée (ms)', 'Premier tiers demandé (ms)', 'Deuxième tiers, premier octet (ms)'], L)
w(f"Médianes de {min(len(v) for v in M.values())} visites par moteur, page et réseau. Les tiers sont ceux de la page à 2 000 Ko dans les trois dernières colonnes.")
assert all(x['domaines'] == int(c.split('-')[1]) for d in D.values() for c, L in d.items() for x in L)

open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
