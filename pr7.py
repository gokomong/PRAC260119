from http.server import HTTPServer, BaseHTTPRequestHandler

class HTTP_handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type','text/palin; chreset=utf-8')
        self.end_headers()
        self.wfile.write("서버 잘 작동중!".encode('utf-8'))

server_address =('',8000)

Httpd = HTTPServer(server_address, HTTP_handler)
print("서버 구동중 ...  ")
Httpd.serve_forever