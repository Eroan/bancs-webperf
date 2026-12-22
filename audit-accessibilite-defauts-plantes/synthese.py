#!/usr/bin/env python3
"""Imprime RESULTATS.md à partir d'un releve brut : python3 synthese.py brut/<série>.json"""
import json, sys, os
d = json.load(open(sys.argv[1])); defauts = json.load(open('defauts.json')); r = d['releve']
def cel(o, i):
    e = r[o]['trouves'].get(i); a = r.get({'axe': 'axe_a_verifier', 'htmlcs': 'htmlcs_avertissement'}.get(o, ''), {'trouves': {}})['trouves'].get(i)
    if e: return 'oui (' + ', '.join(f'`{x}`' for x in e) + ')'
    return 'à vérifier (' + ', '.join(f'`{x}`' for x in a) + ')' if a else 'non'
L = ['# Résultats : défauts plantés relevés par trois outils', '', f"Série : `{os.path.basename(sys.argv[1])}`. " + ', '.join(f'{k} {v}' for k, v in d['versions'].items()) + '.', '',
     f"Score d'accessibilité de Lighthouse sur la page : {d['score_lighthouse']}.", '', '| Défaut planté | axe-core | HTML_CodeSniffer (Pa11y) | Lighthouse |', '|---|---|---|---|']
for i, nom, _ in defauts: L.append(f"| {nom} | {cel('axe', i)} | {cel('htmlcs', i)} | {cel('lighthouse', i)} |")
n = len(defauts); s = {o: {i for i, _, _ in defauts if i in r[o]['trouves']} for o in ('axe', 'htmlcs', 'lighthouse')}
L += ['', '## Comptes', '', f'- Défauts plantés : {n}.'] + [f"- {o} : {len(v)} relevés en erreur sur {n}." for o, v in s.items()]
u = set().union(*s.values()); L += [f"- Les trois réunis : {len(u)} sur {n}. Aucun ne relève en erreur : " + ', '.join(x[1] for x in defauts if x[0] not in u) + '.', '', '## Signalements hors des défauts plantés', '']
for o, v in r.items(): L += [f"- {o} : " + ('; '.join(v['autres']) or 'aucun') + '.']
L += ['', '## Sortie de `plan-de-page.js` sur la même page', '', '```', d.get('plan', ''), '```']
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
