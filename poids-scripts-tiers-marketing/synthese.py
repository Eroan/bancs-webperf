#!/usr/bin/env python3
"""RESULTATS.md : poids transféré et décodé de chaque fichier, dernier relevé."""
import glob, os
ici = os.path.dirname(os.path.abspath(__file__)); f = sorted(glob.glob(f'{ici}/brut/poids-*.tsv'))[-1]
k = lambda x: f'{int(x)/1000:.1f}'.replace('.', ',')
o = ['# Résultats : poids des scripts tiers de marketing et de mesure\n', f'Relevé du {os.path.basename(f)[6:16]}. Fichier public seul : la configuration du compte et les modules chargés ensuite s\'y ajoutent.\n',
     '| Famille | Fichier | Transféré, Ko | Décodé, Ko | Encodage | Cache-Control |', '|---|---|---|---|---|---|']
for l in open(f):
    fa, n, code, t, d, enc, cc, u = l.rstrip('\n').split('\t')
    o.append(f'| {fa} | {n} | {k(t)} | {k(d)} | {enc or "aucun"} | {cc or "absent"} |' if code == '200' else f'| {fa} | {n} | non lu (HTTP {code}) | | | |')
open(f'{ici}/RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
