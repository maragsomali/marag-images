"""Download images and issue PDFs listed in website/export/assets.json into website/static/ (keeps the original paths)."""
import json, os, urllib.request
from urllib.parse import urlparse, unquote
assets = json.load(open("website/export/assets.json"))
report = []
for url in assets:
    u = urlparse(url)
    if not u.netloc.endswith("maragmagazine.so"):
        report.append([url, "external-skipped"]); continue
    path = unquote(u.path).lstrip("/")
    if u.query: path += "_" + u.query.replace("/", "_").replace("&", "_")[:80]
    dest = os.path.join("website/static", path)
    if os.path.exists(dest): report.append([url, "exists"]); continue
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 marag-migration"})
        data = urllib.request.urlopen(req, timeout=120).read()
        if len(data) > 95 * 1024 * 1024:
            report.append([url, f"too-big {len(data)}"]); continue
        open(dest, "wb").write(data); report.append([url, f"ok {len(data)}"])
    except Exception as e:
        report.append([url, f"error {e}"])
json.dump(report, open("website/export/assets_report.json", "w"), indent=1)
print(sum(1 for r in report if r[1].startswith("ok")), "downloaded of", len(report))
