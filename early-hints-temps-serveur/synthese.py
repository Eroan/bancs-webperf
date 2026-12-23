"""Ce que gagne un 103 selon le temps de serveur. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
R = {'lent': '1,6 Mbit/s et 150 ms', 'rapide': '9 Mbit/s et 60 ms'}
V = ' ; '.join(l.strip().replace('nginx version: nginx/', 'nginx ') for l in open('brut/versions.txt') if l.strip())
f = lambda x, d=0: (f'{x:.{d}f}'.replace('.', ',')) if x is not None else 'aucun'
G = collections.defaultdict(list)
m = lambda k, c: st.median([r[c] for r in G[k]]) if all(r[c] is not None for r in G[k]) else None
mm = lambda k, c: f"{min(r[c] for r in G[k]):.0f} à {max(r[c] for r in G[k]):.0f}"
def fin(o): open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
for r in L: G[r['reseau'], r['ms'], r['mode']].append(r)
N = {'rien': 'aucune annonce', 'entete-tout': '`Link` sur la réponse finale : feuille, police, image', '103-feuille': '103 : feuille', '103-feuille-image': '103 : feuille et image', '103-tout': '103 : feuille, police et image'}
init = lambda q, c: '/'.join(sorted({str(r[c]) for r in L if q(r)}))
o = ['# Résultats : Early Hints selon le temps de serveur', '', f'Fichier produit par `synthese.py`. {V}.', '', '## Témoins', '',
     f"- {len(L)} premières visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; HTTP/2 : {sum(r['proto'] == 'h2' for r in L)} ; image principale en LCP : {sum(r['el'] == 'i0.jpg' for r in L)} ; trois sous-ressources demandées une seule fois : {sum(r['demandes'] == 3 for r in L)} ; décalage maximal {f(max(r['cls'] for r in L), 3)}.",
     f"- Origine de la demande de la feuille : sans annonce {init(lambda r: r['mode'] == 'rien', 'initFeuille')}, en 103 {init(lambda r: r['mode'][:3] == '103', 'initFeuille')} ; de l’image : 103 avec image {init(lambda r: r['mode'] in ('103-tout', '103-feuille-image'), 'initImage')}."]
for x, lib in R.items():
    o += ['', f'## {lib}', '', '| Temps de serveur | Annonce | Premier octet | Début de la réponse finale | Feuille reçue | FCP | LCP | LCP, min à max | Police reçue |', '|---|---|---|---|---|---|---|---|---|']
    for ms in (50, 300, 1000):
        for n in N: k = (x, ms, n); o.append(f"| {ms} | {N[n]} | " + ' | '.join(f(m(k, c)) for c in ('premier', 'final', 'feuilleFin', 'fcp', 'lcp')) + f" | {mm(k, 'lcp')} | {f(m(k, 'police'))} |")
o += ['', 'Durées en millisecondes, médianes, depuis le début de la navigation.']
fin(o)
