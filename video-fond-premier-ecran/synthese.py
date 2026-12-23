"""Vidéo de fond au premier écran : ce qu’elle retarde. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
R = {'lent': '1,6 Mbit/s et 150 ms', 'rapide': '9 Mbit/s et 60 ms'}
V = ' ; '.join(l.strip().replace('nginx version: nginx/', 'nginx ') for l in open('brut/versions.txt') if l.strip())
f = lambda x, d=0: (f'{x:.{d}f}'.replace('.', ',')) if x is not None else 'aucun'
G = collections.defaultdict(list)
m = lambda k, c: st.median([r[c] for r in G[k]]) if all(r[c] is not None for r in G[k]) else None
mm = lambda k, c: f"{min(r[c] for r in G[k]):.0f} à {max(r[c] for r in G[k]):.0f}"
def fin(o): open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
for r in L: G[r['reseau'], r['cas']].append(r)
N = {'image': 'image fixe, sans vidéo', 'video-poster': 'vidéo automatique avec `poster`', 'video-poster-precharge': 'la même, `poster` préchargé en priorité haute', 'video-nue': 'vidéo automatique sans `poster`', 'video-apres-load': 'image, vidéo ajoutée après `load`', 'video-apres-load-fondu': 'la même, vidéo en opacité 0 puis révélée en fondu', 'poster-puis-source': 'balise `<video>` avec `poster` préchargé, fichier vidéo donné après `load`'}
P = lambda c, q: '/'.join(sorted({str(r[q]) for r in L if r['cas'] == c}))
o = ['# Résultats : vidéo de fond au premier écran', '', f'Fichier produit par `synthese.py`. {V}.', '', '## Témoins', '',
     f"- {len(L)} premières visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; vidéo lue dans tous les cas qui en portent une : {'oui' if all(r['lue'] for r in L if r['cas'] != 'image') else 'NON'} ; file du réseau vidée avant chaque visite, attente la plus longue {f(max(r['attente'] for r in L) / 1000, 1)} s ; décalage maximal {f(max(r['cls'] for r in L), 3)}.",
     '- Élément LCP : ' + ' ; '.join(f"{N[c]} : {'/'.join(sorted({(r['balise'] + ' ' + r['el']).strip() for r in L if r['cas'] == c}))}" for c in N) + '.',
     '- Surface retenue par le LCP (pixels CSS) : ' + ' ; '.join(f"{N[c]} : {P(c, 'taille')}" for c in N) + '.',
     f"- Priorité à la demande : `poster` de la vidéo {P('video-poster', 'prioPoster')}, préchargé {P('video-poster-precharge', 'prioPoster')}, vidéo {P('video-poster', 'prioVideo')}, image fixe {P('image', 'prioPoster')}."]
for x, lib in R.items():
    o += ['', f'## {lib}', '', '| Premier écran | FCP | LCP | LCP, min à max | Script différé exécuté | Première image du contenu reçue | `load` | Première image de la vidéo | Arrêts de lecture | Reçu au `load` (Ko) | Reçu en tout (Ko) | Travail par seconde de lecture (ms) |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for c in N: k = (x, c); o.append(f"| {N[c]} | {f(m(k, 'fcp'))} | {f(m(k, 'lcp'))} | {mm(k, 'lcp')} | " + ' | '.join(f(m(k, q)) for q in ('script', 'image1', 'load')) + f" | {f(m(k, 'video')) if c != 'image' else 'sans objet'} | {f(m(k, 'attentes'))} | {f(m(k, 'octetsLoad') / 1024)} | {f(m(k, 'octets') / 1024)} | {f(m(k, 'travail'), 1)} |")
o += ['', 'Durées en millisecondes, médianes, depuis le début de la navigation. Travail : thread principal pendant quatre secondes de lecture.']
fin(o)
