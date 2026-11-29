#!/usr/bin/env python3
"""Lokale Vorschau von ../site unter /wahl-optik-entwurf/ mit noindex-Header (aus Praxis Piller übernommen)."""
import http.server, functools, os, sys
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8770
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if path.startswith("/wahl-optik-entwurf/"):
            path = path[len("/wahl-optik-entwurf"):]
        return super().translate_path(path)
    def end_headers(self):
        self.send_header("X-Robots-Tag", "noindex, nofollow")
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()
    def list_directory(self, path):
        self.send_error(404); return None
    def send_error(self, code, message=None, explain=None):
        if code == 404:
            body = open(os.path.join(SITE, "404.html"), "rb").read()
            self.send_response(404); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body); return
        super().send_error(code, message, explain)
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(H, directory=SITE)).serve_forever()
