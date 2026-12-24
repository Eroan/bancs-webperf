"""synthese.py : brut/ -> RESULTATS.md"""
import json, os
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append
def tab(tete, lignes): w('| ' + ' | '.join(tete) + ' |'); w('|' + '---|' * len(tete)); [w('| ' + ' | '.join(l) + ' |') for l in lignes]; w('')
X = [json.loads(l) for l in open('brut/mesures.jsonl')]; C = {0: 'coupé (usine)', 64: '64 Mo', 256: '256 Mo'}
w('# Résultats : cache de requêtes de MariaDB, boutique de 10 000 produits sans cache objet\n'); w('Fichier produit par `synthese.py`. ' + ' ; '.join(open('brut/versions.txt').read().strip().split('\n')) + '. Catalogue : ' + open('brut/catalogue.txt').read().strip() + '.\n')
w('« et » sépare les deux séries. Taux de succès : part des lectures servies par le cache de requêtes.\n')
paire = lambda L, f: ' et '.join(f(x) for x in L)
taux = lambda x: f"{100 * x['hits'] / max(1, x['select']):.0f} %"
for etat, t in (('calme', 'Boutique calme : personne n’écrit'), ('vivante', 'Boutique vivante : cinq écritures de stock par seconde')):
    G = defaultdict(list)
    for x in X:
        if x['etat'] == etat: G[x['mo'], x.get('page') or x['visiteurs']].append(x)
    w(f'## {t}\n'); w('### Une page à la fois, médianes en millisecondes\n')
    tab(['Page', 'Requêtes SQL'] + [f'{C[m]}' for m in C] + [f'taux, {C[m]}' for m in (64, 256)], [[p, ' ou '.join(str(q) for q in sorted({x['requetes'] for m in C for x in G[m, p]}))] + [paire(G[m, p], lambda x: n(x['mediane'], 1)) for m in C] + [paire(G[m, p], taux) for m in (64, 256)] for p in ('accueil', 'boutique', 'boutique filtrée', 'catégorie, page 40', 'fiche produit')])
    w('### Débit, 400 fiches et quatre catégories tirées au sort\n')
    tab(['Configuration'] + [y for v in (8, 32) for y in (f'{v} visiteurs : pages par seconde', 'médiane (ms)', '95e centile (ms)', 'taux de succès', 'évictions')], [[C[m]] + [y for v in (8, 32) for y in (paire(G[m, v], lambda x: n(x['debit'], 1)), paire(G[m, v], lambda x: n(x['mediane'])), paire(G[m, v], lambda x: n(x['p95'])), paire(G[m, v], taux), paire(G[m, v], lambda x: n(x['evictions'])))] for m in C])
w('Écritures : ' + ' ; '.join(l.strip() for l in open('brut/ecritures.txt')) + ' (série, taille en Mo, tours de l’écrivain, durée).')
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
