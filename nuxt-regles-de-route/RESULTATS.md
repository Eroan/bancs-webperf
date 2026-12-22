# Résultats : règles de route de Nuxt sous un serveur Node

nuxt 4.7.1 vue 3.5.48 node v26.13.0. Durée de `swr` et `isr` : 5 s.

## En-tête et fraîcheur

| Page | `Cache-Control` | Heure rendue, 1 s après | 6 s après la 1re lecture | Lecture suivante |
|---|---|---|---|---|
| `/ssr` | absent | différente | différente | différente |
| `/prerendu` | absent | identique | identique | identique |
| `/swr` | s-maxage=5, stale-while-revalidate | identique | identique | différente |
| `/isr` | absent | différente | différente | différente |
| `/client` | absent | sans objet | sans objet | sans objet |
| `/sans-script` | absent | différente | différente | différente |
| `/entetes` | public, max-age=0, s-maxage=300 | différente | différente | différente |

« identique » : même heure que la lecture de référence, la page vient d'un cache ou du build.

## HTML et JavaScript servis

| Page | HTML (octets) | `<h1>` dans le HTML | Fichiers JavaScript référencés | Octets | gzip -6 |
|---|---|---|---|---|---|
| `/ssr` | 1371 | 1 | 4 | 211925 | 78246 |
| `/prerendu` | 1539 | 1 | 4 | 211935 | 78252 |
| `/swr` | 1426 | 1 | 4 | 211925 | 78247 |
| `/isr` | 1426 | 1 | 4 | 211925 | 78249 |
| `/client` | 1150 | 0 | 4 | 211931 | 78251 |
| `/sans-script` | 1234 | 1 | 0 | 0 | 0 |
| `/entetes` | 1379 | 1 | 4 | 211933 | 78249 |

## fichier /_nuxt/

```text
HTTP/1.1 200 OK
cache-control: public, max-age=31536000, immutable
ETag: "2a90d-8uYRHjVpOqdCLtLG63VQ9Brm57E"
```

## /_payload.json

```text
prerendu : HTTP 200
swr : HTTP 200
isr : HTTP 200
ssr : HTTP 404
```

## Exemples publiés dans la fiche

`app-exemples/`, versions dans `package-lock.json`.

