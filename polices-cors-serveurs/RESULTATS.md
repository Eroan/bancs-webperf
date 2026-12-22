# Résultats (2026-12-22)

| Serveur | Réponse | Origine du visiteur | Statut | `Access-Control-Allow-Origin` | `Vary` |
|---|---|---|---|---|---|
| Apache 2.4.71 | police, liste d'origines | admise | 200 | `https://www.exemple.com` | `Origin` |
| Apache 2.4.71 | police, liste d'origines | refusée | 200 | aucun | `Origin` |
| Apache 2.4.71 | police, liste d'origines | absente | 200 | aucun | `Origin` |
| Apache 2.4.71 | police, valeur `*` | admise | 200 | `*` | aucun |
| Apache 2.4.71 | police, valeur `*` | refusée | 200 | `*` | aucun |
| Apache 2.4.71 | police, valeur `*` | absente | 200 | `*` | aucun |
| Apache 2.4.71 | page HTML (témoin) | admise | 200 | aucun | aucun |
| Apache 2.4.71 | page HTML (témoin) | refusée | 200 | aucun | aucun |
| Apache 2.4.71 | page HTML (témoin) | absente | 200 | aucun | aucun |
| nginx 1.31.9 | police, liste d'origines | admise | 200 | `https://www.exemple.com` | `Origin` |
| nginx 1.31.9 | police, liste d'origines | refusée | 200 | aucun | `Origin` |
| nginx 1.31.9 | police, liste d'origines | absente | 200 | aucun | `Origin` |
| nginx 1.31.9 | police, valeur `*` | admise | 200 | `*` | aucun |
| nginx 1.31.9 | police, valeur `*` | refusée | 200 | `*` | aucun |
| nginx 1.31.9 | police, valeur `*` | absente | 200 | `*` | aucun |
| nginx 1.31.9 | page HTML (témoin) | admise | 200 | aucun | aucun |
| nginx 1.31.9 | page HTML (témoin) | refusée | 200 | aucun | aucun |
| nginx 1.31.9 | page HTML (témoin) | absente | 200 | aucun | aucun |

Requête conditionnelle (`If-None-Match`), police à valeur `*` : Apache 304, en-tête `*` ; nginx 304, en-tête `*`.

En-tête `X-Heritage` posé au niveau `server` de nginx : page HTML présent, police absent.

## OpenLiteSpeed 1.9.6

| Réglage | Statut | `Access-Control-Allow-Origin` |
|---|---|---|
| `.htaccess` avec `Header set` | 200 | aucun |
| contexte `exp:` de la configuration, `extraHeaders` | 200 | `*` |
