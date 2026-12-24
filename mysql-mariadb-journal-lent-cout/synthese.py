"""synthese.py : brut/ -> RESULTATS.md (médianes)"""
import os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append; V = open('brut/versions.txt').read().split('\n'); D = defaultdict(list); T = defaultdict(list)
for l in open('brut/mesures.tsv'):
    m, c, p, q, d, o = l.rstrip('\n').split('\t')
    if c != 'chauffe': D[m, c].append(int(q) / float(d)); T[m, c].append(int(o) / int(q))
NOM = [('temoin', 'aucun journal'), ('demi', 'journal lent, seuil 0,5 s'), ('zero', 'journal lent, seuil 0 (toutes les requêtes)'), ('detail', 'seuil 0, entrées détaillées'), ('general', 'journal général')]
w('# Résultats : ce que coûte un journal de requêtes\n')
w(f"Médianes de {min(map(len, D.values()))} passages. " + ' ; '.join(' '.join(x.split()[:2]) for x in V if x and '-ps' not in x) + '. Huit connexions, dix requêtes de WordPress, base en mémoire, deux processeurs.\n')
for m, t, ps in (('mariadb', 'MariaDB', '`performance_schema` activé (coupé d’usine)'), ('mysql', 'MySQL', '`performance_schema` coupé (activé d’usine)')):
    b = st.median(D[m, 'temoin']); w(f'## {t}\n'); w('| Réglage | Requêtes par seconde | Écart | Étendue | Journal, octets par requête |'); w('|---|---|---|---|---|')
    for c, l in NOM + [('schema', ps)]:
        L = D[m, c]; w(f"| {l} | {n(st.median(L))} | {'' if c == 'temoin' else f'{(st.median(L) / b - 1) * 100:+.0f} %'} | {n(min(L))} à {n(max(L))} | {n(st.median(T[m, c]))} |")
    w('')
    w(f"Au rythme mesuré, le seuil 0 écrit {n(st.median(D[m, 'zero']) * st.median(T[m, 'zero']) * 3600 / 1e9, 1)} Go par heure ; à 200 requêtes par seconde, {n(200 * st.median(T[m, 'zero']) * 86400 / 1e9, 1)} Go par jour.\n")
    assert st.median(T[m, 'demi']) < 1 < st.median(T[m, 'zero'])
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
