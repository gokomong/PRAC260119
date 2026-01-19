from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):
    def response_custom(self, code, body):
        self.send_response(code)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(body.encode('utf-8'))

    def do_GET(self):
        # (이전과 동일하게 index.html을 보여주는 코드)
        if self.path == "/":
            with open("index.html", "r", encoding="utf-8") as f:
                self.response_custom(200, f.read())

    def do_POST(self):
        # 1. 헤더에서 데이터 길이 가져오기
        length = int(self.headers['Content-Length'])
        
        # 2. rfile에서 데이터 읽기
        data = self.rfile.read(length).decode('utf-8')
        
        # 3. 콘솔에 출력해서 확인하기
        print(f"서버가 받은 메시지: {data}")
        
        # 4. 사용자에게 응답 보내기
        self.response_custom(200, f"<h1>메시지를 잘 받았습니다: {data}</h1>")

if __name__ == "__main__":
    httpd = HTTPServer(('127.0.0.1', 8080), MyHandler)
    httpd.serve_forever()