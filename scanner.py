import socket
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
from datetime import datetime

SERVICE_MAP = {
    21: "FTP",        22: "SSH",       23: "Telnet",
    25: "SMTP",       53: "DNS",       80: "HTTP",
    110: "POP3",      135: "RPC",      139: "NetBIOS",
    143: "IMAP",      443: "HTTPS",    445: "SMB",
    3306: "MySQL",    3389: "RDP",     5900: "VNC",
    8080: "HTTP-ALT", 8443: "HTTPS-ALT", 27017: "MongoDB",
    6379: "Redis",    5432: "PostgreSQL"
}

lock = Lock()
open_ports = []
scanned_count = 0
total_ports = 0

def get_service(port):
    return SERVICE_MAP.get(port, "Unknown")

def scan_port(target, port, timeout, output_file=None):
    global scanned_count
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            if sock.connect_ex((target, port)) == 0:
                banner = ""
                try:
                    banner = sock.recv(1024).decode(errors="ignore").strip()
                except:
                    pass

                service = get_service(port)

                with lock:
                    open_ports.append(port)
                    line = f"[+] Port {port:<6} OPEN | Service: {service:<15}"
                    if banner:
                        line += f"| Banner: {banner[:50]}"
                    print(line)

                    if output_file:
                        with open(output_file, "a") as f:
                            f.write(line + "\n")
    except:
        pass
    finally:
        with lock:
            scanned_count += 1
            percent = (scanned_count / total_ports) * 100
            bar = "#" * int(percent // 2) + "." * (50 - int(percent // 2))
            sys.stdout.write(f"\r[{bar}] {percent:.1f}%")
            sys.stdout.flush()

def scan_ports(target, start_port, end_port, threads, timeout, output_file=None):
    global total_ports, scanned_count
    total_ports = end_port - start_port + 1
    scanned_count = 0

    if not (0 < start_port <= 65535 and 0 < end_port <= 65535):
        print("[-] Port numbers must be between 1 and 65535")
        return
    if start_port > end_port:
        print("[-] Start port must be less than or equal to end port")
        return

    try:
        resolved = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"[-] Could not resolve hostname: {target}")
        return

    start_time = datetime.now()

    header = f"""
=====================================================
  Python TCP Port Scanner
=====================================================
  Target   : {target} ({resolved})
  Ports    : {start_port} - {end_port}
  Threads  : {threads}
  Timeout  : {timeout}s
  Started  : {start_time.strftime('%Y-%m-%d %H:%M:%S')}
=====================================================
"""
    print(header)

    if output_file:
        with open(output_file, "w") as f:
            f.write(header)

    with ThreadPoolExecutor(max_workers=threads) as executor:
        for port in range(start_port, end_port + 1):
            executor.submit(scan_port, resolved, port, timeout, output_file)

    end_time = datetime.now()
    duration = round((end_time - start_time).total_seconds(), 2)

    footer = f"""

=====================================================
  Scan Complete
  Duration   : {duration} seconds
  Total Open : {len(open_ports)} port(s)
  Open Ports : {sorted(open_ports) if open_ports else "None"}
=====================================================
"""
    print(footer)

    if output_file:
        with open(output_file, "a") as f:
            f.write(footer)
        print(f"[+] Report saved to: {output_file}")

def main():
    parser = argparse.ArgumentParser(description="Python TCP Port Scanner")
    parser.add_argument("target", help="Target IP or hostname")
    parser.add_argument("start_port", type=int, help="Start port")
    parser.add_argument("end_port", type=int, help="End port")
    parser.add_argument("-t", "--threads", type=int, default=100,
                        help="Number of threads (default: 100)")
    parser.add_argument("--timeout", type=float, default=1.0,
                        help="Timeout in seconds (default: 1.0)")
    parser.add_argument("-o", "--output", help="Save report to file (e.g. report.txt)")
    args = parser.parse_args()

    scan_ports(
        args.target,
        args.start_port,
        args.end_port,
        args.threads,
        args.timeout,
        args.output
    )

if __name__ == "__main__":
    main()