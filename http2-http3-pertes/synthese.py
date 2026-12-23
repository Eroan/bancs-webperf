"""Médiane et neuvième décile par protocole, réseau et taux de perte. Écrit RESULTATS.md."""
import collections, glob, json, statistics as st
L = [json.loads(l) for f in sorted(glob.glob('brut/*.jsonl')) for l in open(f)]
G = collections.defaultdict(list)
for r in L: G[r['serveur'], r['reseau'], r['perte'], r['proto']].append(r)
f = lambda x: f'{x:.0f}'; m = lambda k, c: st.median(r[c] for r in G[k]); q = lambda k, c: sorted(r[c] for r in G[k])[min(len(G[k]) - 1, int(len(G[k]) * .9))]
P = {a: (int(b), int(c)) for a, b, c in (l.split() for l in open('brut/pertes.txt'))}
taux = {a: c / (b + c) * 100 for a, (b, c) in P.items()}; ecart = [a for a, t in taux.items() if (v := int(a.split('-')[1])) and abs(t - v) > 4 * (v * (100 - v) / sum(P[a])) ** .5]
ec = lambda a, b: f"{(b - a) / a * 100:+.0f} %".replace('-', '−')
o = ['# Résultats : HTTP/2 et HTTP/3 selon la perte de paquets', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '.', '', '## Témoins', '',
     f"- {len(L)} premières visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; protocole de toutes les requêtes conforme : {'oui' if all(r['protos'] == r['proto'] for r in L) else 'NON'} ; image principale en LCP : {sum(r['el'] == 'i0.jpg' for r in L)} ; {L[0]['ko']} Ko par page.",
     '- Paquets perdus relevés sur le routeur (`-c` : Caddy) : ' + ', '.join(f"{a} {c / (b + c) * 100:.1f} %".replace('.', ',') for a, (b, c) in P.items()) + f". Taux hors de quatre écarts types du taux demandé : {', '.join(ecart) or 'aucun'}."]
for s, r, lib in ((s, r, f'{n}, {x}') for r, x in (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')) for s, n in (('nginx', 'nginx 1.30.9'), ('caddy', 'Caddy 2.11.7'))):
    o += ['', f'## {lib}', '', '| Mesure | Perte | HTTP/2, médiane | HTTP/3, médiane | Écart | HTTP/2, 9e décile | HTTP/3, 9e décile | Écart |', '|---|---|---|---|---|---|---|---|']
    for c, n in (('connexion', 'Ouverture de la connexion'), ('fcp', 'Premier affichage'), ('lcp', 'Image principale (LCP)'), ('load', 'Page complète (`load`)')):
        for l in (0, 1, 3): a, b = (s, r, l, 'h2'), (s, r, l, 'h3'); o.append(f"| {n} | {l} % | {f(m(a, c))} | {f(m(b, c))} | {ec(m(a, c), m(b, c))} | {f(q(a, c))} | {f(q(b, c))} | {ec(q(a, c), q(b, c))} |")
o += ['', 'Durées en millisecondes depuis le début de la navigation. Écart : HTTP/3 par rapport à HTTP/2, négatif quand HTTP/3 est plus rapide.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
