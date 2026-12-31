#!/usr/bin/env python3
"""python3 synthese.py brut/<série> > RESULTATS.md ; sort en erreur si un témoin échoue."""
import json, sys, statistics as st, pathlib
d = pathlib.Path(sys.argv[1]); D = json.loads((d / 'mesures.json').read_text()); M = D['mesures']
CAS = [(157, 122), (157, 123), (158, 122), (158, 123), (159, 123)]
PAGES = ['wordpress.org', 'horizon', 'developer.chrome.com', 'css-200', 'voile-1500']
NOM = {122: '1.2.2 (`RenderDocument` coupé)', 123: '1.2.3'}
ret = lambda m: m['ofcp'] - m['odcl'] >= 700
sig = lambda m: m['oload'] < m['ofcp'] and m['ofcp'] == m['olcp']
f = lambda x: f'{round(x)}'
err = []
print('# Résultats : première image retenue sous Lighthouse sans fenêtre\n')
print('Produit par `synthese.py`. Lighthouse 13.6.0, mobile simulé, durées en ms, médianes. Critères : `PROTOCOLE.md`.\n')
print('```\n' + (d / 'machine.txt').read_text().strip() + '\n```\n')
for p in PAGES:
    print(f'## {p}\n\n| Chrome | chrome-launcher | Image retenue | Signature | FCP observé, médiane [min, max] | DOMContentLoaded observé | load observé | FCP simulé | LCP simulé [min, max] | Score [min, max] |\n|---|---|---|---|---|---|---|---|---|---|')
    for v, l in CAS:
        S = [m for m in M if (m['page'], m['v'], m['l']) == (p, v, l)]
        n = D['locaux'] if p in PAGES[3:] else D['passages']
        if len(S) != n: err.append(f'{p} {v}/{l} : {len(S)} passages sur {n}'); 
        if not S: continue
        for m in S:
            if m['demande'] not in m['chrome'] or m['lh'] != '13.6.0' or m['renderDocumentCoupe'] != (l == 122): err.append(f'{p} {v}/{l} : version ou drapeau inattendu')
        c = lambda k: [m[k] for m in S]; med = lambda k: f(st.median(c(k)))
        r = sum(map(ret, S))
        if p == 'voile-1500' and r != len(S): err.append(f'témoin non vu : {v}/{l} {r}/{len(S)}')
        print(f"| {v} | {NOM[l]} | {r}/{len(S)} | {sum(map(sig, S))}/{len(S)} | {med('ofcp')} [{f(min(c('ofcp')))}, {f(max(c('ofcp')))}] | {med('odcl')} | {med('oload')} | {med('fcp')} | {med('lcp')} [{f(min(c('lcp')))}, {f(max(c('lcp')))}] | {med('score')} [{min(c('score'))}, {max(c('score'))}] |")
    print()
A = [m for m in M if (m['v'], m['l']) == (157, 122) and m['page'] in PAGES[:3]]; B = [m for m in M if (m['v'], m['l']) != (157, 122) and m['page'] in PAGES[:3]]
print(f'## Bilan des trois pages réelles\n\n- Chrome 157 avec chrome-launcher 1.2.2 : {sum(map(ret, A))} passages retenus sur {len(A)}.\n- Les quatre autres cas : {sum(map(ret, B))} sur {len(B)}.')
R = sorted(round(m['ofcp'] - m['odcl']) for m in A if ret(m))
if R: print(f'- Écart entre DOMContentLoaded et première peinture, passages retenus : {R[0]} à {R[-1]} ms, médiane {round(st.median(R))} ms.')
print(f"- Passages relancés après un échec de Lighthouse : {len(D['echecs'])}.\n")
print('## Verdict des témoins\n\n' + ('ÉCHEC : ' + ' ; '.join(err) if err else 'Conformes : versions et drapeaux lus, compte de passages exact, voile vu à chaque passage.'))
sys.exit(1 if err else 0)
