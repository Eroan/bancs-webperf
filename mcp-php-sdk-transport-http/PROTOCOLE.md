# Protocole : transport HTTP du SDK MCP PHP, de 0.8.1 à 0.10.0

Question : un serveur MCP écrit en PHP avec `mcp/sdk` et servi en HTTP (Streamable HTTP) se comporte-t-il de la même
façon en 0.8.1, 0.9.0 et 0.10.0 ? Points relevés : protection contre le DNS rebinding réglée sur le nom d'hôte public,
en-tête `Host` doublé par `nyholm/psr7-server`, sessions avec et sans magasin déclaré, méthodes `GET` et `DELETE`,
lot JSON-RPC, JSON malformé, requête de la révision 2026-07-28 du protocole.

## Montage

`run.sh` installe les trois versions par Composer dans un dossier temporaire (une par sous-dossier), avec
`nyholm/psr7` et `nyholm/psr7-server`, puis lance `b/cas.php` une fois par version. Aucun serveur web : chaque cas
construit une requête PSR-7, un serveur avec un outil `ping`, et lit la réponse rendue par `Server::run()`. Chaque cas
est joué sur un serveur neuf, comme sous PHP-FPM où la mémoire ne survit pas à la requête ; seul le magasin de
sessions sur fichiers est commun aux cas « avec magasin ».

## Témoins, écrits avant le passage

- Liste d'hôtes par défaut, `Host` public : `403` dans les trois versions.
- Liste réglée sur l'hôte public, sans `Origin` : `initialize` rend `200` dans les trois versions.
- `Origin` d'un autre site : `403` dans les trois versions.

`synthese.py` sort en erreur si un témoin manque ou si un cas n'a pas été joué dans les trois versions.

## Limites

- Aucun client MCP réel : la réponse HTTP est lue, pas le comportement d'une application cliente.
- Ni serveur web ni PHP-FPM ; l'en-tête `Host` doublé vient de `ServerRequestCreator::fromGlobals()` appelé avec un
  `$_SERVER` reconstitué (HTTPS, sans port).
- Une seule version de PHP, celle du poste.

## Rejouer

```bash
bash run.sh
```
