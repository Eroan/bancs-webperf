"""Images différées ou non, premier écran et défilement. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
R = {'lent': '1,6 Mbit/s et 150 ms', 'rapide': '9 Mbit/s et 60 ms'}
V = ' ; '.join(l.strip().replace('nginx version: nginx/', 'nginx ') for l in open('brut/versions.txt') if l.strip())
f = lambda x, d=0: f'{x:.{d}f}'.replace('.', ',')
G = collections.defaultdict(list)
m = lambda k, c: st.median(r[c] for r in G[k])
mm = lambda k, c: f"{min(r[c] for r in G[k]):.0f} à {max(r[c] for r in G[k]):.0f}"
def fin(o): open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
Z = json.load(open('brut/tailles.json')); PIED = 'Durées en millisecondes, médianes, depuis le début de la navigation.'
for r in L: G[r['reseau'], r['cas'], r['repos']].append(r); G[r['reseau'], r['cas'], 'tous'].append(r)
for r in L:
    if not r['repos']: r['pire'] = max(r['retards'])
N = {'tout-direct': 'aucune différée', 'direct-high': 'aucune différée, photo principale en `fetchpriority="high"`', 'tout-lazy': 'toutes en `loading="lazy"`, photo principale comprise', 'principale-directe': 'photo principale directe et prioritaire, vignettes en `lazy`', 'quatre-directes': 'la même, quatre premières vignettes directes', 'js-sauf-principale': 'photo principale directe, vignettes par script', 'tout-js': 'toutes par script'}
o = ['# Résultats : combien d’images sans `loading="lazy"` ?', '', f'Fichier produit par `synthese.py`. {V}.', '', '## Témoins', '', f"- {len(L)} premières visites ; par case, {'/'.join(sorted({str(len(v)) for k, v in G.items() if k[2] is True}))} au repos et {'/'.join(sorted({str(len(v)) for k, v in G.items() if k[2] is False}))} avec défilement ; photo principale en LCP : {sum(r['el'] == 'hero.jpg' for r in L)} ; vignettes toutes chargées en fin de défilement : {sum(r['chargees'] == 24 for r in L if not r['repos'])} visites sur {sum(not r['repos'] for r in L)} ; connexion estimée par Chrome : {', '.join(sorted({r['reseauEstime'] for r in L}))}.", f"- Photo principale {f(Z['hero.jpg'] / 1024, 1)} Ko, vignette {f(Z['v0.jpg'] / 1024, 1)} Ko ; vignettes visibles sans défiler : {'/'.join(sorted({str(r['visibles']) for r in L if r['repos']}))}."]
for x, lib in R.items():
    b = m((x, 'principale-directe', 'tous'), 'lcp'); o += ['', f'## {lib}', '', '| Images | LCP | min à max | Écart | Quatre premières vignettes reçues | Octets sans défiler (Ko) | Vignettes en retard à l’écran, sur 24 | Retard médian | Pire retard, médiane des visites | Décalage de mise en page, le plus haut |', '|---|---|---|---|---|---|---|---|---|---|']
    for c in N:
        k, q, d = (x, c, 'tous'), (x, c, True), (x, c, False); o.append(f"| {N[c]} | {f(m(k, 'lcp'))} | {mm(k, 'lcp')} | {m(k, 'lcp') - b:+.0f} | {f(m(k, 'premieres'))} | {f(m(q, 'octets') / 1024)} | {f(m(d, 'vides'))} | {f(st.median(v for r in G[d] for v in r['retards']))} | {f(m(d, 'pire'))} | {f(max(r['cls2'] for r in G[d]), 3)} |")
o += ['', PIED + ' Écart avec la quatrième ligne. Défilement d’un écran toutes les 600 ms, commencé dès la photo principale arrivée ; retard : temps entre l’entrée de la vignette à l’écran et son arrivée.']; fin(o)
