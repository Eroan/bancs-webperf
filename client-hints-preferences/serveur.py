#!/usr/bin/env python3
"""Serveur du banc client-hints-preferences : demande six hints par Accept-CH et Critical-CH, journalise ce qui arrive.
Usage : serveur.py <journal.jsonl>  (port choisi par le système, imprimé sur la sortie)."""
import http.server, json, sys

HINTS = ["Sec-CH-Prefers-Color-Scheme", "Sec-CH-Prefers-Reduced-Motion", "Sec-CH-Prefers-Reduced-Transparency",
         "Sec-CH-Prefers-Contrast", "Sec-CH-Forced-Colors", "Sec-CH-Prefers-Reduced-Data"]
JOURNAL = sys.argv[1]


class R(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/__banc":
            b = b"client-hints-preferences"
            self.send_response(200); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
            return
        recu = {k.lower(): v for k, v in self.headers.items()
                if k.lower().startswith("sec-ch-prefers") or k.lower().startswith("sec-ch-forced")}
        with open(JOURNAL, "a") as f:
            f.write(json.dumps({"chemin": self.path, "hints": recu, "user_agent": "User-Agent" in self.headers}) + "\n")
        b = b"<!doctype html><title>ch</title><p>ok"
        self.send_response(200)
        self.send_header("Accept-CH", ", ".join(HINTS)); self.send_header("Critical-CH", ", ".join(HINTS))
        self.send_header("Content-Type", "text/html"); self.send_header("Content-Length", str(len(b)))
        self.end_headers(); self.wfile.write(b)

    def log_message(self, *a):
        pass


s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), R)
print(f"port {s.server_address[1]}", flush=True)
s.serve_forever()
