#!/usr/bin/env python3
"""Imprime RESULTATS.md à partir d'un relevé brut : python3 synthese.py brut/<série>.json"""
import json, os, sys
M = json.load(open(sys.argv[1]))['moteurs']; g = lambda l: ', '.join(f'`{x}`' for x in l) or 'aucun'
L = ['# Résultats : repérage des scripts anciens', '', f"Série : `{os.path.basename(sys.argv[1])}`.", '', '| Moteur | Adresses à trouver | Manquées | Adresses voisines | Prises à tort | Variables globales trouvées | `ga` déclarée sans le script |', '|---|---|---|---|---|---|---|']
for m in M:
    L.append(f"| {m['moteur']} {m['version']} | {m['a_trouver']} | {g(m['manques'])} | {m['voisins']} | {g(m['faux_positifs'])} | {g(m['globales'])} | {g(m['ga_sans_script'])} |")
    assert not m['manques'] and not m['faux_positifs'] and len(m['globales']) == 4 and not m['ga_sans_script'], m
a = M[0]['analytics_js']
L += ['', "## Ce que fait encore `analytics.js` (Universal Analytics)", '', 'Fichier réel de Google, identifiant fictif, Chrome ; les requêtes de mesure sont relevées puis coupées.', '', f"- Requêtes : {g(a['demandes'])}", f"- Cookies déposés : {g(a['cookies'])}"]
assert len(a['demandes']) > 1, a
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
