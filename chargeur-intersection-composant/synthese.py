#!/usr/bin/env python3
"""Synthèse du banc chargeur-intersection-composant : imprime RESULTATS.md depuis brut/serie-*.json."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.json"))[-1]
d = json.load(open(src)); P = d["passages"]; N = len(P)
req = lambda x, k: x["requetes"].get(k, 0)
jr = lambda x: x["lu"]["journal"]

def ordre_ok(j):
    return (j[:1] == ["inline"] and "lent" in j and "rapide:lib" in j and "rapide:sans-lib" not in j
            and j.index("lent") < j.index("rapide:lib") and [e for e in j if e.startswith("evt:")] == ["evt:lent.js", "evt:rapide.js"])

def nonce_ok(x):
    j = jr(x)
    return ("nonce" in j and "inline-nonce" in j and 'attribut:""' in j and 'attribut-origine:""' in j
            and [e for e in j if e.startswith("violation:")] == ["violation:sans-nonce.js"] and req(x, "/s/sans-nonce.js") == 0)

CAS = [("`/marge?e=190` : cible à 190 px sous la fenêtre", "`marge-190.js` demandé une fois", lambda p: req(p["/marge?e=190"], "/s/marge-190.js") == 1),
       ("`/marge?e=210` : cible à 210 px sous la fenêtre", "`marge-210.js` jamais demandé", lambda p: req(p["/marge?e=210"], "/s/marge-210.js") == 0),
       ("`/grande` (cible de 20 000 px), avant défilement", "`grande.js` jamais demandé", lambda p: req(p["/grande"], "/s/grande.js") == 0),
       ("`/grande`, après `scrollTo(0, 900)`", "`grande.js` demandé une fois", lambda p: req(p["/grande"]["apres_defilement"], "/s/grande.js") == 1),
       ("`/ordre`", "`inline` d'abord, `lent` avant `rapide:lib`, événements `#c-loaded` de `lent.js` puis `rapide.js`", lambda p: ordre_ok(jr(p["/ordre"]))),
       ("`/nonce` (CSP à nonce en en-tête)", "`nonce.js` et en ligne exécutés, attribut `nonce` vide, seul `sans-nonce.js` refusé et jamais demandé", lambda p: nonce_ok(p["/nonce"])),
       ("`/absente`", "`absente.js` jamais demandé", lambda p: req(p["/absente"], "/s/absente.js") == 0)]
pages = ["/marge?e=190", "/marge?e=210", "/grande", "/ordre", "/nonce", "/absente"]
TEMOINS = [("page servie une fois et chargeur demandé une fois, par cas", all(req(p[c], c) == 1 and req(p[c], "/awp.js") == 1 for p in P for c in pages)),
           ("`/marge` : `scrollY` à 0 à la lecture", all(p[c]["lu"]["scrollY"] == 0 for p in P for c in pages[:2])),
           ("fenêtre de 800 px de haut", all(p[c]["lu"]["hauteur"] == 800 for p in P for c in pages)),
           ("`/nonce` : CSP appliquée (témoin sans nonce refusé)", all("violation:sans-nonce.js" in jr(p["/nonce"]) for p in P))]
L = ["# Résultats : chargeur AwpIntersectionLoader, marge, cible très haute, ordre, nonce, cible absente\n",
     f"Série `{os.path.basename(src)}`, {d['date'][:10]}, {d['navigateur']} (sans affichage), {N} passages, navigateur et profil neufs à chaque passage, "
     f"onglet neuf par cas, fenêtre de 1 280 × 800 (charge au départ : {d.get('charge')}). Chargeur : `awp-intersection-loader.js`, "
     "copie exacte du snippet du wiki (empreinte dans `PROTOCOLE.md`). Protocole : `PROTOCOLE.md`.\n", "## Témoins\n"]
L += [f"- {'OK' if v else 'ÉCHEC'} : {t}" for t, v in TEMOINS]
L += ["", "## Verdicts\n", "| Cas | Attendu | Conforme |", "|---|---|---|"]
L += [f"| {c} | {a} | {sum(bool(f(p)) for p in P)}/{N} |" for c, a, f in CAS]
L += ["", "Journal de la page au premier passage :", "", "```json",
      json.dumps({c: jr(P[0][c]) for c in pages} | {"/grande après défilement": P[0]["/grande"]["apres_defilement"]["lu"]["journal"]}, ensure_ascii=False, indent=1), "```"]
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
