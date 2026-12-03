#!/usr/bin/env python3
"""Fetch and print HTTP response headers for a URL. Stdlib only.

Usage:
    python3 http_headers_tool.py <url> [--json] [--head] [--timeout N]

By default a GET request is sent and redirects are followed, so the
headers shown are those of the final response. Use --head to send a
HEAD request instead (some servers answer HEAD differently, or not
at all). Exit code is 0 on success, 1 on invalid input or a network
error.
"""

import argparse
import json
import sys
import urllib.error
import urllib.request


def fetch(url, method, timeout):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": "http-headers-tool/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        status = resp.status
        final_url = resp.geturl()
        headers = [(k, v) for k, v in resp.headers.items()]
    return status, final_url, headers


def main(argv=None):
    parser = argparse.ArgumentParser(description="Fetch and print HTTP response headers for a URL.")
    parser.add_argument("url", help="URL to fetch (must start with http:// or https://)")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    parser.add_argument("--head", action="store_true", help="send a HEAD request instead of GET")
    parser.add_argument("--timeout", type=float, default=10.0, help="timeout in seconds (default 10)")
    args = parser.parse_args(argv)

    if not (args.url.startswith("http://") or args.url.startswith("https://")):
        print(f"error: URL must start with http:// or https://: {args.url}", file=sys.stderr)
        return 1
    if args.timeout <= 0:
        print("error: --timeout must be greater than 0", file=sys.stderr)
        return 1

    method = "HEAD" if args.head else "GET"
    try:
        status, final_url, headers = fetch(args.url, method, args.timeout)
    except urllib.error.HTTPError as exc:
        # An HTTP error status still returns headers; report them.
        status = exc.code
        final_url = exc.geturl()
        headers = [(k, v) for k, v in exc.headers.items()] if exc.headers else []
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        print(f"error: request failed: {exc}", file=sys.stderr)
        return 1

    if args.json:
        out = {
            "url": args.url,
            "final_url": final_url,
            "status": status,
            "headers": {k: v for k, v in headers},
        }
        print(json.dumps(out, indent=2))
    else:
        print(f"HTTP {status}")
        if final_url != args.url:
            print(f"Final URL: {final_url}")
        for name, value in headers:
            print(f"{name}: {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
