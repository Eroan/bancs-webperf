#!/usr/bin/env python3
"""brut/*.tsv -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import collections, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; ech = []; n = lambda v: f"{v:,}".replace(",", " ")
L = ["# Résultats : cookies trop lourds", "", "Série du 2026-12-23, serveurs aux réglages d'usine sauf mention.", "", "", "## Plus long en-tête `Cookie` accepté (un seul en-tête, valeur après `Cookie: `)", "", "| Serveur | Taille acceptée (octets) | Code au-dessus | Début du corps |", "|---|---|---|---|"]
for l in (I/"brut/limites.tsv").read_text().splitlines():
    c = (l.split("\t") + ["", "", ""])[:4]
    if "TEMOIN" in l: ech.append(l)
    L.append(f"| {c[0]} | {n(int(c[1])) if c[1].isdigit() else c[1]} | {c[2]} | {c[3].strip().replace('|', '/')} |")
G = collections.defaultdict(list)
for l in (I/"brut/poids.tsv").read_text().splitlines():
    p, v, t, o, ms, code = l.split("\t"); G[(v, int(t))].append((int(o), int(ms)))
    if code.strip() != "200": ech.append(l)
L += ["", "## Dix requêtes sur une connexion, montant à 1 Mbit/s, aller-retour ajouté de 100 ms (médianes de trois passages)", "", "| Cookie | HTTP/1.1, octets envoyés | HTTP/1.1, durée (ms) | HTTP/2, octets envoyés | HTTP/2, durée (ms) |", "|---|---|---|---|---|"]
for t in (0, 1024, 4096, 8192):
    a, b = G[("http1.1", t)], G[("http2", t)]; m = lambda x, i: n(round(st.median(q[i] for q in x)))
    L.append(f"| {'aucun' if not t else n(t) + ' octets'} | {m(a,0)} | {m(a,1)} | {m(b,0)} | {m(b,1)} |")
L += ["", "## Dix requêtes en HTTP/2 : cookie en un seul champ, ou un champ par cookie (client Node, octets écrits)", "", "| Cookies | Envoi | Première requête | Deuxième requête | Total des dix |", "|---|---|---|---|---|"]
for l in (I/"brut/morceaux.tsv").read_text().splitlines():
    c = l.split("\t"); L.append(f"| {c[0]} | {c[1]} | {n(int(c[2]))} | {n(int(c[3]))} | {n(int(c[4]))} |")
    if c[5] != "200": ech.append(l)
L += ["", "## Chrome réel, dix `fetch()` successifs : octets de requête comptés par nginx (`$request_length`)", "", "| Cookies | HTTP/1.1, dix requêtes | HTTP/2, première | HTTP/2, dernière | HTTP/2, dix requêtes |", "|---|---|---|---|---|"]
J = collections.defaultdict(list)
for l in (I/"brut/navigateur-journal.txt").read_text().splitlines():
    u, pr, o, c = l.split("|"); J[(u.split("m=")[1].split("&")[0], pr)].append(int(o))
    if c != "200": ech.append(l)
for k in ("0x0", "4x512", "8x512", "1x2048", "1x4000", "2x4000"):
    a, b = J[(k, "HTTP/1.1")], J[(k, "HTTP/2.0")]; x, y = k.split("x")
    if len(a) != 10 or len(b) != 10: ech.append(f"Chrome {k} : {len(a)} et {len(b)} requêtes")
    L.append(f"| {'aucun' if x == '0' else f'{x} de {n(int(y))} octets'} | {n(sum(a))} | {n(b[0])} | {n(b[-1])} | {n(sum(b))} |")
N = (I/"brut/navigateur.tsv").read_text().splitlines()
L += ["", f"## Total de cookies refusé par nginx 1.30.9 d'usine, {N[0][2:]}, cookies de 2 047 octets", "", "| Protocole | Cookies acceptés | Longueur de `document.cookie` acceptée | Au-dessus |", "|---|---|---|---|"]
for l in N[1:]: c = l.split("\t"); L.append(f"| {c[1]} | {c[2]} | {n(int(c[3]))} | {c[4]} |")
L[4] = ("Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech[:5]))) + "\n"
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
