#!/usr/bin/env python3
"""Synthèse du banc yoast-indexables-hors-production : imprime RESULTATS.md depuis brut/serie-<date>-<variante>.txt."""
import glob, json, re, sys
D = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*-cible.txt"))[-1].split("serie-")[1].rsplit("-cible", 1)[0]
ATT = {"A": 0, "B": 3, "C-sans-geste": 3, "C-apres-index": 3, "D-cible": 0, "D-reindex": 0}
L = ["# Résultats : entrées Yoast (indexables) figées hors production, écarts après bascule et réparation\n",
     f"Séries `brut/serie-{D}-cible.txt` et `brut/serie-{D}-reindex.txt`. Protocole : `PROTOCOLE.md`.\n"]
for V in ("cible", "reindex"):
    txt = open(f"brut/serie-{D}-{V}.txt").read()
    lignes = [json.loads(l) for l in txt.splitlines() if l.startswith("{")]
    autres = [l for l in txt.splitlines() if not l.startswith("{")]
    L += [f"## Variante `{V}`\n", "Lignes du banc hors relevés :", "", "```"] + autres + ["```", ""]
    L += ["| Phase | Environnement | Objet | État WordPress | Indexable : adresse | Indexable : état | Adresse WordPress | Canonique Yoast | Écart |", "|---|---|---|---|---|---|---|---|---|"]
    for r in lignes:
        e = r["indexable"] != r["wordpress"]
        L.append(f"| {r['phase']} | {r['environnement']} | {r['objet']} | {r['statut_wp']} | `{r['indexable']}` | {r['etat_indexable']} | `{r['wordpress']}` | `{r['canonique']}` | {'ÉCART' if e else ''} |")
    L += ["", "| Phase | Écarts attendus | Écarts observés | Canonique = adresse de l'indexable | Conforme |", "|---|---|---|---|---|"]
    for ph in [p for p in ATT if not p.startswith("D-") or p == f"D-{V}"]:
        rs = [r for r in lignes if r["phase"] == ph]
        n = sum(r["indexable"] != r["wordpress"] for r in rs)
        can = sum(r["canonique"] == r["indexable"] for r in rs)
        L.append(f"| {ph} | {ATT[ph]} | {n} | {can}/{len(rs)} | {'OUI' if n == ATT[ph] and len(rs) == 4 else 'NON'} |")
    pub = [r for r in lignes if r["phase"] == "B" and r["objet"] == "article programmé"]
    L.append(f"Témoin : article programmé publié côté WordPress en phase B : {'OK' if pub and pub[0]['statut_wp'] == 'publish' else 'ÉCHEC'}")
    L.append("")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
