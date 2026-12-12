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
        status, content_type, body = response_for(self.path)

        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        print(f"{self.address_string()} - {format_string % args}")


def response_for(path: str) -> tuple[int, str, bytes]:
    """Devuelve el estado, el tipo de contenido y el cuerpo para una ruta."""
    if path == "/health":
        return 200, "text/plain; charset=utf-8", b"OK"
    if path == "/":
        return 200, "text/html; charset=utf-8", HTML.encode("utf-8")
    return 404, "text/plain; charset=utf-8", b"Recurso no encontrado"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    server = HTTPServer(("0.0.0.0", port), RequestHandler)
    print(f"Aplicación disponible en el puerto {port}")
    server.serve_forever()
