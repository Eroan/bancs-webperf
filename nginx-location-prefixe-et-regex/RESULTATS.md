# Résultats : 22 décembre 2026, nginx 1.30.6

Statuts relevés (sortie complète : `brut/sortie-2026-12-22.txt`).

| Variante | photo | uploads/wc-logs/a.log | uploads/backup/b.zip | webtoffee_export/c.csv | webtoffee_export/d.pdf | uploads//wc-logs, uploads/%77c-logs | uploads/2026/s.php |
|---|---|---|---|---|---|---|---|
| A. refus en regex seul | 200 | 403 | 403 | 403 | 403 | 403 | 200 |
| B. refus puis blocs 404 | 200 | **200** | **200** | 403 | 403 | **200** | 200 |
| C. blocs 404 puis refus | 200 | **200** | **200** | 403 | **200** | **200** | 200 |
| D. préfixes `^~` avant | 200 | 403 | 403 | 403 | 403 | 403 | 200 |
| E. préfixes `^~` après | 200 | 403 | 403 | 403 | 403 | 403 | 200 |
| F. regex imbriquée dans `^~ uploads/` | 200 | 403 | 403 | 403 | **200** | 403 | 403 |

En gras, un fichier qui devait être refusé et qui est servi.

- `location ^~ /wp-content/uploads/` annule tout refus écrit en expression régulière sur un sous-dossier de `uploads/`,
  quel que soit l'ordre des blocs.
- Hors de `uploads/`, l'ordre compte : la première expression régulière qui correspond l'emporte (C, le `.pdf`).
- Un `location ^~` par dossier refusé tient dans les deux ordres : le préfixe le plus long l'emporte.
- Sous B, `s.php` est servi en texte source (`<?php secret();`).
