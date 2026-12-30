import os
from http.server import HTTPServer, SimpleHTTPRequestHandler


class AppHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path == "/bar":
            self.path = "/index.html"
        return super().do_GET()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 80))
    server = HTTPServer(("0.0.0.0", port), AppHandler)
    print(f"Serving Yogeswar's Python app on port {port}...")
    server.serve_forever()
