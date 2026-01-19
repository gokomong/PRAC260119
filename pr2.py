from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):
    def response_custom(self,code,body):
        self.send_response(code)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(body.encode('utf-8'))
    
    def do_GET(self):
        if self.path== "/":
            with open("index.html","r",encoding="utf-8") as f:
                html_content = f.read()
            self.response_custom(200,html_content)
        else :
            with open("404.html","r",encoding="utf-8") as f:
                html_content = f.read()
            self.response_custom(400,html_content)