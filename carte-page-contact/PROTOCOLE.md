# Protocole : la carte d'une page contact, quatre façons de l'intégrer

Écrit le 2026-12-22, avant la série.

## Question

Combien coûte une carte Google Maps en iframe sur une page contact, et que reste-t-il de ce coût avec `loading="lazy"`,
avec une façade au clic, ou avec Leaflet et des tuiles OpenStreetMap ?

## Montage

- Page locale réduite à un titre et à la carte (600 × 400), servie en HTTP local, Chrome headless 1280 × 800, contexte neuf
  à chaque passage, sans bridage, `load` puis 5 s.
- Quatre variantes : iframe visible d'emblée ; iframe `loading="lazy"` 4 000 px plus bas ; façade (`facade.html`, copie de
  l'extrait `google-maps-facade-carte-au-clic` du wiki) mesurée avant puis 5 s après le clic ; Leaflet 1.9.4 servi en local
  avec les tuiles de `tile.openstreetmap.org`.
- Relevé : requêtes et octets de la page et de ses iframes, part de JavaScript, cookies du contexte.
- Adresse d'exemple publique, sans clé d'API ni compte.

## Attendus

- iframe visible : plusieurs dizaines de requêtes, plusieurs centaines de Ko, surtout du JavaScript.
- `loading="lazy"` à 4 000 px : aucune requête vers Google.
- façade : aucune requête avant le clic, le même coût que l'iframe après.
- Leaflet : moins de JavaScript que l'iframe, une dizaine de tuiles.

## Limites

Aucune mesure de temps d'exécution ; Leaflet servi en local, sans compression ; la CMP n'est pas simulée.

## Relancer

`PUPPETEER=<dossier node_modules> bash run.sh 3`
