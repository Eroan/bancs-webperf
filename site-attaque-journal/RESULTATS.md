# Résultats : tri d'un journal pendant une attaque

lignes 33569 ; sortie identique sous mawk et GNU Awk 5.2.1 : oui

```
== Requêtes par minute, les plus chargées
   3060 01/Dec/2026:14:29
   3060 01/Dec/2026:14:28
   3060 01/Dec/2026:14:27
   3060 01/Dec/2026:14:26
   3060 01/Dec/2026:14:25
   3060 01/Dec/2026:14:23
   3060 01/Dec/2026:14:22
   3060 01/Dec/2026:14:21
   3059 01/Dec/2026:14:24
   3059 01/Dec/2026:14:20
== Réseaux (/24 en IPv4, /48 en IPv6)
   7643 198.51.100.0/24
   7485 192.0.2.0/24
   7469 203.0.113.0/24
   7403 2001:db8:77::/48
     12 45.149.224.0/24
     11 36.144.102.0/24
     11 184.63.42.0/24
     11 145.167.7.0/24
== Adresses
     99 198.51.100.63
     98 192.0.2.100
     97 2001:db8:77:54::1
     96 198.51.100.100
     95 2001:db8:77:45::1
== Agents
  30000 Mozilla/5.0 (X11; Linux x86_64) Chrome/109
    910 Mozilla/5.0 (Macintosh) Firefox/150
    898 Mozilla/5.0 (iPhone; CPU iPhone OS 20_1 like Mac OS X)
    885 Mozilla/5.0 (Windows NT 10.0) Chrome/160
    876 Googlebot/2.1
== Chemins : appels, chaînes de requête différentes
30595 30000 /
1219 1 /blog/
610 0 /produit/a/
580 0 /style.css
565 0 /contact/
== Codes de réponse
  18111 504
  15059 200
    399 404
```

nginx, 200 appels par cas (compte, cas, code ou chemin arrivé à l'application) :

```
     11 une 200
    189 une 429
    199 deux-cents 200
      1 deux-cents 429
    200 /avec
    210 /limite
      1 /sans
```
