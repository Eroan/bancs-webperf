#!/usr/bin/env python3
"""Synthèse du banc uptime-kuma-alertes : imprime RESULTATS.md depuis brut/serie-*/ (journaux JSON par ligne)."""
import glob, json, os, sys
serie = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*"))[-1]
lire = lambda f: [json.loads(l) for l in open(f)] if os.path.exists(f) else []
S = json.load(open(f"{serie}/serie.json"))
PH = ["ok", "tronque", "ok2", "push-down", "erreur", "ok3"]
M = ["M1 mot-cle fin de document", "M2 code HTTP seul", "M3 mot-cle en tete", "M4 push"]
passages = []
for p in sorted(glob.glob(f"{serie}/passage-*-scenario.jsonl")):
    b = p[:-len("-scenario.jsonl")]
    sc, al, ac = lire(p), lire(b + "-alertes.jsonl"), lire(b + "-acces.jsonl")
    debut = {e["phase"]: e["t"] for e in sc if "phase" in e}
    pushes = [e["t"] for e in sc if "push" in e]
    bornes = [(ph, debut[ph], debut[PH[i + 1]] if i + 1 < len(PH) else debut["fin"] + 30) for i, ph in enumerate(PH)]
    def dans(t): return next((ph for ph, a, z in bornes if a <= t < z), None)
    ev = [{**a, "phase": dans(a["t"]), "delai": round(a["t"] - debut[dans(a["t"])]) if dans(a["t"]) else None,
           "apres_push": round(a["t"] - max([x for x in pushes if x <= a["t"]] or [a["t"]]))} for a in al]
    acces = {ph: {m: sum(1 for x in ac if a <= x["t"] < z and f"m={m}" in x["chemin"]) for m in "123"} for ph, a, z in bornes}
    passages.append({"nom": os.path.basename(b), "setup": json.load(open(b + "-setup.json")), "ev": ev, "acces": acces})
N = len(passages)
def alertes(P, ph, m, st=None): return [e for e in P["ev"] if e["phase"] == ph and e.get("sonde") == m and (st is None or e["status"] == st)]
def seul(P, ph, m, st): return len(alertes(P, ph, m)) == 1 and len(alertes(P, ph, m, st)) == 1
CAS = [
 ("`ok` : aucune notification", lambda P: not [e for e in P["ev"] if e["phase"] == "ok"]),
 ("`tronque` : M1 en panne, une notification", lambda P: seul(P, "tronque", M[0], 0)),
 ("`tronque` : M2 et M3 muets", lambda P: not alertes(P, "tronque", M[1]) and not alertes(P, "tronque", M[2])),
 ("`tronque` : M4 « No heartbeat » 30 à 35 s après le dernier battement", lambda P: seul(P, "tronque", M[3], 0) and "No heartbeat" in alertes(P, "tronque", M[3])[0]["msg"] and 30 <= alertes(P, "tronque", M[3])[0]["apres_push"] <= 35),
 ("`ok2` : retour de M1 et de M4, M2 et M3 muets", lambda P: seul(P, "ok2", M[0], 1) and seul(P, "ok2", M[3], 1) and not alertes(P, "ok2", M[1]) and not alertes(P, "ok2", M[2])),
 ("`status=down&msg=…` : M4 en panne en moins de 5 s, message repris", lambda P: seul(P, "push-down", M[3], 0) and alertes(P, "push-down", M[3])[0]["delai"] < 5 and "sauvegarde en echec code 1" in alertes(P, "push-down", M[3])[0]["msg"]),
 ("`erreur` (500) : M1, M2 et M3 en panne, une notification chacune", lambda P: all(seul(P, "erreur", m, 0) for m in M[:3])),
 ("`ok3` : retour de M1, M2 et M3, une notification chacune", lambda P: all(seul(P, "ok3", m, 1) for m in M[:3])),
 ("`ok3` : M4 de retour, puis « No heartbeat » 30 à 35 s après le dernier battement", lambda P: [e["status"] for e in alertes(P, "ok3", M[3])] == [1, 0] and "No heartbeat" in alertes(P, "ok3", M[3])[1]["msg"] and 30 <= alertes(P, "ok3", M[3])[1]["apres_push"] <= 35),
]
TEM = [("quatre sondes créées, compte et notification en place", all(P["setup"].get("setup") and P["setup"].get("login") and P["setup"].get("notification") and all(v == "ok" for v in P["setup"]["sondes"].values()) and len(P["setup"]["sondes"]) == 4 for P in passages)),
       ("page demandée par M1, M2 et M3 dans chaque phase", all(all(v >= 1 for v in P["acces"][ph].values()) for P in passages for ph in ["ok", "tronque", "ok2", "erreur", "ok3"]))]
L = ["# Résultats : pannes signalées par Uptime Kuma 2.5.13 (page tronquée, 500, battements)\n",
     f"Série `{os.path.basename(serie)}`, image `{S['image']}` (`{S['empreinte'].split('@')[1]}`), {N} passages, conteneur neuf à chaque passage "
     f"(charge au départ : {S['charge']}). Sondes M1 à M3 à 20 s, 1 nouvelle tentative à 20 s ; M4 Push à 30 s, 0 tentative. Protocole : `PROTOCOLE.md`.\n",
     "## Témoins\n"] + [f"- {'OK' if v else 'ÉCHEC'} : {t}" for t, v in TEM]
L += ["", "## Verdicts\n", "| Cas | Conforme |", "|---|---|"] + [f"| {c} | {sum(bool(f(P)) for P in passages)}/{N} |" for c, f in CAS]
for P in passages:
    L += ["", f"## Notifications reçues, {P['nom']}\n", "| Phase | Sonde | État | Délai depuis le début de la phase (s) | Depuis le dernier battement (s) | Message |", "|---|---|---|---|---|---|"]
    L += [f"| {e['phase']} | {e.get('sonde')} | {'panne' if e['status'] == 0 else 'retour'} | {e['delai']} | {e['apres_push'] if e.get('sonde') == M[3] else ''} | {(e.get('msg') or '').replace('|', '/')[:110]} |" for e in P["ev"]]
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
