#!/usr/bin/env python3
"""Imprime et écrit RESULTATS.md depuis brut/<série>.json."""
import json, os, sys
d = json.load(open(sys.argv[1]))
L = ["# Résultats : retour du focus et défilement sous un `<dialog>` modal\n",
     f"Série : `{os.path.basename(sys.argv[1])}`. " + ", ".join(f"{m['moteur']} {m['version']}" for m in d) + ". Protocole : `PROTOCOLE.md`.\n",
     "## Élément actif après la fermeture\n", "| Ouverture, fermeture | " + " | ".join(m["moteur"] for m in d) + " |", "|---|" + "---|" * len(d)]
for k in d[0]["focus"]:
    L.append(f"| {k} | " + " | ".join(f"`{m['focus'][k]['apres']}`" + ("" if m["focus"][k]["ferme"] else " (non fermé)") for m in d) + " |")
L += ["\nÉlément actif à l'ouverture : " + " ; ".join(f"{m['moteur']} " + ", ".join(sorted({v['dedans'] for v in m['focus'].values()})) for m in d) + ".",
      "\n## Défilement de la page, dialogue ouvert (`scrollY` en px)\n", "| Page | " + " | ".join(m["moteur"] for m in d) + " |", "|---|" + "---|" * len(d)]
for k, n in (("temoin", "témoin, sans règle"), ("regle", "`html:has(dialog:modal) { overflow: hidden }`")):
    L.append(f"| {n} | " + " | ".join(f"molette {m['defilement'][k]['molette']:.0f}, clavier {m['defilement'][k]['clavier']:.0f}" for m in d) + " |")
open("RESULTATS.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
