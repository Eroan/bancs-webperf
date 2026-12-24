"""synthese.py : brut/ -> RESULTATS.md (médianes)"""
import os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append; C = defaultdict(list); T = defaultdict(list); B = {}; R = defaultdict(list)
for l in open('brut/capacite.tsv'):
    c, v, r, k, us, rep = l.split('\t'); C[c, v, r].append((int(k), int(us) / int(k) / 1000)); R[r].append(int(rep) / int(k))
for l in open('brut/delai.tsv'):
    res, c, v, r, t, lu, vide = l.split('\t'); T[res, c, v, r].append((float(t) - float(vide), int(lu)))
for l in open('brut/octets.txt'): c, f, i = l.split(); B[c] = (int(f), int(i))
K = {'rsa2048': 'RSA 2 048', 'rsa4096': 'RSA 4 096', 'p256': 'ECDSA P-256', 'p384': 'ECDSA P-384'}
w('# Résultats : type de clé du certificat, version de TLS et reprise de session\n'); w(' ; '.join(open('brut/versions.txt').read().strip().split('\n')) + '\n')
w(f'## Coût processeur d’une connexion côté serveur\n'); w(f"nginx sur un cœur, {min(map(len, C.values()))} passages de 2 s, six clients. Processeur consommé par le conteneur divisé par le nombre de connexions, une requête par connexion.\n")
w('| Certificat | TLS 1.3, connexion neuve (ms) | Connexions par seconde et par cœur | TLS 1.3, reprise (ms) | TLS 1.2, neuve (ms) | TLS 1.2, reprise (ms) |'); w('|---|---|---|---|---|---|')
m = lambda c, v, r: st.median(x[1] for x in C[c, v, r])
for c in K: w(f"| {K[c]} | {n(m(c, '1.3', 'new'), 2)} | {n(1000 / m(c, '1.3', 'new'))} | {n(m(c, '1.3', 'reuse'), 2)} | {n(m(c, '1.2', 'new'), 2)} | {n(m(c, '1.2', 'reuse'), 2)} |")
w(f"\nTémoin : sessions réellement reprises, {n(min(R['reuse']) * 100, 1)} % au moins des connexions des cas « reprise », {n(max(R['new']) * 100, 1)} % au plus des cas « neuve »."); w('\n## Octets\n'); w('| Certificat | Feuille (octets) | Intermédiaire (octets) | Lus par le client pendant la négociation TLS 1.3 |'); w('|---|---|---|---|')
for c in K: w(f"| {K[c]} | {n(B[c][0])} | {n(B[c][1])} | {n(st.median(x[1] for x in T['lent', c, '1.3', 'neuve']))} |")
w('\n## Délai avant le premier octet, connexion neuve\n'); w(f"{min(map(len, T.values()))} mesures par case, lancement du client retranché.\n"); w('| Certificat | Version | Session | Réseau lent, 150 ms (ms) | Réseau rapide, 60 ms (ms) |'); w('|---|---|---|---|---|')
for c in K:
    for v in ('1.2', '1.3'):
        for r, t in (('neuve', 'neuve'), ('reprise', 'reprise'), ('0-rtt', 'reprise, 0-RTT')):
            if ('lent', c, v, r) in T: w(f"| {K[c]} | TLS {v} | {t} | " + ' | '.join(n(st.median(x[0] for x in T[z, c, v, r])) for z in ('lent', 'rapide')) + ' |')
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
