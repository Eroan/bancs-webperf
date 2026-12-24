"""synthese.py : brut/ -> RESULTATS.md"""
import json, os, re, statistics as st
from collections import defaultdict
from urllib.parse import unquote
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append
def tab(tete, lignes): w('| ' + ' | '.join(tete) + ' |'); w('|' + '---|' * len(tete)); [w('| ' + ' | '.join(l) + ' |') for l in lignes]; w('')
V = ['usine', '256 Ko', '1 Mo', 'sans fichier', 'sans tampon']
w('# Résultats : tampons FastCGI de nginx, fichier temporaire et visiteurs lents\n'); w('Fichier produit par `synthese.py`. ' + ' ; '.join(open('brut/versions.txt').read().split('\n')).strip(' ;') + '. ' + open('brut/reglages.txt').read().strip() + '.\n')
U = {(x['reglage'], x['ko'], x['gzip']): x for x in map(json.loads, open('brut/unite.jsonl'))}; T = {}
for l in open('brut/disque.txt'): v, ko, c = l.strip().split(';'); T[v, int(ko)] = int(c)
w('## Une page à la fois, client local\n'); w(f"Médianes de {min(x['n'] for x in U.values())} requêtes, en millisecondes : page complète, puis premier octet entre parenthèses.\n")
tab(['Réglage'] + [f'{ko} Ko, {g}' for ko in (50, 200, 800) for g in ('gzip', 'sans gzip')] + ['Fichier temporaire (50, 200, 800 Ko)'], [[v] + [f"{n(U[v, ko, g]['mediane'], 2)} ({n(U[v, ko, g]['premier'], 2)})" for ko in (50, 200, 800) for g in (1, 0)] + [', '.join('oui' if T[v, ko] else 'non' for ko in (50, 200, 800))] for v in V])
w('Octets reçus avec gzip : ' + ', '.join(f"{n(U['usine', ko, 1]['octets'] / 1024)} Ko pour {ko}" for ko in (50, 200, 800)) + '.\n')
D = defaultdict(list)
for l in open('brut/debit.txt'): s, v, ko, j = l.strip().split(';', 3); D[v, int(ko)].append(json.loads(j))
w('## Débit, 40 visiteurs locaux, gzip\n'); tab(['Réglage', '200 Ko : pages par seconde', '800 Ko : pages par seconde'], [[v] + [' et '.join(n(x['debit']) for x in D[v, ko]) for ko in (200, 800)] for v in V]); w('Deux séries, ordre inversé.\n')
F = defaultdict(list)
for l in open('brut/fpm-lents.log'):
    m = re.match(r'ko=(\d+)&v=lent-(\w)-(\d+)-(\d)-(\S+) ([\d.]+)', l.strip())
    if m: F[unquote(m[5]).replace('_', ' '), int(m[3]), int(m[4])].append(float(m[6]))
L = defaultdict(list); Q = defaultdict(int)
for l in open('brut/disque-lents.txt'): c, e = l.split(); m = re.match(r'v=lent-(\w)-(\d+)-(\d)-(\S+)', e); Q[m[1], unquote(m[4]).replace('_', ' '), int(m[2]), int(m[3])] = int(c)
for l in open('brut/lents.txt'): s, v, ko, g, a, b, mem = l.strip().split(';'); L[v, int(ko), int(g)].append((json.loads(a), json.loads(b), int(mem)))
w('## Vingt visiteurs lents, un visiteur rapide\n')
for ko, g in ((200, 1), (800, 1), (800, 0)):
    w(f"### Page de {ko} Ko, {'gzip' if g else 'sans gzip'} ({n(L['usine', ko, g][0][1]['octets'] / 1024)} Ko sur la ligne)\n")
    tab(['Réglage', 'Processus PHP occupé par une page lente (ms, médiane)', '95e centile', 'Visiteur rapide : médiane (ms)', '95e centile', 'maximum', 'Pages lentes servies', 'dont passées par un fichier temporaire', 'Mémoire de nginx (Mo)'], [[v, n(st.median(F[v, ko, g]), 1), n(sorted(F[v, ko, g])[int(.95 * len(F[v, ko, g]))], 1), ' et '.join(n(a['mediane'], 1) for a, b, m in L[v, ko, g]), ' et '.join(n(a['p95']) for a, b, m in L[v, ko, g]), ' et '.join(n(a['max']) for a, b, m in L[v, ko, g]), ' et '.join(str(b['pages']) for a, b, m in L[v, ko, g]), ' et '.join(str(Q[s, v, ko, g]) for s in 'AB'), ' et '.join(n(m / 1024) for a, b, m in L[v, ko, g])] for v in V])
w('« et » sépare les deux séries. La durée d’occupation est celle du journal d’accès de FPM : elle s’arrête à la fin du script et ne compte pas la vidange finale vers nginx, que seul le temps du visiteur rapide révèle. Mémoire : somme des processus de travail, relevée une fois pendant la charge.')
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
