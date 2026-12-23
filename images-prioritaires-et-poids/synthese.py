"""Médianes par nombre d'images en priorité haute et par poids de l'image principale. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
G = collections.defaultdict(list)
for r in L: G[r['reseau'], r['v']].append(r)
m = lambda k, c: st.median(r[c] for r in G[k])
e = lambda k, c: f"{min(r[c] for r in G[k])} à {max(r[c] for r in G[k])}"
o = ["# Résultats : combien d'images en priorité haute, et quel poids pour l'image principale", '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '.', '', '## Témoins', '',
     f"- {len(L)} chargements, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; tous en h2 : {'oui' if {r['proto'] for r in L} == {'h2'} else 'NON'} ; dix ressources à chaque chargement : {'oui' if {r['n'] for r in L} == {10} else 'NON'} ; élément du LCP toujours l'image principale : {'oui' if all(r['el'].startswith('hero') for r in L) else 'NON'} ; CLS le plus fort : {max(r['cls'] for r in L)}.", '']
P = {'p-aucune': 'aucune', 'p-hero': 'image principale seule', 'p-hero-menu-low': 'image principale ; les trois images du menu fermé en `low`', 'p-plus1': 'image principale et 1 carte', 'p-plus2': 'image principale et 2 cartes', 'p-plus4': 'image principale et 4 cartes'}
for reseau, lib in (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')):
    o += [f'## Priorité, {lib} (image principale de 200 Ko)', '', '| Images en `fetchpriority="high"` | LCP | min à max | FCP | Dernière carte reçue |', '|---|---|---|---|---|'] + [f"| {n} | {m((reseau, v), 'lcp'):.0f} | {e((reseau, v), 'lcp')} | {m((reseau, v), 'fcp'):.0f} | {m((reseau, v), 'cartes_fin'):.0f} |" for v, n in P.items()] + ['']
C = collections.defaultdict(list)
for r in ('lent', 'rapide'):
    for l in open(f'brut/{r}-complement.jsonl'): j = json.loads(l); C[r, j['v']].append(j)
o += ['## Autres images en priorité haute, placées avant ou après l’image principale (seconde série)', '', '| Images en `fetchpriority="high"` | LCP, 1,6 Mbit/s et 150 ms | min à max | LCP, 9 Mbit/s et 60 ms | min à max |', '|---|---|---|---|---|']
for v, n in (('p-aucune', 'aucune'), ('p-hero', 'image principale seule'), ('p-menu-high', 'image principale et trois images placées avant elle')):
    c = lambda r: f"{st.median(x['lcp'] for x in C[r, v]):.0f} | {min(x['lcp'] for x in C[r, v])} à {max(x['lcp'] for x in C[r, v])}"
    o.append(f"| {n} | {c('lent')} | {c('rapide')} |")
o.append('')
for reseau, lib in (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')):
    o += [f"## Poids de l'image principale, {lib}", '', '| Poids | LCP | min à max | LCP moins FCP |', '|---|---|---|---|']
    for k in (50, 100, 200, 300, 500, 1000):
        v = (reseau, 'p-hero' if k == 200 else f'w-{k}'); o.append(f"| {k} Ko | {m(v, 'lcp'):.0f} | {e(v, 'lcp')} | {st.median(r['lcp'] - r['fcp'] for r in G[v]):.0f} |")
    o.append('')
o.append('Durées en millisecondes depuis le début de la navigation, connexion comprise.')
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
