"""Ce que coûte une table d'Action Scheduler d'un million de lignes. Écrit RESULTATS.md."""
import collections, statistics as st
lis = lambda n: [l.rstrip('\n').split('\t') for l in open(f'brut/{n}.tsv') if l.strip()]
Vo, Ge, Pa = lis('volumes'), lis('gestes'), lis('pages')
E = {'1000+0': '1 000 terminées', '100000+0': '100 000 terminées', '1000000+0': '1 million terminées', '1000000+100000': '1 million terminées, 100 000 en retard'}
f = lambda x, d=1: f'{x:.{d}f}'.replace('.', ','); esp = lambda n: f'{int(n):,}'.replace(',', ' ')
g, p, val = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(set)
for e, k, ms, v in Ge: g[k, e].append(float(ms)); val[k].add(v)
for e, n, code, t, b, m in Pa: p[n, e].append((code, float(t) * 1000, *map(float, b.split()), int(m)))
o = ['# Résultats : une table d’Action Scheduler d’un million de lignes', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt')) + '.', '', '## Témoins', '',
     f"- Pages en 200 : {sum(r[0] == '200' for v in p.values() for r in v)} sur {len(Pa)} ; contenu attendu présent : {sum(r[6] > 0 for v in p.values() for r in v)}. Passages par case : {'/'.join(sorted({str(len(v)) for v in p.values()}))} pages, {'/'.join(sorted({str(len(v)) for v in g.values()}))} gestes.",
     '- Valeurs rendues par geste : ' + ' ; '.join(f"{k} : {'/'.join(sorted(v))}" for k, v in val.items()) + '.', '', '## Volumes', '', '| État | Actions | Lignes de journal | Taille des tables, approchée (Mo) |', '|---|---|---|---|']
for v in Vo: o.append(f"| {E[v[0] + '+' + v[1]]} | {esp(v[2])} | {esp(v[3])} | {esp(v[4])} |")
o += ['', '## Pages', '', '| Page | ' + ' | '.join(E.values()) + ' | Requêtes sur ces tables |', '|---|' + '---|' * (len(E) + 1)]
for n in dict.fromkeys(r[1] for r in Pa): o.append(f'| {n} : durée | ' + ' | '.join(f(st.median(r[1] for r in p[n, e]), 0) for e in E) + f" | {'/'.join(sorted({str(int(r[4])) for e in E for r in p[n, e]}))} |"); o.append(f'| {n} : SQL sur ces tables | ' + ' | '.join(f(st.median(r[5] for r in p[n, e])) for e in E) + ' | |')
o += ['', '## Gestes', '', '| Geste | ' + ' | '.join(E.values()) + ' |', '|---|' + '---|' * len(E)]
for k in dict.fromkeys(r[1] for r in Ge): o.append(f'| {k} | ' + ' | '.join(f(st.median(g[k, e]), 2) for e in E) + ' |')
o += ['', 'Durées en millisecondes, médianes.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
