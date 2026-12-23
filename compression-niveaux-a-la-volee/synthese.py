#!/usr/bin/env python3
"""brut/mesures.jsonl -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, sys
from pathlib import Path
I = Path(__file__).parent; T, *J = [json.loads(l) for l in (I/"brut/mesures.jsonl").read_text().splitlines()]; D = {(j["f"], j["a"], j["n"]): j for j in J}; ech = [f"{j['f']} {j['a']} {j['n']}" for j in J if not j["ok"]]
F = sorted({j["f"] for j in J}, key=lambda f: -next(j["brut"] for j in J if j["f"] == f)); o = lambda v: f"{v:,.0f}".replace(",", " "); g = lambda v: (f"{v:.2f}" if v < 10 else f"{v:.0f}").replace(".", ",")
if len(F) != 4: ech.append(f"{len(F)} fichiers")
L = ["# Résultats : niveaux de compression gzip, Brotli et Zstandard sur des fichiers web réels", "", f"Série du 2026-12-23, zlib {T['zlib']}, Brotli {T['brotli']}, Zstandard {T['zstd']} (bibliothèques de Node {T['node']}), un cœur, compression en un seul bloc. Temps médian pour un fichier, en ms.", "", "Témoins : " + ("conformes (chaque fichier décompressé à l'identique)." if not ech else "EN ÉCHEC : " + " ; ".join(ech[:4]))]
for f in F:
    b = next(j["brut"] for j in J if j["f"] == f); L += ["", f"## `{f}` ({o(b)} octets)", "", "| Algorithme et niveau | Octets | Part de l'original | Temps (ms) |", "|---|---|---|---|"]
    for a in ("gzip", "brotli", "zstd"):
        for (ff, aa, n), j in D.items():
            if ff == f and aa == a: L.append(f"| {a} {n} | {o(j['octets'])} | {j['octets'] / b * 100:.1f} % | {g(j['ms'])} |".replace(".", ",", 1) if False else f"| {a} {n} | {o(j['octets'])} | " + f"{j['octets'] / b * 100:.1f} %".replace(".", ",") + f" | {g(j['ms'])} |")
S = lambda a, n: (sum(D[f, a, n]["octets"] for f in F), sum(D[f, a, n]["ms"] for f in F)); L += ["", "## Les quatre fichiers ensemble", "", "| Algorithme et niveau | Octets | Écart avec gzip 6 | Temps total (ms) |", "|---|---|---|---|"]; ref = S("gzip", 6)[0]
for a, n in sorted({(j["a"], j["n"]) for j in J}): x, t = S(a, n); L.append(f"| {a} {n} | {o(x)} | " + f"{(x / ref - 1) * 100:+.1f} %".replace(".", ",") + f" | {g(t)} |")
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L[:6] + L[-34:])); sys.exit(bool(ech))
