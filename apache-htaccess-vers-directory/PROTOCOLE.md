# Protocole : règles d'un .htaccess déplacées dans `<Directory>`

Question : le bloc WordPress d'un `.htaccess`, recopié tel quel dans une section `<Directory>` avec `AllowOverride None`,
garde-t-il les permaliens, et le `.htaccess` resté sur le disque est-il bien ignoré ?

Protocole rédigé le 2026-12-22 après la mesure, à partir du scénario.

## Montage

- Image officielle `httpd:2.4`, `mod_rewrite` activé, `vhost.inc` ajouté à `httpd.conf`.
- Le `.htaccess` du site contient une directive inconnue : lu, il donne une erreur 500 ; ignoré, rien.
- `index.php` est servi en texte (pas de PHP dans l'image) : son contenu, ACCUEIL, dit que la réécriture l'a atteint.

## Mesure

`httpd -t`, puis trois adresses (`/a.css`, `/un-article/`, `/index.php`). Témoin : la même configuration avec
`AllowOverride All` doit répondre 500.

## Rejouer

```bash
bash run.sh
```
