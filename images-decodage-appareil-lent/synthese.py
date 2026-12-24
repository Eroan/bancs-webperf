"""synthese.py : brut/ -> RESULTATS.md (médianes)"""
import json, os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append; T = {}; Q = json.load(open('brut/encodages.json')); D = defaultdict(list)
for l in open('brut/decodage.jsonl'):
    x = json.loads(l); T[x['moteur'], x['format']] = x['durees']
for l in open('brut/pages.jsonl'): x = json.loads(l); D[x['reseau'], x['page'], x['format']].append(x)
K = {'jpeg': 'JPEG', 'jpeg-progressif': 'JPEG progressif', 'webp': 'WebP', 'avif': 'AVIF, 8 bits', 'avif-10-bits': 'AVIF, 10 bits', 'jxl': 'JPEG XL'}
MO = ['Chrome', 'Chrome, cœurs économes', 'Firefox', 'WebKit']
w('# Résultats : décoder une photo sur un appareil lent, JPEG, WebP, AVIF et JPEG XL\n'); w(' ; '.join(open('brut/versions.txt').read().strip().split('\n')) + '\n')
w('## Décodage seul, image de 1 536 × 1 024\n'); w(f"Médianes de {min(len(v) for v in T.values() if v)} passages, fichier déjà en mémoire, note SSIMULACRA2 visée : 70.\n"); w('| Format | Poids (Ko) | Note | ' + ' | '.join(f'{m} (ms)' for m in MO) + ' |'); w('|---' * (3 + len(MO)) + '|')
for f in K: w(f"| {K[f]} | {n(Q['grande'][f]['octets'] / 1000)} | {n(Q['grande'][f]['note'], 1)} | " + ' | '.join(n(st.median(T[m, f]), 1) if T.get((m, f)) else 'non décodé' for m in MO) + ' |')
b = 'Chrome, cœurs économes'; w('\n## Ce que le décodage reprend sur le téléchargement, cœurs économes\n'); w('| Format | Octets épargnés face au JPEG (Ko) | Décodage en plus (ms) | Débit au-delà duquel le JPEG arrive avant (Mbit/s) |'); w('|---|---|---|---|')
for f in ('webp', 'avif', 'jxl'):
    e = Q['grande']['jpeg']['octets'] - Q['grande'][f]['octets']; t = st.median(T[b, f]) - st.median(T[b, 'jpeg']); w(f"| {K[f]} | {n(e / 1000)} | {n(t, 1)} | {n(e * 8 / 1e6 / (t / 1000)) if t > 0 else 'aucun'} |")
w('\n## Pages, Chrome sur les cœurs rapides\n'); w(f"Médianes de {min(map(len, D.values()))} visites.\n"); w('| Page | Format | Images (Ko) | LCP, 9 Mbit/s (ms) | reçue à | LCP, 50 Mbit/s (ms) | reçue à | `load`, 9 Mbit/s (ms) | `load`, 50 Mbit/s (ms) |'); w('|---' * 9 + '|')
m = lambda r, p, f, k: st.median(x[k] for x in D[r, p, f])
for p, t in (('photo', 'une photo'), ('galerie', '24 photos')):
    for f in ('jpeg', 'webp', 'avif', 'jxl'): w(f"| {t} | {K[f].replace(', 8 bits', '')} | {n(m('rapide', p, f, 'octets') / 1000)} | " + ' | '.join(n(m(r, p, f, k)) for r in ('rapide', 'fibre') for k in ('lcp', 'recue')) + ' | ' + ' | '.join(n(m(r, p, f, 'load')) for r in ('rapide', 'fibre')) + ' |')
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
