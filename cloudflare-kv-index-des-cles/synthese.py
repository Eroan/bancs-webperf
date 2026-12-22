#!/usr/bin/env python3
"""Lit la dernière brut/serie-*.json (ou l'argument), juge les témoins et écrit RESULTATS.md. Code 1 : témoin en échec ou relevé variable."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else sorted((ICI / "brut").glob("serie-*.json"))[-1]
d = json.loads(src.read_text(encoding="utf-8")); P = d["passages"]; p = P[0]
f = lambda n: f"{n:,}".replace(",", " ")
VARIABLES = {"decodageMs", "memoireSetOctets"}
def fixe(o): return {k: fixe(v) for k, v in o.items() if k not in VARIABLES} if isinstance(o, dict) else o
echecs = []
def attendu(nom, ok):
    if not ok: echecs.append(nom)
attendu("relevés identiques d'un passage à l'autre", all(fixe(x) == fixe(p) for x in P))
t, a, pr, c, i, s, v, z = (p[k] for k in ("temoinSansIndex", "absentesAvecIndex", "presentesAvecIndex", "cleAjouteeEtSupprimee", "indexInutilisable", "simultaneesIsolatNeuf", "verificationALaConstruction", "tailleEtFauxPositifs"))
attendu("témoin : 1 000 lectures vides sans index", t["cles"] == t["vides"] == 1000)
attendu("1 000 absences rendues avec index", a["nulls"] == 1000 and a["index"] == 1)
attendu("lectures restantes = faux positifs + 1 avant chargement", a["cles"] == a["fauxPositifsAttendus"] + 1)
attendu("1 000 valeurs justes", pr["valeursJustes"] == 1000)
attendu("clé ajoutée : absente puis rendue", c["sansMiseAJour"] is None and c["apresReecriture"] == "v")
attendu("clé supprimée : une lecture, null", c["supprimee"] is None and c["lecturesPourSupprimee"] == 1)
attendu("index supprimé : clé ignorée jusque-là rendue", c["avantRetrait"] is None and c["apresRetrait"] == "v")
tem = "trop ancien, témoin sans limite d’âge"
attendu("index inutilisable : lecture ordinaire", all(x["valeursJustes"] == 50 and x["erreurs"] == 0 for k, x in i.items() if k != tem))
attendu("témoin de l'index trop ancien : 0 valeur", i[tem]["valeursJustes"] == 0)
attendu("50 simultanées : une lecture d'index", s["/index"]["lecturesIndex"] == 1 and s["/index"]["erreurs"] == 0 and s["/index"]["justes"] == 50)
attendu("garde de construction déclenchée", v["sourceModifiee"] and v["garde"].startswith("index incohérent") and v["accentsTrouves"] == v["surAccents"])
attendu("aucune clé existante refusée", all(z[k]["presentesTrouvees"] == z["n"] for k in z if k.startswith("filtre")))
med = lambda l: sorted(l)[len(l) // 2]
json_ms = med([x["tailleEtFauxPositifs"]["decodageMs"]["json"] for x in P]); filtre_ms = max(x["tailleEtFauxPositifs"]["decodageMs"]["filtre"] for x in P)
mem = med([x["tailleEtFauxPositifs"]["memoireSetOctets"] for x in P])
mois = 30 * 24 * 60; cout = mois * 0.5 / 1e6
L = ["# Résultats : index des clés existantes d'un espace Workers KV", "",
 f"Série `{src.name}` du {d['date'][:10]}, {len(P)} passages, workerd {d['versions']['workerd']}, Miniflare {d['versions']['miniflare']}, Node {d['versions']['node']}. Charge du poste : {d['charge']['debut'][0]:.1f} au départ, {d['charge']['fin'][0]:.1f} à la fin.", "",
 "Témoins : " + ("conformes." if not echecs else "EN ÉCHEC : " + " ; ".join(echecs) + "."), "",
 "| Cas | Relevé |", "|---|---|",
 f"| 1 000 clés absentes, sans index | {f(t['cles'])} lectures, toutes vides |",
 f"| 1 000 clés absentes, avec index | {a['index']} lecture d'index et {a['cles']} lectures de clés ({a['fauxPositifsAttendus']} faux positifs, {a['cles'] - a['fauxPositifsAttendus']} avant la fin du premier chargement) |",
 f"| 1 000 clés présentes, avec index | {f(pr['valeursJustes'])} valeurs justes |",
 "| Clé ajoutée, index non réécrit | rendue absente ; rendue juste après réécriture de l'index et rechargement |",
 f"| Clé supprimée, encore dans l'index | {c['lecturesPourSupprimee']} lecture, `null` |",
 "| Index supprimé (retour arrière), clé qu'il ignorait | absente avant, rendue juste au rechargement suivant |",
 f"| Index absent, tronqué, d'un autre format ou plus vieux que `ageMax` | 50 valeurs justes sur 50, 0 erreur dans chaque cas |",
 f"| Index trop ancien sans limite d'âge (témoin) | {i[tem]['valeursJustes']} valeur juste sur 50 |",
 f"| 50 requêtes simultanées, isolat neuf | {s['/index']['lecturesIndex']} lecture d'index, {s['/index']['erreurs']} erreur, {s['/index']['justes']} valeurs justes |",
 f"| Même cas, promesse de chargement partagée entre requêtes | {s['/partagee']['lecturesIndex']} lecture d'index, {s['/partagee']['erreurs']} erreur |",
 "| Empreinte volontairement fautive | construction refusée par la garde |", "",
 f"## Taille, sur {f(z['n'])} clés synthétiques", "", "| Forme | Octets | Faux positifs mesurés | Clés existantes retrouvées |", "|---|---|---|---|"]
for k in ("filtre 0.01", "filtre 0.001"):
    L.append(f"| Filtre de Bloom, {f'{float(k.split()[1]) * 100:g}'.replace('.', ',')} % demandé | {f(z[k]['octets'])} | {str(z[k]['fauxPositifsPct']).replace('.', ',')} % | {f(z[k]['presentesTrouvees'])} |")
L += [f"| Liste en JSON | {f(z['jsonOctets'])} | 0 | {f(z['n'])} |", "",
 f"Décodage sous Node (ordre de grandeur) : filtre {'moins de 0,1' if filtre_ms < 0.1 else filtre_ms} ms, liste JSON rangée dans un `Set` {json_ms:.0f} ms. Mémoire du `Set` : {mem / 1e6:.0f} Mo.", "",
 "## Coût de l'index (calcul, tarif public de 0,50 USD par million de lectures)", "",
 f"Un isolat actif en continu qui recharge l'index chaque minute fait {f(mois)} lectures par mois de 30 jours, soit {cout:.4f} USD".replace(".", ",") + ". L'index est rentable dès qu'un isolat évite plus d'une lecture vide par période de rechargement.", ""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(src.name, "témoins", "conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)); sys.exit(1 if echecs else 0)
