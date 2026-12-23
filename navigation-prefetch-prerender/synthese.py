"""Temps perçus depuis le clic, par préparation, avance et attente du serveur. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [dict(json.loads(l), reseau=r) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
L = [r for r in L if r['k'] > 2]   # trois navigations d'échauffement
G = collections.defaultdict(list)
for r in L: G[r['reseau'], r['attente'], r['mode'], r['avance']].append(r)
Q = collections.defaultdict(list)
for r in ('lent', 'rapide'):
    for l in open(f'brut/{r}-requetes.jsonl'): j = json.loads(l); Q[r, j['k']].append(j['objet'])
W = json.load(open('brut/poids.json'))
double = collections.Counter(r['mode'] for r in L if len(Q[r['reseau'], r['k']]) > 1)
objets = {m: dict(collections.Counter(o or 'navigation' for r in L if r['mode'] == m for o in Q[r['reseau'], r['k']])) for m in ('aucune', 'prefetch', 'prerender')}
o = ['# Résultats : navigation au clic, sans préparation, avec prefetch, avec prerender', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '.', '', '## Témoins', '',
     f"- {len(L)} navigations, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; protocole : {dict(collections.Counter(r['proto'] for r in L))}.",
     f"- Pages pré-rendues activées : {sum(r['activation'] > 0 for r in L if r['mode'] == 'prerender')} sur {sum(r['mode'] == 'prerender' for r in L)} ; `deliveryType` des pages préchargées : {dict(collections.Counter(r['livraison'] or 'vide' for r in L if r['mode'] == 'prefetch'))}.",
     f"- Requêtes reçues par le serveur (`Sec-Purpose`) : {objets} ; page demandée deux fois : {dict(double) or 'jamais'}.",
     f"- Transmis à l'avance : prefetch {W['html'] / 1024:.0f} Ko (HTML), prerender {(W['html'] + W['hero']) / 1024:.0f} Ko (HTML et image, feuille et script déjà en cache).", '']
N = {'aucune': 'aucune', 'prefetch': 'prefetch', 'prerender': 'prerender'}
for reseau, lib in (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')):
    for attente in (50, 800):
        o += [f'## {lib}, serveur qui répond en {attente} ms', '', '| Préparation | Avance sur le clic | Premier octet | Premier affichage | Image principale affichée | min à max | LCP compté par CrUX |', '|---|---|---|---|---|---|---|']
        for mode, av in [('aucune', 0)] + [(m, a) for m in ('prefetch', 'prerender') for a in (100, 500, 2000)]:
            v = G[reseau, attente, mode, av]; m = lambda c: f'{st.median(r[c] for r in v):.0f}'
            o.append(f"| {N[mode]} | {av if av else 'sans objet'}{' ms' if av else ''} | {m('ttfb')} | {m('fcp')} | {m('lcp')} | {min(r['lcp'] for r in v)} à {max(r['lcp'] for r in v)} | {m('lcp_crux')} |")
        o.append('')
o.append("Durées en millisecondes depuis le clic. « LCP compté par CrUX » : depuis le début de la navigation, ou depuis l'activation pour une page pré-rendue.")
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
