#!/usr/bin/env python3
"""Connect to a TCP service, print its initial banner, then close."""
import argparse
import socket

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("host")
    parser.add_argument("port", type=int)
    parser.add_argument("--timeout", type=float, default=5.0)
    args = parser.parse_args()
    try:
        with socket.create_connection((args.host, args.port), timeout=args.timeout) as sock:
            sock.settimeout(args.timeout)
            try:
                print(sock.recv(4096).decode("utf-8", errors="replace"))
            except socket.timeout:
                print("Connected; no banner received before timeout.")
    except OSError as exc:
        raise SystemExit(f"Connection failed: {exc}")

if __name__ == "__main__":
    main()
