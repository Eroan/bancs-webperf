#!/usr/bin/env python3
"""Assemble l'export de base d'une archive Duplicator 5.x en un seul fichier SQL.

Usage : python3 -I assembler-sql-duplicator.py <…/dup-installer/dup_descriptors_*> <sortie.sql>

Contrôle : pour chaque table, lignes du dump = lignes exportées déclarées dans archive.txt.
Code 1 au moindre écart, à une table sans dump ou sans CREATE TABLE.
"""
import glob
import gzip
import json
import os
import re
import sys

if len(sys.argv) != 3:
    sys.exit(__doc__)
source, sortie = sys.argv[1:]
with open(os.path.join(source, "archive.txt"), encoding="utf-8") as f:
    tables = {t: int(v["insertedRows"]) for t, v in json.load(f)["dbInfo"]["tablesList"].items()}
with gzip.open(os.path.join(source, "db_dumps", "schema.sql.gz"), "rb") as f:
    schema = f.read()
creees = set(re.findall(rb"CREATE TABLE (?:IF NOT EXISTS )?`([^`]+)`", schema))
erreurs = 0
with open(sortie, "wb") as w:
    w.write(b"SET NAMES utf8mb4;\nSET FOREIGN_KEY_CHECKS=0;\n" + schema + b"\n")
    for t in sorted(tables):
        dumps = glob.glob(os.path.join(glob.escape(source), "db_dumps", glob.escape(t) + "-h*.sql.gz"))
        if t.encode() not in creees or len(dumps) != 1:
            print("SANS CREATE OU SANS DUMP", t); erreurs += 1; continue
        lignes = 0
        with gzip.open(dumps[0], "rb") as g:
            for ligne in g:
                lignes += ligne.startswith(b"(")
                w.write(ligne)
        w.write(b"\n")
        if lignes != tables[t]:
            print(f"ÉCART {t} : {lignes} lignes, {tables[t]} attendues"); erreurs += 1
print(f"tables {len(tables)} ; lignes {sum(tables.values())} ; erreurs {erreurs}", file=sys.stderr)
sys.exit(1 if erreurs or not tables else 0)
