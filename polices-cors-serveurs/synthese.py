"""Écrit RESULTATS.md à partir de brut/cors.log."""
import re
from pathlib import Path

I = Path(__file__).parent
log = (I / 'brut/cors.log').read_text()
SERVEUR = {'18474': 'Apache 2.4.71', '18475': 'nginx 1.31.9'}
ORIGINE = {'https://www.exemple.com': 'admise', 'https://pirate.example': 'refusée', '-': 'absente'}


def cellule(ligne, nom):
    return ', '.join(f'`{v.strip()}`' for v in re.findall(nom + r': ([^|\n]*)', ligne, re.I)) or 'aucun'


def cas(url):
    if url == 'page.html':
        return 'page HTML (témoin)'
    return 'police, valeur `*`' if url.startswith('simple/') else "police, liste d'origines"


lignes = [f'| {SERVEUR[p]} | {cas(u)} | {ORIGINE[o]} | {r.split("|")[0].split(" ")[1]} | {cellule(r, "access-control-allow-origin")} | {cellule(r, "vary")} |'
          for p, u, o, r in re.findall(r'^== (\d+) (\S+) Origin:(\S+)\n(HTTP[^\n]*)', log, re.M)]
r304 = [(m[1], cellule(m[2], 'access-control-allow-origin')) for m in re.finditer(r'^304 :\nHTTP/1\.1 (\d+)[^\n]*\n((?:access[^\n]*\n)?)', log, re.M | re.I)]
ols = {n: (r.split('|')[0].split(' ')[1], cellule(r, 'access-control-allow-origin')) for n, r in re.findall(r'^== OLS (\w+)\n(HTTP[^\n]*)', log, re.M)}
texte = f'''# Résultats (2026-12-22)

| Serveur | Réponse | Origine du visiteur | Statut | `Access-Control-Allow-Origin` | `Vary` |
|---|---|---|---|---|---|
{chr(10).join(lignes)}

Requête conditionnelle (`If-None-Match`), police à valeur `*` : Apache {r304[0][0]}, en-tête {r304[0][1]} ; nginx {r304[1][0]}, en-tête {r304[1][1]}.

En-tête `X-Heritage` posé au niveau `server` de nginx : page HTML {'présent' if 'X-Heritage' in re.search(r'== 18475 page.html[^\n]*\n([^\n]*)', log)[1] else 'absent'}, police {'présent' if re.search(r'== 18475 \S*woff2[^\n]*\n[^\n]*X-Heritage', log) else 'absent'}.

## OpenLiteSpeed 1.9.6

| Réglage | Statut | `Access-Control-Allow-Origin` |
|---|---|---|
| `.htaccess` avec `Header set` | {ols['htaccess'][0]} | {ols['htaccess'][1]} |
| contexte `exp:` de la configuration, `extraHeaders` | {ols['contexte'][0]} | {ols['contexte'][1]} |
'''
(I / 'RESULTATS.md').write_text(texte)
print(texte)
