"""Médianes par réseau et mode d'import. Écrit RESULTATS.md."""
import collections, statistics as st
G = collections.defaultdict(list)
for l in open('brut/mesures.tsv'):
    r, m, d, q, mo, c, t0, n0, x0, t1, n1, x1, *p = l.rstrip('\n').split('\t'); G[r, m].append(dict(d=float(d), q=int(q), mo=float(mo), c=int(c), titre=t1, nb=n1, cache=x1, p=p))
f = lambda x, n=2: f'{x:.{n}f}'.replace('.', ',')
N = {'rien': 'aucun réglage', 'ajouts': '`wp_suspend_cache_addition`', 'comptes': '`wp_defer_term_counting`', 'ajouts+comptes': 'les deux', 'tout': 'les deux et `wp_suspend_cache_invalidation`', 'sans-redis': '`WP_REDIS_DISABLED` et `wp_defer_term_counting`'}
o = ['# Résultats : importer des articles avec un cache objet Redis', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '.', '', f"{'/'.join(sorted({str(len(v)) for v in G.values()}))} passages par case, @A@ articles par passage.", '']
A = 0
for r, lib in (('local', 'Redis sur la même machine'), ('distant', 'Redis à 0,5 ms')):
    o += [f'## {lib}', '', '| Réglage | Durée (s) | min à max | Requêtes SQL | Commandes Redis | Pic de mémoire (Mio) | Dernier article vu ensuite | Compteur de la catégorie ensuite |', '|---|---|---|---|---|---|---|---|']
    for m, n in N.items():
        v = G[r, m]; k = lambda c: st.median(x[c] for x in v); vu = collections.Counter('le nouveau' if x['titre'].startswith('Import') else 'un ancien' for x in v); cp = collections.Counter(x['nb'] for x in v)
        A = max(A, int(max(cp, key=lambda z: int(z))))
        o.append(f"| {n} | {f(k('d'))} | {f(min(x['d'] for x in v))} à {f(max(x['d'] for x in v))} | {k('q'):.0f} | {k('c'):.0f} | {f(k('mo'), 1)} | {', '.join(f'{a} ({b})' for a, b in vu.items())} | {', '.join(f'{a} ({b})' for a, b in cp.items())} |")
    s = G[r, 'sans-redis']; o += ['', f"Import avec Redis coupé, avant tout vidage du cache : dernier article vu {dict(collections.Counter('le nouveau' if x['p'][0].startswith('Import') else 'un ancien' for x in s))}, compteur {dict(collections.Counter(x['p'][1] for x in s))} ; après `wp cache flush`, valeurs du tableau.", '']
o = [x.replace('@A@', str(A)) for x in o]
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
