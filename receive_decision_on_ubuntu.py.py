import socket

HOST = '0.0.0.0'  #Listen on all interfaces
PORT = 65432

def receive_model_decision():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print("Waiting for decision...")
        conn, addr = s.accept()
        with conn:
            print(f"Connected by {addr}")
            decision = conn.recv(1024).decode()
            print(f"Received model decision: {decision}")
            #Andrew triggers arm/motor action here

if __name__ == "__main__":
    receive_model_decision()