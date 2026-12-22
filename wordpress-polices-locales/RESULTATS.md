# Résultats (2026-12-22)

## Bibliothèque de polices de WordPress 7.2

- Règle imprimée en ligne dans le `<head>` : `font-family:Inter;font-style:normal;font-weight:700;font-display:fallback`, fichiers dans `wp-content/uploads/fonts/`.
- Faces d'Inter imprimées : 2 sur Twenty Twenty-Five (blocs), 2 sur Twenty Twenty-One (classique).
- Balises de préchargement de police dans la page : 0, 0.

## Adresses de Google restées dans le HTML

| Cas | Restes |
|---|---|
| Témoin, sans extension | 5 : `//fonts.googleapis.com`, `https://fonts.googleapis.com/css2?family=Inter:wght@400;700&#038;display=swap`, `https://fonts.googleapis.com/css2?family=Lora&display=swap`, `https://fonts.googleapis.com/css?family=Poppins:400,600`, `https://fonts.gstatic.com` |
| OMGF 6.5.2, réglages d'origine | 1 : `https://fonts.googleapis.com/css2?family=Lora&display=swap` |
| Local Google Fonts 0.25.0, réglages d'origine | 4 : `https://fonts.googleapis.com/css2?family=Inter:wght@400;700&#038;display=swap`, `https://fonts.googleapis.com/css2?family=Lora&display=swap`, `https://fonts.googleapis.com/css?family=Poppins:400,600`, `https://fonts.gstatic.com` |
| Local Google Fonts 0.25.0, `auto_load` | 2 : `https://fonts.googleapis.com/css2?family=Lora&display=swap`, `https://fonts.gstatic.com` |

Fichiers copiés par OMGF, réglages d'origine :

- `gf2/inter-normal-latin.woff2` : 47948 octets
- `gf1/poppins-normal-latin-ext-600.woff2` : 5524 octets
- `gf1/poppins-normal-latin-ext-400.woff2` : 5644 octets
- `gf1/poppins-normal-latin-400.woff2` : 7884 octets
- `gf1/poppins-normal-latin-600.woff2` : 8000 octets
- `gf2/inter-normal-latin-ext.woff2` : 84624 octets

Local Google Fonts, feuille d'Inter : les sous-ensembles cyrillic-ext, greek, vietnamese, latin-ext, latin pointent sur un même fichier (`inter-unknown-v21-normal-400.woff2`, 48260 octets), le dernier écrit : celui du latin.

## Filtre `wp_preload_resources`

Ligne 7 du HTML ; première feuille de style : ligne 51.

## Poids (octets)

| Police (400 et 700) | Bibliothèque WordPress | API CSS2, latin | API CSS2, latin et latin étendu | Bibliothèque ÷ latin |
|---|---|---|---|---|
| Inter | 232064 | 48260 | 133060 | 4.8 |
| Montserrat | 199960 | 35508 | 103732 | 5.6 |
| Roboto | 140144 | 37520 | 61964 | 3.7 |
| Open Sans | 117412 | 42964 | 73588 | 2.7 |
| Poppins | 101724 | 15748 | 26836 | 6.5 |
| Lato | 56260 | 28148 | 34164 | 2.0 |

Collection : 1959 familles, 7866 faces, dont variables : 0 ; avec unicodeRange : 0.
