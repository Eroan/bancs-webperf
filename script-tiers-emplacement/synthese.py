"""Médianes par place du script tiers. Écrit RESULTATS.md."""
import collections, json, statistics as st
T = json.load(open('brut/variantes.json')); L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
G = collections.defaultdict(list)
for r in L: G[r['reseau'], r['page'], r['v']].append(r)
N = {'aucun': 'aucun script tiers', 'async-avant-css': '`async` dans le `<head>`, avant la feuille de style', 'async-apres-css': '`async` dans le `<head>`, après la feuille', 'async-low': '`async fetchpriority="low"` dans le `<head>`', 'defer': '`defer` dans le `<head>`', 'fin-async': '`async` en fin de `<body>`', 'apres-load': 'inséré après `load`', 'repos': 'inséré après `load`, au repos (`requestIdleCallback`)', 'maison-async': 'servi par le domaine du site, `async` dans le `<head>`', 'maison-defer': 'servi par le domaine du site, `defer`'}
m = lambda k, c: st.median(r[c] for r in G[k]); e = lambda k, c: f"{min(r[c] for r in G[k])} à {max(r[c] for r in G[k])}"; f = lambda x: f'{x:.0f}'
o = ["# Résultats : où placer un script tiers (100 Ko transmis, 120 ms de travail)", '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '. Processeur ralenti quatre fois.', '', '## Témoins', '',
     f"- {len(L)} pages, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; tous en h2 : {'oui' if {r['proto'] for r in L} == {'h2'} else 'NON'} ; élément du LCP : {dict(collections.Counter(r['el'] for r in L))} ; script tiers sorti du cache à la seconde page : {sum(bool(r['cache']) for r in L if r['page'] == 2)} sur {sum(r['v'] != 'aucun' for r in L if r['page'] == 2)}, à la première : {sum(bool(r['cache']) for r in L if r['page'] == 1)} ; exécuté partout où il est posé : {'oui' if all((r['envoi'] is None) == (r['v'] == 'aucun') for r in L) else 'NON'}.",
     f"- Transmis : script tiers {T['poids']['tiers'] / 1024:.0f} Ko, feuille {T['poids']['css'] / 1024:.0f} Ko, HTML {T['poids']['html'] / 1024:.0f} Ko."]
for reseau, lib, page in ((a, b, i) for a, b in (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')) for i in (1, 2)):
    o += ['', f"## {lib}, {'première page' if page == 1 else 'page suivante, script et feuille en cache'}", '', '| Place du script | FCP | min à max | LCP | min à max | `load` | Script reçu | Mesure envoyée | min à max |', '|---|---|---|---|---|---|---|---|---|']
    for v in T['variantes']:
        k = (reseau, page, v); a = v == 'aucun'; o.append(f"| {N[v]} | {f(m(k, 'fcp'))} | {e(k, 'fcp')} | {f(m(k, 'lcp'))} | {e(k, 'lcp')} | {f(m(k, 'load'))} | {'' if a else f(m(k, 'recu'))} | {'' if a else f(m(k, 'envoi'))} | {'' if a else e(k, 'envoi')} |")
o += ['', '## Page suivante : script exécuté en entier avant le premier affichage', '', 'Critère : le script sorti du cache a fini son travail, et envoyé sa mesure, au plus tard 8 ms après le premier affichage.', '', '| Place du script | 1,6 Mbit/s et 150 ms | 9 Mbit/s et 60 ms |', '|---|---|---|']
S = ('lent', 'rapide')
for v in T['variantes']: o.append(f'| {N[v]} | ' + ' | '.join(f"{sum(r['envoi'] is not None and r['envoi'] <= r['fcp'] + 8 for r in G[x, 2, v])} sur {len(G[x, 2, v])}" for x in S) + ' |')
o += ['', 'Durées en millisecondes depuis le début de la navigation. « Mesure envoyée » : instant où le script tiers a fini son travail et envoie sa requête.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
