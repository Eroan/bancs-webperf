"""Synthèse du banc d2-preconnect : imprime RESULTATS.md (stdout) ; sortie 1 si un témoin échoue ou si un passage est incomplet."""
import json, sys
from collections import defaultdict, Counter

echecs = []
print('# Résultats du banc d2-preconnect\n')
for f in sys.argv[1:]:
    d = json.load(open(f))
    p = d['params']
    print(f"## {f.split('/')[-1]}\n")
    print(f"{d['plateforme']}, Node {d['node']}, attente après lancement {p.get('ATTENTE', 0)} ms, ressource demandée {p['DELAI']} ms après `load`, "
          f"charge au départ {(d['charge']['garde'] or '').splitlines()[-1:]} / loadavg {[round(x, 1) for x in d['charge']['debut']]}, à la fin {[round(x, 1) for x in d['charge']['fin']]}\n")
    versions = sorted({(c['nav'], c.get('version')) for c in d['cas']})
    print('Versions lancées : ' + ', '.join(f'{n} = {v}' for n, v in versions) + '\n')
    # complétude
    for c in d['cas']:
        att = 2 if c['double'] else 1
        ok = not c.get('erreur') and c.get('marqueur') and c.get('page_servie') == 1 and len(c.get('reponses', [])) == att \
            and all(r['status'] == 200 for r in c['reponses'])
        if not ok: echecs.append(f"{f}: passage incomplet {c['nav']} {c['origine']} {c['serie']} {c['indice']} {c['ressource']} p{c['passage']} {c.get('erreur')}")
    # témoin de l'instrument
    print('### Témoin de l\'instrument (sans indice, deux requêtes successives : la seconde reprend la connexion)\n')
    print('| navigateur | origine | ressource | n | seconde requête à connectStart -1 |\n|---|---|---|---|---|')
    t = defaultdict(list)
    for c in d['cas']:
        if c['serie'] == 'temoin' and len(c.get('reponses', [])) == 2: t[(c['nav'], c['origine'], c['ressource'])].append(c['reponses'][1]['connectStart'] == -1)
    for k, v in t.items():
        print(f'| {k[0]} | {k[1]} | {k[2]} | {len(v)} | {sum(v)} |')
        if not all(v): echecs.append(f'{f}: témoin instrument en échec {k}')
    print('\n### Cas\n')
    print('| navigateur | origine | preconnect | ressource | n | requête sur connexion déjà ouverte (connectStart -1) | local : connexion ouverte plus de 500 ms avant la requête | local : fermée avant la requête |\n|---|---|---|---|---|---|---|---|')
    g = defaultdict(list)
    for c in d['cas']:
        if c['serie'] == 'cas' and c.get('reponses'): g[(c['nav'], c['origine'], c['indice'], c['ressource'])].append(c)
    for k, v in g.items():
        reu = sum(c['reponses'][0]['connectStart'] == -1 for c in v)
        if k[1] == 'locale':
            req_ms = lambda c: c['requetes_B'][0]['ms'] if c.get('requetes_B') else 10**9
            ouv = sum(any(x['ms'] < req_ms(c) - 500 for x in c['connexions_B']) for c in v)
            fer = sum(any(x['ms'] < req_ms(c) - 500 and x['fermee_ms'] is not None and x['fermee_ms'] < req_ms(c) for x in c['connexions_B']) for c in v)
        else: ouv = fer = '—'
        indice = {'aucun': 'aucun', 'sans': 'sans crossorigin', 'avec': 'avec crossorigin'}[k[2]]
        print(f'| {k[0]} | {k[1]} | {indice} | {k[3]} | {len(v)} | {reu} | {ouv} | {fer} |')
        if k[2] == 'aucun' and reu: echecs.append(f'{f}: témoin négatif réutilisé {k}')
    print()
if echecs:
    print('## ÉCHECS\n'); [print('- ' + e) for e in echecs]; sys.exit(1)
print('Témoins conformes, passages complets.')
