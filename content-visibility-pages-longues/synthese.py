"""Rendu, clic, ancre et défilement avec et sans content-visibility. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for l in open('brut/mesures.jsonl')]; G = collections.defaultdict(list)
for r in L: G[r['n'], r['v']].append(r)
N = {'sans': 'sans', 'auto': '`auto`, hauteur réservée de 700 px', 'auto-sans-taille': '`auto`, sans hauteur réservée'}
f = lambda x: f'{x:.0f}'; d = lambda x: f'{x:.1f}'.replace('.', ','); m = lambda k, c: st.median(r[c] for r in G[k]); mm = lambda k, c: f"{min(r[c] for r in G[k]):.0f} à {max(r[c] for r in G[k]):.0f}"
o = ['# Résultats : `content-visibility: auto` sur une page longue', '', 'Fichier produit par `synthese.py`. ' + open('brut/versions.txt').read().strip() + '. Processeur ralenti quatre fois.', '', '## Témoins', '',
     f"- {len(L)} pages, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; clics relevés : {sum(len(r['clics']) + len(r['texte']) for r in L)} sur {20 * len(L)} ; hauteur moyenne réelle d’un bloc : {f(st.median(r['hauteurBloc'] for r in L if r['v'] == 'sans'))} px."]
for n in (60, 240):
    o += ['', f"## {n} blocs, {f(m((n, 'sans'), 'elements'))} éléments", '', '| `content-visibility` | Style (ms) | Mise en page (ms) | Travail total au chargement (ms) | min à max | Premier affichage (ms) | Ouvrir un menu, médiane (ms) | plus long | Agrandir le texte, médiane (ms) | plus long |', '|---|---|---|---|---|---|---|---|---|---|']
    for v in N: k = (n, v); D = [x for r in G[k] for x in r['clics']]; X = [x for r in G[k] for x in r['texte']]; o.append(f"| {N[v]} | {d(m(k, 'style'))} | {d(m(k, 'page'))} | {d(m(k, 'taches'))} | {mm(k, 'taches')} | {f(m(k, 'fcp'))} | {f(st.median(D))} | {max(D)} | {f(st.median(X))} | {max(X)} |")
    o += ['', '| `content-visibility` | Hauteur de page au départ (px) | après défilement | Cible d’une ancre, écart au haut de l’écran (px) | Décalage pendant le défilement (CLS) | Images de plus de 34 ms | Image la plus longue (ms) |', '|---|---|---|---|---|---|---|']
    for v in N: k = (n, v); o.append(f"| {N[v]} | {f(m(k, 'hauteurAvant'))} | {f(m(k, 'hauteurApres'))} | {f(m(k, 'ancre'))} | {str(m(k, 'cls')).replace('.', ',')} | {f(m(k, 'lentes'))} sur {f(m(k, 'images'))} | {f(m(k, 'pire'))} |")
o += ['', 'Clics : durée Event Timing (pas de 8 ms), l’un ouvre un menu au-dessus des blocs, l’autre change la taille du texte de tous les blocs. Défilement par script, 400 px par image.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
