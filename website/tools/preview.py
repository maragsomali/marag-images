"""Local preview that mimics Firebase cleanUrls: python3 website/tools/preview.py [port]"""
import http.server, os, sys, urllib.parse
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public")
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def translate_path(s, path):
        p = urllib.parse.unquote(urllib.parse.urlparse(path).path)
        f = os.path.join(ROOT, p.lstrip("/"))
        if not os.path.isfile(f) and os.path.exists(f + ".html"): return f + ".html"
        if os.path.isdir(f) and os.path.exists(os.path.join(f, "index.html")): return os.path.join(f, "index.html")
        return f if os.path.exists(f) else os.path.join(ROOT, "404.html")
    def log_message(s, *a): pass
http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8080), H).serve_forever()
