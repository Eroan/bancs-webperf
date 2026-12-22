#!/usr/bin/env python3
"""Imprime RESULTATS.md à partir d'un relevé brut : python3 synthese.py brut/<série>.json"""
import json, os, sys
d = json.load(open(sys.argv[1])); M = d['moteurs']
def f(v):
    if v is None: return '·'
    if v is True: return 'oui'
    if v is False: return 'non'
    if isinstance(v, list): return ' → '.join(f(x) for x in v) if v else 'aucun'
    if isinstance(v, dict): return ', '.join(f'{k} {f(x)}' for k, x in v.items())
    return f'`{v}`' if v != '' else 'vide'
NOMS = {'carte': 'Carte cliquable', 'radio': 'Groupe radio stylé et dialogue', 'evitement': "Lien d'évitement", 'tiroir': 'Tiroir de menu fermé', 'contour': 'Contour, ordre et piège', 'statut': 'Messages de statut'}
L = ['# Résultats : composants au clavier dans trois moteurs', '', f"Série : `{os.path.basename(sys.argv[1])}`. axe-core {d['axe']}. " + ', '.join(f"{m['moteur']} {m['version']}" for m in M) + '.', '', 'Un point médian : relevé non fait dans ce moteur. Sous WebKit, la touche de parcours est Option+Tab.']
for k, n in NOMS.items():
    L += ['', f'## {n}', '', '| Relevé | ' + ' | '.join(m['moteur'] for m in M) + ' |', '|---' * (len(M) + 1) + '|']
    cles = list(dict.fromkeys(c for m in M for c in m[k]))
    for c in cles: L.append(f'| {c} | ' + ' | '.join(f(m[k].get(c)).replace('|', '\\|') for m in M) + ' |')
# Témoins : la série est refusée si l'un échoue
for m in M:
    assert m['carte']['c1']['boutons'] == 'c1', (m['moteur'], 'le bouton de la carte témoin')
    assert m['contour']['defaut']['contour'].split()[0] != 'none', (m['moteur'], 'le contour natif')
    assert 't1' in m['tiroir']['transform']['tab'], (m['moteur'], 'le tiroir focalisable')
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
