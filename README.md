[![make.fun bounty](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/shieui/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/shieui/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

One line of Python that starts a real, threaded HTTP file server on
`http://localhost:8000`, serving the current directory — no imports at the
top, no setup, no dependencies. Run the line, open a browser, and the folder
you are standing in is a website.

```python
__import__('http.server', fromlist=['x']).ThreadingHTTPServer(('localhost', 8000), __import__('http.server', fromlist=['x']).SimpleHTTPRequestHandler).serve_forever()
```

## How it works

`main.py` writes that single line to `/output/entry.txt`.

- `__import__('http.server', fromlist=['x'])` loads the standard-library
  HTTP server module in expression position (the `fromlist` makes
  `__import__` return the submodule itself).
- `ThreadingHTTPServer` binds `localhost:8000` with
  `SimpleHTTPRequestHandler`, which serves files from the working directory.
- `serve_forever()` runs it until you stop it with Ctrl-C.

## Run

```sh
python3 main.py        # writes the line to /output/entry.txt
python3 entry.txt      # or: run the line itself — the server starts
```
