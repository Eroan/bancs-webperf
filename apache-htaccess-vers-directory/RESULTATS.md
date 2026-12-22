# Résultats : 22 décembre 2026, Apache 2.4.69

Sortie complète : `brut/sortie-2026-12-22.txt`.

| Adresse | `AllowOverride None`, règles dans `<Directory>` |
|---|---|
| `/a.css` | 200, le fichier statique |
| `/un-article/` | 200, `index.php` |
| `/index.php` | 200, `index.php` |

- `httpd -t` : « Syntax OK » avec le bloc WordPress recopié sans changement, `RewriteBase` compris.
- Témoin : la même configuration avec `AllowOverride All` répond 500 (directive inconnue dans le `.htaccess`), donc le
  fichier est bien ignoré avec `None`.
