import http.server
import threading
from markdeck.parser import SlideParser
from markdeck.builder import HTMLBuilder
from pathlib import Path

class PreviewServer:
    def __init__(self, file_path, port=8080, theme="dark"):
        self.file_path = file_path
        self.port = port
        self.theme = theme
        self.parser = SlideParser()
        self.builder = HTMLBuilder(theme=theme)

    def run(self):
        html = self._build()
        handler = self._make_handler(html)
        server = http.server.HTTPServer(("", self.port), handler)
        server.serve_forever()

    def _build(self):
        slides = self.parser.parse(self.file_path)
        return self.builder.build(slides)

    def _make_handler(self, html):
        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(200)
                self.send_header("Content-type", "text/html")
                self.end_headers()
                self.wfile.write(html.encode())
            def log_message(self, *args): pass
        return Handler
