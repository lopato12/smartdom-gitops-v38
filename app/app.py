import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

APP_NAME = os.getenv("APP_NAME", "devices")
APP_VERSION = os.getenv("APP_VERSION", "v1.1.0")
PORT = int(os.getenv("PORT", "8118"))

DEVICES = [
    {"id": "dev-38-01", "room": "living-room", "type": "thermostat", "status": "online"},
    {"id": "dev-38-02", "room": "kitchen", "type": "smart-plug", "status": "online"},
]


def build_payload(path: str):
    if path == "/healthz":
        return 200, {"status": "ok", "service": APP_NAME, "version": APP_VERSION}
    if path in ("/", "/devices"):
        return 200, {
            "service": APP_NAME,
            "version": APP_VERSION,
            "variant": 38,
            "devices": DEVICES,
        }
    return 404, {"error": "not found", "path": path}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code, payload = build_payload(self.path)
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", PORT), Handler)
    print(f"Starting {APP_NAME} ({APP_VERSION}) on port {PORT}")
    server.serve_forever()