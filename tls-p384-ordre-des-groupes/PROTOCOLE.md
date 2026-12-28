# P-384 dans l'échange de clés TLS : qui l'obtient selon la liste du serveur, et à quel coût

Contexte : le 3 décembre 2026, Mozilla recommande `X25519MLKEM768` et, à défaut, P-384 plutôt que X25519 et P-256. Le configurateur TLSRef (guideline 6.0) place P-384 en dernier, et un ticket (tlsref/configurator, n° 33) propose de le remonter.

**Promesse jugée** : remonter P-384 dans la liste d'un serveur fait obtenir P-384 aux visiteurs qui n'ont pas l'échange hybride. Deux questions : pour quels clients est-ce vrai, et que coûte-t-il (aller-retour, processeur) ?

## Serveurs

- `s35` : nginx 1.30.9, image officielle, OpenSSL 3.5. `s30` : nginx 1.30.9 du dépôt nginx.org sous Ubuntu 24.04, OpenSSL 3.0 (pas d'échange hybride). `apache` : httpd 2.4.71, OpenSSL 3.5.
- Une liste par port ; `ssl_prefer_server_ciphers off` comme le profil intermediate, sauf la liste `m2pref`. Certificat ECDSA P-256 auto-signé.

| Nom | Serveur | Liste |
|---|---|---|
| l0 | s35 | aucune directive |
| l1 | s35, apache | `X25519MLKEM768/X25519:prime256v1:secp384r1` |
| l2 | s35 | `X25519MLKEM768:secp384r1:X25519:prime256v1` (ordre du ticket n° 33, à plat) |
| l3 | s35, apache | `X25519MLKEM768/secp384r1/X25519:prime256v1` |
| m0 | s30 | aucune directive |
| m1 | s30 | `X25519:prime256v1:secp384r1` |
| m2 | s30 | `secp384r1:X25519:prime256v1` |
| m2pref | s30 | m2 avec `ssl_prefer_server_ciphers on` |
| m3 | s30 | `secp384r1` seul |

## Clients (OpenSSL, `*` = part de clé envoyée dès le premier message)

| Nom | Groupes | Représente |
|---|---|---|
| hybride | `*X25519MLKEM768:*X25519:P-256:P-384` | Chrome 159 par défaut |
| hybride-p384 | `*X25519MLKEM768:*P-384:*X25519:P-256` | Firefox 164, Chrome avec TLSKeyExchangeECCPreferP384 |
| classique | `*X25519:P-256:P-384` | navigateur d'avant l'échange hybride |
| classique-p384 | `*P-384:*X25519:P-256` | client futur sans hybride |
| hybride-annonce | `*X25519:X25519MLKEM768:P-256:P-384` | client qui annonce l'hybride sans en envoyer la part |
| sans-p384 | `*X25519:P-256` | client qui ignore P-384 |
| tls12 | TLS 1.2, `X25519:P-256:P-384` | client TLS 1.2 |

Navigateurs réels : Chrome installé, par défaut puis avec `--enable-features=TLSKeyExchangeECCPreferP384` ; Firefox et WebKit de Playwright ; Firefox avec `security.tls.enable_kyber=false`. Sans fenêtre. Le groupe se lit dans le journal de nginx (`$ssl_curve`, `$ssl_curves`).

## Mesures

1. **Négociation** : groupe obtenu et nombre de ServerHello (deux = Hello Retry Request, un aller-retour de plus), 3 passages, comparés à `attendus.tsv`, écrit avant la série d'après le code d'OpenSSL 3.0.13 (`tls_parse_ctos_key_share`) et la documentation d'OpenSSL 3.5.
2. **Délai** : du lancement au premier octet de réponse, moins un lancement à vide ; 150 ms et 1,6 Mbit/s, 60 ms et 9 Mbit/s (`tc netem`, MTU 1 500), 15 passages, ordre tiré au sort, passage 0 non enregistré.
3. **Processeur du serveur** : nginx sur un cœur, six clients `openssl s_time` de 2 s sur d'autres cœurs, `cpu.stat` divisé par le nombre de connexions, 5 passages, passage 0 non enregistré. Témoin : le journal donne le groupe de chaque connexion, un seul admis par cas.

Attentes sur les coûts, écrites avant la série : un Hello Retry Request ajoute un aller-retour (150 et 60 ms) ; P-384 coûte plus que X25519 au serveur, davantage sous OpenSSL 3.0 que 3.5.

## Limites

Client en ligne de commande pour les durées ; processeur Apple M4 Max (arm64) : les rapports entre courbes diffèrent sur un serveur x86-64. HTTP/3 non testé.

La garde de repos (85 % d'inactivité) n'a laissé partir la série du 28 décembre 2026 qu'après une longue attente, le poste portant des services de macOS ; l'étendue de chaque case est imprimée à côté de sa médiane.

## Lecture

- Aucun navigateur ni client essayé ne change de groupe quand P-384 passe devant X25519 dans une liste plate : le serveur suit les parts de clé que le client envoie. Exception : TLS 1.2 avec `ssl_prefer_server_ciphers on`.
- Seuls un palier propre à P-384 (OpenSSL 3.5) ou une liste réduite à P-384 l'imposent, au prix d'un Hello Retry Request.
- Un client qui envoie de lui-même une part P-384 l'obtient sans aller-retour de plus partout où `secp384r1` figure dans la liste ; sans directive sous OpenSSL 3.5, il obtient X25519.
