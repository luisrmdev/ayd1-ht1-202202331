from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/api"):
            data = {
                "Nombre": "Luis Mario Ramírez Chiquival",
                "Cancion_fav": "Wonderwall de Oasis",
                "version": "1.0.0"
            }
            body = json.dumps(data).encode('utf-8')
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    print("api corriendo en el puerto 8000")
    HTTPServer(("", 8000), RequestHandler).serve_forever()