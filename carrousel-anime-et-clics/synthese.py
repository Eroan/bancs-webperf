"""Occupation du fil principal et durée des clics par façon d'animer. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for l in open('brut/mesures.jsonl')]; G = collections.defaultdict(list)
for r in L: G[r['cpu'], r['v']].append(r)
N = {'aucun': 'aucun carrousel', 'fixe': 'carrousel immobile', 'css-transform': 'animation CSS de `transform`', 'css-left': 'animation CSS de `left`', 'js-transform': 'JavaScript, `transform` à chaque image', 'js-left': 'JavaScript, `left` à chaque image', 'js-left-lecture': 'JavaScript, `left`, largeurs relues et écrites à chaque image'}
f = lambda x: f'{x:.1f}'.replace('.', ','); m = lambda k, c: f(st.median(r[c] for r in G[k])); q = lambda D, p: sorted(D)[min(len(D) - 1, int(len(D) * p))]
att = {v: v not in ('aucun', 'fixe') for v in N}
o = ['# Résultats : un carrousel qui bouge ralentit-il les clics ailleurs ?', '', 'Fichier produit par `synthese.py`. ' + open('brut/versions.txt').read().strip() + '.', '', '## Témoins', '',
     f"- {len(L)} pages, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; clics relevés : {sum(len(r['clics']) for r in L)} sur {20 * len(L)} ; le carrousel bouge là où il doit, et là seulement : {'oui' if all((r['bouge'] or False) == att[r['v']] for r in L) else 'NON'}."]
for cpu in (4, 10):
    o += ['', f'## Processeur ralenti {cpu} fois', '', '| Carrousel | Fil principal occupé (% du temps) | dont script | dont style | dont mise en page | Clic, médiane (ms) | 98e centile | plus long |', '|---|---|---|---|---|---|---|---|']
    for v in N:
        k = (cpu, v); D = [d for r in G[k] for d in r['clics']]; o.append(f"| {N[v]} | {m(k, 'taches')} | {m(k, 'script')} | {m(k, 'style')} | {m(k, 'page')} | {st.median(D):.0f} | {q(D, .98)} | {max(D)} |")
o += ['', 'Clic : durée Event Timing (pas de 8 ms) d’un bouton qui travaille 4 ms puis ouvre un menu au-dessus du carrousel. Occupation relevée pendant 1,5 s sans clic.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
