# Résultats : `rsync --chmod`, openrsync de macOS contre rsync de Debian

macOS 27.2.1 : `openrsync: protocol version 29`. Debian 13 : `rsync  version 3.5.0  protocol version 32`. Source : fichier en 600, dossier en 700.

| Options | `--chmod=` | macOS : sortie | macOS : fichier / dossier | Debian : sortie | Debian : fichier / dossier |
|---|---|---|---|---|---|
| `-rt` | `aucun` | 0 | 600 / 700 | 0 | 600 / 700 |
| `-rt` | `D755,F644` | 1 (rsync: --chmod=D755,F644: invalid argument) | absent / absent | 0 | 644 / 755 |
| `-rt` | `755` | 1 (rsync: --chmod=755: invalid argument) | absent / absent | 0 | 755 / 755 |
| `-rt` | `Du=rwx,Dgo=rx,Fu=rw,Fgo=r` | 0 | 600 / 700 | 0 | 644 / 755 |
| `-rt` | `u=rwX,go=rX` | 0 | 600 / 700 | 0 | 644 / 755 |
| `-rt` | `go+r` | 0 | 600 / 700 | 0 | 644 / 744 |
| `-a` | `aucun` | 0 | 600 / 700 | 0 | 600 / 700 |
| `-a` | `D755,F644` | 1 (rsync: --chmod=D755,F644: invalid argument) | absent / absent | 0 | 644 / 755 |
| `-a` | `755` | 1 (rsync: --chmod=755: invalid argument) | absent / absent | 0 | 755 / 755 |
| `-a` | `Du=rwx,Dgo=rx,Fu=rw,Fgo=r` | 0 | 600 / 700 | 0 | 644 / 755 |
| `-a` | `u=rwX,go=rX` | 0 | 600 / 700 | 0 | 644 / 755 |
| `-a` | `go+r` | 0 | 600 / 700 | 0 | 644 / 744 |
