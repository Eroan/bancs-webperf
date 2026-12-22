"""Écrit RESULTATS.md à partir de brut/serie.txt."""
import re

t = open("brut/serie.txt").read()
S = dict(re.findall(r"^### ([^\n]+)\n(.*?)(?=^### |\Z)", t, re.S | re.M))
s = lambda debut: next((v for k, v in S.items() if k.startswith(debut)), "")
u = lambda motif, x, defaut="non relevé": (re.search(motif, x, re.S) or [None, defaut])[1].strip()
v = s("versions").split("\n")
o = ["# Résultats : cache de page de Joomla", "", f"{v[0]}, PHP {v[1]}, MariaDB 11.8, Apache (image Docker officielle), site neuf, thème Cassiopeia.", "",
     "## Réglages de sortie d'usine", "", "| Réglage | Valeur |", "|---|---|"]
for l in s("réglages").strip().split("\n"):
    k, _, w = l.partition("=" if " = " in l else " enabled=")
    o.append(f"| `{k.strip()}` | {w.strip()} |")
o += ["", "## En-têtes d'une page anonyme", "", "| En-tête | Sans cache | Plugin « Page Cache » actif, page servie du cache |", "|---|---|---|"]
a, b = s("T0").split("--")[1], s("T2")
for h in ("Cache-Control", "Expires", "Set-Cookie", "ETag"):
    o.append("| `" + h + "` | " + " | ".join(u(rf"^{h}: ([^\n]+)" if False else rf"(?:^|\n){h}: ([^\n]+)", x, "absent") for x in (a, b)) + " |")
o += ["", "Réponse à `If-None-Match` :", ""]
o += [f"- {l}" for l in b.split("\n") if "If-None-Match" in l]
o += ["", "## Fraîcheur après modification d'un article (plugin actif)", "",
      "Nombre d'occurrences du nouveau titre dans la page servie (0 : ancienne version).", ""]
f = s("T4")
o += [f"- même adresse, juste après la modification : {u(r'page servie, nouveau titre : (\d+)', f)}",
      f"- même page, autre adresse (`?x=1`) : {u(r'\?x=1\) : nouveau titre (\d+)', f)}",
      f"- après `cache:clean expired` : {u(r'Expired Cache cleaned.*?nouveau titre (\d+)', f)}",
      f"- après `cache:clean` : {u(r'OK\] Cache cleaned.*?nouveau titre (\d+)', f)}"]
d = s("T5")
o += [f"- `cachetime=1`, sans vidage : à 0 s, {u(r'à 0 s : (\d+)', d)} ; à 66 s, {u(r'à 66 s : (\d+)', d)}"]
if re.search(r": [1-9]\d* fichier", s("T3")):
    o += ["", "## Fichiers de cache par paramètre d'URL", ""] + [f"- {l}" for l in s("T3").strip().split("\n") if "fichier(s)" in l]
z = [re.findall(r"^(?:Content-Encoding): (.+)$", x, re.M) for x in s("T6").split("gzip=true")]
o += ["", "## Réglage « Gzip Page Compression »", "", f"Encodage reçu, Apache compressant déjà : {", ".join(z[0])} sans le réglage, {", ".join(z[1])} avec."]
o += ["", "## Ressources de la page d'accueil", "", "Octets bruts et en gzip (`gzip -6`).", "", "| Fichier | Brut | Gzip |", "|---|---|---|"]
js = 0
for n, x, y in re.findall(r"^(\S+) brut=(\d+) gz=(\d+)$", s("T7"), re.M):
    n = n.split("?")[0]; js += int(y) if n.endswith(".js") else 0
    o.append(f"| `{n}` | {x} | {y} |")
o += ["", f"JavaScript, somme en gzip : {js} octets.", "",
      "`Cache-Control` ou `Expires` sur la feuille du thème : " + ("présent" if re.search(r"^(Cache-Control|Expires):", s("T7"), re.M | re.I) else "absent, sans `.htaccess` comme avec le `htaccess.txt` livré") + "."]
i = s("T8")
if "avec surcharge : <img" in i:
    o += ["", "## Image principale d'un article", ""] + [f"- {k} : `{u(re.escape(k) + r' : ([^\n]+)', i)}`" for k in ("article", "avec surcharge")]
open("RESULTATS.md", "w").write("\n".join(o) + "\n")
print("\n".join(o))
