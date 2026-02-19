import argparse
import socket
import concurrent.futures
import sys

def check_port(host, port, timeout):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except:
        sock.close()
        return False

def main():
    parser = argparse.ArgumentParser(description="CLI port scanner for checking open TCP ports on a target host using concurrent socket connections.")
    parser.add_argument("host", help="Target host (IP or hostname)")
    parser.add_argument("--ports", help="Comma-separated list of ports, e.g., '80,443,8080'")
    parser.add_argument("--start-port", type=int, help="Start port for range scan")
    parser.add_argument("--end-port", type=int, help="End port for range scan")
    parser.add_argument("--threads", type=int, default=100, help="Number of threads (default: 100)")
    parser.add_argument("--timeout", type=float, default=1.0, help="Socket timeout in seconds (default: 1.0)")
    args = parser.parse_args()

    if args.ports and (args.start_port is not None or args.end_port is not None):
        parser.error("Specify either --ports OR --start-port/--end-port, not both.")
    elif args.ports:
        try:
            ports = [int(p.strip()) for p in args.ports.split(',')]
        except ValueError:
            parser.error("Invalid port numbers in --ports.")
    elif args.start_port is not None and args.end_port is not None:
        if args.start_port < 1 or args.end_port > 65535 or args.start_port > args.end_port:
            parser.error("Invalid port range: ports must be between 1 and 65535, start <= end.")
        ports = list(range(args.start_port, args.end_port + 1))
    else:
        parser.error("Must specify either --ports or both --start-port and --end-port.")

    try:
        ip = socket.gethostbyname(args.host)
    except socket.gaierror:
        print(f"Error: Cannot resolve host '{args.host}'", file=sys.stderr)
        sys.exit(1)

    print(f"Scanning {args.host} ({ip}): {len(ports)} ports with {args.threads} threads (timeout {args.timeout}s)")

    open_ports = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as executor:
        future_to_port = {
            executor.submit(check_port, ip, port, args.timeout): port
            for port in ports
        }
        for future in concurrent.futures.as_completed(future_to_port):
            port = future_to_port[future]
            try:
                if future.result():
                    open_ports.append(port)
                    print(f"Port {port} open")
            except Exception:
                pass

    if open_ports:
        open_ports.sort()
        print(f"\nOpen ports: {open_ports}")
    else:
        print("\nNo open ports found.")

if __name__ == "__main__":
    main()
