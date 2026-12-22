# Protocole : accès à un site WordPress (force brute, 2FA, sels, retrait de Wordfence, scanners)

Questions, une par script :

| Script | Question |
|---|---|
| `10-2fa.sh` | Two Factor, WP 2FA et Wordfence : le formulaire, XML-RPC et l'API REST demandent-ils un second facteur, et comment débloque-t-on un compte en WP-CLI ? |
| `12-2fa-wordfence.sh` | Même question pour Wordfence, dont la 2FA est coupée globalement sur une installation neuve |
| `15-multicall.py` | `system.multicall` permet-il encore plusieurs essais de mot de passe par requête ? |
| `20-limiter.sh` | Que font une extension de limitation, `limit_req` de nginx, le refus de `xmlrpc.php` et une authentification HTTP sur `wp-admin` ? |
| `22-auth-http.sh` | Trois écritures nginx de l'authentification HTTP sur `/wp-admin/` devant PHP-FPM : laquelle protège vraiment, laquelle laisse `admin-ajax.php` ouvert ? |
| `25-fail2ban.sh` | Le filtre publié bannit-il les échecs, et eux seuls ? |
| `30-sels.sh` | Que coupent la rotation des sels, `wp user session destroy` et un changement de mot de passe ? |
| `40-wordfence-desinstaller.sh` | Que reste-t-il de Wordfence selon la façon de le retirer ? |
| `41-wordfence-admin-contre-wpcli.sh`, `42-wordfence-fichier-absent.sh` | Désactiver depuis l'administration ou en WP-CLI laisse-t-il la même chose ? Que répond le site quand seul `wordfence-waf.php` manque ? |
| `45-user-ini.sh`, `46-user-ini-un-processus.sh` | Que se passe-t-il quand la ligne `auto_prepend_file` et le fichier visé sont supprimés ensemble sous PHP-FPM ? |
| `50-code-extension.sh` | Le traitement de formulaire publié (`code-exemple.php`) refuse-t-il ce qu'il doit refuser ? |
| `60-scanners.sh`, `61-maldet-proprietaire.sh` | ClamAV et maldet : codes de sortie, fichiers de root |

## Montage

- `00-monter.sh` : images officielles `wordpress:7.2-php8.4-apache` et `mariadb:11.4`, réseau et conteneurs jetables, port publié sur `127.0.0.1` seulement ; extensions prises sur WordPress.org à une version fixe.
- Lancer les scripts dans l'ordre de leur numéro : 12, 15, 30, 40, 41, 42 et 50 réutilisent les comptes et les conteneurs créés par 00 et 10. `15-multicall.py` se lance après `. ./commun.sh`.
- Le mot de passe commun aux comptes est tiré au hasard dans `.mdp`, ignoré par Git. Dans la série publiée, il était écrit dans les scripts ; ils ont été repris ensuite pour le sortir, sans autre changement, et n'ont pas été rejoués sous cette forme.
- Fichier de détection : la chaîne de test EICAR, inoffensive. Aucun échantillon malveillant.

## Instruments

Code HTTP, présence du cookie `wordpress_logged_in_…`, champs du formulaire, balises de la réponse XML-RPC. Chaque refus a son témoin : le même appel sans la protection, ou avec le bon mot de passe.

## Limites

- HTTP sans TLS, `WP_ENVIRONMENT_TYPE` à `local` pour que WordPress accepte les mots de passe d'application.
- Une seule adresse cliente : la séparation des compteurs par adresse n'est exercée que par le journal fabriqué de `25-fail2ban.sh`.
- Essais fonctionnels : aucun temps n'est publié, hormis des délais de prise en compte lus à la seconde près.
- `40-wordfence-desinstaller.sh` : l'export de la base échoue dans l'image (pas de `mariadb-dump`) ; les états A et B n'ont rien changé en base, la suite reste valable.
- La page demandée aussitôt après la suppression de `wordfence-waf.php` est servie par OPcache : l'état « panne » se lit dans 42, pas dans 40 ni 41.
