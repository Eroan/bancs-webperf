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
L = ['# Résultats : styles d’un contenu rédigé', '', f"Série : `{os.path.basename(sys.argv[1])}` ({D['date']}). axe-core 4.14.1. " + ', '.join(f"{m['moteur']} {m['version']}" for m in M) + ' (Firefox et WebKit de Playwright).', '',
     '| Relevé | ' + ' | '.join(m['moteur'] for m in M) + ' |', '|---' * (len(M) + 1) + '|']
for k in dict.fromkeys(k for m in M for k in m if k not in ('moteur', 'version')):
    L.append(f'| {k} | ' + ' | '.join(f(m[k]).replace('|', '\\|') if k in m else 'non relevé' for m in M) + ' |')
for m in M:   # attendus écrits avant le premier passage
    n = m['moteur']
    s, a = m['sans_feuille'], m['avec_feuille']
    assert s['page_deborde'] and not a['page_deborde'] and s['puce'] == 'none' and a['puce'] == 'disc' and a['numero'] == 'decimal' and a['lettres'] == 'lower-alpha' and a['romains'] == ('upper-roman' if a['drapeau_s'] else 'lower-roman'), n
    assert a['premier_titre_marge_haute'] == 0 and a['fin'] == 0 and a['titre_marges'][0] > a['titre_marges'][1] and a['titre_apres_titre'] < a['titre_marges'][0], n
    assert a['tableau_defile'] and a['code_defile'] and a['image'][0] <= 288, n
    assert a['composant_puce'] == 'none' and a['composant_padding'] == 7 and a['composant_titre_marge'] == 0 and a['classe_seule_l_emporte'] == 33 and m['axe'] == [], n
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
