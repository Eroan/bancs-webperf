#!/usr/bin/env python3
"""Imprime RESULTATS.md : python3 synthese.py brut/<série>.json ; refuse la série si un attendu échoue."""
import json, os, sys
D = json.load(open(sys.argv[1])); M = D['moteurs']
def f(v):
    if v is None: return 'aucun'
    if v is True: return 'oui'
    if v is False: return 'non'
    if isinstance(v, list): return ' ; '.join(f(x) for x in v) if v else 'aucun'
    if isinstance(v, dict): return ', '.join(f'{k} : {f(x)}' for k, x in v.items())
    return f'`{v}`' if v != '' else 'vide'
L = ['# Résultats : tableau triable accessible', '', f"Série : `{os.path.basename(sys.argv[1])}` ({D['date']}). axe-core 4.14.1. " + ', '.join(f"{m['moteur']} {m['version']}" for m in M) + ' (Firefox et WebKit de Playwright).', '',
     '| Relevé | ' + ' | '.join(m['moteur'] for m in M) + ' |', '|---' * (len(M) + 1) + '|']
for k in dict.fromkeys(k for m in M for k in m if k not in ('moteur', 'version')):
    L.append(f'| {k} | ' + ' | '.join(f(m[k]).replace('|', '\\|') if k in m else 'non relevé' for m in M) + ' |')
for m in M:   # attendus écrits avant le premier passage
    n = m['moteur']
    assert m['offre_croissant']['ordre'] == ['Eco 2', 'eco 10', 'Élan', 'Zénith'], n
    assert m['offre_decroissant']['ordre'] == ['Zénith', 'Élan', 'eco 10', 'Eco 2'], n
    assert m['prix_croissant_clavier']['ordre'] == ['Zénith', 'Eco 2', 'Élan', 'eco 10'] and m['prix_decroissant_clavier']['ordre'] == ['Élan', 'Eco 2', 'Zénith', 'eco 10'], n
    assert m['date_croissant']['ordre'] == ['Zénith', 'eco 10', 'Élan', 'Eco 2'], n
    assert m['prix_decroissant_clavier']['sens'] == [None, 'descending', None, None] and m['prix_decroissant_clavier']['focus'] == 'Prix', n
    assert m['saisie_conservee'] == 'saisi' and m['meme_ligne'] and m['axe'] == [] and m['erreurs'] == 0, n
    assert m['sans_javascript'] == {'boutons': 0, 'lignes': 4} and m['hauteur_bouton'] >= 44, n
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
