#!/usr/bin/env python3
"""Télécharge chaque paquet (npm pack, version figée) dans un dossier temporaire et pèse le fichier qu'une page charge : octets et gzip -9."""
import datetime, gzip, json, subprocess, tarfile, tempfile, urllib.request
from pathlib import Path
F = [  # famille, nom, paquet, version, fichiers chargés par une page
 ("Liste déroulante", "Select2 (jQuery requis)", "select2", "4.2.0", ["dist/js/select2.min.js", "dist/css/select2.min.css"]),
 ("Liste déroulante", "Choices.js", "choices.js", "11.2.4", ["public/assets/scripts/choices.min.js", "public/assets/styles/choices.min.css"]),
 ("Liste déroulante", "Tom Select (complet)", "tom-select", "2.7.0", ["dist/js/tom-select.complete.min.js", "dist/css/tom-select.min.css"]),
 ("Visionneuse", "Fancybox 6", "@fancyapps/ui", "6.1.15", ["dist/fancybox/fancybox.umd.js", "dist/fancybox/fancybox.css"]),
 ("Visionneuse", "GLightbox", "glightbox", "3.3.1", ["dist/js/glightbox.min.js", "dist/css/glightbox.min.css"]),
 ("Visionneuse", "PhotoSwipe 5 (amorce)", "photoswipe", "5.4.4", ["dist/photoswipe-lightbox.esm.min.js", "dist/photoswipe.css"]),
 ("Visionneuse", "PhotoSwipe 5 (cœur, à l'ouverture)", "photoswipe", "5.4.4", ["dist/photoswipe.esm.min.js"]),
 ("Visionneuse", "Magnific Popup (jQuery requis)", "magnific-popup", "1.2.0", ["dist/jquery.magnific-popup.min.js", "dist/magnific-popup.css"]),
 ("Animation Lottie", "lottie-web complet", "lottie-web", "5.13.0", ["build/player/lottie.min.js"]),
 ("Animation Lottie", "lottie-web léger (SVG, sans expressions)", "lottie-web", "5.13.0", ["build/player/lottie_light.min.js"]),
 ("Animation Lottie", "dotlottie-web (script et moteur WebAssembly)", "@lottiefiles/dotlottie-web", "0.84.0", ["dist/index.js", "dist/dotlottie-player.wasm"]),
 ("Animation au défilement", "AOS", "aos", "2.3.4", ["dist/aos.js", "dist/aos.css"]),
 ("Animation au défilement", "WOW.js", "wowjs", "2.1.0", ["dist/wow.min.js"]),
 ("Animation au défilement", "Animate.css", "animate.css", "4.1.1", ["animate.min.css"]),
 ("Animation au défilement", "GSAP et ScrollTrigger", "gsap", "3.15.1", ["dist/gsap.min.js", "dist/ScrollTrigger.min.js"]),
 ("Dépendance", "jQuery", "jquery", "3.7.1", ["dist/jquery.min.js"]),
]
WOO = "11.4.1"; URL = f"https://plugins.svn.wordpress.org/woocommerce/tags/{WOO}/assets/"
def pese(b): return {"octets": len(b), "gzip": len(gzip.compress(b, 9, mtime=0))}
out = []
with tempfile.TemporaryDirectory() as t:
    for fam, nom, paquet, v, fichiers in F:
        nom_tgz = subprocess.run(["npm", "pack", f"{paquet}@{v}", "--silent"], cwd=t, capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]
        with tarfile.open(Path(t) / nom_tgz) as z:
            out.append({"famille": fam, "nom": nom, "version": v, "fichiers": {f: pese(z.extractfile("package/" + f).read()) for f in fichiers}})
fs = {}
for f in ("js/selectWoo/selectWoo.full.min.js", "css/select2.css"):
    with urllib.request.urlopen(URL + f, timeout=60) as r: fs[f] = pese(r.read())
out.insert(1, {"famille": "Liste déroulante", "nom": "SelectWoo 1.0.10 livré par WooCommerce (jQuery requis)", "version": WOO, "fichiers": fs})
(Path(__file__).parent / "brut" / "serie.json").write_text(json.dumps({"date": datetime.date.today().isoformat(), "mesures": out}, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "mesures")
