#!/usr/bin/env python3
"""Serveur du banc redirection-cross-origin-tao : deux origines locales (ports choisis par le système, imprimés)."""
import http.server, threading, time, urllib.parse

PAGE = b"""<!doctype html><title>arrivee</title><body><script>
const n = performance.getEntriesByType('navigation')[0];
document.body.textContent = JSON.stringify({redirectCount: n.redirectCount,
  redirectMs: Math.round(n.redirectEnd - n.redirectStart), referrer: document.referrer});
</script>"""


class R(http.server.BaseHTTPRequestHandler):
    def envoie(self, code, corps=b"", entetes=()):
        self.send_response(code)
        for k, v in entetes:
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(corps))); self.end_headers(); self.wfile.write(corps)

    def do_GET(self):
        u = urllib.parse.urlsplit(self.path); q = dict(urllib.parse.parse_qsl(u.query))
        if u.path == "/__banc":
            return self.envoie(200, b"redirection-cross-origin-tao")
        if u.path == "/hop":
            time.sleep(0.2)
            h = [("Location", q["dest"])]
            if q.get("tao"):
                h.append(("Timing-Allow-Origin", q["tao"]))
            return self.envoie(302, b"", h)
        if u.path == "/depart":
            meta = '<meta name="referrer" content="no-referrer">' if q.get("ref") == "none" else ""
            corps = (f"<!doctype html><title>depart</title>{meta}<script>location.href = "
                     f"{q['cible']!r};</script>").encode()
            return self.envoie(200, corps, [("Content-Type", "text/html")])
        return self.envoie(200, PAGE, [("Content-Type", "text/html")])

    def log_message(self, *a):
        pass


ports = []
for _ in range(2):
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), R)
    ports.append(s.server_address[1])
    threading.Thread(target=s.serve_forever, daemon=True).start()
print(f"ports {ports[0]} {ports[1]}", flush=True)
while True:
    time.sleep(3600)
