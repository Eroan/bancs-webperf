#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie.json et écrit RESULTATS.md. Témoins, pour chaque analyseur : le code court
écrit en crochets nus est exécuté, le crochet ouvrant isolé dans une balise reste cité. Sort en erreur sinon."""
import json
import sys
from datetime import date
from pathlib import Path

ICI = Path(__file__).parent
d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8"))
M = d["mesures"]
if not M:
    sys.exit("série vide")
echecs = []
for a in sorted({m["analyseur"] for m in M}):
    t = {m["forme"]: m for m in M if m["analyseur"] == a}
    if not t["crochets nus (témoin : exécuté)"]["execute"]:
        echecs.append(f"{a} : le code court en crochets nus n'est pas exécuté")
    if t["crochet ouvrant dans une balise (témoin : cité)"]["execute"]:
        echecs.append(f"{a} : le crochet isolé dans une balise est exécuté")
L = ["# Résultats : codes courts cités par des entités, après `wp_kses_post()` puis `do_shortcode()`", "",
     f"Relevé du {date.today().isoformat()}, WordPress {d['wordpress']}, PHP {d['php']}, base {d['base']} (images Docker `wordpress:php8.6-apache` et `wordpress:cli-php8.6`). "
     "Code court `sitemap` enregistré pour l'essai ; `inconnu` ne l'est pas.", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ".", ""]
for a in ("analyseur par défaut", "wp_kses_force_legacy_parser"):
    L += [f"## {'Analyseur par défaut' if a == 'analyseur par défaut' else 'Ancien analyseur, forcé par le filtre `wp_kses_force_legacy_parser`'}", "",
          "| Forme écrite | Entrée | Stocké après `wp_kses_post()` | Rendu après `do_shortcode()` | Verdict |", "|---|---|---|---|---|"]
    for m in [x for x in M if x["analyseur"] == a]:
        c = lambda s: "`" + s.replace("|", "\\|") + "`"
        L.append(f"| {m['forme']} | {c(m['entree'])} | {c(m['stocke'])} | {c(m['rendu'])} | {'exécuté' if m['execute'] else 'cité'} |")
    L.append("")
L += ["## Priorité de `do_shortcode`", "", "| Filtre | Priorité |", "|---|---|"] + [f"| `{k}` | {v} |" for k, v in d["priorites"].items()] + [""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print("RESULTATS.md écrit : témoins " + ("conformes" if not echecs else "EN ÉCHEC"))
sys.exit(1 if echecs else 0)
