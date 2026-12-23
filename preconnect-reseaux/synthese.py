"""Médianes par ressource tierce et par indice. Écrit RESULTATS.md."""
import collections, json, statistics as st
V = json.load(open('brut/variantes.json')); L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
G = collections.defaultdict(list)
for r in L: G[r['reseau'], r['v']].append(r)
N = {'img-maison': 'image principale dans le HTML, sur le domaine du site', 'img-sans': 'image principale dans le HTML, sur un autre domaine', 'img-preconnect': 'la même, avec `preconnect`', 'img-six': 'la même, avec six `preconnect` vers des domaines inutilisés',
     'fond-sans': 'image principale en fond CSS, sur un autre domaine', 'fond-preconnect': 'la même, avec `preconnect`', 'fond-preload': 'la même, avec `preload`', 'police-maison': 'police et sa feuille sur le domaine du site', 'police-sans': 'feuille et police sur deux autres domaines', 'police-preconnect': 'les mêmes, avec deux `preconnect`', 'police-oubli': 'les mêmes, `crossorigin` oublié sur celui de la police'}
med = lambda k, g: st.median(g(r) for r in G[k]); f = lambda x: f'{x:.0f}'; mm = lambda k, g: f'{min(map(g, G[k]))} à {max(map(g, G[k]))}'
cx = lambda v, c: sum(r[c]['connexion'] == 0 for r in L if r['v'] == v); nb = lambda v: sum(r['v'] == v for r in L)
o = ['# Résultats : `preconnect` vers une origine tierce, sur réseau mobile', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '.', '', '## Témoins', '',
     f"- {len(L)} chargements, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; tous en h2 : {'oui' if {r['proto'] for r in L} == {'h2'} else 'NON'} ; connexion de la page toujours neuve : {'oui' if all(r['froide'] for r in L) else 'NON'}. Élément du LCP : {dict(collections.Counter(r['el'] for r in L))}. Police : {int(open('brut/police-octets.txt').read()) / 1024:.0f} Ko.",
     '- Connexion déjà ouverte quand la ressource est demandée : ' + ' ; '.join(f"`{v}` {cx(v, c)}/{nb(v)}" for v, c in (('img-sans', 'hero'), ('img-preconnect', 'hero'), ('fond-sans', 'hero'), ('fond-preconnect', 'hero'), ('police-sans', 'police'), ('police-preconnect', 'police'), ('police-oubli', 'police'))) + '.']
for reseau, lib in (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')):
    o += ['', f'## {lib} : image', '', '| Image principale | FCP | LCP | min à max | Requête de l’image envoyée | Attente de connexion de l’image |', '|---|---|---|---|---|---|']
    for v in V:
        if v.startswith('police'): continue
        k = (reseau, v); o.append(f"| {N[v]} | {f(med(k, lambda r: r['fcp']))} | {f(med(k, lambda r: r['lcp']))} | {mm(k, lambda r: r['lcp'])} | {f(med(k, lambda r: r['hero']['envoi']))} | {f(med(k, lambda r: r['hero']['connexion']))} |")
    o += ['', f'## {lib} : police', '', '| Police | FCP | min à max | Police reçue | min à max | Attente de connexion de la feuille | de la police |', '|---|---|---|---|---|---|---|']
    for v in V:
        if not v.startswith('police'): continue
        k = (reseau, v); o.append(f"| {N[v]} | {f(med(k, lambda r: r['fcp']))} | {mm(k, lambda r: r['fcp'])} | {f(med(k, lambda r: r['police']['fin']))} | {mm(k, lambda r: r['police']['fin'])} | {f(med(k, lambda r: r['feuille']['connexion']))} | {f(med(k, lambda r: r['police']['connexion']))} |")
o += ['', 'Durées en millisecondes depuis le début de la navigation.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
