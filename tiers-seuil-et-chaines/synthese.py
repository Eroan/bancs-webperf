"""synthese.py : brut/ -> RESULTATS.md (médianes)"""
import json, os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append; lire = lambda f: [json.loads(l) for l in open('brut/' + f)]; med = lambda L, k: st.median(x[k] for x in L)
def tab(tete, lignes): w('| ' + ' | '.join(tete) + ' |'); w('|' + '---|' * len(tete)); [w('| ' + ' | '.join(l) + ' |') for l in lignes]; w('')
A = json.load(open('brut/attendus.json'))
N = {'d0': 'aucun tiers', **{f'd{k}': f'{k} domaine' + 's' * (k > 1) for k in (1, 2, 3, 4, 6, 8, 10)}, 'gestionnaire': 'gestionnaire de balises qui en insère neuf', 'gestionnaire-load': 'le même gestionnaire, inséré après `load`', 'low': '10 domaines, `async fetchpriority="low"`', 'defer': '10 domaines, `defer`', 'un-domaine': '10 scripts sur un seul domaine tiers', 'domaine-du-site': '10 scripts sur le domaine du site', 'synchrone': '1 domaine, script synchrone avant la feuille'}
R = (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')); D = {r: defaultdict(list) for r, _ in R}
for r, _ in R:
    for x in lire(r + '.jsonl'): D[r][x['cas']].append(x)
tout = [x for d in D.values() for L in d.values() for x in L]
w('# Résultats : nombre de domaines tiers, gestionnaire de balises et remèdes\n'); w('Fichier produit par `synthese.py`. ' + ' '.join(open('brut/versions.txt').read().split('\n')).strip() + f". Médianes de {min(len(L) for d in D.values() for L in d.values())} visites par page et par réseau, scripts tiers de 50 Ko compressés.\n")
w(f"Témoins : {len(tout)} visites ; scripts et domaines conformes à l'attendu sur {sum(x['scripts'] == A[x['cas']][0] and x['domaines'] == max(A[x['cas']][1], 1 if x['cas'] == 'domaine-du-site' else 0) for x in tout)} ; photo élément du LCP sur {sum(x['el'] == 'hero.jpg' for x in tout)}.\n")
for r, t in R:
    b = med(D[r]['d0'], 'lcp'); w(f'## {t}\n')
    tab(['Page', 'Premier affichage (ms)', 'LCP (ms)', 'min à max', 'Écart de LCP (ms)', 'Écart', 'LCP retardé de plus de 10 %', 'Photo demandée (ms)', 'Dernier tiers reçu (ms)', '`load` (ms)'],
        [[N[c], n(med(L, 'fcp')), n(med(L, 'lcp')), f"{n(min(x['lcp'] for x in L))} à {n(max(x['lcp'] for x in L))}", f"{med(L, 'lcp') - b:+.0f}", f"{(med(L, 'lcp') / b - 1) * 100:+.0f} %", f"{sum(x['lcp'] > b * 1.1 for x in L)} sur {len(L)}", n(med(L, 'photoDemandee')), n(med(L, 'finTiers')), n(med(L, 'load'))] for c in N for L in [D[r][c]] if L])
w('## Les trois moteurs, chacun face à sa page sans tiers\n')
for r, t in R:
    M = defaultdict(list)
    for x in lire(f'moteurs-{r}.jsonl'): M[x['moteur'], x['cas']].append(x)
    w(f'### {t}\n'); tab(['Page'] + [f'{m} : {k}' for m in ('Chrome', 'Firefox', 'WebKit') for k in ('photo reçue (ms)', 'premier affichage (ms)')],
        [[N[c]] + [y for m in ('chrome', 'firefox', 'webkit') for y in (f"{n(med(M[m, c], 'photo'))} ({med(M[m, c], 'photo') - med(M[m, 'd0'], 'photo'):+.0f})", n(med(M[m, c], 'fcp')))] for c in ('d0', 'd2', 'd4', 'd10', 'gestionnaire', 'synchrone')])
w(f"Médianes de {min(len(L) for L in M.values())} visites par moteur. Entre parenthèses : écart avec la page sans tiers du même moteur.")
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
