import socket
import sys
import json
from datetime import datetime

def scan_ports(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result = s.connect_ex((target, port))
        if result == 0:
            s.close()
            return True
        s.close()
        return False
    except Exception as e:
        print(f"Error: {e}")
        sys.exit()

def main():
    target = input("Enter Target IP/Domain: ")
    print(f"Scanning target: {target} at {datetime.now()}")

    common_ports = [22, 80, 443, 8080]
    scan_results = {}

    for port in common_ports:
        if scan_ports(target, port):
            print(f"[+] Port {port} is open")
            scan_results[f"port_{port}"] = "OPEN"
        else:
            print(f"[-] Port {port} is closed")
            scan_results[f"port_{port}"] = "CLOSED"

    filename = f"{target}_report.json"
    with open(filename, "w") as json_file:
        json.dump(scan_results, json_file, indent=4)

    print(f"\n[!] Scan complete. Report saved as: {filename}")

if __name__ == "__main__":
    main()