#!/usr/bin/env python3
"""Lit brut/serie.json, écrit RESULTATS.md."""
import json
from pathlib import Path
I = Path(__file__).parent
d = json.loads((I / "brut/serie.json").read_text())
L = ["# Résultats : `hadRecentInput` sans aucun geste sous émulation mobile", "",
     f"Série du {d['date'][:10]}, Chrome {d['chrome']} sans affichage, {len(d['series'])} chargements, un décalage provoqué par script dans chacun, aucune interaction.", "",
     "| Contexte | Page | Délai visé (ms) | Écart réel au FCP (ms) | Décalages marqués `hadRecentInput` | Somme brute (médiane) | Somme filtrée (médiane) |", "|---|---|---|---|---|---|---|"]
g = {}
for s in d["series"]:
    g.setdefault((s["contexte"], s["cas"], s["delai"]), []).append(s)
med = lambda x: sorted(x)[len(x) // 2]
for (c, k, t), v in g.items():
    e = [s["ecart"] for s in v]
    L.append(f"| {c} | {k} | {t} | {min(e)} à {max(e)} | {sum(s['marque'] for s in v)} sur {len(v)} | {med([s['valeur'] for s in v])} | {med([0 if s['marque'] else s['valeur'] for s in v])} |")
L += ["", "## Ce que rend la sonde du wiki (`summary()`)", "", "| Contexte | Délai (ms) | " + " | ".join(["`cls`", "`clsTotal`", "`clsBrut`", "`ecartes`", "`fcp`"]) + " |", "|---|---|---|---|---|---|---|"]
for s in d["sonde"]:
    r = s["resume"]
    L.append(f"| {s['contexte']} | {s['delai']} | {r['cls']} | {r['clsTotal']} | {r.get('clsBrut', 'absent')} | {json.dumps(r.get('ecartes', 'absent'), ensure_ascii=False)} | {'relevé' if r.get('fcp') else 'absent'} |")
(I / "RESULTATS.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
