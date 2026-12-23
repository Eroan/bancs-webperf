#!/usr/bin/env python3
"""synthese.py : imprime RESULTATS.md depuis brut/"""
import collections
import statistics as st


def lire(f):
    P, E, bad = collections.defaultdict(list), collections.defaultdict(float), 0
    for l in open(f):
        c = l.rstrip('\n').split('\t')
        if c[0] == 'page':
            P[c[1], c[3], c[2]].append(float(c[4]))
            bad += c[5] != '1'
        else:
            E[c[1], c[2], c[3]] += float(c[4])
    return P, E, bad


def q(x, p):
    return sorted(x)[min(len(x) - 1, int(len(x) * p))]


T = ['1', '2']
B = [l.rstrip('\n').split('\t') for l in open('brut/bases.tsv')]
V = open('brut/versions.txt').read().split('\n')
gros = [b for b in B if b[0] == 'gros'][0]
pet = [int(b[2]) for b in B if b[0] != 'gros']
P, E, bad = lire('brut/pages.tsv')
M = list(dict.fromkeys(k[0] for k in P))
o = ['# Résultats', '', V[0] + '.', '',
     f"Données : {len(B)} bases, {sum(int(b[2]) for b in B)} Mo et {sum(int(b[3]) for b in B)} tables au total ; la grosse fait {gros[2]} Mo et {gros[1]} articles, les autres {min(pet)} à {max(pet)} Mo.",
     '', '## Taille du buffer pool', '',
     f"Témoins : {sum(map(len, P.values()))} pages mesurées, {bad} sans l'article attendu.", '',
     "Durée des requêtes d'une page (ms), connexion comprise ; entre parenthèses, les deux passages.", '',
     '| Buffer pool | petits sites : médiane | 95e centile | gros site : médiane | 95e centile | pages InnoDB lues sur disque par page web | taux de succès du pool | lecture moyenne (µs) |',
     '|---|---|---|---|---|---|---|---|']
for m in M:
    r = [f'| {m}']
    for t in ('petit', 'gros'):
        a, b = P[m, t, '1'], P[m, t, '2']
        for p in (.5, .95):
            r.append(f'{q(a + b, p):.2f} ({q(a, p):.2f} ; {q(b, p):.2f})')
    n = sum(len(P[m, t, x]) for t in ('petit', 'gros') for x in T)
    s = {k: sum(E[m, x, k] for x in T) for k in ('Innodb_buffer_pool_reads', 'Innodb_buffer_pool_read_requests', 'us', 'lect')}
    lus = s['Innodb_buffer_pool_reads']
    r.append(f'{lus / n:.1f}')
    r.append(f"{(1 - lus / s['Innodb_buffer_pool_read_requests']) * 100:.2f} %")
    r.append(f"{s['us'] / s['lect'] if s['lect'] else 0:.0f} |")
    o.append(' | '.join(r))

P, E, bad = lire('brut/tables.tsv')
M = list(dict.fromkeys(k[0] for k in P))
tout = {m: P[m, 'tables', '1'] + P[m, 'tables', '2'] for m in M}
som = {(m, k): sum(E[m, x, k] for x in T) for m in M for k in ('Opened_tables', 'Table_open_cache_overflows', 'Table_open_cache_misses', 'Table_open_cache_hits')}
ref = '24000 / 16'
o += ['', '## Cache des tables ouvertes', '',
      'Réglages lus sur le serveur (table_open_cache, instances, table_definition_cache, open_files_limit) : ' + ' ; '.join(x for x in V[1:] if x) + '.', '',
      f"Témoins : {sum(map(len, P.values()))} pages, {bad} sans les 25 lignes attendues. Une page lit une ligne dans 25 tables d'un site.", '',
      '| table_open_cache / instances | médiane (ms) | passages | 95e centile (ms) | tables ouvertes par page | débordements par page | échecs du cache |',
      '|---|---|---|---|---|---|---|']
for m in M:
    n = len(tout[m])
    mi, hi = som[m, 'Table_open_cache_misses'], som[m, 'Table_open_cache_hits']
    o.append(f"| {m} | {st.median(tout[m]):.2f} | {st.median(P[m, 'tables', '1']):.2f} ; {st.median(P[m, 'tables', '2']):.2f} | {q(tout[m], .95):.2f} | {som[m, 'Opened_tables'] / n:.1f} | {som[m, 'Table_open_cache_overflows'] / n:.1f} | {mi / (mi + hi) * 100:.1f} % |")
c = []
for m in M:
    ecart = (som[m, 'Opened_tables'] - som[ref, 'Opened_tables']) / len(tout[m])
    if m != ref and ecart > 1:
        c.append(f"{m} : {(st.median(tout[m]) - st.median(tout[ref])) * 1000 / ecart:.0f} µs")
o += ['', f"Coût d'une table rouverte, déduit de l'écart avec {ref} : " + (', '.join(c) or 'sans objet') + '.']
R = collections.defaultdict(list)
for l in open('brut/recherche.tsv'):
    m, n, ms, lus, art, lart, k = l.rstrip('\n').split('\t')
    R[m, 'première' if n == '0' else 'suivantes'].append((float(ms), int(lus), float(art), int(lart), int(k)))
o += ['', '## Recherche WordPress sur la grosse base (`LIKE` sur le titre et le contenu)', '',
      f"Témoins : {sum(map(len, R.values()))} recherches ; les 600 articles du petit site relus après chacune : {'oui' if all(x[4] == 600 for v in R.values() for x in v) else 'NON'}.", '',
      '| Buffer pool | recherche | durée médiane (ms) | pages lues sur disque (médiane) | relecture du petit site ensuite (ms) | pages relues |', '|---|---|---|---|---|---|']
for (m, n), v in R.items():
    o.append(f"| {m} | {n} | {st.median(x[0] for x in v):.0f} | {st.median(x[1] for x in v):.0f} | {st.median(x[2] for x in v):.2f} | {st.median(x[3] for x in v):.0f} |")
S, K, bad = collections.defaultdict(list), collections.defaultdict(list), 0
for l in open('brut/simultane.tsv'):
    c = l.rstrip('\n').split('\t')
    if c[0] == 'page':
        S[c[1]].append(float(c[4]))
        bad += c[5] != '1'
    elif c[0] == 'memoire':
        K[c[1]].append(int(c[3]) / 1024)
o += ['', '## Cache des tables ouvertes, huit clients simultanés', '', f"Témoins : {sum(map(len, S.values()))} pages, {bad} incomplètes.", '',
      '| table_open_cache / instances | médiane (ms) | 95e centile (ms) | mémoire de mysqld en fin de série (Mo, deux passages) |', '|---|---|---|---|']
for m, v in S.items():
    o.append(f"| {m} | {st.median(v):.2f} | {q(v, .95):.2f} | {' ; '.join(f'{x:.0f}' for x in K[m])} |")
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n')
print('\n'.join(o))
