#!/usr/bin/env python3
"""Lit brut/*.txt (« étape | OK ou ERREUR | sortie ») et écrit RESULTATS.md : une ligne par étape, verdicts attendus en fin."""
import glob, os, subprocess
B = os.path.dirname(os.path.abspath(__file__))
def image(n):
    return subprocess.run(["docker", "image", "inspect", "-f", "{{index .RepoDigests 0}}", n], capture_output=True, text=True).stdout.strip()
out = ["# Résultats : MD5() et SHA1() absents de MySQL depuis la 9.6, montée sur place 8.4 vers 9.7", "",
       "Protocole : `PROTOCOLE.md`. Images : " + " ; ".join(f"`{i}`" for i in (image(os.environ.get(k, d)) for k, d in (("AVANT", "mysql:8.4"), ("APRES", "mysql:9.7"), ("MARIA", "mariadb:lts")))) + ".", ""]
L = {}
for f in ("requetes", "colonne-generee", "index-fonctionnel", "contrainte-check", "valeur-par-defaut", "corrige-avant", "import-et-mariadb"):
    lignes = [l.rstrip("\n").split(" | ", 2) for l in open(f"{B}/brut/{f}.txt") if " | " in l]
    L[f] = {l[0]: l[1:] for l in lignes}
    out += [f"## Cas {f}", "", "| Étape | Résultat | Sortie |", "|---|---|---|"]
    out += ["| `" + a.replace("|", "/") + "` | " + b + " | " + c.replace("|", "/").strip() + " |" for a, b, c in lignes] + [""]
def v(cas, etape):
    return next((x[0] for k, x in L[cas].items() if k.startswith(etape)), "ABSENT")
ATT = [("requetes", "temoin 8.4", "OK"), ("requetes", "sans composant : select md5", "ERREUR"), ("requetes", "sans composant : update u", "ERREUR"),
       ("requetes", "avec composant : select md5", "OK"), ("requetes", "avec composant : insert", "OK"), ("requetes", "apres redemarrage", "OK"),
       ("colonne-generee", "demarrage", "OK"), ("colonne-generee", "sans composant : select id", "ERREUR"), ("colonne-generee", "avec composant : select id", "ERREUR"),
       ("colonne-generee", "avec composant : drop table", "ERREUR"), ("index-fonctionnel", "demarrage", "ERREUR"), ("contrainte-check", "demarrage", "ERREUR"),
       ("corrige-avant", "demarrage", "OK"), ("corrige-avant", "sans composant : insert", "OK"), ("import-et-mariadb", "temoin MariaDB", "OK")]
out += ["## Verdicts, attendus écrits avant la série d'après le bogue MySQL 120948", "", "| Cas | Étape | Attendu | Obtenu |", "|---|---|---|---|"]
out += [f"| {c} | {e} | {a} | {v(c, e)}{'' if v(c, e) == a else ' (ÉCART)'} |" for c, e, a in ATT]
liste = [l.rstrip("\n").split("\t") for l in open(f"{B}/brut/extensions-liste.tsv")]
trouve = [l.rstrip("\n").split("\t") for l in open(f"{B}/brut/extensions.tsv")]
noms = sorted({l[0] for l in trouve}, key=lambda s: -next(int(x[2]) for x in liste if x[0] == s))
out += ["", "## Extensions de wordpress.org qui appellent MD5() ou SHA1() en SQL", "",
        f"{len(liste)} extensions les plus installées, lues par l'analyseur de PHP le 2026-12-30 ; {len(noms)} concernées. Témoin positif attendu : translatepress-multilingual ({'trouvé' if 'translatepress-multilingual' in noms else 'ABSENT'}).", "",
        "| Extension | Version | Installations | Fichiers | Premier extrait |", "|---|---|---|---|---|"]
for n in noms:
    x = next(x for x in liste if x[0] == n); f = [l for l in trouve if l[0] == n]
    out.append(f"| {n} | {x[1]} | {int(x[2]):,} | ".replace(",", " ") + ", ".join(sorted({os.path.basename(l[1]) for l in f})) + " | `" + f[0][3].strip()[:110].replace("|", "/").replace("`", "'") + "` |")
open(f"{B}/RESULTATS.md", "w").write("\n".join(out) + "\n")
print(f"{sum(v(c, e) == a for c, e, a in ATT)}/{len(ATT)} conformes")
