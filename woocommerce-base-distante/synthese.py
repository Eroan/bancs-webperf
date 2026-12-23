"""Durée des pages d'une boutique selon la distance de la base et de Redis. Écrit RESULTATS.md."""
import collections, statistics as st
G = collections.defaultdict(list)
for l in open('brut/mesures.tsv'):
    a, m, p, ms, code, q, c, ok = l.rstrip('\n').split('\t'); G[int(a), m, p].append((float(ms), int(q), int(c), int(code), int(ok)))
R = {int(x[0]): float(x[2]) for x in (l.split('\t') for l in open('brut/reglages.txt')) if len(x) == 3}
P = ['accueil', 'catégorie', 'fiche produit', 'panier', 'commande']; N = {'sans': 'sans Redis', 'voisin': 'Redis voisin de PHP', 'distant': 'Redis à la même distance que la base'}
f = lambda x: f'{x:.0f}'; d = lambda x: f'{x:.2f}'.replace('.', ','); med = lambda k, i: st.median(x[i] for x in G[k]); A = [x for v in G.values() for x in v]
o = ['# Résultats : boutique WooCommerce, base de données et Redis à distance', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '.', '', '## Témoins', '',
     f"- {len(A)} pages, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; en 200 : {sum(x[3] == 200 for x in A)} ; page complète, produit présent au panier et à la commande : {sum(x[4] for x in A)}.",
     '- Aller-retour mesuré d’une requête `SELECT 1`, retard ajouté de 0, 0,5 puis 1,5 ms : ' + ', '.join(d(R[k]) for k in sorted(R)) + ' ms.', f"- Commandes Redis reçues quand il est coupé : {max(x[2] for k, v in G.items() if k[1] == 'sans' for x in v)} au plus."]
o += ['', '## Requêtes par page', '', '| Page | SQL, sans Redis | SQL, avec Redis | Commandes Redis |', '|---|---|---|---|'] + [f"| {p} | {f(med((0, 'sans', p), 1))} | {f(med((0, 'voisin', p), 1))} | {f(med((0, 'voisin', p), 2))} |" for p in P]
o += ['', '## Durée de la page (ms)', '', '| Base | Redis | ' + ' | '.join(P) + ' |', '|---|---|' + '---|' * len(P)]
for a in (0, 500, 1500):
    for m in N:
        if (a, m, P[0]) in G: o.append(f"| {'sur place' if a == 0 else 'à ' + str(a / 1000).replace('.', ',') + ' ms'} | {N[m]} | " + ' | '.join(f"{f(med((a, m, p), 0))} ({f(min(x[0] for x in G[a, m, p]))} à {f(max(x[0] for x in G[a, m, p]))})" for p in P) + ' |')
o += ['', '## Écart dû à la distance, en allers-retours de la base (sans Redis)', '', '| Page | Requêtes SQL | Écart à 0,5 ms (ms) | en allers-retours | Écart à 1,5 ms (ms) | en allers-retours | dont au-delà des requêtes |', '|---|---|---|---|---|---|---|']
for p in P:
    e = {a: med((a, 'sans', p), 0) - med((0, 'sans', p), 0) for a in (500, 1500)}; o.append(f"| {p} | {f(med((0, 'sans', p), 1))} | " + ' | '.join(f"{f(e[a])} | {f(e[a] / (R[a] - R[0]))}" for a in e) + f" | {f(e[1500] / (R[1500] - R[0]) - med((0, 'sans', p), 1))} |")
o += ['', 'Médiane, puis minimum et maximum. Aucun cache de pages.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
