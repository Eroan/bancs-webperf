#!/usr/bin/env python3
"""Synthèse du banc smarty-fonctions-php-gabarits : imprime RESULTATS.md depuis brut/serie-*.jsonl."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
lignes = [json.loads(l) for l in open(src)]
meta = [l for l in lignes if l.get("meta")]
cas = [l for l in lignes if not l.get("meta")]
L = ["# Résultats : fonctions PHP dans un gabarit Smarty 4 et 5\n",
     f"Série `{os.path.basename(src)}`, Smarty {', '.join(m['smarty'] for m in meta)}, PHP {meta[0]['php']}. Protocole : `PROTOCOLE.md`.\n"]
for m in meta:
    L += [f"## Smarty {m['smarty']}\n", "| Gabarit | Non enregistrée : sortie | Avis | Enregistrée : sortie | Avis |", "|---|---|---|---|---|"]
    noms = list(dict.fromkeys(c["cas"] for c in cas))
    for n in noms:
        a, b = (next(c for c in cas if c["version"] == m["version"] and c["cas"] == n and c["enregistrees"] is e) for e in (False, True))
        f = lambda c: "erreur : " + " ".join(c["erreur"].split()).replace("|", chr(92) + "|") if c["erreur"] else f"`{c['sortie']}`"
        av = lambda c: " ; ".join(dict.fromkeys(x["message"] for x in c["avis"])) or "aucun"
        L.append(f"| {n} : `{a['gabarit'].replace('|', chr(92) + '|')}` | {f(a)} | {av(a)} | {f(b)} | {av(b)} |")
    L.append("")
nb = {m["smarty"]: sum(1 for c in cas if c["version"] == m["version"] and not c["enregistrees"] and c["avis"]) for m in meta}
L.append("Gabarits qui lèvent un avis sans enregistrement : " + ", ".join(f"{v} sous {k}" for k, v in nb.items()) + f", sur {len(noms)}. "
         f"Avec enregistrement : {sum(1 for c in cas if c['enregistrees'] and c['avis'])}. Gabarits refusés (erreur) : "
         + ", ".join(f"{sum(1 for c in cas if c['version'] == m['version'] and c['erreur'])} sous {m['smarty']}" for m in meta) + ".")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
