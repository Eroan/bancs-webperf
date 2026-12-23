#!/usr/bin/env python3
"""brut/* -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, sys
from pathlib import Path
I = Path(__file__).parent; B = I/"brut"; J = [json.loads(l) for l in (I/"brut/mesures.jsonl").read_text().splitlines()]; ech = []
P = [l.split("\t", 1) for l in (I/"brut/panne.tsv").read_text().splitlines() if "\t" in l]; d = (I/"brut/defauts.txt").read_text().split("\n")
g = lambda v: (f"{v:.2f}" if v < 10 else f"{v:.0f}").replace(".", ",")
N = {"aucune": "aucune (`--save ''`)", "bgsave": "un instantané (`BGSAVE`) pendant la mesure", "aof-everysec": "AOF, `appendfsync everysec`", "aof-always": "AOF, `appendfsync always`"}
if len(J) != 8: ech.append(f"{len(J)} cas")
for j in J:
    if j["cles"] != j["taille"] or j["dernier"] != "ok": ech.append(f"{j['cas']} {j['taille']} : {j['cles']} clés, {j['dernier']}")
    if (j["aof"] == 1) != j["cas"].startswith("aof"): ech.append(f"{j['cas']} : AOF {j['aof']}")
p = dict(P)
if p.get("rdb_last_bgsave_status") != "err": ech.append("la panne n'a pas eu lieu")
if "branché : 1" not in p.get("titre lu avant", ""): ech.append("Redis non branché dans WordPress avant la panne")
L = ["# Résultats : persistance de Redis pour un cache", "", f"Série du 2026-12-23, Redis {J[0]['version']}, valeurs de 4 Ko non compressibles, un lecteur-écrivain pendant 8 s, données sur le volume Docker du poste.", "", "Témoins : " + ("conformes (nombre de clés, mode actif, instantané réussi dans la série et échoué dans l'essai de panne)." if not ech else "EN ÉCHEC : " + " ; ".join(ech)), "", "Réglages par défaut sans fichier de configuration : " + ", ".join(f"`{a} {b}`" for a, b in zip(d[0::2], d[1::2])) + ".", "", "## Latence des commandes (ms)", "", "| Données | Persistance | `GET` médiane | `GET` 99 % | `SET` médiane | `SET` 99 % | Dernier `fork` | Mémoire recopiée |", "|---|---|---|---|---|---|---|---|"]
for j in J: L.append(f"| {j['ram_mo']} Mo | {N[j['cas']]} | {g(j['lecture'][0])} | {g(j['lecture'][1])} | {g(j['ecriture'][0])} | {g(j['ecriture'][1])} | " + (g(j["fork_ms"]) if j["fork_ms"] else "aucun") + f" | {j['cow_mo']} Mo |")
L += ["", "Les maxima isolés (jusqu'à 230 ms) apparaissent dans plusieurs modes et viennent aussi de la machine virtuelle Docker : ils ne sont pas attribués.", "", "## Instantané impossible (disque plein), réglage par défaut", "", "| Relevé | Valeur |", "|---|---|"] + [f"| {a} | {b.strip()} |" for a, b in P]
Q = [l.split("\t") for l in (B/"panne-spinupwp.tsv").read_text().splitlines()]; Z = [l.split("\t") for l in (B/"redemarrage.tsv").read_text().splitlines()]
if [z[1] for z in Z] != ["ancien", "ancien", "vide"]: ech.append("redémarrage : " + str(Z))
L += ["", "## Même panne avec le drop-in de SpinupWP", "", "| Relevé | Valeur |", "|---|---|"] + [f"| {a} | {b} |" for a, b in Q] + ["", "## Persistance coupée, puis redémarrage", "", "Valeur « ancien » enregistrée sur disque, persistance coupée, valeur changée en « nouveau », Redis redémarré.", "", "| Réglage | Valeur relue | Persistance après redémarrage |", "|---|---|---|"] + [f"| {a} | {b} | {c} |" for a, b, c in Z]
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
