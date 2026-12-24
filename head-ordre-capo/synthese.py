"""Ordre des balises du head et premier affichage. Écrit RESULTATS.md."""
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
for r in L: G[r['reseau'], r['serveur'], r['cas']].append(r)
N = {'capo': 'ordre CAPO', 'capo-image-apres-css': 'CAPO, photo préchargée après les feuilles', 'capo-image-async-apres-css': 'CAPO, photo et script `async` après les feuilles', 'styles-avant-script': 'CAPO, feuilles avant le script synchrone', 'cms': 'ordre courant d’un CMS', 'inverse': 'ordre exactement inverse', 'capo-gros-json-fin': 'CAPO, 30 Ko de JSON-LD à la fin du `head`', 'gros-json-devant': 'CAPO, les mêmes 30 Ko en haut du `head`'}
W = {'nginx': 'nginx, HTTP/2', 'caddy-h3': 'Caddy, HTTP/3'}
o = ['# Résultats : ordre des balises du `head`', '', f'Fichier produit par `synthese.py`. {V}.', '', '## Témoins', '', f"- {len(L)} premières visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; protocoles : {', '.join(sorted({r['serveur'] + ' ' + r['proto'] for r in L}))} ; ressources par visite : {'/'.join(sorted({str(r['demandes']) for r in L}))} ; scripts exécutés : {'/'.join(sorted({str(r['scripts']) for r in L}))} sur 5 fichiers et un en ligne ; photo principale en LCP : {sum(r['el'] == 'hero.jpg' for r in L)}."]
for x, lib in R.items():
    for w, lw in W.items():
        b = {c: m((x, w, 'capo'), c) for c in ('fcp', 'lcp')}; o += ['', f'## {lib}, {lw}', '', '| Ordre | Inversions | Feuilles reçues | Script synchrone reçu | Photo reçue | FCP | min à max | Écart avec CAPO | LCP | min à max | Écart avec CAPO |', '|---|---|---|---|---|---|---|---|---|---|---|']
        for c in N: k = (x, w, c); o.append(f"| {N[c]} | {f(Z[c][1], 1)} % | {f(m(k, 'feuilles'))} | {f(m(k, 'sync'))} | {f(m(k, 'image'))} | {f(m(k, 'fcp'))} | {mm(k, 'fcp')} | {m(k, 'fcp') - b['fcp']:+.0f} | {f(m(k, 'lcp'))} | {mm(k, 'lcp')} | {m(k, 'lcp') - b['lcp']:+.0f} |")
o += ['', PIED + ' Inversions : part des couples de balises placés à l’envers des poids de capo.js.']; fin(o)
