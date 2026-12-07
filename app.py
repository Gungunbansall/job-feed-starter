"""Tiny web server: GET /jobs?city=Pune&q=analyst  ->  JSON list of jobs."""
import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from jobfeed.feed import load, search

JOBS = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json"))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/jobs":
            return self.send_json(404, {"error": "try /jobs?city=Pune&q=analyst"})
        params = parse_qs(url.query)
        city = params.get("city", [None])[0]
        q = params.get("q", [None])[0]
        fresher_only = params.get("fresher_only", ["true"])[0].lower() != "false"
        self.send_json(200, search(JOBS, city=city, role_contains=q, fresher_only=fresher_only))

    def send_json(self, status, data):
        body = json.dumps(data, indent=1).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Running on http://localhost:{port}/jobs")
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
