#!/usr/bin/env python3
"""Convertit l'export SQL d'une sauvegarde WP Staging (*.wpstgdb.sql) en SQL que mysql ou mariadb importe.

Usage : python3 -I convertir-sql-wpstg.py <export.wpstgdb.sql> <sortie.sql> <préfixe des tables>

{WPSTG_TMP_PREFIX} et {WPSTG_FINAL_PREFIX} deviennent le préfixe donné, '{WPSTG_NULL}' devient NULL,
'{WPSTG_BINARY}<hex>' devient X'<hex>'. Code 1 s'il reste un marqueur ou si aucune table n'est créée.
"""
import re
import sys

if len(sys.argv) != 4:
    sys.exit(__doc__)
source, sortie, prefixe = sys.argv[1:]
with open(source, encoding="utf-8", errors="surrogateescape", newline="") as f:
    sql = f.read()
VALEUR = r"(?<=[(,])'%s'(?=[,)])"
sql, nuls = re.subn(VALEUR % r"\{WPSTG_NULL\}", "NULL", sql)
sql, binaires = re.subn(VALEUR % r"\{WPSTG_BINARY\}([0-9A-Fa-f]*)", lambda m: "X'" + m.group(1) + "'", sql)
sql = sql.replace("{WPSTG_TMP_PREFIX}", prefixe).replace("{WPSTG_FINAL_PREFIX}", prefixe)
restants = re.findall(r"\{WPSTG_[A-Z_]+\}", sql)
tables = len(re.findall(r"^CREATE TABLE ", sql, re.M))
with open(sortie, "w", encoding="utf-8", errors="surrogateescape", newline="") as f:
    f.write("SET NAMES utf8mb4;\nSET FOREIGN_KEY_CHECKS=0;\nSET SESSION sql_mode='';\n" + sql
            + "\nSET FOREIGN_KEY_CHECKS=1;\n")
for m in sorted(set(restants)):
    i = sql.index(m); print("MARQUEUR RESTANT", repr(sql[max(0, i - 60):i + 60]))
print(f"tables {tables} ; NULL {nuls} ; binaires {binaires} ; marqueurs restants {len(restants)}", file=sys.stderr)
sys.exit(1 if restants or not tables else 0)
