#!/usr/bin/env python3
"""Synthèse du banc docker-desktop-memoire-vmm : lit brut/*.tsv et brut/*.meminfo, écrit RESULTATS.md.

Chaque chiffre repris ailleurs (wiki, newsletter) est imprimé ici. Médiane [min, max] sur les passages valides.
"""
import glob
import os
import statistics
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
BRUT = os.path.join(ICI, "brut")
GIO = 1024 * 1024  # Kio -> Gio
SEUIL_KIO = 256 * 1024  # retour : RSS sous « avant + 256 Mio »
VARIANTES = ["tmpfs-alea", "cache-volume", "tmpfs"]  # tmpfs : série 1, /dev/zero, présentée à part


def lire_tsv(chemin):
    lignes = []
    with open(chemin) as f:
        for l in f:
            t, phase, rss = l.rstrip("\n").split("\t")
            lignes.append((float(t), phase, int(rss)))
    return lignes


def lire_meminfo(chemin):
    m = {}
    with open(chemin) as f:
        for l in f:
            phase, cle, val = l.rstrip("\n").split("\t")
            m[(phase, cle.rstrip(":"))] = int(val)
    return m


def fmt(vals, dec=2, unite=""):
    if not vals:
        return "aucune valeur"
    return f"{statistics.median(vals):.{dec}f}{unite} [{min(vals):.{dec}f}, {max(vals):.{dec}f}]"


def apres_a(lignes, t_sortie, s):
    """RSS du premier relevé « apres » au moins s secondes après le premier relevé « apres »."""
    for t, ph, rss in lignes:
        if ph == "apres" and t >= t_sortie + s:
            return rss
    return None


def main():
    machine = open(os.path.join(BRUT, "machine.txt")).read().strip() + "\n--- série 2\n" + (open(os.path.join(BRUT, "machine-serie2.txt")).read().strip() if os.path.exists(os.path.join(BRUT, "machine-serie2.txt")) else "absente")
    sortie = ["# Résultats : mémoire rendue à l'hôte par Docker VMM après un conteneur", "",
              "Produit par `synthese.py` à partir de `brut/`. Protocole : `PROTOCOLE.md`.", "",
              "## Machine", "", "```", machine, "```", ""]
    for v in VARIANTES:
        fichiers = sorted(glob.glob(os.path.join(BRUT, f"{v}-[0-9][0-9].tsv")))
        if not fichiers:
            print(f"ÉCHEC : aucun passage pour {v}")
            sys.exit(1)
        avant, pic, a30, a60, a120, delais, valides, invalides, retours = [], [], [], [], [], [], 0, [], 0
        pics_ecartes, delais_tous, complets = [], [], 0
        cached_fin, shmem_fin, cached_apres, shmem_apres, free_avant, free_apres = [], [], [], [], [], []
        for f in fichiers:
            n = os.path.basename(f)[:-4]
            L = lire_tsv(f)
            av = [r for _, ph, r in L if ph == "avant"]
            pe = [r for _, ph, r in L if ph == "pendant"]
            ap = [(t, r) for t, ph, r in L if ph == "apres"]
            if len(av) != 5 or not pe or len(ap) < 120:
                invalides.append(f"{n} (relevés incomplets : {len(av)}/{len(pe)}/{len(ap)})")
                continue
            ra = statistics.mean(av)
            rp = max(pe + [ap[0][1]])
            complets += 1
            dt = next((t - ap[0][0] for t, r in ap if r < ra + SEUIL_KIO), None)
            if dt is not None:
                delais_tous.append(dt)
            if v.startswith("tmpfs") and rp - ra < 3 * GIO:
                invalides.append(f"{n} (témoin positif : pic +{(rp - ra) / GIO:.2f} Gio < 3 Gio)")
                pics_ecartes.append((rp - ra) / GIO)
                continue
            valides += 1
            t0 = ap[0][0]
            avant.append(ra / GIO)
            pic.append(rp / GIO)
            a30.append(apres_a(L, t0, 30) / GIO)
            a60.append(apres_a(L, t0, 60) / GIO)
            a120.append(ap[-1][1] / GIO)
            d = next((t - t0 for t, r in ap if r < ra + SEUIL_KIO), None)
            if d is not None:
                retours += 1
                delais.append(d)
            mi = os.path.join(BRUT, f"{n}.meminfo")
            if os.path.exists(mi):
                m = lire_meminfo(mi)
                cached_fin.append(m.get(("fin-charge", "Cached"), 0) / GIO)
                shmem_fin.append(m.get(("fin-charge", "Shmem"), 0) / GIO)
                cached_apres.append(m.get(("apres", "Cached"), 0) / GIO)
                shmem_apres.append(m.get(("apres", "Shmem"), 0) / GIO)
                free_avant.append(m.get(("avant", "MemFree"), 0) / GIO)
                free_apres.append(m.get(("apres", "MemFree"), 0) / GIO)
        titre = {"tmpfs": "`tmpfs` (série 1, /dev/zero, témoin en échec sur la moitié des passages : voir PROTOCOLE.md)", "tmpfs-alea": "`tmpfs-alea` (série 2, /dev/urandom)", "cache-volume": "`cache-volume` (séries 1 et 2)"}[v]
        sortie += [f"## Variante {titre}", "",
                   f"Passages valides : {valides}/{len(fichiers)}" + (f" ; écartés : {', '.join(invalides)}" if invalides else ""), "",
                   "| Relevé (RSS de `com.docker.sailor`, Gio) | Médiane [min, max] |", "|---|---|",
                   f"| Avant (moyenne de 5 relevés) | {fmt(avant)} |",
                   f"| Pic pendant la charge | {fmt(pic)} |",
                   f"| 30 s après la sortie | {fmt(a30)} |",
                   f"| 60 s après la sortie | {fmt(a60)} |",
                   f"| 120 s après la sortie | {fmt(a120)} |", "",
                   f"Retour sous « avant + 256 Mio » dans les 120 s : {retours}/{valides} passages ; délai {fmt(delais, 0, ' s')}.", "",
                   f"Tous passages complets, témoin compris : retour dans les 120 s pour {len(delais_tous)}/{complets} ; délai {fmt(delais_tous, 0, ' s')}"
                   + (f" ; hausse au pic des passages écartés : {fmt(pics_ecartes, 2, ' Gio')}." if pics_ecartes else "."), "",
                   "| Côté VM (`/proc/meminfo`, Gio) | Médiane [min, max] |", "|---|---|",
                   f"| MemFree avant | {fmt(free_avant)} |",
                   f"| Cached à la fin de la charge | {fmt(cached_fin)} |",
                   f"| Shmem à la fin de la charge | {fmt(shmem_fin)} |",
                   f"| Cached 120 s après | {fmt(cached_apres)} |",
                   f"| Shmem 120 s après | {fmt(shmem_apres)} |",
                   f"| MemFree 120 s après | {fmt(free_apres)} |", ""]
    open(os.path.join(ICI, "RESULTATS.md"), "w").write("\n".join(sortie))
    print("\n".join(sortie))


if __name__ == "__main__":
    main()
