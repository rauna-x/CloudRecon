import socket
import sys
import json
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

def grab_banner(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        result = s.connect_ex((target, port))
        
        if result == 0:
            if port in [80, 8080]:
                s.send(b"HEAD / HTTP/1.1\r\nHost: " + target.encode() + b"\r\n\r\n")
            elif port == 443:
                try:
                    import ssl
                    context = ssl.create_default_context()
                    s = context.wrap_socket(s, server_hostname=target)
                    s.send(b"HEAD / HTTP/1.1\r\nHost: " + target.encode() + b"\r\n\r\n")
                except:
                    pass
            
            banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
            s.close()
            
            if banner:
                first_line = banner.split('\n')[0]
                for line in banner.split('\n'):
                    if "Server:" in line:
                        return f"OPEN ({line.strip()})"
                return f"OPEN ({first_line})"
            return "OPEN (No banner responses captured)"
        s.close()
        return "CLOSED"
    except Exception:
        return "FILTERED/TIMEOUT"

def main():
    target = input("Enter Target IP/Domain: ")
    print(f"Initiating Multi-Threaded Scan on: {target} at {datetime.now()}")

    common_ports = [22, 80, 443, 8080]
    scan_results = {}

    def worker(port):
        status = grab_banner(target, port)
        return port, status

    with ThreadPoolExecutor(max_workers=10) as executor:
        results = executor.map(worker, common_ports)

    for port, status in results:
        print(f"[*] Port {port}: {status}")
        scan_results[f"port_{port}"] = status

    filename = f"{target}_v3_report.json"
    with open(filename, "w") as json_file:
        json.dump(scan_results, json_file, indent=4)

    print(f"\n[!] Scan complete. Multi-threaded report saved: {filename}")

if __name__ == "__main__":
    main()
