#!/usr/bin/env python3
"""brut/* -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import collections, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; B = I/"brut"; ech = []; G = collections.defaultdict(list); us = lambda v: f"{round(v*1000):,}".replace(",", " ")
for l in (B/"mesures.tsv").read_text().splitlines():
    v, f, c, t, r, k, x = l.split("\t")
    if not t or k != "0" or x != "0": ech.append(l.replace("\t", " ")); continue
    G[(v, f, int(c))].append((float(t), float(r)))
N = [("u", "socket Unix"), ("t", "TCP, 127.0.0.1"), ("uk", "socket Unix, connexions gardées"), ("tk", "TCP, connexions gardées"), ("statique", "témoin : fichier statique")]
L = ["# Résultats : nginx vers PHP-FPM, socket Unix ou TCP local", "", "Série du 2026-12-23. " + " ; ".join((B/"versions.txt").read_text().split("\n")[:2]) + ", même conteneur.", "", "", "## Durée d'une requête HTTP complète, une à la fois (µs, médiane et étendue de cinq passages)", "", "| Voie | Réponse de 2 octets | Réponse de 100 Ko |", "|---|---|---|"]
def c(v, f, n, i, u):
    r = [x[i] for x in G[(v, f, n)]]; return f"{u(st.median(r))} ({u(min(r))} à {u(max(r))})" if r else "sans objet"
for v, n in N: L.append(f"| {n} | {c(v,'p',1,0,us)} | {c(v,'g',1,0,us)} |")
e = lambda v: f"{round(v):,}".replace(",", " ")
L += ["", "## Débit à 32 requêtes simultanées, huit processus PHP (requêtes par seconde)", "", "| Voie | Réponse de 2 octets | Réponse de 100 Ko |", "|---|---|---|"]
for v, n in N: L.append(f"| {n} | {c(v,'p',32,1,e)} | {c(v,'g',32,1,e)} |")
M = collections.defaultdict(list)
for l in (B/"immobilise.tsv").read_text().splitlines(): v, k, t = l.split("\t"); M[v].append((k, float(t)))
L += ["", "## Douze requêtes après une rafale, huit processus PHP, 4 processus nginx (trois rafales)", "", "| Réglage | Requêtes servies en moins de 100 ms | Codes | La plus longue (s) |", "|---|---|---|---|"]
for v, n in (("f0", "sans connexion gardée"), ("f", "`keepalive 8` et `fastcgi_keep_conn on`")):
    r = M[v]; k = collections.Counter(x[0] for x in r); L.append(f"| {n} | {sum(x[0] == '200' and x[1] < .1 for x in r)} sur {len(r)} | {', '.join(f'{a} : {b}' for a, b in sorted(k.items()))} | {max(x[1] for x in r):.1f} |".replace(".", ","))
if any(x[0] != "200" for x in M["f0"]): ech.append("rafale sans connexion gardée en échec")
L += ["", "## File pleine (`listen.backlog = 4`, un processus occupé une seconde par requête, 40 requêtes ensemble)", "", "```", (B/"debordement.txt").read_text().strip(), "```"]
L[4] = "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech[:6])) + "\n"
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
