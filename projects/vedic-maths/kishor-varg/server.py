"""Local BachelorPulse server with the Python random-question endpoint."""

from __future__ import annotations

import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from question_generator import generate_question


ROOT = Path(__file__).resolve().parents[3]


class BachelorPulseHandler(SimpleHTTPRequestHandler):
    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/vedic-maths-question":
            kind = parse_qs(parsed.query).get("type", ["mixed"])[0]
            try:
                payload = generate_question(kind)
                body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                self.send_response(200)
            except ValueError as error:
                body = json.dumps({"error": str(error)}).encode("utf-8")
                self.send_response(400)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()


def main() -> None:
    os.chdir(ROOT)
    address = ("127.0.0.1", 8000)
    print("BachelorPulse running at http://127.0.0.1:8000/")
    print("Practice page: http://127.0.0.1:8000/projects/vedic-maths/kishor-varg/")
    ThreadingHTTPServer(address, BachelorPulseHandler).serve_forever()


if __name__ == "__main__":
    main()
