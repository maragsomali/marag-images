"""Mirror maragmagazine.so issues and article texts into cache/ (run daily by GitHub Actions).
Renders pages with headless Chromium so client-side content is captured."""
import json, os, re, time
from urllib.parse import urlparse, unquote
from playwright.sync_api import sync_playwright

BASE = "https://maragmagazine.so"
NAV = {"/", "/maqaallo", "/cadadyo", "/qorayaal", "/ku-saabsan", "/raadi"}
os.makedirs("cache/articles", exist_ok=True)

def slug(url):
    p = unquote(urlparse(url).path).strip("/")
    return re.sub(r"[^A-Za-z0-9\-]+", "-", p)[:150] or "home"

def links(page):
    return page.eval_on_selector_all("a[href]", "els => els.map(e => [e.href, (e.innerText||'').trim()])")

def render(page, url):
    for _ in range(3):
        try:
            page.goto(url, wait_until="networkidle", timeout=60000)
            page.wait_for_timeout(1500)
            return True
        except Exception as e:
            print("retry", url, e); time.sleep(3)
    return False

with sync_playwright() as p:
    br = p.chromium.launch()
    page = br.new_page()
    render(page, BASE + "/cadadyo")
    issues = []
    for href, text in links(page):
        u = urlparse(href)
        if u.netloc.endswith("maragmagazine.so") and u.path.startswith("/cadadyo/"):
            m = re.search(r"(\d+)", text) or re.search(r"(\d+)", u.path)
            url = BASE + u.path
            if m and url not in [i["url"] for i in issues]:
                issues.append({"number": int(m.group(1)), "label": " ".join(text.split()), "url": url})
    issues.sort(key=lambda i: -i["number"])
    old = {}
    if os.path.exists("cache/issues.json"):
        old = {i["url"]: i for i in json.load(open("cache/issues.json"))}
    newest = max(i["number"] for i in issues) if issues else 0
    for iss in issues:
        prev = old.get(iss["url"])
        if prev and prev.get("articles") and iss["number"] < newest - 1:
            iss["articles"] = prev["articles"]; continue
        if not render(page, iss["url"]):
            iss["articles"] = prev.get("articles", []) if prev else []; continue
        arts = []
        for href, text in links(page):
            u = urlparse(href)
            if not u.netloc.endswith("maragmagazine.so"): continue
            path = u.path.rstrip("/") or "/"
            if path in NAV or path.startswith(("/cadadyo", "/qoraa", "/qorayaal", "/qaybta", "/akhri")): continue
            url = BASE + u.path
            if url not in arts: arts.append(url)
        iss["articles"] = arts
        print(iss["number"], len(arts))
    json.dump(issues, open("cache/issues.json", "w"), ensure_ascii=False, indent=1)
    for iss in issues:
        for url in iss["articles"]:
            fn = f"cache/articles/{slug(url)}.json"
            if os.path.exists(fn): continue
            if not render(page, url): continue
            data = page.evaluate("""() => {
              const h = document.querySelector('h1');
              const a = document.querySelector('article') || document.querySelector('main') || document.body;
              return {title: h ? h.innerText.trim() : document.title, text: a.innerText};
            }""")
            data.update({"url": url, "issue": iss["number"]})
            json.dump(data, open(fn, "w"), ensure_ascii=False, indent=1)
            print("cached", url)
            time.sleep(1)
    br.close()
