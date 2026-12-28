"""synthese.py : brut/ -> RESULTATS.md ; sort en erreur sur un relevé variable, un écart à l'attendu, un témoin en échec"""
import os, re, statistics as st, sys
from collections import Counter, defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from configurer import L
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
lis = lambda f: [l.rstrip('\n').split('\t') for l in open(f'brut/{f}')]
O = []; w = O.append; E = []
V = open('brut/versions.txt').read().strip().split('\n')
w('# Résultats : P-384 dans l’échange de clés, selon la liste du serveur\n'); w('\n'.join(f'- {v}' for v in V) + '\n')
NEG = defaultdict(set); K = Counter()
for s, l, c, g, h in lis('negociation.tsv'): NEG[s, l, c].add((g, int(h) if g != 'echec' else 0)); K[s, l, c] += 1
ATT = {tuple(x[:3]): (x[3], int(x[4])) for x in (l.rstrip('\n').split('\t') for l in open('attendus.tsv'))}
if set(ATT) != set(NEG): E.append('cas manquants : ' + str(set(ATT) ^ set(NEG)))
LISTE = {(s, x[0]): x[2] or 'aucune directive' for s, ls in L.items() for x in ls}; LISTE['apache', 'l1'], LISTE['apache', 'l3'] = LISTE['s35', 'l1'], LISTE['s35', 'l3']
CL = ['hybride', 'hybride-p384', 'classique', 'classique-p384', 'hybride-annonce', 'sans-p384', 'tls12']
w('## Groupe obtenu\n'); w(f'{min(K.values())} passages par case, identiques. « + HRR » : le serveur a demandé une autre part de clé (Hello Retry Request), un aller-retour de plus.\n')
w('| Serveur | Liste | ' + ' | '.join(CL) + ' |'); w('|---|---|' + '---|' * len(CL)); ecarts = []
for s, l in dict.fromkeys(k[:2] for k in ATT):
    r = []
    for c in CL:
        x = NEG[s, l, c]
        if len(x) != 1: E.append(f'variable : {s} {l} {c} {x}'); continue
        g, h = next(iter(x)); r.append('échec' if g == 'echec' else g + (' + HRR' if h == 2 else ''))
        if (g, h) != ATT[s, l, c]: ecarts.append(f'{s} {l} {c} : attendu {ATT[s, l, c]}, obtenu {(g, h)}')
    w(f"| {s} | {l} : `{LISTE[s, l]}`{' (préférence du serveur)' if l == 'm2pref' else ''} | " + ' | '.join(r) + ' |')
w(f"\nÉcarts à `attendus.tsv` : {len(ecarts)} sur {len(ATT)}." + ''.join(f'\n- {e}' for e in ecarts)); 
w('\n## Navigateurs\n'); w('Versions : ' + ' ; '.join(open('brut/navigateurs-versions.txt').read().strip().split('\n')) + '. Groupe lu dans le journal de nginx ; valeurs GREASE retirées, `0x11ec` (écrit ainsi sous OpenSSL 3.0) rendu par son nom.\n')
NAV = defaultdict(set); ANN = defaultdict(set); PL = {p: x for ls in L.values() for x, p, _, _ in ls}
for l in open('brut/navigateurs.txt'): port, proto, g, gs, c = l.split(); NAV[c, PL[int(port)]].add(g); ANN[c].add(':'.join(x.replace('0x11ec', 'X25519MLKEM768') for x in gs.split(':') if not re.fullmatch(r'0x([0-9a-f])a\1a', x)))
ls = list(PL.values()); w('| Navigateur | Groupes annoncés | ' + ' | '.join(ls) + ' |'); w('|---|---|' + '---|' * len(ls))
for c in ANN:
    for l in ls:
        if len(NAV[c, l]) != 1: E.append(f'navigateur {c} {l} : {NAV[c, l]}')
    w(f"| {c} | {', '.join(f'`{x}`' for x in sorted(ANN[c]))} | " + ' | '.join('/'.join(sorted(NAV[c, l])) for l in ls) + ' |')
