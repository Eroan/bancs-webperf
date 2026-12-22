"""Imprime RESULTATS.md à partir du journal de la dernière série."""
import json
from pathlib import Path
R=Path(__file__).parent; S=sorted((R/"brut").glob("serie-*"))[-1]; L=(S/"journal.txt").read_text().splitlines()
g=lambda p:[l.split("|",1)[1] for l in L if l.startswith(p+"|")]
print(f"# Résultats : blocs maison, gabarits en base, blocs GenerateBlocks 1.x\n\nSérie `{S.name}`.\n\n## Installation\n\n```")
print("\n".join(l for l in L if "|" not in l)); print("```\n\n## Blocs maison sur le site public\n\n| Thème | Page | Rendu | Feuilles et script chargés |\n|---|---|---|---|")
for l in g("BLOCS"): print("| "+" | ".join(l.split("|"))+" |")
print("\n## Blocs connus de l'éditeur\n\n| Option | Bloc | Connu de l'éditeur | Proposé à l'insertion |\n|---|---|---|---|")
o=lambda b:"oui" if b else "non"
for l in g("EDITEUR"):
    n,j=l.split("|",1)
    for b,v in json.loads(j).items(): print(f"| {n} | `{b}` | {o(v['connu'])} | {o(v.get('inserable'))} |")
for t,p in (("GenerateBlocks 1.x","V1"),("Conversion 1.x vers 2.x par l'API de l'éditeur","CONVERSION"),("Après désactivation d'une extension","DESACTIVATION"),("Gabarit d'un thème à blocs","GABARIT"),("Styles globaux","STYLES"),("Export du thème","EXPORT")):
    print(f"\n## {t}\n"); [print("- "+l.replace("|"," : ").strip()) for l in g(p)]
