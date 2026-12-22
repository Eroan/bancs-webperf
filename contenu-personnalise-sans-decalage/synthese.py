#!/usr/bin/env python3
"""Synthèse : imprime RESULTATS.md depuis une série brute ; sortie 1 si un témoin ou un attendu échoue."""
import glob, json, os, re, statistics, subprocess, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob('brut/serie-*.json'), key=os.path.getmtime)[-1]
d = json.load(open(src)); M = d['mesures']
cas = json.loads(subprocess.check_output(['node', '-e', "import('./serveur.mjs').then(m=>console.log(JSON.stringify({c:m.CAS,s:m.SCRIPT,d:m.DONNEE,t:m.CORPS})))"]))
C = cas['c']; ko = []
L = ['# Résultats : contenu personnalisé au-dessus du premier écran, avec ou sans décalage', '',
     f"Série `{os.path.basename(src)}` du {d['date'][:10]} : {d['passages']} passages, Playwright {d['playwright']}, sans fenêtre. "
     + 'Moteurs lancés : ' + ', '.join(f'{k} {v}' for k, v in d['moteurs'].items()) + f". Script externe servi à {cas['s']} ms, donnée à {cas['d']} ms de plus, corps tardif à {cas['t']} ms. "
     + f"Charge du poste : {d['charge_debut']:.1f} au début, {d['charge_fin']:.1f} à la fin.", '',
     'Fichier produit par `synthese.py`. « Décalage » : le haut de la bannière change entre deux images après le premier rendu. FCP en ms, médiane [min, max].', '',
     '| Moteur | Cas | Décalage | FCP | CLS (Chrome) | Bloc affiché | Conforme à l\'attendu |', '|---|---|---|---|---|---|---|']
for m in d['moteurs']:
    for k, c in C.items():
        S = [x for x in M if x['moteur'] == m and x['cas'] == k]; n = len(S)
        sauts = sum(len(x['hauts']) > 1 for x in S); aff = sum(x['liens'] > 0 for x in S); f = [x['fcp'] for x in S]
        veut = c.get('affiche', {}).get(m, not c.get('neuf') and k != 'temoin-vide')
        ok = (n == d['passages'] and None not in f and all(x['images'] > 5 and not x['erreurs'] for x in S) and sauts == (n if c['saut'][m] else 0)
              and aff == (n if veut else 0) and min(f) >= c['plancher'][m] and (c['plancher'][m] > 0 or c.get('tardif') or max(f) < cas['s'])
              and max(f) < c.get('plafond', 1e9))
        if not ok: ko.append(f'{m} {k}')
        cls = f"{statistics.median(x['cls'] for x in S):.3f}" if m == 'chrome' else '-'
        L.append(f"| {m} | `{k}` | {sauts}/{n} | {statistics.median(f):.0f} [{min(f):.0f}, {max(f):.0f}] | {cls} | {aff}/{n} | {'oui' if ok else 'NON'} |" if None not in f else f'| {m} | `{k}` | FCP absent | | | | NON |')
L += ['', '## Entrées piégées dans localStorage, extrait `publie/en-ligne.html`', '', '| Entrée | Liens attendus | ' + ' | '.join(d['moteurs']) + ' |', '|---|---|' + '---|' * len(d['moteurs'])]
for nom in dict.fromkeys(e['nom'] for e in d['entrees']):
    E = [e for e in d['entrees'] if e['nom'] == nom]
    for e in E:
        if e['liens'] != e['attendu'] or e['cache'] != (e['attendu'] == 0) or e['xss'] or e['erreurs']: ko.append(f"{e['moteur']} entrée {nom}")
    L.append(f"| {nom} | {E[0]['attendu']} | " + ' | '.join(str(e['liens']) for e in E) + ' |')
s = lambda f: len(re.search(r'<script>.*?</script>', open('publie/' + f).read(), re.S).group(0).encode())
L += ['', f"Poids des scripts en ligne publiés, balises comprises : {s('en-ligne.html')} octets (`en-ligne.html`), {s('reserve.html')} octets (`reserve.html`, script du head).", '',
      'Verdict : ' + ('tous les cas conformes aux attendus.' if not ko else 'ÉCARTS : ' + ', '.join(ko))]
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L)); sys.exit(bool(ko))