```text
npm warn install-scripts
npm warn install-scripts Run `npm install-scripts ls` to review, or `npm install-scripts approve <pkg>` to allow.
image créée
nuxt build : code 0
## /
HTTP/1.1 200 OK
h1 dans le HTML : 1
## /blog/a
HTTP/1.1 200 OK
h1 dans le HTML : 1
## /produits/a
HTTP/1.1 200 OK
cache-control: s-maxage=3600, stale-while-revalidate
h1 dans le HTML : 1
## /compte
HTTP/1.1 200 OK
h1 dans le HTML : 0
## image du haut
<img width="1200" height="600" data-nuxt-img sizes="(max-width: 767px) 100vw, 1200px" srcset="/_ipx/f_webp&amp;s_1x1/une.jpg 1w, /_ipx/f_webp&amp;s_2x2/une.jpg 2w, /_ipx/f_webp&amp;s_1200x600/une.jpg 1200w, /_ipx/f_webp&amp;s_2400x1200/une.jpg 2400w" onerror="this.setAttribute(&#39;data-error&#39;, 1)" loading="eager" src="/_ipx/f_webp&amp;s_2400x1200/une.jpg">
<img width="1200" height="600" data-nuxt-img srcset="/_ipx/f_webp&amp;s_1200x600/une.jpg 1x, /_ipx/f_webp&amp;s_2400x1200/une.jpg 2x" onerror="this.setAttribute(&#39;data-error&#39;, 1)" loading="lazy" src="/_ipx/f_webp&amp;s_1200x600/une.jpg">
<link rel="preload" as="image" href="/_ipx/f_webp&s_2400x1200/une.jpg" imagesizes="(max-width: 767px) 100vw, 1200px" imagesrcset="/_ipx/f_webp&s_1x1/une.jpg 1w, /_ipx/f_webp&s_2x2/une.jpg 2w, /_ipx/f_webp&s_1200x600/une.jpg 1200w, /_ipx/f_webp&s_2400x1200/une.jpg 2400w" fetchpriority="high">
variantes :
/_ipx/f_webp&amp;s_1200x600/une.jpg HTTP 200 image/webp 1374 octets
/_ipx/f_webp&amp;s_1x1/une.jpg HTTP 200 image/webp 60 octets
/_ipx/f_webp&amp;s_2400x1200/une.jpg HTTP 200 image/webp 5196 octets
/_ipx/f_webp&amp;s_2x2/une.jpg HTTP 200 image/webp 60 octets
## écritures de sizes : sm:100vw md:1200px, la même avec preload, puis 100vw sm:50vw md:400px (exemple de la documentation)
<link rel="preload" as="image" href="/_ipx/f_webp&s_2400x1200/une.jpg" imagesizes="(max-width: 767px) 100vw, 1200px" imagesrcset="/_ipx/f_webp&s_640x320/une.jpg 640w, /_ipx/f_webp&s_1200x600/une.jpg 1200w, /_ipx/f_webp&s_1280x640/une.jpg 1280w, /_ipx/f_webp&s_2400x1200/une.jpg 2400w" fetchpriority="high">
<img width="1200" height="600" data-nuxt-img sizes="(max-width: 767px) 100vw, 1200px" srcset="/_ipx/f_webp&amp;s_640x320/une.jpg 640w, /_ipx/f_webp&amp;s_1200x600/une.jpg 1200w, /_ipx/f_webp&amp;s_1280x640/une.jpg 1280w, /_ipx/f_webp&amp;s_2400x1200/une.jpg 2400w" src="/_ipx/f_webp&amp;s_2400x1200/une.jpg">
<img width="1200" height="600" data-nuxt-img sizes="(max-width: 767px) 100vw, 1200px" srcset="/_ipx/f_webp&amp;s_640x320/une.jpg 640w, /_ipx/f_webp&amp;s_1200x600/une.jpg 1200w, /_ipx/f_webp&amp;s_1280x640/une.jpg 1280w, /_ipx/f_webp&amp;s_2400x1200/une.jpg 2400w" loading="eager" src="/_ipx/f_webp&amp;s_2400x1200/une.jpg">
<img width="1200" height="600" data-nuxt-img sizes="(max-width: 639px) 100vw, (max-width: 767px) 50vw, 400px" srcset="/_ipx/f_webp&amp;s_1x1/une.jpg 1w, /_ipx/f_webp&amp;s_2x2/une.jpg 2w, /_ipx/f_webp&amp;s_320x160/une.jpg 320w, /_ipx/f_webp&amp;s_400x200/une.jpg 400w, /_ipx/f_webp&amp;s_640x320/une.jpg 640w, /_ipx/f_webp&amp;s_800x400/une.jpg 800w" src="/_ipx/f_webp&amp;s_800x400/une.jpg">
## polices
@font-face{font-family:Poppins Fallback\: Arial;src:local(Arial),local(Arial Regular),local(Arial-Regular),local(ArialMT);size-adjust:112.158%;ascent-override:93.6182%;descent-override:31.2061%;line-gap-override:8.916%;unicode-range:U+0-2CC,U+2CE-2D7,U+2DA,U+2
@font-face{font-family:Poppins Fallback\: Helvetica Neue;src:local(Helvetica Neue),local(Helvetica Neue Regular),local(HelveticaNeue-Regular),local(HelveticaNeue);size-adjust:111.111%;ascent-override:94.5%;descent-override:31.5%;line-gap-override:9%;unicode-ra
@font-face{font-family:Poppins Fallback\: Liberation Sans;src:local(Liberation Sans),local(Liberation Sans Regular),local(LiberationSans-Regular);size-adjust:112.158%;ascent-override:93.6182%;descent-override:31.2061%;line-gap-override:8.916%;unicode-range:U+0
@font-face{font-family:Poppins Fallback\: Noto Sans;src:local(Noto Sans),local(Noto Sans Regular),local(NotoSans-Regular);size-adjust:105.485%;ascent-override:99.54%;descent-override:33.18%;line-gap-override:9.48%;unicode-range:U+0-2CC,U+2CE-2D7,U+2DA,U+2DC-2F
@font-face{font-family:Poppins Fallback\: Segoe UI;src:local(Segoe UI),local(Segoe UI Regular),local(SegoeUI-Regular),local(SegoeUI);size-adjust:112.775%;ascent-override:93.1055%;descent-override:31.0352%;line-gap-override:8.8672%;unicode-range:U+0-2CC,U+2CE-2
@font-face{font-family:Poppins;src:local(Poppins Bold Italic),url(./fonts/Frl-0lca6iN16O6CMYiwM6ax86Q5R_bLGbMZzjkqtsc-oWkDiyrUHWQy7UF6_WvmJNx-V1oj55xPHvFTcsfDz-0.woff2)format("woff2");font-display:swap;unicode-range:U+100-2BA,U+2BD-2C5,U+2C7-2CC,U+2CE-2D7,U+2D
0
fichiers de police : 8, dossiers : .output/public/_nuxt/fonts 
HTTP/1.1 200 OK
cache-control: public, max-age=31536000, immutable
Content-Type: font/woff2
## hook build:manifest
indices prefetch sans le hook : 0
nuxt build avec le hook : code 0
indices prefetch avec le hook : 0
nuxt analyze --no-serve : code 0
│  Do not deploy analyze results! Use nuxt build before deploying.  │
│                                                                   │
├───────────────────────────────────────────────────────────────────╯
◆ ✨ Analysis build complete!
```
