import socket
from concurrent.futures import ThreadPoolExecutor

open_ports = []

def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.5)
    
    result = s.connect_ex(("127.0.0.1", port))
    if result == 0:
        open_ports.append(port)
    s.close()

def run_scan():
    print("[*] Scanning ports on localhost...\n")
    
    with ThreadPoolExecutor(max_workers=100) as executor:
        executor.map(scan_port, range(1, 1025))
    
    print("[+] Open Ports Found:")
    for port in open_ports:
        print(f" - Port {port}")
    
    return open_ports