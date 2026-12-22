import json
from pathlib import Path
B = Path(__file__).parent
r = json.load(open(B / "brut/resultats.json"))
noms = {"defaut": "sans réglage", "interval": "filtre, `interval` à 60", "minimal": "filtre, `minimalInterval` à 60", "retire": "script retiré"}
L = ["# Résultats", "", (B / "brut/versions.txt").read_text().strip().replace("\n", ", ") + f", Chrome {r['navigateur']}. Décompte sur {r['duree_s']} s.", "",
     "| Cas | Écran | Intervalle lu (s) | Requêtes | Focus | Erreurs JavaScript |", "|---|---|---|---|---|---|"]
for x in r["res"]:
    i = "pas de Heartbeat" if x["intervalle"] is None else f"{x['intervalle']:g}"
    L.append(f"| {noms[x['cas']]} | {x['ecran']} | {i} | {x['requetes']} | {'' if x['focus'] is None else 'oui' if x['focus'] else 'non'} | {'; '.join(x['erreurs']) or 'aucune'} |")
(B / "RESULTATS.md").write_text("\n".join(L) + "\n")
