# ModSecurity et OWASP CRS devant WordPress : quelles actions légitimes sont refusées, et avec quelle exception

Montage : `owasp/modsecurity-crs:nginx` (règles CRS 4) en relais devant `wordpress:7.2-php8.4-apache`, base `mariadb:11.8`. Quatre relais devant le même site, réglages de l'image par ailleurs :

- `defaut` : niveau de paranoïa 1, aucune exception ;
- `greffon` : le même, avec `wordpress-rule-exclusions-plugin` v1.2.0 ;
- `greffon-pl2` : le même en niveau 2 ;
- `exception` : `greffon`, plus le fichier `exception.conf` (l'exception publiée au wiki).

Le client se connecte par le formulaire de WordPress, prend un nonce REST, puis joue des actions d'administration ordinaires et quatre attaques d'école. Chaque requête porte un en-tête `X-Banc`, retrouvé dans le journal d'audit : le relevé associe donc chaque refus aux règles qui l'ont produit.

Attendus : les quatre attaques refusées par les quatre relais ; des actions légitimes refusées en `defaut` ; moins avec le greffon ; l'enregistrement du réglage d'une extension tierce (`admin-ajax.php`, champ contenant un script) refusé malgré le greffon, admis avec l'exception, et la même charge envoyée dans un autre champ toujours refusée.

Témoin : les mêmes actions sans relais passent toutes.

Premier passage du 2026-12-22, deux refus que les attendus ne prévoyaient pas, malgré le greffon : une page de plus de 128 Ko envoyée en JSON (400, règle 200002, limite `SecRequestBodyNoFilesLimit`) et la méthode DELETE de l'API REST (911100). Le relais `exception` reçoit donc aussi une limite de 1 Mio et les méthodes de l'API, et le scénario ajoute l'enregistrement tel que l'éditeur l'envoie (POST avec `X-HTTP-Method-Override`).

Deuxième passage : la forme `tx.allowed_methods=GET HEAD POST …`, celle des versions antérieures à CRS 4.31.0, fait refuser toutes les requêtes de l'API (911100), car la liste attend désormais des entrées entre barres (`|GET| |HEAD|`). `exception.conf` passe à `tx.plugin_allowed_methods_<id>`, qui ajoute à la liste par défaut ; `ancien-format.conf` garde l'écriture fautive et le relais `ancien-format` en rejoue l'effet.
