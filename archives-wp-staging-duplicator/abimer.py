#!/usr/bin/env python3
"""abimer.py <archive.wpstg|archive.daf> <dossier> : copies abîmées, chacune avec sa sortie attendue (code 1)."""
import json, os, sys
s, d = sys.argv[1:]; o = open(s, "rb").read(); e = os.path.splitext(s)[1]
def ecrire(n, b): open(os.path.join(d, n + e), "wb").write(b)
i = o.index(b"accent, apostrophe courbe") if e == ".wpstg" else o.index(b"<SS>", o.index(b"binaire-3mo.pdf</RP>")) + 5000
ecrire("octet-change", o[:i] + bytes([o[i] ^ 1]) + o[i + 1:])
ecrire("tronquee", o[: len(o) // 2])
if e == ".wpstg":
    ecrire("prefixe-inconnu", o.replace(b"wpstg_u_un-octet.bin", b"wpstg_z_un-octet.bin"))
    ecrire("chemin-remontant", o.replace(b"wpstg_a_dossier-racine/note.txt", b"wpstg_a_../../racine/note12.txt"))
    for cle in ("isEncrypted", "isZlibCompressed"):
        l = o.rstrip(b"\n").rfind(b"\n") + 1; m = json.loads(o[l:])
        m["networks"]["1"]["blogs"]["1"][cle] = True; ecrire(cle, o[:l] + json.dumps(m).encode() + b"\n")
else:
    ecrire("chemin-remontant", o.replace(b"<RP>dossier-racine/note.txt</RP>", b"<RP>../../racine/note123.txt</RP>"))