if len(ANN) != 5: E.append(f'navigateurs lus : {list(ANN)}')
G = {('l1', 'hybride'): 'X25519MLKEM768', ('l1', 'classique'): 'X25519', ('l1', 'classique-p384'): 'secp384r1', ('l3', 'classique'): 'secp384r1', ('m1', 'classique'): 'X25519', ('m1', 'classique-p384'): 'secp384r1', ('m3', 'classique'): 'secp384r1'}
CP = defaultdict(list)
for s, l, c, k, us, g in lis('capacite.tsv'):
    vus = dict(x.split('=') for x in g.strip(',').split(','))
    if set(vus) != {G[l, c]}: E.append(f'témoin processeur {l} {c} : {vus}')
    if abs(int(vus.get(G[l, c], 0)) / int(k) - 1) > .01: E.append(f'connexions journal/client {l} {c} : {vus} contre {k}')
    CP[l, c].append(int(us) / int(k) / 1000)
w('\n## Processeur du serveur par connexion neuve\n'); w(f'nginx sur un cœur, certificat ECDSA P-256, TLS 1.3, {min(map(len, CP.values()))} passages de 2 s, six clients. Le journal confirme le groupe de chaque connexion.\n')
w('| OpenSSL | Liste | Client | Groupe | HRR | Médiane (ms) | Min à max |'); w('|---|---|---|---|---|---|---|')
for (l, c), g in G.items():
    v = CP[l, c]; w(f"| {'3.5' if l[0] == 'l' else '3.0'} | {l} | {c} | {g} | {'oui' if ATT['s35' if l[0] == 'l' else 's30', l, c][1] == 2 else 'non'} | {n(st.median(v), 2)} | {n(min(v), 2)} à {n(max(v), 2)} |")
T = defaultdict(list)
for r, s, l, c, t, h, v in lis('delai.tsv'):
    T[r, s, l, c].append(float(t) - float(v))
    if int(h) != ATT[s, l, c][1] and (g := next(iter(NEG[s, l, c])))[1] != int(h): E.append(f'délai : ServerHello {s} {l} {c} {h}')
w('\n## Délai avant le premier octet, connexion neuve\n'); w(f'{min(map(len, T.values()))} mesures par case, lancement du client retranché ; médiane (min à max).\n')
w('| Serveur | Liste | Client | Groupe | HRR | 150 ms (ms) | 60 ms (ms) |'); w('|---|---|---|---|---|---|---|')
for s, l, c in dict.fromkeys(k[1:] for k in T):
    g, h = next(iter(NEG[s, l, c])); w(f"| {s} | {l} | {c} | {g} | {'oui' if h == 2 else 'non'} | " + ' | '.join(f"{n(st.median(x))} ({n(min(x))} à {n(max(x))})" for x in (T['lent', s, l, c], T['rapide', s, l, c])) + ' |')
m = lambda r, *k: st.median(T[r, *k])
w(f"\nCoût du Hello Retry Request : s35, l3 contre l1, client classique : +{n(m('lent', 's35', 'l3', 'classique') - m('lent', 's35', 'l1', 'classique'))} ms et +{n(m('rapide', 's35', 'l3', 'classique') - m('rapide', 's35', 'l1', 'classique'))} ms ; s30, m3 contre m1 : +{n(m('lent', 's30', 'm3', 'classique') - m('lent', 's30', 'm1', 'classique'))} ms et +{n(m('rapide', 's30', 'm3', 'classique') - m('rapide', 's30', 'm1', 'classique'))} ms.")
w('\nCharge moyenne du poste (1, 5, 15 min) avant et après les durées : ' + ' ; '.join(l.split('averages: ')[1].strip() for l in open('brut/charge.txt')) + '.')
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
if E: print('ÉCHEC\n' + '\n'.join(E)); sys.exit(1)
