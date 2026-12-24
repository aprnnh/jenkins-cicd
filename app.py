from http.server import BaseHTTPRequestHandler, HTTPServer


def message():
    return "Hello from my Jenkins CI/CD pipeline, version 2!"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(message().encode())


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
