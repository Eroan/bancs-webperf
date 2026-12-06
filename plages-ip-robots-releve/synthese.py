#!/usr/bin/env python3
"""Synthèse du relevé plages-ip-robots-releve : imprime RESULTATS.md depuis brut/releve-*.jsonl."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/releve-*.jsonl"))[-1]
X = [json.loads(l) for l in open(src)]
m = X[0]; listes = [x for x in X if "url" in x and "dns" not in x]; dns = [x for x in X if "dns" in x]
temoins = [("chaque liste lue en HTTP 200 avec au moins un préfixe", all(x.get("code") == 200 and x.get("prefixes", 0) > 0 for x in listes))]
L = ["# Résultats : plages d'adresses publiées par les opérateurs de robots\n",
     f"Relevé `{os.path.basename(src)}` du {m['date'][:10]} ({m['date'][11:16]} UTC), Python {m['python']}. Protocole : `PROTOCOLE.md`.\n",
     "## Témoin\n"] + [f"- {'OK' if v else 'ÉCHEC'} : {n}" for n, v in temoins]
L += ["", "## Listes\n", "| Opérateur | Robot | URL demandée | Adresse finale (si redirigée) | Préfixes | IPv4 | IPv6 | `creationTime` | Clés des préfixes |", "|---|---|---|---|---|---|---|---|---|"]
for x in listes:
    fin = x.get("url_finale") if x.get("url_finale") and x.get("url_finale") != x["url"] else ""
    if "erreur" in x:
        L.append(f"| {x['operateur']} | {x['robot']} | `{x['url']}` | | erreur : {x['erreur']} | | | | |")
    else:
        L.append(f"| {x['operateur']} | {x['robot']} | `{x['url']}` | {('`'+fin+'`') if fin else ''} | {x['prefixes']} | {x['ipv4']} | {x['ipv6']} | {x['creationTime'] or '-'} | {', '.join('`'+k+'`' for k in x['cles_prefixes'])}{(' ; schéma `'+x['schema']+'`, services '+', '.join('`'+v+'`' for v in x['services'])+(' (exhaustif)' if all(x.get('exhaustif') or []) else '')) if x.get('schema') else ''} |")
L += ["", "## DNS inverse puis direct, et présence dans la liste de l'opérateur\n", "| Adresse | Nom inverse | Nom direct → adresses | Vérifiée par le DNS | Dans la liste |", "|---|---|---|---|---|"]
for x in dns:
    L.append(f"| `{x['dns']}` | `{x.get('inverse', '-')}` | {', '.join('`'+a+'`' for a in x.get('direct', []))} | {'oui' if x.get('verifie') else 'non'} | {'oui' if x['dans_la_liste'] else 'non'} (`{x['liste'].split('/')[-1]}`) |")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
