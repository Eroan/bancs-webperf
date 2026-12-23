"""Tailles, durées des suppressions, médianes de pages. Écrit RESULTATS.md."""
import collections, statistics as st
G = collections.OrderedDict(); C = set()
for l in open('brut/pages.tsv'):
    e, p, ms, code, o = l.rstrip('\n').split('\t'); G.setdefault(e, collections.defaultdict(list))[p].append(float(ms)); C.add(code)
f = lambda x: f'{x:.1f}'.replace('.', ',')
o = ['# Résultats : 100 000 révisions, effet sur les pages et coût du nettoyage', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt')) + '. Buffer pool de 128 Mo.', '', '## Taille de `wp_posts`', '', '| Moment | Lignes | dont révisions | Données et index (Mo) | Espace libre annoncé (Mo) | Fichier sur le disque (Mo) |', '|---|---|---|---|---|---|']
T = [l.rstrip('\n').split('\t') for l in open('brut/tailles.tsv')]; F = {t[0][8:]: t[1] for t in T if t[0].startswith('fichier ')}
o += ['| ' + ' | '.join(t + [F[t[0]]]) + ' |' for t in T if not t[0].startswith('fichier ')]
o += ['', '## Durée des gestes (s)', '', '| Geste | Durée |', '|---|---|'] + ['| ' + ' | '.join(l.rstrip('\n').replace('.', ',').split('\t')) + ' |' for l in open('brut/durees.tsv')]
P = list(next(iter(G.values())).keys()); P = [p for p in ('accueil', 'article', 'recherche', 'liste admin', 'éditeur')]
o += ['', '## Pages (ms, médiane, minimum à maximum)', '', f"{'/'.join(map(str, sorted({len(v) for g in G.values() for v in g.values()})))} chargements par case, codes {'/'.join(sorted(C))}.", '', '| Moment | ' + ' | '.join(P) + ' |', '|---' * (len(P) + 1) + '|']
o += [f'| {e} | ' + ' | '.join(f'{f(st.median(g[p]))} ({f(min(g[p]))} à {f(max(g[p]))})' for p in P) + ' |' for e, g in G.items()]
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
