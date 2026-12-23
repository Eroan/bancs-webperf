#!/usr/bin/env python3
"""brut/mesures.json -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; D = json.loads((I/"brut/mesures.json").read_text()); ech = []
f = lambda v, d=1: f"{v:.{d}f}".replace(".", ","); e = lambda v, d=1: f"{f(st.median(v), d)} ({f(min(v), d)} à {f(max(v), d)})"
noms = {"chrome": "Chrome", "firefox": "Firefox", "webkit": "WebKit"}; ver = {x["nom"]: x["version"] for x in D}
for x in D:
    for k in ("froid", "chaud"):
        if x[k]["nb"] != 1 + x["ko"] // 10: ech.append(f"{x['nom']} {x['ko']} Ko {k} : {x[k]['nb']} clés")
        if not x[k]["iso"]: ech.append(f"{x['nom']} non isolé")
L = ["# Résultats : coût synchrone de `localStorage`", "", "Série du 2026-12-23, " + ", ".join(f"{noms[k]} {v or '(version non rendue)'}" for k, v in ver.items()) + ", Mac ARM, sans ralentissement du processeur.", "", "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech[:6])), "", "## Premier accès (ms, médiane et étendue)", "", "| Navigateur | Volume stocké | Navigateur relancé | Seconde page, même navigateur | Seconde page, processeur ralenti 9 fois |", "|---|---|---|---|---|"]
for k in noms:
    for ko in (0, 100, 1000, 4500):
        r = [x for x in D if x["nom"] == k and x["ko"] == ko]
        if r: L.append(f"| {noms[k]} | {ko if ko else 'une clé'}{' Ko' if ko else ''} | {e([x['froid']['premier'] for x in r], 2)} | {e([x['chaud']['premier'] for x in r], 2)} | {e([x['bride']['premier'] for x in r], 2) if k == 'chrome' else 'sans objet'} |")
L += ["", "## Accès suivants, 4,5 Mo stockés", "", "| Navigateur | Lecture de 20 octets (µs) | Écriture de 20 octets (µs) | Écriture de 100 Ko (ms) |", "|---|---|---|---|"]
for k in noms:
    r = [x["froid"] for x in D if x["nom"] == k and x["ko"] == 4500]; L.append(f"| {noms[k]} | {f(st.median(x['lect'] for x in r)*1000)} | {f(st.median(x['ecr'] for x in r)*1000)} | {f(st.median(x['ecr100'] for x in r), 2)} |")
L += ["", "## État JSON d'une seule clé", "", "| Navigateur | Taille (caractères) | `getItem()` (ms) | `JSON.parse()` (ms) |", "|---|---|---|---|"]
for k in noms:
    r = [x["json"] for x in D if x["nom"] == k and x.get("json")]; L.append(f"| {noms[k]} | {r[0]['taille']:,} | ".replace(",", " ") + f"{e([x['lecture'] for x in r], 2)} | {e([x['analyse'] for x in r], 2)} |")
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
