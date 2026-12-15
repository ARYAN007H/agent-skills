import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

from pulsepay.auth import verify_webhook
from pulsepay.db import save_event


def dispatch_request(method: str, path: str, body: bytes = b"", signature: str = "") -> tuple[int, dict]:
    if method == "GET" and path == "/health":
        return 200, {"ok": True}
    if method == "POST" and path == "/webhook":
        if not verify_webhook(body, signature):
            return 401, {"error": "invalid signature"}
        event = json.loads(body.decode() or "{}")
        result = save_event(event)
        return 200, result
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, payload = dispatch_request("GET", self.path)
        self._send(status, payload)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length)
        sig = self.headers.get("X-Stripe-Signature", "")
        status, payload = dispatch_request("POST", self.path, body, sig)
        self._send(status, payload)

    def _send(self, status: int, payload: dict):
        raw = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(raw)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
