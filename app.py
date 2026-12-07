from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os

HOST = "0.0.0.0"
PORT = int(os.getenv("PORT", "8000"))

class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/health"):
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")
            return
        payload = {
            "message": "Hello CDAC!",
            "description": "Welcome to the Python Docker CI/CD Project.",
            "status": "Application is running successfully!"
        }
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.log_date_time_string(), fmt % args))

if __name__ == "__main__":
    print(f"Hello CDAC server listening on {HOST}:{PORT}")
    HTTPServer((HOST, PORT), HelloHandler).serve_forever()
