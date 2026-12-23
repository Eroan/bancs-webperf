# Protocole : points d'entrée de WordPress et coût des extensions

## Questions

1. Combien de temps prend la même réponse JSON (une option) par PHP seul, `SHORTINIT`, `admin-ajax.php`, `template_redirect` et l'API REST ?
2. Combien de temps ajoutent 20, 50 et 100 extensions selon ce qu'elles font ?

## Montage

- WordPress sans extension, thème par défaut, FPM avec OPcache, MariaDB 11.4 en mémoire sur le même hôte.
- Extensions fabriquées de quatre genres, chargées par une mu-plugin selon l'adresse : fichier vide, dix fonctions accrochées sans effet, une option absente lue à `init`, vingt classes chargées et instanciées.
- Une requête à la fois, ordre tiré au sort, cinq tours à vide, temps du premier octet.

## Attendus écrits avant la série

`SHORTINIT` plusieurs fois plus rapide que les voies complètes. Une extension vide ne coûte rien de mesurable ; une requête SQL par extension se voit.
Témoins : même valeur rendue par les cinq points d'entrée, réponses 200.

## Limites

Aucune extension réelle : le banc sépare le nombre du contenu. Sur un vrai site, chaque extension ajoute son démarrage au coût des quatre voies complètes. `admin-ajax.php` est appelé par un visiteur non connecté.

## Rejouer

`bash run.sh 60 && python3 synthese.py`
