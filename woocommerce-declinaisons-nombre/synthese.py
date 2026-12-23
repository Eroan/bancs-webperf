"""Poids, temps serveur et temps de choix selon le nombre de déclinaisons. Écrit RESULTATS.md."""
import collections, json, statistics as st
F = collections.defaultdict(list); C = collections.defaultdict(list); tout = 0; faux = 0
for l in open('brut/mesures.tsv'):
    q, n, mode, r, ms, code, req, mem, brut, gz, attr, nb = l.rstrip('\n').split('\t'); n = int(n); tout += 1
    attendu = (n if mode == 'page' else 0) if q == 'fiche' else 1
    faux += code != '200' or int(nb) != attendu
    (F if q == 'fiche' else C)[n, mode, r].append(dict(ms=float(ms), req=int(req), mem=int(mem), brut=int(brut), gz=int(gz), attr=int(attr)))
B = [json.loads(l) for l in open('brut/navigateur.jsonl')]; N = collections.defaultdict(list)
for x in B: N[x['n'], x['mode']].append(x)
f = lambda x: f'{x:.0f}'; d = lambda x: f'{x:.1f}'.replace('.', ','); m = lambda G, k, c: st.median(x[c] for x in G[k]); T = (10, 30, 100, 300); lib = {'page': 'dans la page', 'appel': 'demandées au serveur'}
o = ['# Résultats : fiche produit de 10 à 300 déclinaisons', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '. Thème Storefront.', '', '## Témoins', '',
     f"- {tout} réponses, {faux} fausse(s) (code 200, et nombre de déclinaisons attendu dans la page ou déclinaison trouvée) ; {len(B)} parcours dans Chrome, déclinaison trouvée et bouton actif : {sum(bool(x['trouve']) and x['bouton'] for x in B)}.",
     '', '## La page, médianes', '', '| Déclinaisons | Leurs données | HTML (Ko) | HTML compressé (Ko) | Serveur sans Redis (ms) | avec Redis (ms) | Requêtes SQL sans Redis | avec Redis | Mémoire PHP (Mo) |', '|---|---|---|---|---|---|---|---|---|']
for n in T:
    for k in lib: s, a = (n, k, 'sans'), (n, k, 'avec'); o.append(f"| {n} | {lib[k]} | {f(m(F, s, 'brut') / 1024)} | {f(m(F, s, 'gz') / 1024)} | {f(m(F, s, 'ms'))} | {f(m(F, a, 'ms'))} | {f(m(F, s, 'req'))} | {f(m(F, a, 'req'))} | {f(m(F, s, 'mem') / 1048576)} |")
o += ['', '## Le choix d’une déclinaison', '', '| Déclinaisons | Leurs données | Travail du fil principal au chargement (ms) | dont scripts (ms) | Choix de la taille : blocage (ms) | Choix de la couleur : blocage (ms) | Déclinaison trouvée après (ms) | Réponse du serveur sans Redis (ms) | avec Redis (ms) | Poids de la réponse (Ko) |', '|---|---|---|---|---|---|---|---|---|---|']
for n in T:
    for k in lib: c = (lambda r: f(m(C, (n, k, r), 'ms'))) if k == 'appel' else (lambda r: ''); o.append(f"| {n} | {lib[k]} | {f(m(N, (n, k), 'taches'))} | {f(m(N, (n, k), 'script'))} | {d(m(N, (n, k), 'taille'))} | {d(m(N, (n, k), 'couleur'))} | {f(m(N, (n, k), 'trouve'))} | {c('sans')} | {c('avec')} | {d(m(C, (n, k, 'sans'), 'brut') / 1024) if k == 'appel' else ''} |")
o += ['', 'Chrome : processeur ralenti quatre fois, serveur local avec Redis, sans latence de réseau ajoutée. Blocage : durée synchrone de l’événement `change`.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
