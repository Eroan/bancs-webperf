"""Recherche de commandes avec et sans index plein texte : durée et commandes trouvées. Écrit RESULTATS.md."""
import collections, statistics as st
G = collections.defaultdict(list); S = {}
for l in open('brut/mesures.tsv'):
    e, n, s, ms, code, nb = l.rstrip('\n').split('\t'); G[e, n].append((float(ms), int(code), int(nb))); S[n] = s
I = dict(l.strip().split(' ', 1) for l in open('brut/index.txt') if ' ' in l); f = lambda x: f'{x:.1f}'.replace('.', ','); e = lambda n: f'{n:,}'.replace(',', ' '); A = [x for v in G.values() for x in v]
mio = lambda x: f(int(x) / 1048576); av, ap = I['avant'].split(), I['apres'].split(); m = lambda k: st.median(x[0] for x in G[k]); mm = lambda k: f"{f(min(x[0] for x in G[k]))} à {f(max(x[0] for x in G[k]))}"; nb = lambda k: ' à '.join(e(x) for x in sorted({min(x[2] for x in G[k]), max(x[2] for x in G[k])}))
o = ['# Résultats : index plein texte de WooCommerce pour la recherche de commandes', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '.', '', '## Témoins', '',
     f"- {e(int(I['commandes']))} commandes au départ ; réponses en 200 : {sum(x[1] == 200 for x in A)} sur {len(A)} ; {'/'.join(sorted({str(len(v)) for v in G.values()}))} mesures par case.", f"- Options après activation (index demandé, index des adresses, index des lignes) : {I['options']}.", '',
     '## Recherche', '', '| Recherche | Texte saisi | Sans index (ms) | min à max | Avec index (ms) | min à max | Commandes trouvées sans index | avec index |', '|---|---|---|---|---|---|---|---|']
for n in S:
    if n != 'création': o.append(f"| {n} | `{S[n]}` | {f(m(('sans', n)))} | {mm(('sans', n))} | {f(m(('avec', n)))} | {mm(('avec', n))} | {nb(('sans', n))} | {nb(('avec', n))} |")
o += ['', '## Coût de l’index', '', f"- Création : {I['duree']} s, démarrage de WP-CLI compris.", f"- Place : fichiers des deux tables de {mio(av[0])} à {mio(ap[0])} Mio ; fichiers propres à l’index : {mio(ap[1])} Mio.", f"- Création d’une commande : {f(m(('sans', 'création')))} ms sans index ({mm(('sans', 'création'))}), {f(m(('avec', 'création')))} ms avec ({mm(('avec', 'création'))})."]
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
