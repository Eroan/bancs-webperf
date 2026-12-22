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
L = ['# Résultats : téléversement de fichiers', '', f"Série : `{os.path.basename(sys.argv[1])}` ({D['date']}). axe-core 4.14.1. " + ', '.join(f"{m['moteur']} {m['version']}" for m in M) + ' (Firefox et WebKit de Playwright).', '',
     '| Relevé | ' + ' | '.join(m['moteur'] for m in M) + ' |', '|---' * (len(M) + 1) + '|']
for k in dict.fromkeys(k for m in M for k in m if k not in ('moteur', 'version')):
    L.append(f'| {k} | ' + ' | '.join(f(m[k]).replace('|', '\\|') if k in m else 'non relevé' for m in M) + ' |')
for m in M:   # attendus écrits avant le premier passage
    n = m['moteur']
    assert m['second_choix_cumule']['champ'] == ['a.pdf', 'b.png'] and m['champ_nu_second_choix'] == ['b.png'], n
    assert m['refuses']['champ'] == ['a.pdf', 'b.png'] and 'c.txt' in m['refuses']['erreur'] and 'lourd.pdf' in m['refuses']['erreur'] and m['refuses']['invalide'] == 'true', n
    assert m['retrait']['champ'] == ['b.png'] and m['retrait']['focus'] == 'Retirer b.png' and m['retrait']['invalide'] is None, n
    assert m['retrait_du_dernier']['champ'] == [] and m['retrait_du_dernier']['focus'] == 'pieces', n
    assert m['focus_possible'] == {'hidden': False, 'masque_a_l_oeil': True} and m['axe'] == [] and m['erreurs'] == 0, n
    assert m['reception'] == ['<32 hexa>.pdf'] and m['envoi_sans_fichier'] == [] and m['progression'] == {'complete': True, 'recus': 1}, n
    if n == 'Chrome': assert m['depot_sur_le_champ']['champ'] == ['a.pdf'] and m['php_png'] == ['<32 hexa>.png'] and m['php_code_nomme_jpg'] == ['format refusé'] and m['php_trop_lourd'] == ['trop lourd'], n
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
