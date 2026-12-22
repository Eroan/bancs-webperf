#!/usr/bin/env python3
"""Relevé des outils tiers nommés dans le HTML d'accueil des premiers domaines .fr de la liste Tranco.
Usage : releve.py <top-1m.csv> <identifiant de liste> <nombre> ; une requête GET par domaine, rien d'autre.
Le brut ne garde que le rang, l'état et les outils reconnus : aucun nom de domaine."""
import sys, re, json, subprocess, datetime, concurrent.futures as cf, os
ici = os.path.dirname(os.path.abspath(__file__))
sig = {f: {o: re.compile(r, re.I) for o, r in d.items()} for f, d in json.load(open(f'{ici}/signatures.json')).items()}
csv, liste, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
dom = [l.strip().split(',') for l in open(csv)]; dom = [(int(r), d) for r, d in dom if d.endswith('.fr')][:n]
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36'
def un(x):
    r, d = x
    for h in (d, 'www.' + d):
        p = subprocess.run(['curl', '-sL', '--compressed', '-m', '20', '--max-redirs', '6', '--max-filesize', '6000000', '-A', UA,
                            '-H', 'Accept-Language: fr-FR,fr;q=0.9', '-w', '\n%{http_code}', f'https://{h}/'], capture_output=True)
        t = p.stdout.decode('utf-8', 'replace'); corps, _, code = t.rpartition('\n')
        if code.startswith('2') and len(corps) > 3000 and '<body' in corps.lower():
            return {'rang': r, 'etat': 'lue', 'outils': {f: [o for o, m in s.items() if m.search(corps)] for f, s in sig.items()}}
    return {'rang': r, 'etat': f'écartée ({code}, {len(corps)} o)'}
s = f'{ici}/brut/releve-{datetime.datetime.now():%Y-%m-%dT%H%M}.jsonl'
with open(s, 'w') as o, cf.ThreadPoolExecutor(24) as ex:
    o.write(json.dumps({'liste': liste, 'demandes': n, 'date': f'{datetime.date.today()}'}) + '\n')
    for l in ex.map(un, dom): o.write(json.dumps(l, ensure_ascii=False) + '\n')
print(s)
