import json, statistics as s, sys
d = json.load(open('brut/serie.json')); ech = []
L = ['# Résultats', '', f"Série du {d['date'][:10]}, Chrome {d['chrome']} sans fenêtre, {len(d['res'])//3} passages par cas.", '', '| Cas | images par seconde, médiane [min, max] | images longues, médiane [min, max] |', '|---|---|---|']
B = {'continu': (26, 100), 'pauses': (10, 25), 'immobile': (0, 0)}
for c, (a, b) in B.items():
    r = [x for x in d['res'] if x['cas'] == c]; f = [x['fps'] for x in r]; p = [int(x['partLongues'].split()[0]) for x in r]
    L.append(f'| {c} | {s.median(f):.0f} [{min(f)}, {max(f)}] | {s.median(p):.0f} % [{min(p)}, {max(p)}] |')
    if not all(a <= x <= b for x in p): ech.append(c)
    if (c == 'immobile') != all(x['y'] == 0 for x in r): ech.append(c + ' défilement')
L += ['', f'{len(ech)} écart(s) aux attendus.' + (' ' + ', '.join(ech) if ech else '')]
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L)); sys.exit(bool(ech))
