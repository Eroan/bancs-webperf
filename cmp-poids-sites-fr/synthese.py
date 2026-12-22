#!/usr/bin/env python3
"""RESULTATS.md (argument marketing : RESULTATS-marketing.md) : médiane [min ; max] par CMP, sur les sites où la CMP a chargé au moins une requête."""
import json, glob, os, sys, statistics as st, collections
q = sys.argv[1] if len(sys.argv) > 1 else 'cmp'; ici = os.path.dirname(os.path.abspath(__file__)); f = sorted(glob.glob(f'{ici}/brut/{q}-*.jsonl'))[-1]
l = [json.loads(x) for x in open(f)]; t, l = l[0], l[1:]
def m(v, u=1, d=0):
    v = [x / u for x in v if x is not None]; g = lambda x: f'{x:.{d}f}'.replace('.', ',')
    return f'{g(st.median(v))} [{g(min(v))} ; {g(max(v))}]' if v else 'non lu'
o = [f"# Résultats : poids des {'CMP' if q == 'cmp' else 'outils de marketing et de mesure'} sur des sites .fr\n", f"Relevé du {t['date']}, {t['chrome']}, première visite sans clic, {t['parCmp']} sites au plus par CMP.\n",
     '| CMP | Sites mesurés (chargés) | Requêtes | JavaScript transféré, Ko | JavaScript décodé, Ko | Domaines | Nœuds du bandeau | Balise | `__tcfapi` | Consent Mode |', '|---|---|---|---|---|---|---|---|---|---|']
for c in dict.fromkeys(x['cmp'] for x in l):
    a = [x for x in l if x['cmp'] == c]; b = [x for x in a if x.get('requetes')]
    if not b: o.append(f'| {c} | {len(a)} (0) | | | | | | | | |'); continue
    mo = ', '.join(f'{k} {v}' for k, v in collections.Counter(x['mode'] for x in b).most_common())
    o.append(f"| {c} | {len(a)} ({len(b)}) | {m([x['requetes'] for x in b])} | {m([x['js'] for x in b],1000)} | {m([x['jsDecode'] for x in b],1000)} | {m([x['hotes'] for x in b])} | {m([x['noeuds'] for x in b])} | {mo} | {sum(x['tcf'] for x in b)}/{len(b)} | {sum(x['consentMode'] for x in b)}/{len(b)} |")
open(f"{ici}/RESULTATS{'' if q == 'cmp' else '-' + q}.md", 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
