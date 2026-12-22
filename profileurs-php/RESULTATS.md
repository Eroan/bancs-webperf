# Résultats : trois profileurs PHP déclenchés sur une seule requête

Second passage du 22 décembre 2026, Debian 13, PHP-FPM 8.4.29. Sortie brute dans `brut/sortie.txt`.

| Outil | Version | Installation | Sans cookie | Clé fausse | Bonne clé |
|---|---|---|---|---|---|
| Excimer | 1.2.3 | paquet `php8.4-excimer` | 0 profil | 0 | 1 |
| Xdebug | 3.4.5 | paquet `php8.4-xdebug`, réglages dans `mods-available/xdebug.ini` | 0 | 0 | 1 par requête (`XDEBUG_TRIGGER` ou `XDEBUG_PROFILE`), fichier `cachegrind.out.<pid>.gz` |
| Xdebug | 3.4.5 | les mêmes réglages en `php_admin_value` dans le pool | non essayé | non essayé | **0** |
| SPX | 0.4.22 | compilé à l'étiquette `v0.4.22` | 0 | interface non servie | 1 |

- **Xdebug ne prend pas son mode dans le pool** : écrit en `php_admin_value`, `xdebug.mode` reste sans effet.
- Xdebug chargé coupe le JIT : `JIT is incompatible with third party extensions that override zend_execute_ex(). JIT disabled.`
- Excimer en `EXCIMER_REAL` : la fonction qui attend 0,3 s occupe 99 % du profil, celle qui calcule 1 %.
- SPX en ligne de commande (`SPX_ENABLED=1 php index.php`) imprime le profil à plat : 200 000 appels de la petite fonction
  comptés.

Aucun coût mesuré : les durées de la sortie brute viennent d'une machine partagée.
