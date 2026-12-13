#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (la plus récente, ou celle passée en argument) et écrit RESULTATS.md.
Chaque valeur reprise ailleurs sort d'ici."""
import json
import sys
from pathlib import Path

ICI = Path(__file__).parent
series = sorted((ICI / "brut").glob("serie-*.json"))
source = Path(sys.argv[1]) if len(sys.argv) > 1 else (series[-1] if series else None)
if source is None:
    sys.exit("aucune série dans brut/")
d = json.loads(source.read_text(encoding="utf-8"))
M = d["mesures"]
if not M:
    sys.exit("série vide")
N = d["passages"]

def constant(f):
    vals = [json.dumps(f(m), ensure_ascii=False, sort_keys=True) for m in M]
    return (json.loads(vals[0]), len(set(vals)) == 1)

problemes, c1 = constant(lambda m: m["problemes"])
console, c2 = constant(lambda m: sorted(x["texte"] for x in m["console"]))
# L'ordre des entrées dépend de l'instant où chaque appel se termine : comparaison et tableau triés par URL.
ressources, c3 = constant(lambda m: sorted(m["ressources"], key=lambda r: (r["url"], r["statut"])))
repetes, c4 = constant(lambda m: m["repetes"])
pause, c5 = constant(lambda m: m["pauseDuration"])
stable = all((c1, c2, c3, c4, c5))
echecs = []
if not any(p["type"] == "XMLHttpRequestSynchronousInNonWorkerOutsideBeforeUnload" for p in problemes):
    echecs.append("aucun problème d'obsolescence pour le XHR synchrone")
if not any(r["statut"] == 404 for r in ressources):
    echecs.append("le 404 témoin manque à Resource Timing")
L = ["# Résultats : signalement d'un XHR synchrone et lecture de Resource Timing", "",
     f"Série `{source.name}` du {d['date'][:10]}, {N} passage(s), Chrome {d['chrome']} par Playwright {d['playwright']}.", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". "
     + ("Chaque relevé est identique d'un passage à l'autre." if stable else "Relevés variables d'un passage à l'autre."), "",
     "## Problèmes rapportés par le navigateur (`Audits.issueAdded`, panneau Problèmes de DevTools)", ""]
L += [f"- `{p['code']}` : `{p['type']}`" for p in problemes] or ["- aucun"]
L += ["", "## Messages de console", ""] + ([f"- {t}" for t in console] or ["- aucun"])
L += ["", "Aucun message de console ne mentionne le XHR synchrone." if not any("ynchronous" in t for t in console) else "Un message de console mentionne le XHR synchrone.", "",
      "## Resource Timing (entrées `fetch` et `xmlhttprequest`)", "", "| URL | Type | `responseStatus` | Plus d'une seconde |", "|---|---|---|---|"]
L += [f"| `{r['url']}` | {r['type']} | {r['statut']} | {'oui' if r['plusDUneSeconde'] else 'non'} |" for r in ressources]
noms = [r["url"] for r in ressources]
L += ["", f"- GET répétés trois fois ou plus (extrait de console de la fiche) : {', '.join(repetes) or 'aucun'}.",
      f"- Fetch d'une réponse `no-store` dont le corps n'est jamais lu (`/api/non-lue`) : {'présent' if '/api/non-lue' in noms else 'absent'} de Resource Timing.",
      f"- Long Animation Frames, `pauseDuration` : {pause}.", ""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : témoins {'conformes' if not echecs else 'EN ÉCHEC'}, relevés {'stables' if stable else 'VARIABLES'}")
sys.exit(1 if echecs else 0)
