#!/usr/bin/env python3
import socket
import threading

HOST = "0.0.0.0"   # bind لكل الواجهات
PORT = 1337

questions = [
    ("Question 1: What is the capital of Jordan?", "amman"),
    ("Question 2: What protocol does nc use by default?", "tcp"),
    ("Question 3: Decode this base64 -> aGVsbG8=", "hello"),
    ("Question 4: What port does SSH use?", "22"),
    ("Question 5: What is 2+2?", "4"),
]

FLAG = "CSC{congrats_you_solved_it}"

def handle_client(conn, addr):
    try:
        conn.sendall(b"Welcome to the CTF challenge!\n\n")
        for q, a in questions:
            conn.sendall(q.encode() + b"\n> ")
            data = conn.recv(1024)
            if not data:
                break
            answer = data.decode().strip().lower()
            if answer != a:
                conn.sendall(b"Wrong answer! Connection closed.\n")
                return
        conn.sendall(b"\nCorrect! Here is your flag: " + FLAG.encode() + b"\n")
    except Exception as e:
        print(f"Error with {addr}: {e}")
    finally:
        conn.close()

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(5)
    print(f"Listening on 0.0.0.0:{PORT}")
    try:
        while True:
            conn, addr = s.accept()
            print(f"Connection from {addr}")
            t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            t.start()
    except KeyboardInterrupt:
        print("Shutting down")
    finally:
        s.close()

if __name__ == "__main__":
    main()
