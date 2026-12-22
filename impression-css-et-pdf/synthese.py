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
L = ['# Résultats : feuille d’impression et PDF', '', f"Série : `{os.path.basename(sys.argv[1])}` ({D['date']}). axe-core 4.14.1. " + ', '.join(f"{m['moteur']} {m['version']}" for m in M) + ' (Firefox et WebKit de Playwright).', '',
     '| Relevé | ' + ' | '.join(m['moteur'] for m in M) + ' |', '|---' * (len(M) + 1) + '|']
for k in dict.fromkeys(k for m in M for k in m if k not in ('moteur', 'version')):
    L.append(f'| {k} | ' + ' | '.join(f(m[k]).replace('|', '\\|') if k in m else 'non relevé' for m in M) + ' |')
for m in M:   # attendus écrits avant le premier passage
    n = m['moteur']
    s, a = m['styles_sans_feuille'], m['styles_avec_feuille']
    assert s['menu'] == 'block' and a['menu'] == 'none' and s['entete'] == 'fixed' and a['entete'] == 'static', n
    assert s['cadre'] == 'auto' and a['cadre'] == 'visible' and s['anime'] == '0' and a['anime'] == '1', n
    assert 'https://exemple.com/doc' in a['url'] and a['reponse'], n
    if n == 'Chrome':
        s, a = m['pdf_sans_feuille'], m['pdf_avec_feuille']
        assert a['menu'] == 0 and a['entete_fixe'] == 1 and s['entete_fixe'] == s['pages'], n
        assert a['numero_de_page'] and a['adresse_du_lien'] == 1 and a['reponse_repliee'] == 1 and a['fin_du_cadre'] == 1 and a['balise'] and a['derniere_ligne'] == 1 and a['image_differee_dans_le_pdf'] == 1 and s['image_differee_demandee_avant_impression'] == 0, n
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
