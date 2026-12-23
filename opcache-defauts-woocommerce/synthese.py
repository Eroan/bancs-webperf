#!/usr/bin/env python3
"""synthese.py : imprime RESULTATS.md depuis brut/"""
import json, statistics as st, collections
L = [l.rstrip('\n').split('\t') for l in open('brut/mesures.tsv')]; R = collections.defaultdict(list); M = collections.defaultdict(list); F = {}
bad = [l for l in L if l[3] != '200' or l[4] != '1']
for v, p, ms, c, ok, mem, f in L: R[v, p].append(float(ms)); M[v, p].append(int(mem) / 1048576); F[p] = max(F.get(p, 0), int(f))
V = list(dict.fromkeys(l.split()[0] for l in open('brut/versions.txt'))); P = ['article', 'boutique', 'produit', 'panier', 'admin']; n = len(R[V[0], 'article'])
o = ['# Résultats', '', f"Témoins : {len(L)} mesures, {len(bad)} en erreur ou incomplètes ; {n} par page et par réglage. " + ' ; '.join(l.strip() for l in open('brut/versions.txt')) + '. ' + open('brut/boutique.txt').readline().strip() + '.', '', '## Durée médiane de la page (ms) et écart avec le réglage du parc', '', '| Réglage | ' + ' | '.join(P) + ' |', '|---|' + '---|' * len(P)]
med = {k: st.median(x) for k, x in R.items()}
for v in V: o.append(f'| {v} | ' + ' | '.join(f"{med[v,p]:.1f} ({(med[v,p]/med['parc',p]-1)*100:+.0f} %)" for p in P) + ' |')
o += ['', '## Pic de mémoire de la requête (Mo, médiane)', '', '| Réglage | ' + ' | '.join(P) + ' |', '|---|' + '---|' * len(P)]
for v in V: o.append(f'| {v} | ' + ' | '.join(f'{st.median(M[v,p]):.1f}' for p in P) + ' |')
o += ['', 'Fichiers PHP inclus par page : ' + ', '.join(f'{p} {F[p]}' for p in P) + '.', '', "## État d'OPcache en fin de série", '', '| Réglage | Mémoire occupée (Mo) | libre (Mo) | gaspillée (Mo) | Chaînes : taille (Mo) | occupées (Mo) | libres (Mo) | Scripts | Clés / maximum | cache plein | Taux de réussite | redémarrages (mémoire, clés) | échecs pendant la série |', '|---|' + '---|' * 12]
for v in V:
    a, s = (json.load(open(f'brut/etat-{v}{x}.json')) for x in ('-avant', '')); m, i, t = s['memory_usage'], s['interned_strings_usage'], s['opcache_statistics']; q = 1048576
    o.append(f"| {v} | {m['used_memory']/q:.1f} | {m['free_memory']/q:.1f} | {m['wasted_memory']/q:.1f} | {i['buffer_size']/q:.1f} | {i['used_memory']/q:.1f} | {i['free_memory']/q:.2f} | {t['num_cached_scripts']} | {t['num_cached_keys']} / {t['max_cached_keys']} | {'oui' if s['cache_full'] else 'non'} | {t['opcache_hit_rate']:.1f} % | {t['oom_restarts']}, {t['hash_restarts']} | {t['misses']-a['opcache_statistics']['misses']} |")
o += ['', '## Sonde sans `opcache_get_status()`', '', '```'] + open('brut/sonde.txt').read().rstrip().split('\n') + ['```']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
