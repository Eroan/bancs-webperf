"""synthese.py : brut/ -> RESULTATS.md (médianes)"""
import json, os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append; D = defaultdict(list)
for l in open('brut/mesures.jsonl'): x = json.loads(l); D[x['mode'], x['effet']].append(x)
K = {'aucun': 'aucun effet', 'aucun-bis': 'aucun effet, seconde mesure (témoin)', 'ombre-petite': '`box-shadow: 0 1px 3px` sur les cartes', 'ombre-large': '`box-shadow: 0 24px 64px` sur les cartes', 'filtre-drop-shadow': '`filter: drop-shadow()` sur les cartes', 'halo-degrade': 'halo en `radial-gradient` dans chaque carte', 'halo-flou': 'halo en `filter: blur(40px)` dans chaque carte', 'photo-floue': '`filter: blur(12px)` sur les photos', 'masque': '`mask-image` en dégradé sur les photos', 'melange': '`mix-blend-mode: multiply` sur les photos', 'fond-fixe': 'fond de page en `background-attachment: fixed`', 'entete-translucide': 'en-tête fixe translucide, sans flou', 'entete-flou-8': 'en-tête fixe, `backdrop-filter: blur(8px)`', 'entete-flou-24': 'en-tête fixe, `backdrop-filter: blur(24px)`', 'cartes-verre': '60 cartes en `backdrop-filter: blur(12px)`'}
L = lambda m, e: [x['tout'] / x['images'] for x in D[m, e]]
w('# Résultats : ce que coûtent flous, ombres et effets de verre pendant le défilement\n')
w(open('brut/versions.txt').read().strip() + f", sans fenêtre, {min(map(len, D.values()))} passages. Écran de 390 × 844 à densité 3 ; 240 images par passage, 60 par seconde. Processeur consommé par tous les processus de Chrome, divisé par le nombre d'images peintes.\n")
w('| Effet | Avec carte graphique (ms par image) | Écart | Sans carte graphique (ms par image) | Écart | Étendue sans carte graphique |'); w('|---|---|---|---|---|---|')
b = {m: st.median(L(m, 'aucun')) for m in ('gpu', 'logiciel')}
ec = lambda v, m: f'{(st.median(v) / b[m] - 1) * 100:+.0f} %'
for e, t in K.items():
    g, s = L('gpu', e), L('logiciel', e); w(f"| {t} | {n(st.median(g), 1)} | {'' if e == 'aucun' else ec(g, 'gpu')} | {n(st.median(s), 1)} | {'' if e == 'aucun' else ec(s, 'logiciel')} | {n(min(s), 1)} à {n(max(s), 1)} |")
w(f"\nTémoins : {sum(x['images'] for v in D.values() for x in v)} images peintes pour {240 * sum(map(len, D.values()))} demandées, {sum(x['perdues'] for v in D.values() for x in v)} perdues ; même position finale à chaque passage : {len({x['y'] for v in D.values() for x in v}) == 1 and 'oui' or 'non'}.")
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
