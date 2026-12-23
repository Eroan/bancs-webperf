# Résultats

Produit par `synthese.py` à partir de `brut/`. Liste demandée partout : `ssl_ecdh_curve X25519:prime256v1`.

## nginx 1.30.9, OpenSSL 3.5.10

| Directive posée dans | X25519 | prime256v1 | secp384r1 | X448 | ffdhe2048 | X25519MLKEM768 | Liste respectée |
|---|---|---|---|---|---|---|---|
| `server` du site seulement | accepté | accepté | accepté | accepté | accepté | accepté | **non** |
| `http { }` | accepté | accepté | refusé | refusé | refusé | refusé | oui |
| `server` par défaut et `server` du site | accepté | accepté | refusé | refusé | refusé | refusé | oui |
| `server` du site, seul serveur du port | accepté | accepté | refusé | refusé | refusé | refusé | oui |

`nginx -t` : `server` du site seulement ok, `http { }` ok, `server` par défaut et `server` du site ok, `server` du site, seul serveur du port ok.

## nginx 1.31.11, OpenSSL 3.5.10

| Directive posée dans | X25519 | prime256v1 | secp384r1 | X448 | ffdhe2048 | X25519MLKEM768 | Liste respectée |
|---|---|---|---|---|---|---|---|
| `server` du site seulement | accepté | accepté | accepté | accepté | accepté | accepté | **non** |
| `http { }` | accepté | accepté | refusé | refusé | refusé | refusé | oui |
| `server` par défaut et `server` du site | accepté | accepté | refusé | refusé | refusé | refusé | oui |
| `server` du site, seul serveur du port | accepté | accepté | refusé | refusé | refusé | refusé | oui |

`nginx -t` : `server` du site seulement ok, `http { }` ok, `server` par défaut et `server` du site ok, `server` du site, seul serveur du port ok.
