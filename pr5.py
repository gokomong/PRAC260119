import socket

# 1. 소켓 객체 생성 (문 생성)
# AF_INET: IPv4 주소 체계 사용
# SOCK_STREAM: TCP 프로토콜 사용
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. 바인딩 (주소 할당)
# '127.0.0.1'은 내 컴퓨터(localhost), 포트 번호는 8080으로 설정
server_socket.bind(('127.0.0.1', 8080))

# 3. 리슨 (접속 대기 상태)
# 5는 동시 접속 대기열(Backlog)의 크기
server_socket.listen(5)
print("서버가 시작되었습니다. 클라이언트의 접속을 기다리는 중... (Port: 8080)")

try:
    while True:
        # 4. 수락 (Accept)
        # 클라이언트가 접속하면 새로운 소켓(client_soc)과 주소(addr)를 반환
        client_soc, addr = server_socket.accept()
        print(f"클라이언트 연결됨: {addr}")

        # 5. 데이터 수신 (Receive)
        data = client_soc.recv(1024) # 최대 1024바이트 읽기
        print(f"받은 메시지: {data.decode('utf-8')}")

        # 6. 데이터 송신 (Send)
        msg = "서버로부터의 응답: 메시지를 잘 받았습니다!"
        client_soc.sendall(msg.encode('utf-8'))

        # 7. 클라이언트 소켓 닫기
        # client_soc.close()
        # print(f"{addr}와의 연결을 종료합니다.\n")

except KeyboardInterrupt:
    print("\n서버를 종료합니다.")
finally:
    # 서버 소켓 닫기
    server_socket.close()