"""Exécutions, tâches distinctes et tâches jouées deux fois, par façon de déclencher. Écrit RESULTATS.md."""
import collections
G = collections.OrderedDict()
for l in open('brut/taches.tsv'):
    c, t, n, p, a, b = l.rstrip('\n').split('\t'); G.setdefault(c, collections.defaultdict(list))[t].append((int(n), p, float(a), float(b)))
o = ['# Résultats : deux déclenchements du cron de WordPress qui se chevauchent', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt')) + '.', '', 'Six tâches de 0,7 s en retard ; second déclenchement une seconde après le premier (2,2 s pour « verrou expiré », où le verrou dure 1 s au lieu de 60).', '',
     '| Déclenchement | Tours | Tâches prévues | Tâches jouées au moins une fois | Exécutions | Jouées deux fois | Processus par tour |', '|---|---|---|---|---|---|---|']
for c, T in G.items():
    ex = sum(map(len, T.values())); d = sum(len({x[0] for x in v}) for v in T.values()); o.append(f"| {c} | {len(T)} | {6 * len(T)} | {d} | {ex} | {ex - d} | {'/'.join(map(str, sorted({len({x[1] for x in v}) for v in T.values()})))} |")
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
