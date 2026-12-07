"""Best One Line of Python entry.

Writes a single line of Python to /output/entry.txt: one line that starts a
real, threaded HTTP file server on localhost:8000, serving the current
directory. No imports at the top, no setup, no dependencies — the whole web
server is the one line.
"""

import os

LINE = "__import__('http.server', fromlist=['x']).ThreadingHTTPServer(('localhost', 8000), __import__('http.server', fromlist=['x']).SimpleHTTPRequestHandler).serve_forever()"

OUT = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
