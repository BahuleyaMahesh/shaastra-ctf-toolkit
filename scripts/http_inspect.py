#!/usr/bin/env python3
"""Fetch a page and display status, headers and a short response preview."""
import argparse
import urllib.error
import urllib.request

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("--timeout", type=float, default=10)
    args = parser.parse_args()
    request = urllib.request.Request(args.url, headers={"User-Agent": "CTF-Research-Client/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=args.timeout) as response:
            body = response.read(4096)
            print("Status:", response.status)
            print("Final URL:", response.geturl())
            for key, value in response.headers.items():
                print(f"{key}: {value}")
            print("\n--- Body preview ---")
            print(body.decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as exc:
        print("HTTP error:", exc.code, exc.reason)
        print(exc.read(2048).decode("utf-8", errors="replace"))
    except OSError as exc:
        raise SystemExit(f"Request failed: {exc}")

if __name__ == "__main__":
    main()
