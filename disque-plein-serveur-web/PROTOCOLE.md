# Disque plein sur un serveur web : ce qui casse, ce qui ment

Conteneur Debian avec un système de fichiers `tmpfs` de 20 Mo (et un second limité à 200 inodes), nginx et PHP-FPM. Aucun chiffre de durée.

Attendus, écrits avant le passage :

1. écrire un fichier de configuration par redirection (`> fichier`) sur un disque plein laisse un fichier vide ; `sed -i` échoue et laisse l'original intact ;
2. `file_put_contents()` de PHP rend `false` ou un nombre d'octets trop court, et le fichier précédent est tronqué ;
3. un journal supprimé mais tenu ouvert par un processus continue d'occuper la place : `du` ne le voit plus, `df` si ; `lsof +L1` le nomme ; le vider par `/proc/<pid>/fd/<n>` rend la place sans redémarrage ;
4. sans inode libre, `df -h` montre de la place, `touch` échoue avec « No space left on device », `df -i` à 100 % ;
5. nginx sert encore une page statique, mais un téléversement plus gros que son tampon échoue en 500, et PHP perd les sessions ;
6. `mkfs.ext4` réserve 5 % à root : `df` annonce 100 % pour un utilisateur ordinaire alors que root écrit encore.
