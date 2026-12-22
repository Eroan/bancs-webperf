#!/usr/bin/env python3
"""Extrait une sauvegarde WP Staging (.wpstg, format 2.x) sans WordPress ni l'extension.

Usage : python3 -I extraire-wpstg.py <sauvegarde.wpstg> <dossier de sortie>
        python3 -I extraire-wpstg.py <sauvegarde.wpstg> --lister

Archive chiffrée ou compressée : refusée (code 1). Un seul site (pas de multisite).
Contrôles : entête locale, taille et crc32 de chaque fichier, chemin gardé dans le dossier de sortie.
Code 1 au moindre écart, à un préfixe de chemin inconnu ou si aucun fichier n'est écrit.

Format relevé : une ligne d'index par fichier entre headerStart et headerEnd (métadonnées JSON, dernière
ligne de l'archive) : 72 caractères hexadécimaux puis le chemin préfixé (wpstg_u_ = uploads…).
Octets 0-5 début, 6-9 mtime, 10-13 crc32, 14-18 taille stockée, 19-23 taille réelle (petit-boutiste).
"""
import json
import os
import struct
import sys
import zlib

PREFIXES = {
    "wpstg_p_": "wp-content/plugins/", "wpstg_t_": "wp-content/themes/", "wpstg_u_": "wp-content/uploads/",
    "wpstg_m_": "wp-content/mu-plugins/", "wpstg_l_": "wp-content/languages/", "wpstg_c_": "wp-content/",
    "wpstg_a_": "",
}

if len(sys.argv) != 3:
    sys.exit(__doc__)
source = sys.argv[1]
lister = sys.argv[2] == "--lister"
sortie = None if lister else os.path.abspath(sys.argv[2])

with open(source, "rb") as f:
    taille = os.path.getsize(source)
    f.seek(max(0, taille - 8_000_000))
    try:
        meta = json.loads([l for l in f.read().split(b"\n") if l.strip()][-1])["networks"]["1"]["blogs"]["1"]
    except (ValueError, KeyError, IndexError, TypeError):
        sys.exit("ÉCHEC : métadonnées illisibles en fin d'archive (tronquée, multisite ou autre format)")
    if meta.get("isEncrypted") or meta.get("isZlibCompressed"):
        sys.exit("ÉCHEC : sauvegarde chiffrée ou compressée, non gérée")
    f.seek(meta["headerStart"])
    index = [l for l in f.read(meta["headerEnd"] - meta["headerStart"]).split(b"\n") if l.strip()]
    ecrits = erreurs = octets = 0
    for ligne in index:
        b = bytes.fromhex(ligne[:72].decode())
        chemin = ligne[72:].decode("utf-8")
        debut = int.from_bytes(b[0:6], "little")
        mtime, crc = struct.unpack("<II", b[6:14])
        stockee, reelle = int.from_bytes(b[14:19], "little"), int.from_bytes(b[19:24], "little")
        if chemin[:8] not in PREFIXES:
            print("PRÉFIXE INCONNU", chemin); erreurs += 1; continue
        rel = PREFIXES[chemin[:8]] + chemin[8:]
        if lister:
            print(reelle, rel); continue
        f.seek(debut)
        if f.readline().rstrip(b"\n")[12:] != ligne[12:]:
            print("ENTÊTE LOCALE DIFFÉRENTE", rel); erreurs += 1; continue
        donnees = f.read(stockee)
        if stockee != reelle or len(donnees) != reelle or (reelle and zlib.crc32(donnees) != crc):
            print("TAILLE OU CRC", rel); erreurs += 1; continue
        cible = os.path.normpath(os.path.join(sortie, rel))
        if not cible.startswith(sortie + os.sep):
            print("CHEMIN HORS DOSSIER", rel); erreurs += 1; continue
        os.makedirs(os.path.dirname(cible), exist_ok=True)
        with open(cible, "wb") as o:
            o.write(donnees)
        os.utime(cible, (mtime, mtime))
        ecrits += 1; octets += reelle
print(f"entrées {len(index)} ; écrites {ecrits} ; octets {octets} ; erreurs {erreurs}", file=sys.stderr)
sys.exit(1 if erreurs or (not lister and not ecrits) else 0)
