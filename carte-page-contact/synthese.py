#!/usr/bin/env python3
"""RESULTATS.md : médiane [min ; max] par variante."""
import json, glob, os, statistics as st
ici = os.path.dirname(os.path.abspath(__file__)); f = sorted(glob.glob(f'{ici}/brut/carte-*.json'))[-1]; d = json.load(open(f))
def m(v, u=1): v = [round(x / u) for x in v]; return f'{round(st.median(v))} [{min(v)} ; {max(v)}]'
o = ['# Résultats : carte d\'une page contact\n', f"Relevé du {os.path.basename(f)[6:16]}, {d['chrome']}, 1280 × 800, sans interaction sauf mention.\n",
     '| Variante | Requêtes | Transféré, Ko | Dont JavaScript, Ko | Cookies déposés |', '|---|---|---|---|---|']
for v in dict.fromkeys(x['variante'] for x in d['mesures']):
    for q in ('charge', 'clic'):
        a = [x[q] for x in d['mesures'] if x['variante'] == v and q in x]
        if a: o.append(f"| {v}{', après le clic' if q == 'clic' else ''} | {m([x['requetes'] for x in a])} | {m([x['octets'] for x in a], 1000)} | {m([x['js'] for x in a], 1000)} | {m([x['cookies'] for x in a])} |")
e = [x['clic']['etat'] for x in d['mesures'] if 'clic' in x]
o += ['', f"Façade après le clic : iframe présente {sum(x['iframe'] for x in e)}/{len(e)}, focus sur l'iframe {sum(x['focus'] == 'IFRAME' for x in e)}/{len(e)}, adresse encore visible {sum(x['adresse'] for x in e)}/{len(e)}, hauteur du bloc {sorted({x['hauteur'] for x in e})} px."]
open(f'{ici}/RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
