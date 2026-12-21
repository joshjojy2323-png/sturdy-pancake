"""
Zero-dependency local SPA dev server for Farewell 2026.
Serves static assets normally and routes /admin (and any SPA path) to index.html.

Usage:
    python server.py
    python server.py 8080
"""

import mimetypes
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("text/css", ".css")
mimetypes.add_type("image/svg+xml", ".svg")


class SPAHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT_DIR, **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        rel = parsed.path.lstrip("/")
        full = os.path.normpath(os.path.join(ROOT_DIR, rel))

        # Prevent directory traversal outside ROOT_DIR
        if not full.startswith(ROOT_DIR):
            self.send_error(403, "Forbidden")
            return

        if rel and os.path.isfile(full):
            return super().do_GET()

        # Fallback SPA route (e.g. /admin -> /index.html)
        self.path = "/index.html"
        return super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5173
    server = ThreadingHTTPServer(("127.0.0.1", port), SPAHandler)
    print(f"Farewell 2026 running at http://127.0.0.1:{port}")
    print(f"Admin & QR page at      http://127.0.0.1:{port}/admin")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
        server.server_close()


if __name__ == "__main__":
    main()
