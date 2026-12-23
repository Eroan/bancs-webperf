"""Premier affichage et LCP de chaque page d'une visite, et cumul, par stratégie de CSS. Écrit RESULTATS.md."""
import collections, json, statistics as st
T = json.load(open('brut/variantes.json')); L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
G = collections.defaultdict(list)
for r in L: G[r['reseau'], r['v']].append(r['pages'])
N = {'bloquante': 'feuille bloquante partout', 'critique': '7 Ko critiques en ligne sur chaque page', 'premiere': 'critique sur la première page seulement', 'tout': 'toute la feuille en ligne'}
P = [p for r in L for p in r['pages']]; m = lambda k, i, c: st.median(v[i][c] for v in G[k]); f = lambda x: f'{x:.0f}'
cache = lambda i, c: collections.Counter('cache' if r['pages'][i][c] == 0 else 'aucune' if r['pages'][i][c] < 0 else 'réseau' for r in L)
o = ['# Résultats : CSS critique en ligne ou feuille externe, sur une visite de trois pages', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '. Processeur ralenti quatre fois.', '', '## Témoins', '',
     f"- {len(L)} visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; protocole {dict(collections.Counter(p['proto'] for p in P))} ; élément du LCP : {dict(collections.Counter(p['el'] for p in P))} ; CLS le plus fort : {max(p['cls'] for p in P)}.",
     f"- Script commun, provenance page 1, 2 puis 3 : {dict(cache(0, 'js'))}, {dict(cache(1, 'js'))}, {dict(cache(2, 'js'))}. Feuille : {dict(cache(0, 'css'))}, {dict(cache(1, 'css'))}, {dict(cache(2, 'css'))}.",
     f"- Connexion ouverte à la page 1 seulement : {'oui' if all(v[1]['connexion'] == 0 and v[2]['connexion'] == 0 and v[0]['connexion'] > 0 for g in G.values() for v in g) else 'NON'}.", '',
     '| Feuille | HTML transmis, feuille externe (Ko) | HTML, critique en ligne (Ko) | HTML, tout en ligne (Ko) |', '|---|---|---|---|']
ko = lambda x: f'{x / 1024:.1f}'.replace('.', ',')
for k in (14, 50, 100): o.append(f"| {k} Ko | {ko(T['html'][f'{k}b-2'])} | {ko(T['html'][f'{k}c-2'])} | {ko(T['html'][f'{k}t-2']) if k == 14 else ''} |")
for reseau, lib in (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')):
    for c, nom in (('fcp', 'premier affichage'), ('lcp', 'image principale (LCP)')):
        o += ['', f'## {lib} : {nom}', '', '| Feuille | Stratégie | Page 1 | Page 2 | Page 3 | Cumul des trois | min à max du cumul |', '|---|---|---|---|---|---|---|']
        for v in T['visites']:
            k = (reseau, v); s = [sum(p[c] for p in x) for x in G[k]]; a, b = v.split('-'); o.append(f"| {a} Ko | {N[b]} | {f(m(k, 0, c))} | {f(m(k, 1, c))} | {f(m(k, 2, c))} | {f(st.median(s))} | {min(s)} à {max(s)} |")
o += ['', 'Durées en millisecondes depuis le début de chaque navigation.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
