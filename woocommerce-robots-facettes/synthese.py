"""Ce que des robots sur les filtres font aux visiteurs, et ce que chaque parade rend. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for l in open('brut/mesures.jsonl')]; V = [r for r in L if r['type'] == 'visiteur']; R = [r for r in L if r['type'] == 'robots']
G = collections.defaultdict(list)
for r in V: G[r['cas'], r['page']].append(r)
C = ['aucun robot', '5 robots', '20 robots', '50 robots', '50 robots, limite sur les robots déclarés', '50 robots, limite sur toutes les pages filtrées', '50 robots, processus PHP à part pour les pages filtrées']
P = ['page en cache', 'fiche produit, panier rempli', 'page filtrée']
q = lambda k, p: (lambda a: a[min(len(a) - 1, int(len(a) * p))] if a else None)(sorted(r['ms'] for r in G[k] if r['code'] == 200)); f = lambda x: f'{x:.0f}' if x is not None else 'aucune'
o = ['# Résultats : robots sur les pages filtrées d’une boutique de 10 000 produits', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt')) + '.', '', '## Témoins', '',
     f"- {len(V)} requêtes de visiteur, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case. Page en cache servie par nginx (`HIT`) : {sum(r['cache'] == 'HIT' for r in V if r['page'] == P[0])} sur {sum(r['page'] == P[0] for r in V)} ; fiche produit et page filtrée jamais prises en cache : {'oui' if not any(r['cache'] == 'HIT' for r in V if r['page'] != P[0]) else 'NON'}.",
     f"- Réponses 200 complètes : {sum(r['juste'] for r in V if r['code'] == 200)} sur {sum(r['code'] == 200 for r in V)} ; autres codes que 200 et 429 : {sum(r['code'] not in (200, 429) for r in V)}.", '',
     '| Situation | Page en cache, médiane | 95e centile | Fiche produit avec panier, médiane | 95e centile | Page filtrée, médiane | 95e centile | Pages filtrées refusées au visiteur | Pages servies aux robots, par seconde | Refus aux robots, par seconde |', '|---|---|---|---|---|---|---|---|---|---|']
for c in C:
    s = [r for r in R if r['cas'] == c]; T = sum(r['secondes'] for r in s); pf = G[c, P[2]]
    o.append(f'| {c} | ' + ' | '.join(f"{f(q((c, p), .5))} | {f(q((c, p), .95))}" for p in P) + f" | {sum(r['code'] == 429 for r in pf)} sur {len(pf)} | {sum(r['reponses'] for r in s) / T:.1f} | {sum(r['refus'] for r in s) / T:.1f} |".replace('.', ','))
o += ['', 'Durées en millisecondes, réponse complète, réseau local. Dix processus PHP, deux cœurs.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
