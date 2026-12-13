#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie.json et écrit RESULTATS.md. Témoins, pour chaque analyseur : le paragraphe
autorisé sort inchangé, la balise script ne figure plus dans la sortie. Sort en erreur sinon."""
import json
import sys
from datetime import date
from pathlib import Path

ICI = Path(__file__).parent
d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8"))
M = d["mesures"]
if not M:
    sys.exit("série vide")
ANALYSEURS = ("analyseur par défaut", "wp_kses_force_legacy_parser")
echecs = []
for a in ANALYSEURS:
    t = {m["cas"]: m for m in M if m["analyseur"] == a}
    if t["témoin : paragraphe autorisé"]["sortie"] != "<p>Bonjour</p>":
        echecs.append(f"{a} : le paragraphe autorisé est modifié")
    if "<script" in t["témoin : balise script non autorisée"]["sortie"]:
        echecs.append(f"{a} : la balise script est gardée")
c = lambda s: "`" + s.replace("|", "\\|").replace("\n", "⏎") + "`" if s else "(vide)"
cas = [m["cas"] for m in M if m["analyseur"] == ANALYSEURS[0]]
par = {(m["analyseur"], m["cas"]): m for m in M}
L = ["# Résultats : `wp_kses()` sous les deux analyseurs de WordPress 7.2", "",
     f"Relevé du {date.today().isoformat()}, WordPress {d['wordpress']}, PHP {d['php']}, base {d['base']} (images Docker `wordpress:php8.6-apache` et `wordpress:cli-php8.6`). "
     "`wp_kses( $entree, $allowedposttags )` appelé dans un WordPress installé, par `wp eval-file`. "
     f"Valeur du filtre `wp_kses_force_legacy_parser` sans intervention : {'vrai' if d['filtre_par_defaut'] else 'faux'} ; "
     f"fonction `wp_sanitize_html_kses()` {'présente' if d['fonction_nouvelle'] else 'absente'}.", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ".", "",
     "Un saut de ligne de l'entrée ou de la sortie est noté ⏎.", "",
     "| Cas | Entrée | Analyseur par défaut | Ancien analyseur (filtre `wp_kses_force_legacy_parser`) | Sorties identiques |", "|---|---|---|---|---|"]
ident = 0
for k in cas:
    n, o = par[(ANALYSEURS[0], k)], par[(ANALYSEURS[1], k)]
    meme = n["sortie"] == o["sortie"]
    ident += meme
    L.append(f"| {k} | {c(n['entree'])} | {c(n['sortie'])} | {c(o['sortie'])} | {'oui' if meme else 'non'} |")
L += ["", f"Cas joués : {len(cas)} ; sorties identiques sous les deux analyseurs : {ident} ; différentes : {len(cas) - ident}.", ""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print("RESULTATS.md écrit : témoins " + ("conformes" if not echecs else "EN ÉCHEC"))
sys.exit(1 if echecs else 0)
