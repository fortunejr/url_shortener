from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
from datetime import datetime

from database import get_connection

class RedirectHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        short_code = self.path.strip("/")

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT original_url FROM short_urls WHERE short_code = ?",
            (short_code,)
        )
        result = cursor.fetchone()

        if not result:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Short URL not found")
            conn.close()
            return

        original_url = result[0]

        # Log click
        cursor.execute(
            "INSERT INTO clicks (short_code, timestamp, ip_address, user_agent) VALUES (?, ?, ?, ?)",
            (
                short_code,
                datetime.now().isoformat(),
                self.client_address[0],
                self.headers.get("User-Agent")
            )
        )

        conn.commit()
        conn.close()

        # Redirect
        self.send_response(302)
        self.send_header("Location", original_url)
        self.end_headers()

def run_redirect_server():
    server = HTTPServer(("localhost", 8000), RedirectHandler)
    server.serve_forever()
