"""Aplicación web mínima para la práctica de DevOps."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import os


HTML = """<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Hola Mundo | DevOps</title>
    <style>
      body {
        align-items: center;
        background: #f1f5f9;
        color: #0f172a;
        display: flex;
        font-family: system-ui, sans-serif;
        justify-content: center;
        margin: 0;
        min-height: 100vh;
        text-align: center;
      }
      main {
        background: white;
        border-radius: 1rem;
        box-shadow: 0 10px 30px #0f172a1a;
        padding: 3rem;
      }
      h1 { color: #2563eb; }
    </style>
  </head>
  <body>
    <main>
      <h1>¡Hola, Mundo!</h1>
      <p>Mi primera aplicación web en contenedor Docker.</p>
      <p>Práctica de DevOps</p>
    </main>
  </body>
</html>
"""


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body = b"OK"
            content_type = "text/plain; charset=utf-8"
        elif self.path == "/":
            body = HTML.encode("utf-8")
            content_type = "text/html; charset=utf-8"
        else:
            self.send_error(404, "Recurso no encontrado")
            return

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        print(f"{self.address_string()} - {format_string % args}")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    server = HTTPServer(("0.0.0.0", port), RequestHandler)
    print(f"Aplicación disponible en el puerto {port}")
    server.serve_forever()
