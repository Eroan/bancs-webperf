import subprocess as sp, os, json, urllib.request, statistics as st
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import PIL
W = Path(os.environ["TRAVAIL"]); W.mkdir(exist_ok=True); H = Path(__file__).parent
S = [W / f"kodim{n:02d}.png" for n in (1, 3, 5, 7, 13, 15, 19, 23)]
for s in S:
    if not s.exists(): s.write_bytes(urllib.request.urlopen(f"https://r0k.us/graphics/kodak/kodak/{s.name}", timeout=60).read())
v = W / "visuel.png"; im = Image.new("RGB", (768, 512), (250, 240, 225)); d = ImageDraw.Draw(im); d.rectangle((0, 256, 768, 512), fill=(20, 30, 110))
for i, t in enumerate((18, 26, 40)):
    f = ImageFont.load_default(t); d.text((30, 20 + 70 * i), "Livraison offerte des 50 euros", fill=(220, 0, 20), font=f); d.text((30, 280 + 70 * i), "Livraison offerte des 50 euros", fill=(255, 40, 40), font=f)
im.save(v)
def x(*a): return sp.run([str(b) for b in a], check=True, capture_output=True, text=True).stdout.strip()
def score(s, f):
    p = W / "dec.png"
    if f.suffix == ".avif": x("avifdec", f, p)
    elif f.suffix == ".webp": x("dwebp", f, "-o", p)
    else: Image.open(f).convert("RGB").save(p)
    return float(x("ssimulacra2", s, p).split()[-1])
C = {}
for q in (45, 50, 55, 60, 65, 70, 75, 80): C[f"avifenc -q {q} -y 420"] = (".avif", lambda s, o, q=q: x("avifenc", "-q", q, "-y", "420", s, o))
for q in (50, 55, 60, 65): C[f"avifenc -q {q} (4:4:4)"] = (".avif", lambda s, o, q=q: x("avifenc", "-q", q, "-y", "444", s, o))
for q in (75, 80, 85, 90): C[f"cwebp -q {q}"] = (".webp", lambda s, o, q=q: x("cwebp", "-quiet", "-q", q, "-m", "6", s, "-o", o))
for q in (75, 80, 85): C[f"cwebp -q {q} -sharp_yuv"] = (".webp", lambda s, o, q=q: x("cwebp", "-quiet", "-q", q, "-m", "6", "-sharp_yuv", s, "-o", o))
for q in (75, 80, 85): C[f"JPEG Pillow {q} 4:2:0"] = (".jpg", lambda s, o, q=q: Image.open(s).convert("RGB").save(o, quality=q, optimize=True, progressive=True))
for n, code in {"sharp avif() par défaut": "avif()", "sharp webp() par défaut": "webp()", "sharp avif q60 4:2:0": "avif({quality:60,chromaSubsampling:'4:2:0'})"}.items():
    C[n] = (".avif" if "avif" in code else ".webp", lambda s, o, code=code: x("node", "-e", f"require(process.env.SHARP)(process.argv[1]).{code}.toFile(process.argv[2])", s, o))
r = {"versions": {"avifenc": x("avifenc", "--version").splitlines()[0], "cwebp": x("cwebp", "-version").splitlines()[0], "Pillow": PIL.__version__, "sharp": x("node", "-p", "JSON.stringify(require(process.env.SHARP).versions)")}, "cas": {}}
for n, (e, f) in C.items():
    L = []
    for s in S + [v]:
        o = W / ("o" + e); o.unlink(missing_ok=True); f(s, o); L.append([s.name, o.stat().st_size, score(s, o)])
    r["cas"][n] = L; print(n, L[-1], flush=True)
(H / "brut/releve.json").write_text(json.dumps(r, indent=1))
l = ["# Résultats", "", f"Versions : {json.dumps(r['versions'], ensure_ascii=False)}", "", "| Encodage | Ko, médiane des 8 photos | SSIMULACRA2, médiane (mini) | Visuel à texte : Ko | Visuel : SSIMULACRA2 |", "|---|---|---|---|---|"]
for n, L in r["cas"].items():
    p = L[:-1]; l.append(f"| {n} | {st.median(a[1] for a in p)/1000:.1f} | {st.median(a[2] for a in p):.1f} ({min(a[2] for a in p):.1f}) | {L[-1][1]/1000:.1f} | {L[-1][2]:.1f} |")
(H / "RESULTATS.md").write_text("\n".join(l) + "\n"); print("\n".join(l))
