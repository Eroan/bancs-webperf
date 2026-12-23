"""Pools par taille, puis tâches planifiées par déclencheur. Écrit RESULTATS.md."""
import collections, json
V = [l.strip() for l in open('brut/versions.txt')]
o = ['# Résultats : combien de processus PHP-FPM, et qui doit exécuter le cron', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(V) + '. PHP limité à 4 cœurs.', '']
G = collections.defaultdict(list)
for l in open('brut/pools.jsonl'):
    r = json.loads(l); s, t, c = r['e'].split(';'); G[c, int(t)].append(r)
codes = collections.Counter()
for v in G.values():
    for r in v: codes.update(r['codes'])
o += [f"Témoin : codes reçus {dict(codes)}. Deux séries par case, dans un ordre puis dans l'autre.", '']
entiers = lambda v, k: ' et '.join(str(round(r[k])) for r in v)
debit = lambda v: ' et '.join(str(r['debit']).replace('.', ',') for r in v)
T = {'calcul': '40 visiteurs, pages qui calculent', 'attente': '40 visiteurs, pages qui attendent 500 ms un service extérieur', 'mixte': "4 visiteurs, pendant que 5 pages lentes (3 s d'attente) tournent en boucle"}
for c, lib in T.items():
    o += [f'## {lib}', '', '| Processus | Pages par seconde | Médiane (ms) | 95e centile (ms) |', '|---|---|---|---|']
    for t in (5, 10, 20, 40):
        v = G[c, t]; o.append(f"| {t} | {debit(v)} | {entiers(v, 'mediane')} | {entiers(v, 'p95')} |")
    o.append('')
o += ['## Mémoire propre du pool après les séries', '', '| Processus | Mémoire anonyme (`RssAnon`) cumulée, maître compris |', '|---|---|']
o += [f'| {t} | {float(m):.0f} Mo |' for t, n, m in (l.split() for l in open('brut/memoire.txt'))]
C = collections.defaultdict(list)
for l in open('brut/cron.jsonl'):
    r = json.loads(l); s, m, p = r['e'].split(';'); C[p, m].append((s, r))
X = collections.defaultdict(list)
for l in open('brut/taches.txt'):
    e, n, sapi, pid, a, b = l.rstrip('\n').split('\t'); s, m, p = e.split(';'); X[p, m, s].append((int(n), sapi, pid))
M = {'rien': 'aucune tâche', 'visite': 'visites (cron natif)', 'http': 'appel HTTP de `wp-cron.php`', 'cli': '`php wp-cron.php`', 'wp': 'WP-CLI'}
o += ['', "## Douze tâches planifiées d'une seconde de calcul, pool de 5 processus, 5 visiteurs", '']
for p, lib in (('/', 'Pages qui calculent'), ('/?attente=200', 'Pages qui attendent 200 ms')):
    o += [f'### {lib}', '', '| Déclenchement des tâches | Médiane (ms) | 95e centile (ms) | Pages par seconde | Tâches distinctes / exécutions | Exécutées par |', '|---|---|---|---|---|---|']
    for m, nom in M.items():
        v = [r for _, r in C[p, m]]; x = [X[p, m, s] for s, _ in C[p, m]]
        faites = ' et '.join(f'{len({y[0] for y in z})} / {len(z)}' for z in x)
        o.append(f"| {nom} | {entiers(v, 'mediane')} | {entiers(v, 'p95')} | {debit(v)} | {faites} | {'/'.join(sorted({y[1] for z in x for y in z})) or 'sans objet'} |")
    o.append('')
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
