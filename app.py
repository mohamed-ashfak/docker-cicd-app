"""Small demo web app for a DevOps portfolio project.

Uses only the Python standard library so it runs anywhere with python3,
with no pip installs needed. Endpoints:
  /        -> JSON greeting with app name/version from environment
  /health  -> JSON health status (used by Docker/Kubernetes health checks)
"""

import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

APP_NAME = os.environ.get("APP_NAME", "docker-cicd-app")
APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")
PORT = int(os.environ.get("PORT", "8080"))


def health_payload():
    return {"status": "ok", "app": APP_NAME, "version": APP_VERSION}


def home_payload():
    return {
        "message": "Hello from a containerised app with CI/CD!",
        "app": APP_NAME,
        "version": APP_VERSION,
    }


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body, code = health_payload(), 200
        elif self.path == "/":
            body, code = home_payload(), 200
        else:
            body, code = {"error": "not found"}, 404
        data = json.dumps(body).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):  # keep logs simple and readable
        print("%s - %s" % (self.address_string(), fmt % args))


def main():
    server = HTTPServer(("0.0.0.0", PORT), Handler)
    print(f"{APP_NAME} v{APP_VERSION} listening on port {PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()
