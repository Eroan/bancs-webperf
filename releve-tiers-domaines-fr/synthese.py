#!/usr/bin/env python3
"""Imprime RESULTATS.md à partir du dernier relevé."""
import json, glob, os, collections
ici = os.path.dirname(os.path.abspath(__file__)); f = sorted(glob.glob(f'{ici}/brut/releve-*.jsonl'))[-1]
l = [json.loads(x) for x in open(f)]; tete, l = l[0], l[1:]; lues = [x for x in l if x['etat'] == 'lue']; n = len(lues)
o = [f"# Résultats : outils tiers dans le HTML d'accueil de domaines .fr\n", f"Relevé du {tete['date']}, liste Tranco {tete['liste']}, {tete['demandes']} premiers domaines en .fr : {n} pages lues, {len(l)-n} écartées (pas de site, refus, redirection vide).\n",
     "Un outil posé par un gestionnaire de balises, après consentement ou par un script externe n'apparaît pas : ces parts sont des minimums.\n"]
def pct(k, t): return f"{100*k/t:.1f}".replace('.', ',') + ' %'
wp = [x for x in lues if 'WordPress' in x['outils']['cms']]
for fam in lues[0]['outils']:
    c = collections.Counter(t for x in lues for t in x['outils'][fam]); w = collections.Counter(t for x in wp for t in x['outils'][fam])
    au = sum(1 for x in lues if x['outils'][fam])
    o += [f"\n## {fam}\n", f"Au moins un outil reconnu : {au} pages ({pct(au, n)}).\n", f"| Outil | Pages | Part des pages lues | Dont WordPress ({len(wp)} pages) |", '|---|---|---|---|']
    o += [f"| {t} | {k} | {pct(k, n)} | {w[t]} ({pct(w[t], len(wp))}) |" for t, k in c.most_common()]
open(f'{ici}/RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
