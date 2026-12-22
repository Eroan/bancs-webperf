# Résultats

Produit par `synthese.py` depuis `brut/`.

## Versions

```
7.2
Rank Math 1.0.285
PHP 8.4.29
mariadb from 11.4.14-MariaDB, client 15.2 for debian-linux-gnu (aarch64) using  EditLine wrapper
```

## Article non redirigé, sans cache de page (40 requêtes par état et par passage)

| Passage | Redirections actives | Requêtes SELECT sur la table | Leur durée, médiane (ms) | Page, médiane [Q1 ; Q3] (ms) | Mémoire de pointe (Mo) |
|---|---|---|---|---|---|
| A | 0 | 2 | 0.1 | 28 [26 ; 30] | 5.5 |
| A | 500 | 2 | 1.0 | 29 [27 ; 31] | 5.5 |
| A | 5000 | 2 | 9.2 | 41 [40 ; 43] | 11.4 |
| B | 5000 | 2 | 9.5 | 41 [39 ; 43] | 11.4 |
| B | 500 | 2 | 1.1 | 30 [29 ; 34] | 5.5 |
| B | 0 | 2 | 0.1 | 27 [26 ; 28] | 5.5 |

## Extension activée sans passer l'étape de connexion

```
-- extension activée seulement
mentions de Rank Math dans le HTML : 0
404 /sitemap_index.xml
200 /wp-sitemap.xml
-- constante posée, règles de réécriture non rafraîchies
mentions de Rank Math dans le HTML : 3
404 /sitemap_index.xml
301 /wp-sitemap.xml
-- constante posée, puis wp rewrite flush
mentions de Rank Math dans le HTML : 3
200 /sitemap_index.xml
301 /wp-sitemap.xml
```

## Redirection et paramètres

```
$ redirection d'une adresse à paramètre
500 redirections
HTTP/1.1 301 Moved Permanently
X-Redirect-By: Rank Math
Location: http://localhost/nouvelle-7/?utm_source=x
```

## Journal 404

```
limite : 100 ; mode : simple
1 adresses 404 demandées : 1 lignes au journal
99 adresses 404 demandées : 99 lignes au journal
100 adresses 404 demandées : 100 lignes au journal
101 adresses 404 demandées : 1 lignes au journal
102 adresses 404 demandées : 2 lignes au journal
200 adresses 404 demandées : 100 lignes au journal
201 adresses 404 demandées : 1 lignes au journal
250 adresses 404 demandées : 50 lignes au journal
```

## Sitemap et site déconseillé aux moteurs

```
301 -> http://localhost/sitemap_index.xml /sitemap.xml
301 -> http://localhost/sitemap_index.xml /wp-sitemap.xml
$ wp rankmath sitemap generate
Generated sitemap for index, page 1.
Generated sitemap for post, page 1.
Generated sitemap for page, page 1.
Generated sitemap for category, page 1.
Success: Generated 4 sitemap cache file(s).
fichiers en cache : 4
-- présence dans post-sitemap.xml (1 = présent) ; témoin : hello-world 1 ; 
après écriture SQL : par-sql 0 ; 
après wp post create : par-sql 0 ; par-cli 0 ; 
création par l'API REST : HTTP 201
après l'API REST : par-sql 0 ; par-cli 0 ; par-rest 0 ; 
après wp post create avec WP_ADMIN (is_admin() vrai) : par-sql 1 ; par-cli 1 ; par-rest 1 ; par-cli-admin 1 ; 
après un second wp post create : par-cli-admin 1 ; par-cli-2 0 ; 
après wp rankmath sitemap generate : par-cli-admin 1 ; par-cli-2 1 ; 
-- blog_public = 0
<meta name="robots" content="noindex, nofollow"/>
User-agent: *
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php

Sitemap: http://localhost/sitemap_index.xml
200 /sitemap_index.xml
```
