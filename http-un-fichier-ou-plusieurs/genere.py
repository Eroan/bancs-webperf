#!/usr/bin/env python3
"""Même code en 1, 6, 25, 100 et 300 modules ; CSS et JS réels (Bootstrap), découpés à taille égale en règles ou blocs complets."""
import random, sys, gzip
from pathlib import Path
W = Path(sys.argv[1]); random.seed(7); mots = [w.strip() for w in open('/usr/share/dict/words') if 4 < len(w) < 10][:40000]
def bloc(i):
    a, b, c = random.sample(mots, 3); return f"/*{a}*/window.__m=(window.__m||0)+1;(function(){{var {a}_{i}=function(e){{return e&&e.{b}?e.{b}.{c}({random.randint(10,99999)}):document.querySelector('.{b}-{c}')}};window.__r=[{a}_{i},'{c} {b} {random.random():.6f}']}})();\n"
B = [bloc(i) for i in range(1800)]; tot = ''.join(B)
for n in (1, 6, 25, 100, 300):
    k = len(B) // n; T = ''
    for j in range(n):
        (W/f"{n}-{j}.js").write_text(''.join(B[j*k:(j+1)*k])); T += f'<script defer src="{n}-{j}.js"></script>'
    (W/f"p{n}.html").write_text(f'<!doctype html><meta charset="utf-8"><title>{n}</title><link rel="icon" href="data:,">{T}<body><p>Banc {n}</p>')
print(len(tot), len(gzip.compress(tot.encode(), 6)), {n: sum(len(gzip.compress((W/f"{n}-{j}.js").read_bytes(), 6)) for j in range(n)) for n in (1, 6, 25, 100, 300)})
