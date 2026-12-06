# Cible des sondes du banc uptime-kuma-alertes : /page suit la phase écrite dans le fichier MODE ; /webhook journalise
# chaque notification reçue. Journaux JSON par ligne, horodatés en secondes epoch (préfixe des fichiers : SORTIE).
import http.server, json, os, sys, time
SORTIE, MODE = os.environ["SORTIE"], os.environ["MODE"]
HAUT = b"<!doctype html><html><head><title>Banc supervision</title></head><body><header>Banc supervision</header><main>"
BAS = b"</main><footer>pied-de-page-banc</footer></body></html>"
def journal(nom, d):
    with open(f"{SORTIE}-{nom}.jsonl", "a") as f: f.write(json.dumps({"t": round(time.time(), 3), **d}, ensure_ascii=False) + "\n")
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/__banc"):
            self.send_response(200); self.end_headers(); self.wfile.write(b"uptime-kuma-alertes"); return
        mode = open(MODE).read().strip()
        journal("acces", {"chemin": self.path, "mode": mode})
        if mode == "erreur":
            self.send_response(500); self.end_headers(); self.wfile.write(b"erreur"); return
        corps = HAUT + b"x" * 2000 + (BAS if mode == "ok" else b"")   # tronque : 200, corps coupé avant </html>
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(corps))); self.end_headers(); self.wfile.write(corps)
    def do_POST(self):
        b = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            j = json.loads(b); hb = j.get("heartbeat") or {}
            journal("alertes", {"sonde": (j.get("monitor") or {}).get("name"), "status": hb.get("status"), "msg": j.get("msg")})
        except Exception:
            journal("alertes", {"brut": b[:200].decode("utf-8", "replace")})
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self, *a): pass
s = http.server.ThreadingHTTPServer(("0.0.0.0", 0), H)
print(s.server_address[1], flush=True)
s.serve_forever()
