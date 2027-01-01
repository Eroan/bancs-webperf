import re, sys
T = open('brut/resultats.txt', encoding='utf-8').read()
ATT = {'option': 2, 'options_env': 3, 'dir_relatif_env': 3, 'dir_absolu_env': 3, 'nom_pid': 1, 'nom_fixe_env': 2, 'sigterm': 0, 'sigint': 1}
L = ['# Résultats', '', '| Node | Cas | sortie | profils écrits | fichiers (date et processus masqués) |', '|---|---|---|---|---|']; ech = []; vus = 0
for bloc in re.split(r'^== node ', T, flags=re.M)[1:]:
    v, reste = bloc.split('\n', 1)
    for cas, code, f in re.findall(r'^-- (\w+) : sortie (\d+), (.*)$', reste, flags=re.M):
        fs = [x for x in f.split() if x.endswith('.cpuprofile')]; vus += 1
        L.append(f"| {v} | {cas} | {code} | {len(fs)} | {' '.join('`'+x.replace('/tmp/c/', './')+'`' for x in fs) or 'aucun'} |")
        if len(fs) != ATT[cas] or (cas == 'sigterm') != (code == '143'): ech.append(f'{v} {cas}')
L += ['', f'{vus} cas lus, {len(ech)} écart(s) aux attendus.' + (' ' + ', '.join(ech) if ech else '')]
open('RESULTATS.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('\n'.join(L)); sys.exit(bool(ech) or vus != 24)
