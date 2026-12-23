"""Coût de @import au premier affichage. Écrit RESULTATS.md."""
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
N = {'une': 'une seule feuille', 'liens': 'trois `<link>`', 'import': 'une feuille qui en importe deux', 'chaine': 'chaîne de trois : a importe b, b importe c', 'chaine-precharge': 'la même chaîne, b et c préchargées', 'tierce-lien': 'un `<link>` local, un `<link>` vers une autre origine', 'tierce-import': 'une feuille locale qui importe depuis une autre origine'}
o = ['# Résultats : `@import` et premier affichage', '', f'Fichier produit par `synthese.py`. {V}.', '', '## Témoins', '',
     f"- {len(L)} premières visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; feuilles reçues par cas : " + ', '.join(f"{c} {'/'.join(sorted({str(r['feuilles']) for r in L if r['cas'] == c}))}" for c in N) + f" ; CSS reçu : {f(min(r['octets'] for r in L) / 1024, 1)} à {f(max(r['octets'] for r in L) / 1024, 1)} Ko."]
for x, lib in R.items():
    b = m((x, 'une'), 'fcp'); o += ['', f'## {lib}', '', '| Livraison du CSS | Première feuille demandée | Dernière feuille demandée | CSS complet | FCP | min à max | Écart avec une seule feuille |', '|---|---|---|---|---|---|---|']
    for c in N: k = (x, c); o.append(f"| {N[c]} | " + ' | '.join(f(m(k, q)) for q in ('premiere', 'derniere', 'finie', 'fcp')) + f" | {mm(k, 'fcp')} | {m(k, 'fcp') - b:+.0f} |")
o += ['', 'Durées en millisecondes, médianes, depuis le début de la navigation. Même CSS, 24 Ko en gzip au total, dans tous les cas.']
fin(o)
