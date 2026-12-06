#!/usr/bin/env python3
"""Synthèse du banc client-hints-preferences : imprime RESULTATS.md depuis une série brute (brut/serie-*.jsonl)."""
import glob, json, os, sys

src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
machine = json.load(open(src.replace(".jsonl", ".machine.json")))
DEMANDES = ["sec-ch-prefers-color-scheme", "sec-ch-prefers-reduced-motion", "sec-ch-prefers-reduced-transparency",
            "sec-ch-prefers-contrast", "sec-ch-forced-colors", "sec-ch-prefers-reduced-data"]

passages, cur = [], None
for ligne in open(src):
    e = json.loads(ligne)
    if "passage" in e:
        cur = {"n": e["passage"], "req": []}; passages.append(cur)
    else:
        cur["req"].append(e)

temoins = [
    ("journal non vide, User-Agent présent sur chaque requête",
     all(p["req"] for p in passages) and all(r["user_agent"] for p in passages for r in p["req"])),
    ("première requête de chaque passage sans aucun hint (profil neuf)", all(p["req"] and not p["req"][0]["hints"] for p in passages)),
]

L = ["# Résultats : client hints de préférence utilisateur envoyés par Chrome\n",
     f"Série `{os.path.basename(src)}`, {machine['date'][:10]}, {machine['navigateur']}, {len(passages)} passages "
     "(profil neuf à chaque passage). Protocole : `PROTOCOLE.md`.\n",
     "## Témoins\n"]
L += [f"- {'OK' if ok else 'ÉCHEC'} : {nom}" for nom, ok in temoins]
L.append("")
if not all(ok for _, ok in temoins):
    L.append("**Série invalide : un témoin a échoué, aucun chiffre ci-dessous ne se cite.**\n")

L += ["## Requêtes du document par passage\n", "| Passage | Requêtes | Hints à la 1re | Hints à la 2e |", "|---|---|---|---|"]
for p in passages:
    h = [len(r["hints"]) for r in p["req"]]
    L.append(f"| {p['n']} | {len(p['req'])} | {h[0] if h else '-'} | {h[1] if len(h) > 1 else '-'} |")
relance = sum(1 for p in passages if len(p["req"]) == 2 and not p["req"][0]["hints"] and p["req"][1]["hints"])
L.append(f"\nRequête relancée par `Critical-CH` (2 requêtes, la première sans hint, la seconde avec) : {relance}/{len(passages)} passages.\n")

L += ["## Hints reçus (dernière requête de chaque passage)\n", "| En-tête demandé | Reçu | Valeurs brutes observées | Entre guillemets |", "|---|---|---|---|"]
for nom in DEMANDES:
    vals = [p["req"][-1]["hints"].get(nom) for p in passages if p["req"]]
    recus = [v for v in vals if v is not None]
    brutes = ", ".join(sorted({f"`{v}`" for v in recus})) or "-"
    guill = "-" if not recus else ("oui" if all(v.startswith('"') for v in recus) else ("non" if not any(v.startswith('"') for v in recus) else "mixte"))
    L.append(f"| `{nom}` | {len(recus)}/{len(vals)} | {brutes} | {guill} |")
recus_noms = [n for n in DEMANDES if any(p["req"] and n in p["req"][-1]["hints"] for p in passages)]
L.append(f"\nHints reçus : {len(recus_noms)} sur {len(DEMANDES)} demandés.\n")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
