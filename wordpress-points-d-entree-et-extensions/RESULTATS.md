# Résultats : points d'entrée de WordPress et coût des extensions

Série du 2026-12-23, WordPress 7.2 (thème par défaut), PHP 8.4.28 avec OPcache, MariaDB 11.4 sur le même hôte, 60 passages par cas, une requête à la fois, ordre tiré au sort.

Témoins : conformes (même valeur rendue par chaque point d'entrée, réponses 200).

## Rendre une option en JSON, selon le point d'entrée (premier octet, ms)

| Point d'entrée | Médiane | 9e décile |
|---|---|---|
| PHP seul, sans WordPress | 0,7 | 0,8 |
| `SHORTINIT` | 1,2 | 1,4 |
| `admin-ajax.php` | 4,7 | 5,0 |
| `template_redirect` | 5,6 | 6,4 |
| REST | 6,5 | 7,3 |
| page d'accueil | 17,6 | 19,6 |

## Temps ajouté à la page d'accueil par des extensions fabriquées (ms, médianes)

Page d'accueil sans extension : 17,6 ms.

| Chaque extension contient | 20 extensions | 50 extensions | 100 extensions |
|---|---|---|---|
| un fichier vide | +0,0 | +0,0 | -0,0 |
| dix fonctions accrochées qui ne font rien | +0,0 | +0,2 | +0,4 |
| une option absente lue à `init` | +0,7 | +1,6 | +3,1 |
| vingt classes chargées et instanciées (500 méthodes) | +0,2 | +0,4 | +1,1 |
