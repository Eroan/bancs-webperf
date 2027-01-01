#!/usr/bin/env python3
"""Imprime et écrit RESULTATS.md depuis brut/<série>.jsonl."""
import json, os, sys
d = [json.loads(l) for l in open(sys.argv[1])]
g = lambda t: [x for x in d if x["type"] == t]
meta, ctx = g("meta")[0], g("contexte")[0]
fr = lambda v, n=2: f"{v:.{n}f}".replace(".", ",")
oui = lambda b: "oui" if b else "non"
M = g("methode")
base = next(m for m in M if m["nom"] == "WP_HTML_Tag_Processor")["ms"][2]
L = ["# Résultats : poser un attribut sur une image en PHP\n",
     f"Série `{os.path.basename(sys.argv[1])}`. PHP {meta['php']} (libxml {meta['libxml']}), API HTML de WordPress {ctx['wordpress']}, {meta['iterations']} appels par passe, "
     f"5 passes alternées, processeur inactif à {ctx['repos']} % avant la série. Protocole : `PROTOCOLE.md`.\n",
     f"## Un article de {M[0]['entree']} octets\n",
     "| Méthode | Durée médiane par appel (ms) | De la plus courte à la plus longue | Rapport au Tag Processor | Sortie (octets) | Identique hors attribut | DOCTYPE ajouté | `<body>` ajouté | Accents intacts | Entités | Légende gardée |",
     "|---|---|---|---|---|---|---|---|---|---|---|"]
for m in M:
    assert m["attribut"], m["nom"]
    L.append(f"| {m['nom']} | {fr(m['ms'][2], 3)} | {fr(m['ms'][0], 3)} à {fr(m['ms'][-1], 3)} | {fr(m['ms'][2] / base, 1)} | {m['octets']} | {oui(m['identique_hors_attribut'])} | "
             f"{oui(m['doctype'])} | {oui(m['body'])} | {oui(m['accents'])} | {m['entites']} | {oui(m['legende'])} |")
L += ["\n## Image trouvée selon le balisage qui la précède\n", "| Cas | `WP_HTML_Tag_Processor` | `WP_HTML_Processor` | Erreur rendue |", "|---|---|---|---|"]
C = g("cas")
for n in dict.fromkeys(c["nom"] for c in C):
    a, b = (next(c for c in C if c["nom"] == n and c["classe"] == k) for k in ("WP_HTML_Tag_Processor", "WP_HTML_Processor"))
    L.append(f"| {n} | {oui(a['trouve'])} | {oui(b['trouve'])} | {(b['erreur'] + ' : ' + (b['motif'] or '')) if b['erreur'] else 'aucune'} |")
t = g("texte")[0]
L.append(f"\n`set_modifiable_text()` sur le texte d'un `<b>` : {oui(t['ok'])}, sortie `{t['sortie']}`.")
open("RESULTATS.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
