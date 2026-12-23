# Protocole : fabriquer les tailles d'une photo, GD ou Imagick

## Questions

1. Durée, mémoire comptée par PHP et mémoire réelle du processus, pour les sept images que WordPress tire d'une photo, en JPEG, WebP et AVIF ?
2. Que se passe-t-il avec une photo de 48 mégapixels ? Et quand la mémoire d'Imagick est bornée à 128 Mo ?

## Montage

- Image `wordpress:7.2-php8.4-apache` (GD et Imagick fournis), deux cœurs, un processus PHP neuf par cas, `wp_generate_attachment_metadata()`.
- Photos : mosaïques de huit photos Kodak (r0k.us, téléchargées par `run.sh`, non recopiées ici) assemblées sans agrandissement, pour garder le détail d'une vraie prise de vue.
- Mémoire réelle : hausse de `VmHWM` (`/proc/self/status`) pendant la fabrication. Mémoire comptée par PHP : `memory_get_peak_usage(true)`.
- Borne : `Imagick::setResourceLimit()` sur `MEMORY` et `MAP`.

## Attendus écrits avant la série

GD plus rapide et compté par `memory_limit` ; Imagick plus lourd et hors de ce compte. Borné, il passe par le disque, donc plus lent.
Témoin : sept images produites, dans le format demandé.

## Limites

Qualité d'image non comparée : à réglage égal, les deux bibliothèques ne rendent pas le même fichier, et les poids ne se comparent pas seuls. ImageMagick en version Q16.

## Rejouer

`bash run.sh 3 && python3 synthese.py`
