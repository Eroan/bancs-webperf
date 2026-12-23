"""LCP selon le serveur et ce qui concurrence l'image principale. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
G = collections.defaultdict(list)
for r in L: G[r['reseau'], r['serveur'], r['page']].append(r)
S = {'nginx-1.30.9': 'nginx 1.30.9, HTTP/2', 'nginx-1.31.11': 'nginx 1.31.11, HTTP/2', 'caddy-h2': 'Caddy 2.11.7, HTTP/2', 'caddy-h3': 'Caddy 2.11.7, HTTP/3'}
N = {'seule': 'image principale seule', 'script': 'avec un script `async` de 100 Ko', 'images': 'avec huit autres images', 'images-hautes': 'avec huit autres images, toutes en `fetchpriority="high"`'}
f = lambda x: f'{x:.0f}'; m = lambda k, c: st.median(r[c] for r in G[k]); mm = lambda k, c: f"{min(r[c] for r in G[k])} à {max(r[c] for r in G[k])}"
pr = lambda c, p: '/'.join(sorted({str(r[c]) for r in L if r['page'] == p}))
o = ["# Résultats : l'image principale passe-t-elle devant, selon le serveur ?", '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '.', '', '## Témoins', '',
     f"- {len(L)} premières visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; protocole attendu partout : {'oui' if all(r['protos'] == r['attendu'] for r in L) else 'NON'} ; image principale en LCP : {sum(r['el'] == 'i0.jpg' for r in L)}.",
     f"- Priorité donnée par Chrome : image principale {pr('prioHero', 'seule')}, script {pr('prioScript', 'script')}, autres images {pr('prioImage', 'images')}, les mêmes en `high` {pr('prioImage', 'images-hautes')}."]
for r, lib in (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')):
    o += ['', f'## {lib}', '', '| Page | Serveur | LCP | min à max | Rang d’arrivée de l’image principale | Script reçu | `load` |', '|---|---|---|---|---|---|---|']
    for p in N:
        for s in S: k = (r, s, p); o.append(f"| {N[p]} | {S[s]} | {f(m(k, 'lcp'))} | {mm(k, 'lcp')} | {f(m(k, 'rang'))} | {f(m(k, 'script')) if p == 'script' else ''} | {f(m(k, 'load'))} |")
o += ['', 'Durées en millisecondes, médianes. Rang : place de l’image principale parmi les images et le script de la page, dans l’ordre de fin de réception.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
