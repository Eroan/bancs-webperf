#!/usr/bin/env python3
"""Synthèse du banc redis-docker-exposition : imprime RESULTATS.md depuis brut/serie-*.jsonl."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
L0 = [json.loads(l) for l in open(src)]
m = L0[0]
acces = {x["acces"]: x["reponse"] for x in L0 if "acces" in x}
cont = {x["conteneur"]: x for x in L0 if "conteneur" in x}
par = [x for x in L0 if "parametre" in x]
autres = [x for x in L0 if not ({"docker", "acces", "conteneur", "parametre"} & set(x))]
temoins = [("a répond depuis 127.0.0.1", acces["a depuis 127.0.0.1 (témoin)"] == "+PONG"),
           ("b répond depuis 127.0.0.1", acces["b depuis 127.0.0.1 (témoin)"] == "+PONG")]
L = ["# Résultats : Redis 8 sous Docker, exposition du port et réglages par défaut de l'image officielle\n",
     f"Série `{os.path.basename(src)}` : Docker {m['docker']} ({m['systeme']}), image `{m['image']}` ({m['condensat']}), "
     f"Redis {m['redis']}, lancée sans fichier de configuration. Protocole : `PROTOCOLE.md`.\n", "## Témoins\n"]
L += [f"- {'OK' if v else 'ÉCHEC'} : {n}" for n, v in temoins]
L += ["", "## Publication du port\n", "| Conteneur | Publication | Ports publiés (`docker port`) |", "|---|---|---|"]
for k in ("a", "b"):
    L.append(f"| {k} | `{cont[k]['publication']}` | `{cont[k]['ports']}` |")
L += ["", "| Accès (`PING`) | Réponse |", "|---|---|"]
L += [f"| {k} | `{v or 'aucune (connexion refusée ou sans réponse)'}` |" for k, v in acces.items()]
L += ["", "## Réglages en vigueur (`CONFIG GET`)\n", "| Paramètre | Valeur |", "|---|---|"]
L += [f"| `{p['parametre']}` | `{p['valeur']}` |" if p['valeur'] else f"| `{p['parametre']}` | (vide) |" for p in par]
L += ["", "## Divers\n"]
for x in autres:
    for k, v in x.items():
        L.append(f"- {k} : `{v}`")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
