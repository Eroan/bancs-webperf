#!/usr/bin/env python3
"""Synthèse du banc valkey-rdb-redis : imprime RESULTATS.md depuis brut/serie-*.jsonl."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
X = [json.loads(l) for l in open(src)]
m = X[0]; ecrits = [x for x in X if "ecrit_par" in x]; lus = [x for x in X if "lu_par" in x]
tem = [x for x in lus if "témoin" in x["provenance"]]
temoins = [(f"Valkey relit la clé : {x['provenance']}", x["cle_relue"] == "valeur" and x["etat"].startswith("running")) for x in tem]
L = ["# Résultats : Valkey 9.2.1 démarré sur le `dump.rdb` d'un autre serveur\n",
     f"Série `{os.path.basename(src)}`, Docker {m['docker']}, `valkey/valkey:9.2.1` ({m['valkey_condensat']}). "
     "Protocole : `PROTOCOLE.md`.\n", "## Témoins\n"]
L += [f"- {'OK' if v else 'ÉCHEC'} : {n}" for n, v in temoins]
L += ["", "## Dumps écrits\n", "| Serveur | Version | En-tête du fichier |", "|---|---|---|"]
L += [f"| `{x['ecrit_par']}` | {x['version']} | `{x['entete']}` |" for x in ecrits]
L += ["", "## Démarrage de Valkey 9.2.1 sur chaque dump\n", "| Dump | État du conteneur | Clé relue | Journal |", "|---|---|---|---|"]
L += [f"| {x['provenance']} | {x['etat']} | {x['cle_relue'] or '-'} | {x['journal'].replace('|', ' ; ')} |" for x in lus]
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
