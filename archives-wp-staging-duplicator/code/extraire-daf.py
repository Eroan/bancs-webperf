#!/usr/bin/env python3
"""Extrait une archive Duplicator au format DupArchive (.daf) sans WordPress ni l'installeur.

Usage : python3 -I extraire-daf.py <archive.daf> <dossier de sortie>
        python3 -I extraire-daf.py <archive.daf> --lister

Lit aussi la zone de l'installeur, qui porte l'export de la base (dup-installer/). Archive chiffrée : non gérée.
Contrôles : taille et crc32 de chaque bloc puis de chaque fichier (au-delà de 100 Mo, blocs seulement), chemin gardé dans le dossier de sortie.
Code 1 au moindre écart, à une balise inconnue ou si aucun fichier n'est écrit.

Format relevé : <A>…</A>, puis <D>…</D> par dossier et <F>…</F> par fichier, suivi de blocs
<G><OS>taille d'origine</OS><SS>taille stockée</SS><HA>crc32</HA></G> et de leurs octets. Le premier octet
de <X> dans <F> vaut 01 quand les blocs sont compressés (deflate brut).
"""
import os
import re
import sys
import zlib

if len(sys.argv) != 3:
    sys.exit(__doc__)
lister = sys.argv[2] == "--lister"
sortie = None if lister else os.path.abspath(sys.argv[2])
f = open(sys.argv[1], "rb")


def balise(nom):
    """Lit jusqu'à la balise fermante comprise et laisse le curseur juste après."""
    fin, tampon = b"</" + nom + b">", b""
    while fin not in tampon:
        morceau = f.read(256)
        if not morceau:
            raise SystemExit("ÉCHEC : fin de fichier inattendue")
        tampon += morceau
    n = tampon.index(fin) + len(fin)
    f.seek(n - len(tampon), os.SEEK_CUR)
    return tampon[:n]


def champ(texte, nom):
    m = re.search(b"<" + nom + b">(.*?)</" + nom + b">", texte, re.S)
    if not m:
        raise SystemExit("ÉCHEC : champ %s absent" % nom.decode())
    return m.group(1)


def cible(rel):
    c = os.path.normpath(os.path.join(sortie, rel))
    return c if c.startswith(sortie + os.sep) else None


version = champ(balise(b"A"), b"V").decode()
fichiers = octets = erreurs = 0
while True:
    genre = f.read(3)
    if not genre:
        break
    f.seek(-len(genre), os.SEEK_CUR)
    if genre == b"<D>":
        rel = champ(balise(b"D"), b"RP").decode("utf-8")
        if not lister and cible(rel):
            os.makedirs(cible(rel), exist_ok=True)
        continue
    if genre != b"<F>":
        print("BALISE INCONNUE à l'octet", f.tell()); erreurs += 1; break
    e = balise(b"F")
    taille, mtime = int(champ(e, b"FS")), int(champ(e, b"MT"))
    rel, compresse = champ(e, b"RP").decode("utf-8"), champ(e, b"X")[:1] == b"\x01"
    recu = crc = 0
    blocs, sain = [], True
    while recu < taille:
        g = balise(b"G")
        brut = f.read(int(champ(g, b"SS")))
        try:
            brut = zlib.decompress(brut, -15) if compresse else brut
        except zlib.error:
            brut = b""
        if len(brut) != int(champ(g, b"OS")) or format(zlib.crc32(brut), "08x") != champ(g, b"HA").decode():
            sain = False
        crc = zlib.crc32(brut, crc)
        recu += int(champ(g, b"OS"))
        blocs.append(b"" if lister else brut)
    attendu = champ(e, b"HA").decode()
    sans_empreinte = attendu == "0" * 32  # au-delà de 100 Mo, Duplicator n'écrit que le crc32 des blocs
    if not sain or recu != taille or (taille and not sans_empreinte and format(crc, "08x") != attendu):
        print("TAILLE OU CRC", rel); erreurs += 1; continue
    if rel == "__dup__archive__index.json":
        continue
    fichiers += 1; octets += taille
    if lister:
        print(taille, rel); continue
    c = cible(rel)
    if not c:
        print("CHEMIN HORS DOSSIER", rel); erreurs += 1; continue
    os.makedirs(os.path.dirname(c), exist_ok=True)
    with open(c, "wb") as o:
        o.writelines(blocs)
    os.utime(c, (mtime, mtime))
print(f"DupArchive {version} ; fichiers {fichiers} ; octets {octets} ; erreurs {erreurs}", file=sys.stderr)
sys.exit(1 if erreurs or not fichiers else 0)
