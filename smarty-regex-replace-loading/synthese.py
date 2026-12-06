#!/usr/bin/env python3
"""Synthèse du banc smarty-regex-replace-loading : imprime RESULTATS.md depuis brut/serie-*.jsonl."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
lignes = [json.loads(l) for l in open(src)]
meta, cas = lignes[-1], lignes[:-1]
ordinaires = [c for c in cas if not c["limite"]]
ok = sum(1 for c in ordinaires if c["obtenu"] == c["attendu"])
lim = [c for c in cas if c["limite"]]
temoin = next(c for c in cas if c["cas"].startswith("témoin négatif"))
L = ["# Résultats : `regex_replace` qui pose `loading=\"lazy\"` dans un bloc HTML de Smarty\n",
     f"Série `{os.path.basename(src)}`, Smarty {meta['smarty']}, PHP {meta['php']}, gabarit `tpl/bloc.tpl` (bloc publié). "
     "Protocole : `PROTOCOLE.md`.\n", "## Témoin\n",
     f"- {'OK' if temoin['obtenu'] == temoin['attendu'] else 'ÉCHEC'} : bloc sans image rendu inchangé\n",
     "## Cas\n", "| Cas | Entrée | Sortie | Conforme à l'attendu |", "|---|---|---|---|"]
for c in cas:
    L.append(f"| {c['cas']} | `{c['entree']}` | `{c['obtenu']}` | {'oui' if c['obtenu'] == c['attendu'] else 'NON'} |")
L.append(f"\n{ok}/{len(ordinaires)} cas ordinaires conformes ; limite connue reproduite : "
         f"{'oui' if all(c['obtenu'] == c['attendu'] for c in lim) else 'non'} (attribut inséré dans la valeur `alt`).\n")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
