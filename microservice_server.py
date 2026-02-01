import json
from http.server import BaseHTTPRequestHandler, HTTPServer
import socket

PORT = 8000

class Microservice(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()

        response_data = {
            "id": 1,
            "status": "Active",
            "message": "Hello from Jay's Microservice",
            "host_ip": socket.gethostbyname(socket.gethostname())
        }

        self.wfile.write(json.dumps(response_data).encode('utf-8'))

if __name__ == "__main__":
    server_address = ("", PORT)
    httpd = HTTPServer(server_address, Microservice)
    print("Microservice Server running on port:", PORT)
    httpd.serve_forever()
