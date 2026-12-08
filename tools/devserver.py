"""Tiny local static server that mimics Cloudflare Pages' 404 behaviour.

Missing paths get gastonia-land-clearing/404.html served *at the requested URL* with a
404 status, exactly like production. Used by tools/screenshots.ps1 to capture the 404 page
on a nested URL, so broken relative asset paths show up as an unstyled screenshot.

Usage:  python tools/devserver.py [port]      (default 8765, binds 127.0.0.1)
"""
import os, sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "gastonia-land-clearing")


class PagesHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # /__mobile?src=/path/&h=4000 -> same-origin 390px iframe wrapper for mobile screenshots.
        # (A file:/// wrapper around an http:// iframe is cross-origin, so headless Chrome's
        #  --virtual-time-budget doesn't apply inside it and scroll-reveal is captured mid-fade.)
        if self.path.startswith("/__mobile?"):
            from urllib.parse import urlsplit, parse_qs
            from html import escape
            qs = parse_qs(urlsplit(self.path).query)
            src = qs.get("src", ["/"])[0]
            h = int(qs.get("h", ["4000"])[0])
            body = (f"<body style='margin:0'><iframe src='{escape(src, quote=True)}' "
                    f"style='border:0;width:390px;height:{h}px'></iframe></body>").encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def send_error(self, code, message=None, explain=None):
        p404 = os.path.join(SITE, "404.html")
        if code == 404 and os.path.isfile(p404):
            body = open(p404, "rb").read()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)
            return
        super().send_error(code, message, explain)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    ThreadingHTTPServer(("127.0.0.1", port), partial(PagesHandler, directory=SITE)).serve_forever()
