"""Poids du HTML et premier écran. Écrit RESULTATS.md."""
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
for r in L: G[r['reseau'], r['cas']].append(r)
F = {'balises': 'balises en fin de page', 'donnees': 'données JSON en fin de page', 'styles-tete': 'styles en ligne dans le `head`'}
C = [('temoin', 'page de base')] + [(f'{k}-{n}', l) for k, l in F.items() for n in (20, 50, 90, 190)]
o = ['# Résultats : poids du HTML et premier écran', '', f'Fichier produit par `synthese.py`. {V}.', '', '## Témoins', '', f"- {len(L)} premières visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; photo principale en LCP : {sum(r['el'] == 'hero.jpg' for r in L)} ; décalage de mise en page le plus haut : {f(max(r['cls'] for r in L), 4)}.", f"- Feuille de style {f(Z['s.css'][0] / 1024, 1)} Ko en gzip, photo {f(Z['hero.jpg'][1] / 1024, 1)} Ko."]
for x, lib in R.items():
    b = {c: m((x, 'temoin'), c) for c in ('fcp', 'lcp')}
    o += ['', f'## {lib}', '', '| Où est le surplus | HTML transféré (Ko) | HTML décodé (Ko) | Éléments | HTML reçu | FCP | min à max | Écart | LCP | min à max | Écart |', '|---|---|---|---|---|---|---|---|---|---|---|']
    for c, l in C: k = (x, c); o.append(f"| {l} | {f(m(k, 'transfere') / 1024)} | {f(m(k, 'decode') / 1024)} | {f(m(k, 'noeuds'))} | {f(m(k, 'html'))} | {f(m(k, 'fcp'))} | {mm(k, 'fcp')} | {m(k, 'fcp') - b['fcp']:+.0f} | {f(m(k, 'lcp'))} | {mm(k, 'lcp')} | {m(k, 'lcp') - b['lcp']:+.0f} |")
o += ['', PIED + ' Écart avec la page de base.']; fin(o)
