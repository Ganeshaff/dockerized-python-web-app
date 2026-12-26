from http.server import BaseHTTPRequestHandler, HTTPServer

class AppHandler(BaseHTTPRequestHandler):
    def do_HEAD(self):
        if self.path.split("?", 1)[0] not in ("/", "/index.html"):
            self.send_error(404, "Not Found")
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()

    def do_GET(self):
        if self.path.split("?", 1)[0] not in ("/", "/index.html"):
            self.send_error(404, "Not Found")
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()

        html = """
        <html>
            <head><title>GK Docker Lab</title></head>
            <body>
                <h1>Welcome to My Dockerized Python Application!</h1>
                <p>Project 3 - Cloud Engineering</p>
                <p>Created by Ganesh Kumar S.</p>
            </body>
        </html>
        """
        self.wfile.write(html.encode("utf-8"))

server = HTTPServer(("0.0.0.0", 5000), AppHandler)
print("Python web server listening on port 5000", flush=True)
server.serve_forever()
