"""Coût d’un sizes faux sur une grille. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
R = {'lent': '1,6 Mbit/s et 150 ms', 'rapide': '9 Mbit/s et 60 ms'}
V = ' ; '.join(l.strip().replace('nginx version: nginx/', 'nginx ') for l in open('brut/versions.txt') if l.strip())
f = lambda x, d=0: (f'{x:.{d}f}'.replace('.', ',')) if x is not None else 'aucun'
G = collections.defaultdict(list)
m = lambda k, c: st.median([r[c] for r in G[k]]) if all(r[c] is not None for r in G[k]) else None
mm = lambda k, c: f"{min(r[c] for r in G[k]):.0f} à {max(r[c] for r in G[k]):.0f}"
def fin(o): open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
for r in L: G[r['reseau'], r['cas']].append(r)
N = {'juste': '`sizes` juste', 'absent': '`sizes` absent', 'wordpress-sans-auto': '`sizes` par défaut de WordPress, sans `auto`', 'wordpress-auto': 'le même, `auto` sur les images en `loading="lazy"`'}
o = ['# Résultats : `sizes` faux sur une grille de douze photos', '', f'Fichier produit par `synthese.py`. {V}.', '', '## Témoins', '',
     f"- {len(L)} visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; douze images demandées une fois : {sum(r['demandes'] == 12 for r in L)} ; une photo de la grille en LCP : {sum(r['el'].startswith('p') for r in L)}."]
for x, lib in (('lent', 'Mobile de 390 px, densité 3, 1,6 Mbit/s et 150 ms'), ('rapide', 'Ordinateur de 1 440 px, densité 1, 9 Mbit/s et 60 ms')):
    o += ['', f'## {lib}', '', f"Largeur nécessaire : {'/'.join(sorted({str(r['affichee']) for r in L if r['reseau'] == x}))} pixels.", '', '| `sizes` | Fichier choisi, quatre premières | Fichier choisi, huit suivantes | Poids au `load` (Ko) | Poids des douze (Ko) | LCP (ms) | min à max | `load` (ms) |', '|---|---|---|---|---|---|---|---|']
    for c in N: k = (x, c); u = lambda q: '/'.join(sorted({r[q] for r in G[k]})); o.append(f"| {N[c]} | {u('haut')} | {u('bas')} | {f(m(k, 'octetsLoad') / 1024)} | {f(m(k, 'octets') / 1024)} | {f(m(k, 'lcp'))} | {mm(k, 'lcp')} | {f(m(k, 'load'))} |")
fin(o)
