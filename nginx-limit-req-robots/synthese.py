#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (toutes, ou celles passées en argument) et écrit RESULTATS.md.
Chaque nombre repris ailleurs sort d'ici."""
import json
import sys
from collections import Counter
from pathlib import Path

ICI = Path(__file__).parent
sources = [Path(a) for a in sys.argv[1:]] or sorted((ICI / "brut").glob("serie-*.json"))
if not sources:
    sys.exit("aucune série dans brut/")
L = ["# Résultats : limitation de débit nginx pour les robots visés (map, limit_req, 429)", "",
     "Réglages : `rate=10r/m`, `burst=5 nodelay`, `limit_req_status 429`, clé posée par `map` pour les seuls agents visés. "
     "Le conteneur est redémarré avant chaque scénario.", ""]
echec = False
for s in sources:
    d = json.loads(s.read_text(encoding="utf-8"))
    L += [f"## {d['version']} (image `{d['image']}`), série du {d['date'][:10]}", "",
          f"Module realip compilé dans l'image (`nginx -V`) : {'oui' if d['realip'] else 'non'}.", "",
          "| Scénario | Réponses par statut | Instants des réponses 200 (s) |", "|---|---|---|"]
    for nom, releves in d["scenarios"].items():
        c = Counter(str(st) for _, st in releves)
        ok = [t for t, st in releves if st == 200]
        instants = ", ".join(f"{t:.1f}".replace(".", ",") for t in ok) if len(ok) <= 20 else f"{len(ok)} réponses, de {ok[0]:.1f} à {ok[-1]:.1f}".replace(".", ",")
        L.append(f"| {nom} | " + " ; ".join(f"{k} : {v}" for k, v in sorted(c.items())) + f" | {instants} |")
    t = d["scenarios"]
    nav = t["30 requêtes d'un navigateur en 10 s vers /panier/"]
    gpt = t["30 requêtes de GPTBot en 10 s vers /panier/"]
    if any(st != 200 for _, st in nav) or all(st == 200 for _, st in gpt):
        echec = True
    longue = t["GPTBot, une requête toutes les 0,2 s pendant 61 s vers /panier/"]
    passees = [x for x, st in longue if st == 200]
    L += ["", f"Rafale continue : {len([x for x in passees if x <= 60.0])} requêtes passées dans les 60 premières secondes, {len(passees)} à 61 s ; "
          f"la 16e passe à {passees[15]:.1f} s.".replace(".", ",", 1) if len(passees) >= 16 else f"Rafale continue : {len(passees)} requêtes passées en 61 s.", ""]
L.append("Témoins : " + ("EN ÉCHEC (navigateur limité, ou robot jamais limité)" if echec else "conformes (navigateur jamais limité, robot visé limité)") + ".")
L.append("")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {len(sources)} série(s), témoins {'EN ÉCHEC' if echec else 'conformes'}")
sys.exit(1 if echec else 0)
