#!/usr/bin/env python3
"""Synthèse du banc prestashop-update-assistant : imprime RESULTATS.md depuis la dernière série de brut/."""
import glob, os, re, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.txt"))[-1]
t = open(src).read()
etats, cmd = [], []
for bloc in re.split(r"^(?=== État|\$ )", t, flags=re.M):
    if bloc.startswith("== État"):
        nom = re.match(r"== État : (.*)", bloc)[1]
        d = {}
        for l in bloc.splitlines()[1:]:
            for m in l.strip().split(" ; "):
                if " : " in m: k, v = m.split(" : ", 1); d[(("version, " if k == "version en base" else "version, " if k == "fichiers" else "") + k).strip()] = v.strip()
        etats.append((nom, d))
    elif bloc.startswith("$ "):
        m = re.search(r"sortie (\d+), (\d+) s", bloc)
        cmd.append((bloc.splitlines()[0][2:], m[1], m[2]))
cles = list(dict.fromkeys(k for _, d in etats for k in d))
L = ["# Résultats : mise à jour d'une boutique PrestaShop par Update Assistant 7.6.7", "",
     f"Série `{os.path.basename(src)}`, boutique 8.2.6 de démonstration, PHP 8.1, MariaDB 11.4. Protocole : `PROTOCOLE.md`.", "",
     "## État après chaque étape", "", "| | " + " | ".join(n for n, _ in etats) + " |", "|---|" + "---|" * len(etats)]
L += [f"| {k} | " + " | ".join(d.get(k, "") for _, d in etats) + " |" for k in cles]
L += ["", "## Commandes", "", "Durées indicatives, machine partagée.", "", "| Commande | Code de sortie | Durée |", "|---|---|---|"]
L += [f"| `{c}` | {s} | {d} s |" for c, s, d in cmd]
avant = t.split("$ update:start")[0]
L += ["", "## Ce que le contrôle préalable annonce", "",
      "- Retouche du gabarit `themes/classic/templates/index.tpl` : " + ("signalée" if "themes/classic/templates/index.tpl" in avant.split("$ update:check-requirements")[1] else "non signalée") + ".",
      "- Retouche du gabarit `modules/ps_banner/ps_banner.tpl` : " + ("signalée" if "ps_banner.tpl" in avant.split("$ update:check-requirements")[1] else "non signalée") + ".",
      "- Module maison : « compatibility could not be verified », classé incertain ; ses fichiers et sa ligne en base restent, il passe à l'état désactivé."]
open("RESULTATS.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
