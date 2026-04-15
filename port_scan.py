#!/usr/bin/python3

import socket
import sys     
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

usage = "python3 port_scan.py TARGET START_PORT END_PORT"

print("-"*70)
print("🔥 Advanced Python Port Scanner")
print("-"*70)

# Argument check
if len(sys.argv) != 4:
    print(usage)
    sys.exit()

target = sys.argv[1]
start_port = int(sys.argv[2])
end_port = int(sys.argv[3])

try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Name resolution error")
    sys.exit()

print(f"\nScanning target: {target_ip}\n")

# Clear result file
with open("result.txt", "w") as f:
    f.write(f"Scan Result for {target_ip}\n")
    f.write(f"Time: {datetime.now()}\n\n")

open_ports = []

def scan(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target_ip, port))

        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown"

            # Banner grabbing
            try:
                s.send(b"Hello\r\n")
                banner = s.recv(1024).decode().strip()
            except:
                banner = "No banner"

            output = f"✅ Port {port} OPEN | Service: {service} | Banner: {banner}"
            print(output)

            # Save to file
            with open("result.txt", "a") as f:
                f.write(output + "\n")

            open_ports.append(port)

        s.close()

    except:
        pass


# FAST THREADING
with ThreadPoolExecutor(max_workers=200) as executor:
    executor.map(scan, range(start_port, end_port + 1))

print("\n🔥 Scan Completed!")
print(f"Open Ports: {open_ports}")

# Final save
with open("result.txt", "a") as f:
    f.write("\nScan Completed!\n")
    f.write(f"Open Ports: {open_ports}\n")