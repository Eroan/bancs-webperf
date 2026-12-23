#!/usr/bin/env python3
"""brut/mesures.tsv -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import collections, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; G = collections.defaultdict(list); ech = []
for l in (I/"brut/mesures.tsv").read_text().splitlines():
    c = l.split("\t"); G[(c[0], c[1])].append(c[2:])
f = lambda v: f"{round(st.median(v))} ({round(min(v))} à {round(max(v))})"
S = [("nginx-fpm", "nginx et PHP-FPM"), ("mod_php", "Apache, mod_php"), ("litespeed", "OpenLiteSpeed, lsphp")]
M = [("rien", "aucun travail (témoin)"), ("direct", "travail en fin de script"), ("arret", "`register_shutdown_function()`"), ("flush", "`flush()` puis travail"), ("accel", "`X-Accel-Buffering: no`, `flush()`, travail"), ("longueur", "`Content-Length`, `flush()`, travail"), ("finish", "`fastcgi_finish_request()` ou `litespeed_finish_request()`"), ("finish-echo", "même chose, puis `echo` et `flush()`"), ("finish-ignore", "même chose, `ignore_user_abort(true)` avant"), ("finish-tampon", "même chose, `echo` pris dans un tampon jeté")]
L = ["# Résultats : travail de 500 ms après l'envoi de la page", "", "Série du 2026-12-23. " + " ; ".join((I/"brut/versions.txt").read_text().split("\n")).strip(" ;"), "", ""]
for s, n in S:
    if (s, "rien") not in G: continue
    L += [f"## {n}", "", "| Méthode | Premier octet (ms) | Fin de la réponse (ms) | Page reçue | Travail allé au bout |", "|---|---|---|---|---|"]
    for m, t in M:
        r = G[(s, m)]; etats = "/".join(sorted({x[4] for x in r})); fait = sum(x[5] == "oui" for x in r)
        L.append(f"| {t} | {f([float(x[0])*1000 for x in r])} | {f([float(x[1])*1000 for x in r])} | {etats} | {'sans objet' if m == 'rien' else f'{fait} sur {len(r)}'} |")
    t = st.median([float(x[1])*1000 for x in G[(s, "rien")]])
    if t > 60: ech.append(f"{n} : témoin à {t:.0f} ms")
    if any(x[3] != "200" for m, _ in M for x in G[(s, m)]): ech.append(f"{n} : code HTTP")
    L.append("")
sat = [float(x[1])*1000 for x in G[("nginx-fpm", "saturation")]]; lots = [sorted(sat[i:i+10]) for i in range(0, len(sat), 10)]
L += ["## Dix requêtes ensemble, cinq processus, `fastcgi_finish_request()` avant le travail", "", f"Cinq plus rapides : {f([v for l in lots for v in l[:5]])} ms ; cinq plus lentes : {f([v for l in lots for v in l[5:]])} ms.", "",
      "## Requête suivante du même visiteur pendant le travail", "", f"Session laissée ouverte : {f([float(x[1])*1000 for x in G[('nginx-fpm','session-ouverte')]])} ms ; refermée par `session_write_close()` : {f([float(x[1])*1000 for x in G[('nginx-fpm','session-ferme')]])} ms.", ""]
L[3] = "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech)); 
(I/"RESULTATS.md").write_text("\n".join(L)); print("\n".join(L)); sys.exit(bool(ech))
