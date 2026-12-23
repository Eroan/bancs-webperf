#!/usr/bin/env python3
"""Lit brut/serie-*.json (la plus récente ou l'argument) et écrit RESULTATS.md. Sortie 1 : témoin en échec ou relevé variable."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else sorted((ICI / "brut").glob("serie-*.json"))[-1]
d = json.loads(src.read_text(encoding="utf-8")); N = d["passages"]; var, ech = [], []
def cas(modele, page, ecran="bureau"):
    r = [m for m in d["mesures"] if (m["modele"], m["page"], m["ecran"]) == (modele, page, ecran)]
    if len(r) != N: ech.append(f"{modele}/{page}/{ecran} : {len(r)} passages au lieu de {N}")
    return r
def stable(nom, vals):
    if len({json.dumps(x, sort_keys=True) for x in vals}) != 1: var.append(f"{nom} : {vals}")
    return vals[0]
def o(n): return f"{n:,}".replace(",", " ")
L = ["# Résultats : next/image, next/script et next/link", "",
     f"Série `{src.name}` du {d['date'][:10]}, {N} passages, Next.js {d['next']}, React {d['react']}, Chrome {d['navigateur']} sans fenêtre.", "", "TEMOINS", "",
     "## next/image : HTML servi", "", "| Page | `srcset` | `sizes` | `loading` | `fetchpriority` | Préchargement dans le `<head>` |", "|---|---|---|---|---|---|"]
IM = ["defaut", "sizes", "fill", "fill-sizes", "eager", "eager-high", "high", "preload", "preload-high"]
for n in IM:
    p = f"img-{n}"; i = stable(p + " balise", [m["dom"]["img"][0] | {"servie": 0} for m in cas("partiel", p)]); l = stable(p + " lien", [m["liens"] for m in cas("partiel", p)])
    if n in ("defaut", "sizes", "fill", "fill-sizes", "high") and l: ech.append(p + " : préchargement inattendu")
    pre = "aucun" if not l else f"{len(l)}, " + ("`fetchpriority=" + l[0]["fetchpriority"] + "`" if l[0]["fetchpriority"] else "sans `fetchpriority`")
    L.append(f"| `{p}` | {i['srcset'].replace('  ', ' ')} | {i['sizes'] or 'absent'} | {i['loading'] or 'absent'} | {i['fetchpriority'] or 'absent'} | {pre} |")
L += ["", "## next/image : fichier demandé (image affichée dans un bloc de 600 px)", "", "| Page | Bureau, 1 280 px, densité 1 | Priorité initiale puis finale | Mobile, 412 px, densité 2,625 | Priorité initiale puis finale |", "|---|---|---|---|---|"]
for n in IM:
    c = []
    for e in ("bureau", "mobile"):
        r = stable(f"img-{n} {e}", [m["requetes"] for m in cas("partiel", f"img-{n}", e)])
        if len(r) != 1: ech.append(f"img-{n} {e} : {len(r)} requêtes")
        c += [f"`w={r[0]['w']}`, {o(r[0]['octets'])} octets", f"{r[0]['priorite']} puis {r[0]['finale']}"]
    L.append(f"| `img-{n}` | " + " | ".join(c) + " |")
L += ["", "## next/script (script servi en 300 ms)", "", "| Page | HTML servi | Demandé après `load` | Exécuté après `DOMContentLoaded` | Page déjà hydratée à l'exécution | `load` attend le script |", "|---|---|---|---|---|---|"]
for p in ("script-avant", "script-defaut", "script-repos"):
    r = cas("partiel", p); b = stable(p, [m["baliseServie"] for m in r]); f = lambda g: f"{sum(map(g, r))} sur {N}"
    apres = lambda m: m["dom"]["ext"][0]["debut"] > m["dom"]["t"]["load"]
    if p == "script-repos" and not all(map(apres, r)): ech.append("script-repos demandé avant load")
    html = ", ".join([x for x, k in (("balise `<script src>`", "script"), ("préchargement", "preload"), ("entrée `self.__next_s`", "dansFlux")) if b[k]]) or "aucune trace du script"
    L.append(f"| `{p}` | {html} | {f(apres)} | {f(lambda m: m['dom']['t']['exec'] > m['dom']['t']['dcl'])} | {f(lambda m: m['dom']['t']['hydratation'] < m['dom']['t']['exec'])} | {f(lambda m: m['dom']['t']['load'] > m['dom']['t']['exec'])} |")
L += ["", "## next/link : 20 liens visibles vers la même route dynamique", "", "| Construction | Page | Requêtes de préchargement | Octets reçus (en-têtes compris) | Réponses qui portent le contenu de la fiche |", "|---|---|---|---|---|"]
for mod in ("partiel", "ancien"):
    for n in ("defaut", "true", "false"):
        r = cas(mod, f"liens-{n}"); q = stable(f"{mod} liens-{n}", [{k: m["prechargement"][k] for k in ("n", "avecContenu")} for m in r]); oc = [m["prechargement"]["octets"] for m in r]
        if n == "false" and (q["n"] or any(m["survol"]["n"] for m in r)): ech.append(f"{mod} liens-false : requêtes")
        L.append(f"| `{mod}` | `liens-{n}` | {q['n']} | {o(min(oc)) + (' à ' + o(max(oc)) if min(oc) != max(oc) else '')} | {q['avecContenu']} |")
L += ["", "Avec `prefetch={false}`, le survol d'un lien n'a déclenché aucune requête, dans les deux constructions.", ""]
L[4] = "Témoins : " + ("conformes" if not ech else "EN ÉCHEC : " + " ; ".join(ech)) + ". " + ("Relevés identiques d'un passage à l'autre, hors octets des préchargements de liens." if not var else "Relevés variables : " + " ; ".join(var) + ".")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8"); print("\n".join(L)); sys.exit(1 if ech or var else 0)
