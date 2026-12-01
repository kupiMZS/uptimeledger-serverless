"""Controlled localhost demo API for UptimeLedger."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from time import sleep


class DemoHandler(BaseHTTPRequestHandler):
    """Provide predictable HTTP test scenarios."""

    def do_GET(self):
        if self.path == "/redirect":
            self.send_response(302)
            self.send_header("Location", "/healthy")
            self.end_headers()
            return

        if self.path == "/healthy":
            status_code = 200
            body = b"Service healthy"

        elif self.path == "/unhealthy":
            status_code = 503
            body = b"Service unavailable"

        elif self.path == "/slow":
            sleep(0.5)
            status_code = 200
            body = b"Slow response"

        else:
            status_code = 404
            body = b"Not found"

        self.send_response(status_code)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        try:
            self.wfile.write(body)
        except BrokenPipeError, ConnectionResetError:
            pass


def main():
    address = ("127.0.0.1", 8765)
    server = ThreadingHTTPServer(address, DemoHandler)

    print("Demo API listening on http://127.0.0.1:8765", flush=True)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping demo API.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
