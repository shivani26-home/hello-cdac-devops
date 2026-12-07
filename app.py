from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os

HOST = "0.0.0.0"
PORT = int(os.getenv("PORT", "8000"))

class HelloHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        payload = {
            "message": "Hello CDAC!",
            "description": "Welcome to the Python Docker CI/CD Project.",
            "status": "Application is running successfully!"
        }

        body = json.dumps(payload, indent=2).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        self.wfile.write(body)


if __name__ == "__main__":

    print("Hello CDAC application started!")

    server = HTTPServer((HOST, PORT), HelloHandler)

    server.serve_forever()
