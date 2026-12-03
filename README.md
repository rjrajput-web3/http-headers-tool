# http-headers-tool

Fetch and print HTTP response headers for a URL. Stdlib-only Python CLI.

No dependencies. Requires Python 3.8 or newer.

## Usage

```bash
python3 http_headers_tool.py <url> [--json] [--head] [--timeout N]
```

- `url` — must start with `http://` or `https://`
- `--json` — print the result as JSON (url, final_url, status, headers)
- `--head` — send a HEAD request instead of GET
- `--timeout N` — timeout in seconds (default 10)

Redirects are followed, so the headers shown are those of the final
response. When the final URL differs from the one given, it is printed
as `Final URL:`. HTTP error statuses (404, 500, ...) still print their
headers. Exit code is 0 on success, 1 on invalid input or a network
error.

## Examples

```bash
$ python3 http_headers_tool.py https://example.com
HTTP 200
Date: Thu, 03 Dec 2026 05:07:34 GMT
Content-Type: text/html; charset=utf-8
alt-svc: h3=":443"; ma=86400
CF-RAY: a6400c6b3adc7ca2-EWR
Server: cloudflare
last-modified: Tue, 01 Dec 2026 18:03:11 GMT
allow: GET, HEAD
Accept-Ranges: bytes
Age: 8
cf-cache-status: HIT
Connection: close
Transfer-Encoding: chunked
```

```bash
$ python3 http_headers_tool.py https://example.com --json
{
  "url": "https://example.com",
  "final_url": "https://example.com",
  "status": 200,
  "headers": {
    "Date": "Thu, 03 Dec 2026 05:07:37 GMT",
    "Content-Type": "text/html; charset=utf-8",
    "Server": "cloudflare"
  }
}
```

Header values such as `Date` and `CF-RAY` change on every request;
the shape above is what the tool prints.

Invalid input exits with code 1:

```bash
$ python3 http_headers_tool.py example.com
error: URL must start with http:// or https://: example.com
```

## License

MIT
