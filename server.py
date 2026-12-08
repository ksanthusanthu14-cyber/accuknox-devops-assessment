from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import subprocess
import html

HOST = "0.0.0.0"
PORT = 4499

class WisecowHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/healthz":
            body = b"OK"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        try:
            fortune = subprocess.run(
                ["/usr/games/fortune"],
                capture_output=True,
                text=True,
                timeout=5
            ).stdout.strip()

            if not fortune:
                fortune = "Keep learning. Great things take time."

            cow = subprocess.run(
                ["/usr/games/cowsay", fortune],
                capture_output=True,
                text=True,
                timeout=5,
                check=True
            ).stdout

            page = (
                "<!DOCTYPE html><html><head>"
                "<title>Wisecow - Random Wisdom</title>"
                "</head><body>"
                "<h1>Welcome to Wisecow!</h1>"
                f"<pre>{html.escape(cow)}</pre>"
                "</body></html>"
            ).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)

        except Exception as error:
            print(f"Request error: {error}", flush=True)
            self.send_error(500, "Wisecow internal error")

    def log_message(self, format, *args):
        print(f"{self.client_address[0]} - {format % args}", flush=True)


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), WisecowHandler)
    print(f"Wisecow Python server running on port {PORT}", flush=True)
    server.serve_forever()