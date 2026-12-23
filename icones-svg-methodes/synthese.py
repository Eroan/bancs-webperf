"""Poids, premier affichage, icônes complètes et rendu par façon de poser les icônes. Écrit RESULTATS.md."""
import collections, json, statistics as st
V = json.load(open('brut/variantes.json')); L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
G = collections.defaultdict(list)
for r in L: G[r['reseau'], r['v'], r['page']].append(r)
N = {'aucune': 'aucune icône (témoin)', 'en-ligne': 'SVG en ligne à chaque emploi', 'sprite-page': 'sprite dans la page, `<use>`', 'sprite-fichier': 'sprite en fichier, `<use>`', 'img': 'un fichier par icône, `<img>`', 'masque': 'un fichier par icône, masque CSS', 'police': 'police d’icônes réduite aux 40 signes'}
f = lambda x: f'{x:.0f}'; d = lambda x: f'{x:.1f}'.replace('.', ','); m = lambda r, v, p, c: st.median(x[c] for x in G[r, v, p]); T = V['poids']
o = ['# Résultats : quarante icônes, six façons de les poser', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '. Processeur ralenti quatre fois.', '', '## Témoins', '',
     f"- {len(L)} pages, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; tout en h2 : {'oui' if {r['proto'] for r in L} == {'h2'} else 'NON'}. Transmis : sprite {d(T['sprite'] / 1024)} Ko, quarante fichiers {d(T['fichiers'] / 1024)} Ko, police {d(T['police'] / 1024)} Ko."]
for n, lib in ((40, '40 icônes différentes, une fois chacune'), (400, '40 icônes différentes, dix fois chacune (400)')):
    o += ['', f'## {lib}', '', '| Méthode | HTML en gzip (Ko) | HTML en Brotli, niveau 5 (Ko) | Requêtes d’icônes | Reçu, page 1 (Ko) | page 2 (Ko) | Éléments | Style et mise en page (ms) | Travail total (ms) |', '|---|---|---|---|---|---|---|---|---|']
    for k in N: v = f'{k}-{n}'; a = lambda c, p=1: st.median(x[c] for r in ('lent', 'rapide') for x in G[r, v, p]); o.append(f"| {N[k]} | {d(T[v]['html'] / 1024)} | {d(T[v]['br'] / 1024)} | {f(a('requetes'))} | {d(a('octets') / 1024)} | {d(a('octets', 2) / 1024)} | {f(a('noeuds'))} | {d(a('rendu'))} | {d(a('taches'))} |")
    for r, res in (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')):
        o += ['', f'{res} :', '', '| Méthode | Page 1 : premier affichage | Page 1 : page et icônes reçues | Page 2 : premier affichage | Page 2 : page et icônes reçues |', '|---|---|---|---|---|'] + [f"| {N[k]} | {f(m(r, f'{k}-{n}', 1, 'fcp'))} | {f(m(r, f'{k}-{n}', 1, 'icones'))} | {f(m(r, f'{k}-{n}', 2, 'fcp'))} | {f(m(r, f'{k}-{n}', 2, 'icones'))} |" for k in N]
o += ['', 'Durées en millisecondes, médianes. « Page et icônes reçues » : fin de réception du HTML ou du dernier fichier d’icônes, jamais avant le premier affichage. Seul le gzip est servi au navigateur ; le poids en Brotli est calculé sur les mêmes pages.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
