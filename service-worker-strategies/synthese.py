"""synthese.py : brut/ -> RESULTATS.md (médianes)"""
import json, os, re, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
def journal(f): return [(float(a), int(s), u) for a, s, u in (l.strip().split(' ', 2) for l in open('brut/' + f)) if re.search(r'\.(css|js|jpg)$', u) and not u.endswith('sw.js')]
O = []; w = O.append; lire = lambda f: [json.loads(l) for l in open('brut/' + f)]; med = lambda L, k: st.median(x[k] for x in L)
def tab(tete, lignes): w('| ' + ' | '.join(tete) + ' |'); w('|' + '---|' * len(tete)); [w('| ' + ' | '.join(l) + ' |') for l in lignes]; w('')
N = {'sans': 'sans service worker, statiques en `immutable`', 'muet': 'service worker sans gestionnaire `fetch`', 'relais': 'relais de toutes les requêtes', 'statiques': 'statiques depuis le cache, navigation non interceptée', 'reseau': 'HTML réseau d’abord, statiques depuis le cache', 'reseau-precharge': 'le même, avec `navigationPreload`', 'cache': 'HTML et statiques depuis le cache', 'court': 'sans service worker, statiques en `no-cache`', 'statiques-court': 'statiques en `no-cache` servis par le service worker'}
E = {'sans': '', 'actif': 'actif', 'arrete': 'arrêté'}; R = (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms'))
w('# Résultats : service worker contre cache HTTP, page suivante\n'); w('Fichier produit par `synthese.py`. ' + ' '.join(open('brut/versions.txt').read().split('\n')).strip() + '.\n')
for r, t in R:
    X = lire(r + '.jsonl'); G = defaultdict(list); J = journal(r + '-nginx.log')
    for x in X: x['statiques'] = sum(x['debut'] <= a <= x['fin'] and f"/{x['v']}/" in u for a, s, u in J); G[x['v'], x['etat']].append(x)
    b = G['sans', 'sans']; w(f'## {t}\n')
    w(f"Témoins : {len(X)} visites, médianes de {min(map(len, G.values()))} par case ; page contrôlée par son service worker sur {sum(x['controle'] for x in X if x['v'] not in ('sans', 'court'))} sur {sum(x['v'] not in ('sans', 'court') for x in X)}.\n")
    tab(['Seconde page', 'État du service worker', 'Premier octet (ms)', 'FCP (ms)', 'Écart de FCP', 'LCP (ms)', 'Écart de LCP', 'min à max du LCP', 'Démarrage lu dans la page (ms)', 'Feuille obtenue en (ms)', 'Statiques demandés au serveur'],
        [[N[v], E[e], n(med(L, 'premierOctet')), n(med(L, 'fcp')), f"{med(L, 'fcp') - med(b, 'fcp'):+.0f}", n(med(L, 'lcp')), f"{med(L, 'lcp') - med(b, 'lcp'):+.0f}", f"{n(min(x['lcp'] for x in L))} à {n(max(x['lcp'] for x in L))}", '' if L[0]['demarrage'] is None else n(med(L, 'demarrage')), n(med(L, 'feuille')), n(med(L, 'statiques'))] for v in N for e in E for L in [G[v, e]] if L])
w('## Trois moteurs, service worker actif, HTTP/1.1 sur `localhost`\n')
for r, t in R:
    M = defaultdict(list)
    J = journal(f'moteurs-{r}-nginx.log')
    for x in lire(f'moteurs-{r}.jsonl'): x['statiques'] = sum(x['debut'] <= a <= x['fin'] and f"/{x['v']}/" in u for a, s, u in J); M[x['moteur'], x['v']].append(x)
    w(f'### {t}\n'); tab(['Seconde page'] + [f'{m} : {k}' for m in ('Chrome', 'Firefox', 'WebKit', 'WebKit, navigation privée') for k in ('premier affichage (ms)', 'photo chargée (ms)', 'statiques demandés')], [[N[v]] + [y for m in ('chrome', 'firefox', 'webkit', 'webkit-prive') for y in [f"{n(med(M[m, v], k))} ({med(M[m, v], k) - med(M[m, 'sans'], k):+.0f})" for k in ('fcp', 'photo')] + [n(med(M[m, v], 'statiques'))]] for v in ('sans', 'relais', 'statiques', 'cache')])
w(f"Médianes de {min(map(len, M.values()))} visites. Entre parenthèses : écart avec la page sans service worker du même moteur. Profil persistant neuf à chaque visite, sauf « navigation privée » (contexte ordinaire de Playwright).")
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
