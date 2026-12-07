"""Minimal HTTP API for the job feed: GET /jobs?city=Pune&q=analyst"""
import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from jobfeed.feed import load, search


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/jobs":
            self.send_error(404)
            return
        params = parse_qs(parsed.query)
        city = params.get("city", [None])[0]
        q = params.get("q", [None])[0]
        body = json.dumps(search(load(), city=city, role_contains=q)).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
