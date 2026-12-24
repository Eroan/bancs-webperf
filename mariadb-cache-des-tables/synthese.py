"""synthese.py : brut/ -> RESULTATS.md"""
import gzip, os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
q95 = lambda L: sorted(L)[int(.95 * len(L))]
O = []; w = O.append
def tab(tete, lignes): w('| ' + ' | '.join(tete) + ' |'); w('|' + '---|' * len(tete)); [w('| ' + ' | '.join(l) + ' |') for l in lignes]; w('')
B = [l.split('\t') for l in open('brut/bases.tsv')]; V = open('brut/versions.txt').read().strip().split('\n')
w('# Résultats : cache des tables ouvertes de MariaDB\n'); w(f"MariaDB {V[0]} ; {V[1]}. {len(B)} bases, {sum(int(b[3]) for b in B)} tables.\n")
for f, t in (('seul', 'Un client'), ('huit', 'Huit clients simultanés')):
    T = defaultdict(lambda: defaultdict(list)); E = defaultdict(dict); bad = 0
    for l in (gzip.open('brut/huit.tsv.gz', 'rt') if f == 'huit' else open('brut/seul.tsv')):
        c = l.rstrip('\n').split('\t')
        if c[0] == 'page': T[c[1]][c[2][0]].append(float(c[4])); bad += c[5] != '1'
        else: E[c[1], c[2]][c[3]] = c[4]
    tot = sum(len(x) for r in T.values() for x in r.values()); w(f'## {t}\n'); w(f'Témoins : {tot} pages, {bad} sans les 25 lignes attendues. Une page lit une ligne dans 25 tables d’un site. Deux passages séparés par « et ».\n')
    ouv = lambda r, p: int(E[r, p].get('Opened_tables') or E[r, p]['ouvertes']) / (len(T[r][p]) + (1600 if f == 'huit' else 0))
    tab(['`table_open_cache` / instances / `table_definition_cache`', 'médiane (ms)', '95e centile (ms)', 'tables rouvertes par page', 'instances actives en fin de passage', 'mémoire de `mariadbd` (Mo)'], [[r] + [' et '.join(g(r, p) for p in '12') for g in (lambda r, p: n(st.median(T[r][p]), 2), lambda r, p: n(q95(T[r][p]), 2), lambda r, p: n(ouv(r, p), 1), lambda r, p: E[r, p]['instances_actives'], lambda r, p: n(int(E[r, p]['memoire']) / 1024))] for r in T])
w('Huit clients : les réouvertures comptent aussi les 200 pages de chauffe de chaque client.')
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
