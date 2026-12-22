# Protocole : courriels de WooCommerce selon le changement de statut, capturés par Mailpit

Écrit le 2026-12-22, avant la série.

## Questions

1. Un mu-plugin de quelques lignes suffit-il à faire partir tout `wp_mail()` vers Mailpit, hors production ?
2. Pour chaque passage de statut d'une commande, quels courriels WooCommerce envoie-t-il, et à qui ? Quels passages n'envoient rien ?
3. Que se passe-t-il quand le type de courriel est désactivé, quand `admin_email` change, quand l'envoi différé est actif ?
4. Que dit le journal `transactional-emails` dans chacun de ces cas ?

## Montage

- Docker : `wordpress:7.2-php8.4-apache`, `mariadb:11.8` en mémoire, `wordpress:cli-php8.4`, `axllent/mailpit:v1.35.1`, réseau propre
  au banc, interface de Mailpit publiée sur 127.0.0.1 seulement. Conteneurs supprimés à la fin.
- WooCommerce 11.4.1, réglages d'origine ; `WP_ENVIRONMENT_TYPE` à `local` ; `mailpit.php` et `vider.php` en mu-plugins.
- `scenario.php` crée une commande et la fait changer de statut par l'API de WooCommerce (`wc_create_order()`, `update_status()`),
  sans passer par la page de commande ni par un moyen de paiement. Mailpit est vidé avant chaque cas, et au milieu des cas à deux passages.
- Lancement : `bash banc.sh`. Sortie brute : `sortie.txt`.

## Attendus (écrits avant la série, d'après le code)

- Commande laissée en attente de paiement : aucun courriel.
- Attente vers « en cours » ou « en attente » (on-hold) : un courriel à la boutique, un au client.
- Commande créée directement « en cours » (`wc_create_order` avec ce statut) : non prévu, à mesurer.
- « En cours » vers « on-hold » : aucun courriel, ce passage n'est dans aucune liste de déclencheurs.
- Type désactivé : pas de courriel au client, une ligne « disabled » au journal.
- Envoi différé : rien avant le passage de la file Action Scheduler, tout après.

## Limites

- Un passage par cas : résultat fonctionnel, pas une durée. Aucun courriel réel, aucune délivrabilité mesurée.
- Une extension de paiement peut poser d'autres statuts ou envoyer ses propres courriels.

## Écarts constatés

- Deux passages le 2026-12-22, cas 0 à 3 identiques. Au premier, la file différée était lancée par `--group=woocommerce-emails`,
  refusé par WP-CLI (« The group does not exist ») : aucun message après la file. Le script publié la lance par `--hooks=`.
- Au second, les deux courriels différés sont bien arrivés, mais WP-CLI annonce « 0 scheduled tasks completed » : un autre
  déclencheur d'Action Scheduler a pu traiter la file avant la commande. Le banc prouve l'attente, pas ce qui la lève.
