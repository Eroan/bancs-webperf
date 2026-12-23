#!/usr/bin/env python3
"""brut/*.jsonl -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; ech = []; m = lambda v: round(st.median(v))
N = [("iw10", "10 segments"), ("iw20", "20 segments"), ("iw30", "30 segments"), ("iw10b4", "10 segments, `ssl_buffer_size 4k`"), ("etroit10", "10 segments, 5 Mbit/s et file de 20 paquets"), ("etroit30", "30 segments, 5 Mbit/s et file de 20 paquets")]
D = {k: [json.loads(l) for l in (I/f"brut/{k}.jsonl").read_text().splitlines()] for k, _ in N}; T = sorted({x["ko"] for x in D["iw10"]})
n = lambda v: f"{v:,}".replace(",", " ")
L = ["# Résultats : fenêtre TCP initiale", "", f"Série du 2026-12-23, nginx 1.30.9, TLS 1.3, aller-retour de 100 ms. {(I/'brut/noyau.txt').read_text().strip()}.", "", "", "## Octets cumulés reçus, réponse de 300 Ko, par aller-retour après l'envoi de la requête (médianes)", "", "| Fenêtre | 1er (avant 150 ms) | 2e (avant 250 ms) | 3e (avant 350 ms) | 4e (avant 450 ms) |", "|---|---|---|---|---|"]
for k, nom in N[:4]:
    r = [x["pas"] for x in D[k] if x["ko"] == 300]; L.append(f"| {nom} | " + " | ".join(n(m([max([o for t, o in p if t < s] or [0]) for p in r])) for s in (150, 250, 350, 450)) + " |")
L += ["", "## Fin de la réponse selon sa taille (ms, médianes)", "", "| Fenêtre | " + " | ".join(f"{t} Ko" for t in T) + " |", "|---|" + "---|" * len(T)]
for k, nom in N:
    L.append(f"| {nom} | " + " | ".join(str(m([x["fin"] for x in D[k] if x["ko"] == t])) for t in T) + " |")
    if not all(x["complet"] for x in D[k]): ech.append(f"{k} : réponse incomplète")
    p = m([x["premier"] for x in D[k] if x["ko"] <= 10])
    if not 95 < p < 130: ech.append(f"{k} : premier octet à {p} ms")
L += ["", "## Premier octet déchiffré par le client selon la taille de la réponse (ms, médianes)", "", "| Réglage | " + " | ".join(f"{t} Ko" for t in T[:6]) + " |", "|---|" + "---|" * 6]
for k, nom in N[:4]: L.append(f"| {nom} | " + " | ".join(str(m([x["premier"] for x in D[k] if x["ko"] == t])) for t in T[:6]) + " |")
J = lambda f: [json.loads(l) for l in (I/f"brut/{f}.jsonl").read_text().splitlines()]
L += ["", "## Plus grosse réponse complète au premier aller-retour (corps, pas de 250 octets)", "", "| Réglage | Octets |", "|---|---|"]
for k, nom in (("iw10", "10 segments, `ssl_buffer_size 16k`"), ("iw10b4", "10 segments, `ssl_buffer_size 4k`"), ("iw10tk", "10 segments, 4k, `ssl_session_tickets off`"), ("iw20", "20 segments, 16k")):
    s = J(f"seuil-{k}"); ok = [x["octets"] for x in s if x["fin"] < 150]; v = max(ok) if ok else 0; L.append(f"| {nom} | {n(v) if v < 14500 else 'plus de 14 500'} |")
L += ["", "## Réponse de 60 Ko sur une connexion déjà chaude (300 Ko reçus avant)", "", "| `tcp_slow_start_after_idle` | Aussitôt (ms) | Après 1 s d'inactivité (ms) |", "|---|---|---|"]
for k, nom in (("iw10", "1 (usine)"), ("iw10ac", "0")): s = J(f"inactif-{k}"); L.append(f"| {nom} | {m([x['fin'] for x in s if not x['pause']])} | {m([x['fin'] for x in s if x['pause']])} |")
X = {}
for l in (I/"brut/paquets.txt").read_text().splitlines():
    u, tt, o = l.split(); X.setdefault((u, int(tt)), []).append(int(o))
L += ["", "## Paquets utiles envoyés par nginx, réponse de 20 Ko, fenêtre de 10 (`tcpdump` côté client)", "", "| Protocole | Instant (ms) | Segments | Octets | Détail |", "|---|---|---|---|---|"]
for (u, tt), v in X.items(): L.append(f"| {u} | {tt} | {len(v)} | {n(sum(v))} | {', '.join(map(str, v))} |")
if not X: ech.append("aucun paquet relevé")
L[4] = "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech)) + "\n"
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
