import socket
import threading
target = input("Enter website or IP adress: ")

print(f"Scanning {target}...")

def scan_port(port):
    sock = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
    sock.settimeout(0.5)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} is OPEN")

    sock.close()

    threads = []

    for port in range(1, 1025):
        t = threading.Thread(target=scan_port, args=(port,))
        threads.append(t)   
        t.start()

    for t in threads:
        t.join() 
   

print("Scan complete.")
