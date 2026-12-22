#!/usr/bin/env python3
"""Imprime RESULTATS.md : python3 synthese.py brut/<série>.json ; sort en erreur si un attendu du protocole échoue."""
import json, os, sys
D = json.load(open(sys.argv[1])); M = D['moteurs']; R = {m['moteur']: m for m in M}
def f(v):
    if v is None: return 'aucun'
    if v is True: return 'oui'
    if v is False: return 'non'
    if isinstance(v, list): return ' ; '.join(f(x) for x in v) if v else 'aucun'
    if isinstance(v, dict): return ', '.join(f'{k} : {f(x)}' for k, x in v.items())
    return f'`{v}`' if v != '' else 'vide'
L = ['# Résultats : tableaux, noms accessibles et chargements conditionnels', '', f"Série : `{os.path.basename(sys.argv[1])}` ({D['date']}). axe-core 4.14.1. " + ', '.join(f"{m['moteur']} {m['version']}" for m in M) + ' (Firefox et WebKit de Playwright).', '',
     '| Relevé | ' + ' | '.join(m['moteur'] for m in M) + ' |', '|---' * (len(M) + 1) + '|']
for k in dict.fromkeys(k for m in M for k in m if k not in ('moteur', 'version')):
    L.append(f'| {k} | ' + ' | '.join(f(m[k]).replace('|', '\\|') if k in m else 'non relevé' for m in M) + ' |')
E = []
def att(nom, vrai): 
    if not vrai: E.append(nom)
C = R['Chrome']
t = C['tableau simple']; att('1 simple', (t['table'], t['row'], t['columnheader'], t['rowheader'], t['cell']) == (1, 4, 3, 3, 6) and t['nom'].startswith('Délais') and t['axe'] == [])
t = C['tableau libelles_complets']; att('1 libellés', (t['columnheader'], t['rowheader']) == (3, 2) and t['axe'] == [])
a, b = C['tableau wordpress_bloc_d_origine'], C['tableau wordpress_bloc_filtre']
att('12 WordPress', a['table'] == b['table'] == 1 and a['nom'] == '' and b['nom'] == 'Prix de livraison' and b['axe'] == [] and (b['columnheader'], b['rowheader']) == (2, 1))
att('1 témoin', sum(C['tableau grille_sans_role'][k] for k in ('table', 'row', 'columnheader', 'cell')) == 0)
for x in ('button', 'a'):
    for e in ('div', 'section'): att(f'3 témoin {x} {e}', C[f'nom {x} > {e}']['nom'] == 'Offre exemple')
for e in ('figure', 'article', 'aside', 'blockquote', 'nav'): att(f'3 button {e}', C[f'nom button > {e}']['nom'] == '')
att('3 témoins axe', C['nom temoin bouton vide']['axe'] == ['button-name'] and C['nom temoin lien vide']['axe'] == ['link-name'])
att('3 légende', C['nom lien dans la legende'] == {'nom': 'Offre exemple', 'axe': []})
att('4 body', C['zones body']['banner'] == 1 and C['zones body']['contentinfo'] == 1)
for e in ('main', 'section', 'article', 'aside', 'nav'): att(f'4 {e}', C[f'zones {e}']['banner'] == 0 and C[f'zones {e}']['contentinfo'] == 0)
for n, m in R.items():
    s, a = m['until-found sans_regle'], m['until-found avec_regle']
    att(f'5 {n}', not s['ecran'] and not s['media_print'] and not s['sans_javascript'] and not a['ecran'] and a['media_print'] and a['sans_javascript'])
    g = lambda c, l: m[f'image {c} {l}']
    att(f'6 témoin {n}', g('display_none_seul', 375)['demandes'] == 1 and g('display_none_seul', 1280)['demandes'] == 1)
    att(f'6 {n}', g('picture_source_vide', 375)['demandes'] == 0 and g('picture_source_vide', 375)['boite'] == 0 and g('picture_source_vide', 1280)['demandes'] == 1 and g('picture_source_vide', 1280)['avant_la_fin_du_script'])
    att(f'8 {n}', m['importmap une_carte']['b'] == 'b' and m['importmap deux_cartes']['b'] == ('erreur' if n == 'Firefox' else 'b'))
    d, e = m['datalist sans_script'], m['datalist avec_script']; att(f'9 {n}', all(d.values()) and not e['Nice'] and e['Lyon'] and e['vide'])
    att(f'10 {n}', m['text-box']['applique'] and abs(m['text-box']['rogne'] - m['text-box']['repli']) <= 2)
    att(f'extrait {n}', [x['entetes'] for x in m['controle tableaux']] == [6, 5, 0, 3, 3] and [x['titre'] for x in m['controle tableaux']][1:] == ['Ventes par branche', '(sans titre)', '(sans titre)', 'Prix de livraison'] and m['axe tableaux'] == [])
att('5 PDF', not C['until-found sans_regle']['dans_le_pdf'] and C['until-found avec_regle']['dans_le_pdf'])
for c in ('avec', 'sans'): att(f'7 témoin {c}', C[f'viewport {c}_initial_scale 0']['echelle'] == 1)
att('7', C['viewport avec_initial_scale 1000']['echelle'] == 1 and C['viewport sans_initial_scale 1000']['echelle'] < 1)
att('11', any('près du corps' in o for o in C['select personnalisable']['options']))
L += ['', 'Attendus : ' + ('tous conformes.' if not E else 'EN ÉCHEC : ' + ' ; '.join(E))]
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L)); sys.exit(1 if E else 0)
