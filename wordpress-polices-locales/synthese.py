"""Écrit RESULTATS.md à partir de brut/ (natif.log, ext.log, local-google-fonts-font.css, poids.md)."""
import re
from pathlib import Path

I = Path(__file__).parent
natif, ext, css, poids = ((I / 'brut' / f).read_text() for f in ('natif.log', 'ext.log', 'local-google-fonts-font.css', 'poids.md'))


def restes(nom):
    bloc = ext.split(f'-- {nom} : restes Google')[1].split('-- feuilles')[0]
    return [l.strip().split(' ', 1)[1] for l in bloc.splitlines() if '//fonts.' in l]


def cas(nom):
    r = restes(nom)
    return f'{len(r)} : ' + ', '.join(f'`{x}`' for x in r)


faces = re.findall(r'/\* ([a-z-]+) \*/\s*@font-face\s*\{[^}]*?([\w-]+\.woff2)', css)[:7]
tailles = dict((b.split('/')[-1], int(a)) for a, b in re.findall(r'^(\d+) (fonts/952\S+woff2)', ext, re.M))
commun = [a for a, b in faces if 'unknown' in b]
fichier = next(b for a, b in faces if 'unknown' in b)
regle = re.search(r'@font-face\{(font-family:Inter;[^}]*?font-display:[a-z]+)', natif)[1]
blocs, classique = natif.split('== twentytwentyone')
omgf = sorted(set(re.findall(r'^(\d+) omgf/(\S+woff2)', ext, re.M)))
sortie = f'''# Résultats (2026-12-22)

## Bibliothèque de polices de WordPress 7.2

- Règle imprimée en ligne dans le `<head>` : `{regle}`, fichiers dans `wp-content/uploads/fonts/`.
- Faces d'Inter imprimées : {blocs.count('font-face{font-family:Inter')} sur Twenty Twenty-Five (blocs), {classique.count('font-face{font-family:Inter')} sur Twenty Twenty-One (classique).
- Balises de préchargement de police dans la page : {', '.join(re.findall(r'^(\d)$', natif, re.M))}.

## Adresses de Google restées dans le HTML

| Cas | Restes |
|---|---|
| Témoin, sans extension | {cas('sans-extension')} |
| OMGF 6.5.2, réglages d'origine | {cas('omgf')} |
| Local Google Fonts 0.25.0, réglages d'origine | {cas('local-google-fonts-defaut')} |
| Local Google Fonts 0.25.0, `auto_load` | {cas('local-google-fonts-auto')} |

Fichiers copiés par OMGF, réglages d'origine :

{chr(10).join(f'- `{b}` : {a} octets' for a, b in omgf)}

Local Google Fonts, feuille d'Inter : les sous-ensembles {', '.join(commun)} pointent sur un même fichier (`{fichier}`, {tailles[fichier]} octets), le dernier écrit : celui du latin.

## Filtre `wp_preload_resources`

Ligne {re.search(r'^(\d+):<link rel=.preload', ext, re.M)[1]} du HTML ; première feuille de style : ligne {re.search(r"^(\d+):<link rel=.stylesheet", ext, re.M)[1]}.

## Poids (octets)

{poids}'''
(I / 'RESULTATS.md').write_text(sortie)
print(sortie)
