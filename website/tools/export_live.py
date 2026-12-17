"""One-off export of the live maragmagazine.so (run in GitHub Actions; this session cannot reach the site).
Saves the fully rendered HTML of every page into website/export/html/ and an asset list,
so the new site can be rebuilt with the original formatting, images and PDFs."""
import json, os, re, time
from urllib.parse import urlparse, unquote, urljoin
from playwright.sync_api import sync_playwright

BASE = "https://maragmagazine.so"
OUT = "website/export"
os.makedirs(f"{OUT}/html", exist_ok=True)

def fname(url):
    p = unquote(urlparse(url).path).strip("/") or "home"
    return re.sub(r"[^A-Za-z0-9\-]+", "-", p)[:150] + ".html"

seen, queue, assets = set(), [BASE + "/", BASE + "/cadadyo", BASE + "/maqaallo", BASE + "/qorayaal", BASE + "/ku-saabsan"], set()
for i in json.load(open("cache/issues.json")):
    queue.append(i["url"]); queue += [a for a in i["articles"] if not a.endswith(".pdf")]
    assets.update(a for a in i["articles"] if a.endswith(".pdf"))

with sync_playwright() as p:
    br = p.chromium.launch(); page = br.new_page(viewport={"width": 1280, "height": 900})
    while queue:
        url = queue.pop(0)
        key = urlparse(url).path.rstrip("/") or "/"
        if key in seen: continue
        seen.add(key)
        ok = False
        for _ in range(3):
            try:
                page.goto(url, wait_until="networkidle", timeout=60000); page.wait_for_timeout(1200); ok = True; break
            except Exception as e:
                print("retry", url, e); time.sleep(3)
        if not ok: continue
        open(f"{OUT}/html/{fname(url)}", "w").write(page.content())
        hrefs = page.eval_on_selector_all("a[href]", "els => els.map(e => e.href)")
        srcs = page.eval_on_selector_all("img", "els => els.map(e => e.currentSrc || e.src)")
        for s in srcs:
            if s and not s.startswith("data:"): assets.add(s)
        for h in hrefs:
            u = urlparse(h)
            if not u.netloc.endswith("maragmagazine.so"): continue
            if u.path.endswith(".pdf"): assets.add(BASE + u.path); continue
            # follow author pages, category pages and pagination too
            if u.path.startswith(("/qoraa", "/qorayaal", "/qaybta", "/maqaallo", "/cadadyo")):
                queue.append(BASE + u.path + (("?" + u.query) if u.query else ""))
        print("saved", url, flush=True)
    br.close()

json.dump(sorted(assets), open(f"{OUT}/assets.json", "w"), indent=1)
print("pages", len(seen), "assets", len(assets))
