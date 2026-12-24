"""synthese.py : brut/ -> RESULTATS.md (médianes)"""
import json, os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append; lire = lambda f: open('brut/' + f).read()
def tab(tete, lignes): w('| ' + ' | '.join(tete) + ' |'); w('|' + '---|' * len(tete)); [w('| ' + ' | '.join(l) + ' |') for l in lignes]; w('')
def series(cle='cas'):
    D = {}
    for r in ('lent', 'rapide'):
        D[r] = defaultdict(list)
        for l in lire(r + '.jsonl').splitlines(): x = json.loads(l); D[r][x[cle]].append(x)
    return D
med = lambda L, k: st.median(x[k] for x in L)

D = series(); T = json.loads(lire('tailles.json')); w('# Résultats : fichiers par graisse ou police variable\n'); w(f"Médianes de {min(len(v) for d in D.values() for v in d.values())} visites par cas et par réseau. " + ' '.join(lire('versions.txt').split('\n')).strip() + '\n')
S = [v for k, v in T.items() if k.startswith('g')]; w(f"Poids : une graisse {n(min(S) / 1000, 1)} à {n(max(S) / 1000, 1)} Ko, variable {T['axe'][0]}-{T['axe'][1]} {n(T['variable.woff2'] / 1000, 1)} Ko (soit {n(T['variable.woff2'] / st.median(S), 2)} graisses), variable réduit à 400-700 {n(T['variable-400-700.woff2'] / 1000, 1)} Ko. {T['caracteres']} caractères.\n")
for r, t in (('lent', 'Réseau lent (1,6 Mbit/s, 150 ms)'), ('rapide', 'Réseau rapide (9 Mbit/s, 60 ms)')):
    w(f'## {t}\n'); L = []
    for k in (1, 2, 3, 4, 6):
        for m, l in (('fichiers', 'fichiers par graisse'), ('precharges', 'fichiers par graisse, tous préchargés'), ('variable', 'variable'), ('reduite', 'variable réduit 400-700')):
            x = D[r].get(f'{m}-{k}')
            if x: L.append([str(k), l, n(med(x, 'octets') / 1000, 1), n(med(x, 'fcp')), n(med(x, 'derniere')), n(med(x, 'lcp'))])
    tab(['Graisses employées', 'Forme', 'Polices (Ko)', 'Premier affichage (ms)', 'Dernier fichier de police reçu (ms)', 'LCP (ms)'], L)

F = [l.split('\t') for l in lire('familles.tsv').splitlines()]; Q = [(f, (int(a) + int(b)) / 2, int(v)) for f, a, b, v in F]; assert all(int(x) > 5000 for f in F for x in f[1:])
w(f"## Douze familles de Fontsource, jeu latin (relevé du {lire('familles-date.txt').strip()})\n"); tab(['Famille', 'Une graisse (Ko, moyenne de 400 et 700)', 'Variable, axe entier (Ko)', 'Rapport', 'Variable plus léger à partir de'], [[f, n(s / 1000, 1), n(v / 1000, 1), n(v / s, 2), f"{next(k for k in range(1, 9) if k * s > v)} graisses"] for f, s, v in sorted(Q, key=lambda x: x[2] / x[1])])
w(f"Variable plus léger que deux graisses : {sum(v < 2 * s for _, s, v in Q)} familles sur {len(Q)} ; que trois graisses : {sum(v < 3 * s for _, s, v in Q)} sur {len(Q)}. Rapport médian : {n(st.median(v / s for _, s, v in Q), 2)}.")

open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
