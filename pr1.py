from http.server import HTTPServer, BaseHTTPRequestHandler

class RoutingHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header('Content-tupe','text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write("<h1>메인 페이지입니다 </h1>".encode('utf-8'))
    
if __name__ =="__main__":
    httpd = HTTPServer(('127.',8000),RoutingHandler)
