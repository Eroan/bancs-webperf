#!/usr/bin/env python3
"""Banc : rafales de requêtes contre nginx (conteneur redémarré avant chaque scénario, pour repartir d'une zone vide).
Écrit brut/serie-<image>.json. Usage : banc.py <port> <nom du conteneur> <étiquette de l'image>"""
import json, subprocess, sys, time, urllib.request, urllib.error, datetime

port, conteneur, image = sys.argv[1], sys.argv[2], sys.argv[3]
O = f"http://127.0.0.1:{port}"
GPT = "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.2; +https://openai.com/gptbot)"
NAV = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36"
META = "meta-externalagent/1.1 (+https://developers.facebook.com/docs/sharing/webmasters/crawler)"

def statut(chemin, ua):
    try:
        with urllib.request.urlopen(urllib.request.Request(O + chemin, headers={"User-Agent": ua}), timeout=5) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code

def redemarrer():
    subprocess.run(["docker", "restart", conteneur], check=True, capture_output=True)
    for _ in range(50):
        try:
            if statut("/", NAV) == 200:
                return
        except Exception:
            pass
        time.sleep(0.1)
    sys.exit("BANC ABSENT après redémarrage")

def rafale(chemin, ua, nombre, intervalle):
    redemarrer()
    debut, releves = time.monotonic(), []
    for i in range(nombre):
        cible = debut + i * intervalle
        time.sleep(max(0, cible - time.monotonic()))
        releves.append([round(time.monotonic() - debut, 1), statut(chemin, ua)])
    return releves

version = subprocess.run(["docker", "exec", conteneur, "nginx", "-v"], capture_output=True, text=True).stderr.strip()
realip = "--with-http_realip_module" in subprocess.run(["docker", "exec", conteneur, "nginx", "-V"], capture_output=True, text=True).stderr
scenarios = {
    "30 requêtes de GPTBot en 10 s vers /panier/": rafale("/panier/", GPT, 30, 10 / 30),
    "30 requêtes d'un navigateur en 10 s vers /panier/": rafale("/panier/", NAV, 30, 10 / 30),
    "30 requêtes de meta-externalagent (minuscules) en 10 s vers /panier/": rafale("/panier/", META, 30, 10 / 30),
    "30 requêtes de GPTBot en 10 s vers /?wc-ajax=get_refreshed_fragments": rafale("/?wc-ajax=get_refreshed_fragments", GPT, 30, 10 / 30),
    "30 requêtes de GPTBot en 10 s vers / (page de contenu)": rafale("/", GPT, 30, 10 / 30),
    "GPTBot, une requête toutes les 0,2 s pendant 61 s vers /panier/": rafale("/panier/", GPT, 306, 0.2),
}
json.dump({"date": datetime.datetime.now().isoformat(timespec="seconds"), "image": image, "version": version, "realip": realip, "scenarios": scenarios},
          open(f"brut/serie-{image.replace(':', '-')}.json", "w"), ensure_ascii=False, indent=1)
print(f"écrit brut/serie-{image.replace(':', '-')}.json ; {version}")
