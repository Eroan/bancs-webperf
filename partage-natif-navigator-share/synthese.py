#!/usr/bin/env python3
"""Imprime RESULTATS.md à partir d'un relevé brut : python3 synthese.py brut/<série>.json"""
import json, os, sys
M = json.load(open(sys.argv[1]))['moteurs']
def f(v):
    if v is True: return 'oui'
    if v is False: return 'non'
    if isinstance(v, list): return ' ; '.join(f(x) for x in v) if v else 'aucun'
    if isinstance(v, dict): return ', '.join(f'{k} {f(x)}' for k, x in v.items())
    return f'`{v}`' if v != '' else 'vide'
L = ['# Résultats : bouton de partage natif, copie et repli', '', f"Série : `{os.path.basename(sys.argv[1])}`. axe-core 4.14.1. " + ', '.join(f"{m['moteur']} {m['version']}" for m in M) + '.', '',
     '`natif`, `copier`, `champ` : le bouton ou le champ est visible. `selection` : texte sélectionné dans le champ. `sans_geste` : `share()` appelé au chargement ; `geste_perime` : 8 secondes après le clic.', '',
     '| Relevé | ' + ' | '.join(m['moteur'] for m in M) + ' |', '|---' * (len(M) + 1) + '|']
for k in [k for k in M[0] if k not in ('moteur', 'version')]:
    L.append(f'| {k} | ' + ' | '.join(f(m[k]).replace('|', '\\|') for m in M) + ' |')
URL = 'https://exemple.com/article/'
for m in M:   # attendus écrits avant le premier passage : la série est refusée si l'un échoue
    n = m['moteur']
    assert m['partage_accepte']['recu'] == [{'title': "Titre de l'article", 'url': URL}] and not m['partage_accepte']['champ'], n
    assert m['sans_geste'] in ('absent', 'NotAllowedError') and m['geste_perime'] in ('absent', 'NotAllowedError'), n
    assert not m['partage_annule']['champ'] and m['partage_annule']['message'] == '', n
    assert not m['partage_deja_ouvert']['champ'], n
    assert m['partage_refuse']['champ'] and m['partage_refuse']['selection'] == URL, n
    assert m['copie_acceptee']['copie'] == URL and m['copie_acceptee']['message'] == 'Lien copié.', n
    assert m['copie_refusee']['champ'] and m['copie_refusee']['selection'] == URL, n
    assert not m['page_http']['securise'] and m['page_http']['champ'], n
    assert m['sans_javascript'] == {'liens': 3, 'boutons': 0}, n
    assert m['axe'] == [] and all(v.get('erreurs', 0) == 0 for v in m.values() if isinstance(v, dict)), n
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
