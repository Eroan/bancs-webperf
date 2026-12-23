"""Médianes par lien, taille et source. Écrit RESULTATS.md."""
import collections, statistics as st
G = collections.defaultdict(list); N = collections.defaultdict(set)
for l in open('brut/mesures.tsv'):
    a, t, c, ms, n = l.rstrip('\n').split('\t'); G[a, int(t), c].append(float(ms)); N[int(t)].add(int(n))
m = lambda *k: st.median(G[k]); f = lambda x: f'{x:.2f}'.replace('.', ',') if x < 10 else f'{x:.1f}'.replace('.', ',')
T = [100, 800, 3000, 10000]
o = ['# Résultats : options autochargées lues en local ou par le réseau', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt')) + '.', '', '## Témoins', '',
     f"- {sum(map(len, G.values()))} lectures, {'/'.join(map(str, sorted({len(v) for v in G.values()})))} par case ; même nombre d'options rendu par les trois sources à chaque taille : {'oui' if all(len(x) == 1 for x in N.values()) else 'NON'}.", '- Lien distant : ' + open('brut/reglages.txt').read().split('limit')[0].split('root')[0].strip() + ', 0,5 ms et 1 Gbit/s posés côté serveur.', '', '## Jeux', ''] + ['- ' + l.strip() for l in open('brut/tailles.txt')] + ['', '## Durée d\'une lecture complète (ms, médiane)', '', '| Options | Base, locale | Redis, local | Redis igbinary, local | Base, distante | Redis, distant | Redis igbinary, distant |', '|---|---|---|---|---|---|---|']
for t in T: o.append(f'| {t} Ko | ' + ' | '.join(f(m(a, t, c)) for a in ('local', 'distant') for c in ('base', 'redis', 'igbinary')) + ' |')
o += ['', '## Surcoût du réseau, distant moins local (ms)', '', '| Options | Base | Redis |', '|---|---|---|'] + [f"| {t} Ko | {f(m('distant', t, 'base') - m('local', t, 'base'))} | {f(m('distant', t, 'redis') - m('local', t, 'redis'))} |" for t in T]
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
