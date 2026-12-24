"""synthese.py : brut/ -> RESULTATS.md"""
import os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append; E = defaultdict(list); G = defaultdict(list)
for l in open('brut/exports.tsv'):
    m, c, p, a, b, t = l.split('\t')
    if p != '0': E[m, c].append((float(b) - float(a), int(t)))
for l in open('brut/pages.tsv'):
    m, c, p, t, le, ec, tot = l.split('\t')
    if p != '0': G[m, c].append((int(p), float(t), float(le), float(ec), float(tot)))
q = lambda L, x: sorted(L)[min(len(L) - 1, int(len(L) * x))]
NOM = {'aucun': 'aucun export', 'defaut': 'options d’usine', 'unique': '`--single-transaction`', 'gzip': '`--single-transaction`, gzip', 'zstd': '`--single-transaction`, zstd -3', 'zstd-nice': 'le même sous `nice -n 19`', 'backup': '`mariadb-backup`, flux non compressé'}
V = [l.split() for l in open('brut/versions.txt') if l.strip()]
w('# Résultats : exporter la base pendant que le site sert du trafic\n')
w(f"{min(map(len, E.values()))} exports par cas. " + ' ; '.join(f"{x[0].replace('mariadb', 'MariaDB').replace('mysql', 'MySQL')} {x[1]}, {n(int(x[2]))} métadonnées, {n(float(x[3]))} Mo" for x in V) + '. Cent pages par seconde, une sur cinq écrit.\n')
for m, t in (('mariadb', 'MariaDB'), ('mysql', 'MySQL')):
    w(f'## {t}\n'); w('| Export | Durée (s) | Fichier (Mo) | Lecture d’une page, médiane (ms) | 95e centile | Écriture, médiane (ms) | Écriture la plus longue (ms) | Pages rendues en plus d’une seconde |'); w('|---|---|---|---|---|---|---|---|')
    for c in NOM:
        if (m, c) not in E: continue
        L = G[m, c]; ec = [x[3] for x in L if x[3] > 0]
        w(f"| {NOM[c]} | {'' if c == 'aucun' else n(st.median(x[0] for x in E[m, c]), 1)} | {'' if c == 'aucun' else n(st.median(x[1] for x in E[m, c]) / 1e6)} | {n(st.median(x[2] for x in L), 1)} | {n(q([x[2] for x in L], .95), 1)} | {n(st.median(ec), 1)} | {n(max(ec))} | {sum(x[4] > 1000 for x in L)} sur {len(L)} |")
    w('')
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
