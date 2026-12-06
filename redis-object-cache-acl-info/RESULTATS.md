# Résultats : Redis Object Cache et un utilisateur ACL sans la commande `INFO`

Série `serie-2026-12-06T15-31.jsonl` : WordPress 7.1.5, PHP 8.4.28, phpredis 6.3.0, Redis 8.12.1, WP-CLI 3.0.1. Protocole : `PROTOCOLE.md`.

## Témoins

- OK : avec +info, Redis Object Cache 3.0.0 connecté, page en 200 et cache rempli
- OK : avec +info, Redis Object Cache 3.0.2 connecté, page en 200 et cache rempli

## Cas

| Redis Object Cache | Règle ACL | Page `/?p=1` (code final, redirections) | Message « Error establishing a Redis connection » dans la page | `wp redis status` | Erreur Redis remontée | Clés sous le préfixe | Commandes refusées (journal ACL) |
|---|---|---|---|---|---|---|---|
| 3.0.0 (lue : 3.0.0) | sans +info (`+@all -@dangerous`) | 500 0 | oui | Error: Error establishing a Redis connection. To disable Redis, delete the `obje | `NOPERM User site2 has no permissions to run the 'info' command in /var/www/html/wp-content/object-cache.php:1196` | 0 | 1×info |
| 3.0.0 (lue : 3.0.0) | avec +info (`+@all -@dangerous +info`) | 200 1 | non | Status: Connected | - | 47 | aucune |
| 3.0.2 (lue : 3.0.2) | sans +info (`+@all -@dangerous`) | 200 1 | non | Status: Connected | `NOPERM User site2 has no permissions to run the 'info' command in /var/www/html/wp-content/object-cache.php:1209` | 47 | 1×info |
| 3.0.2 (lue : 3.0.2) | avec +info (`+@all -@dangerous +info`) | 200 1 | non | Status: Connected | - | 47 | aucune |
