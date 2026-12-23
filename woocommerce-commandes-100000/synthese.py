"""Médianes par volume, mode de stockage et page. Écrit RESULTATS.md."""
import collections, statistics as st
G = collections.defaultdict(list)
for l in open('brut/mesures.tsv'):
    v, m, p, r = l.rstrip('\n').split('\t'); a = r.split(); G[int(v), m, p].append((float(a[0][3:]), int(a[1]), int(a[2]), a[0][:3]))
V = collections.defaultdict(dict)
for l in open('brut/volumes.tsv'):
    m, v, t, n, mo = l.rstrip('\n').split('\t'); V[m, int(v)][t] = (int(n), float(mo))
f = lambda x: f'{x:.1f}'.replace('.', ','); e = lambda n: f'{n:,}'.replace(',', ' ')
P = ['liste', 'en cours', 'recherche nom', 'recherche courriel', 'compte client', 'création']
N = {'liste': "Liste d'administration", 'en cours': 'Liste filtrée sur « en cours »', 'recherche nom': 'Recherche par nom de client', 'recherche courriel': 'Recherche par adresse électronique', 'compte client': 'Mon compte, commandes', 'création': 'Création par `wc_create_order()`'}
o = ['# Résultats : WooCommerce à 1 000 et 100 000 commandes, HPOS contre stockage en articles', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '.', '', '## Témoins', '']
o.append(f"- Réponses en 200 : {sum(x[3] == '200' for v in G.values() for x in v)} sur {sum(len(v) for v in G.values())} ; {'/'.join(sorted({str(len(v)) for v in G.values()}))} mesures par case.")
for m in ('hpos', 'posts'): o.append(f"- `{m}` : " + open(f'brut/etat-{m}.txt').read().strip().split(' ', 1)[1] + '.')
o.append('- Commandes en base au début de chaque série, HPOS puis articles : ' + ' ; '.join(f"{e(V['hpos', v]['wc_orders'][0])} puis {e(V['posts', v]['posts'][0] - V['hpos', v]['posts'][0] + V['hpos', v]['wc_orders'][0])}" for v in (1000, 100000)) + ' (celles que la première série a créées sont recopiées avec les autres).')
o += ['', '## Durée de la page', '', '| Page | Commandes en base | HPOS (ms) | min à max | Articles (ms) | min à max | Requêtes SQL, HPOS puis articles | Commandes affichées, HPOS puis articles |', '|---|---|---|---|---|---|---|---|']
for p in P:
    for v in (1000, 100000):
        h, a = G[v, 'hpos', p], G[v, 'posts', p]; c = lambda x: f'{f(st.median(i[0] for i in x))} | {f(min(i[0] for i in x))} à {f(max(i[0] for i in x))}'; q = lambda x, i: f'{st.median(j[i] for j in x) - (5 if i == 2 and p[:2] in ("li", "en", "re") else 0):.0f}'  # 5 repères fixes dans la page d'administration, relevés sur une recherche sans résultat
        o.append(f'| {N[p]} | {e(v)} | {c(h)} | {c(a)} | {q(h, 1)} puis {q(a, 1)} | {'sans objet' if p == 'création' else q(h, 2) + ' puis ' + q(a, 2)} |')
o += ['', '## Place en base à 100 000 commandes', '', '| Table | Lignes, HPOS | Mio | Lignes, articles | Mio |', '|---|---|---|---|---|']
for t in V['hpos', 100000]: h, a = V['hpos', 100000][t], V['posts', 100000][t]; o.append(f'| `{t}` | {e(h[0])} | {f(h[1])} | {e(a[0])} | {f(a[1])} |')
o.append('| Total | | ' + f(sum(x[1] for x in V['hpos', 100000].values())) + ' | | ' + f(sum(x[1] for x in V['posts', 100000].values())) + ' |')
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
