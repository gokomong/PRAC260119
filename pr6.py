import socket

# 1. 소켓 생성 및 설정
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(('127.0.0.1', 8080))
server_socket.listen(1)

print("서버가 8080 포트에서 대기 중입니다...")

try:
    while True:
        # 2. 클라이언트 연결 수락
        client_socket, addr = server_socket.accept()
        
        # 3. 요청 데이터 읽기 (미션 2에서 하신 부분)
        request = client_socket.recv(1024).decode('utf-8')
        print(f"요청 받음:\n{request}")

        # --- 여기서부터 미션 3의 핵심 (수정할 부분) ---
        
        # # TODO: HTTP 응답 메시지 조립하기
        # response = "HTTP/1.1 200 OK\r\n"
        # response += "Content-Type: text/html; charset=utf-8\r\n"
        # response += "\r\n"
        # response += with open("index.html")
            # 1. 먼저 파일을 읽어서 변수에 저장합니다.
        with open("index.html", "r", encoding="utf-8") as f:
            html_content = f.read()

        # 2. 문자열들을 합칩니다.
        response = "HTTP/1.1 200 OK\r\n"
        response += "Content-Type: text/html; charset=utf-8\r\n"
        response += "\r\n"
        response += html_content # 읽어온 내용을 여기에 더해줍니다.

        # 3. 마지막에 한 번에 처리합니다.
        # client_socket.sendall(response.encode('utf-8'))
        # response = "여기에 직접 조립한 응답 문자열을 넣으세요"
        
        # 4. 응답 전송 (encode 잊지 마세요!)
        client_socket.sendall(response.encode('utf-8'))
        
        # 5. 연결 종료
        client_socket.close()

except KeyboardInterrupt:
    server_socket.close()