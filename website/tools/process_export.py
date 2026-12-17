"""Turn the rendered pages of the old site (website/export/html/) into website content:
article bodies with their original formatting and images, featured images, author pages (slug, photo, bio),
issue covers and intros, and the 'Ku saabsan' page.
Usage: python3 website/tools/process_export.py"""
import glob, json, os, re
from urllib.parse import unquote
from bs4 import BeautifulSoup, NavigableString, Comment

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EX = f"{W}/export/html"
C = f"{W}/content"
os.makedirs(f"{C}/authors", exist_ok=True); os.makedirs(f"{C}/pages", exist_ok=True)

def fname(path):
    p = unquote(path).strip("/") or "home"
    return f"{EX}/" + re.sub(r"[^A-Za-z0-9\-]+", "-", p)[:150] + ".html"

ALLOWED = {"p": [], "b": [], "strong": [], "i": [], "em": [], "u": [], "ul": [], "ol": [], "li": [], "h2": [], "h3": [], "h4": [],
           "blockquote": [], "a": ["href"], "img": ["src", "alt"], "br": [], "table": [], "thead": [], "tbody": [], "tr": [],
           "td": ["colspan", "rowspan"], "th": ["colspan", "rowspan"], "figure": [], "figcaption": [], "sup": [], "sub": [], "hr": []}

def clean(node):
    for c in node.find_all(string=lambda t: isinstance(t, Comment)): c.extract()
    for t in node.find_all(["script", "style", "button", "svg", "form", "input"]): t.decompose()
    for t in list(node.find_all(True)):
        if t.name not in ALLOWED: t.unwrap(); continue
        t.attrs = {k: v for k, v in t.attrs.items() if k in ALLOWED[t.name]}
        if t.name == "a" and t.get("href", "").startswith("http"): t["target"] = "_blank"; t["rel"] = "noopener"
        if t.name == "img": t["loading"] = "lazy"
    # <p><b>Short heading</b></p> -> <h2>
    for p in node.find_all("p"):
        kids = [k for k in p.contents if not (isinstance(k, NavigableString) and not k.strip())]
        txt = " ".join(p.get_text(" ", strip=True).split())
        if len(kids) == 1 and getattr(kids[0], "name", None) in ("b", "strong") and 0 < len(txt) <= 90 and not txt.endswith((".", ",")):
            p.name = "h2"; p.clear(); p.append(txt)
        elif not txt and not p.find("img"):
            p.decompose()
    for t in node.find_all(["p", "li", "blockquote", "h2", "h3", "td"]): t["dir"] = "auto"
    html = node.decode_contents()
    html = re.sub(r"(?<=[^>\s])\s*\n\s*(?=[^<\s])", " ", html).replace("\u00a0", " ")
    return re.sub(r"\n{3,}", "\n\n", html).strip()

def soup(f): return BeautifulSoup(open(f, encoding="utf-8").read(), "html.parser")

stats = dict(articles=0, missing=0, authors=0, issues=0)
author_slugs = {}
for f in glob.glob(f"{C}/articles/*.json"):
    a = json.load(open(f))
    if a.get("source") == "manual": continue
    ef = fname(a["path"])
    if not os.path.exists(ef): stats["missing"] += 1; print("no export for", a["path"]); continue
    s = soup(ef); art = s.find("article")
    pr = art.select_one(".prose-marag") if art else None
    if not pr: stats["missing"] += 1; print("no body in", ef); continue
    hd = art.find("header")
    h1 = hd.find("h1")
    a["title"] = " ".join(h1.get_text(" ", strip=True).split())
    cat = hd.find("span"); a["category"] = cat.get_text(strip=True).upper() if cat else a["category"]
    sp = h1.find_next_sibling("p")
    if sp: a["summary"] = " ".join(sp.get_text(" ", strip=True).split())
    al = hd.find("a", href=re.compile(r"^/qoraa/"))
    if al:
        a["author"] = al.get_text(strip=True); a["author_slug"] = al["href"].split("/qoraa/")[1].strip("/")
    img = art.find("img")
    if img and img.find_parent("header") is None and not img.find_parent(class_="prose-marag") and not img.find_parent("aside"):
        a["image"] = img.get("src")
    aside = art.find("aside")
    if aside:
        bio = aside.find("p", class_=re.compile("line-clamp|text-sm"))
        if bio: a["author_bio"] = bio.get_text(" ", strip=True)
        ph = aside.find("img")
        if ph and a.get("author_slug"): author_slugs.setdefault(a["author_slug"], {})["photo"] = ph.get("src")
    a["blocks"] = [["html", clean(pr)]]
    a["source"] = "export"
    json.dump(a, open(f, "w"), ensure_ascii=False, indent=1); stats["articles"] += 1

for ef in glob.glob(f"{EX}/qoraa-*.html"):
    s = soup(ef); m = s.find("main")
    slug = os.path.basename(ef)[6:-5]
    h1 = m.find("h1")
    if not h1: continue
    img = m.find("img")
    bio = ""
    for p in m.find_all("p"):
        t = p.get_text(" ", strip=True)
        if len(t) > len(bio) and not p.find_parent("article"): bio = t
    d = dict(slug=slug, name=h1.get_text(" ", strip=True), bio=bio)
    if img and not img.find_parent("article") and not img.find_parent("a", href=re.compile(r"^/(?!qoraa)")): d["photo"] = img.get("src")
    elif author_slugs.get(slug, {}).get("photo"): d["photo"] = author_slugs[slug]["photo"]
    json.dump(d, open(f"{C}/authors/{slug}.json", "w"), ensure_ascii=False, indent=1); stats["authors"] += 1

for f in glob.glob(f"{C}/issues/*.json"):
    i = json.load(open(f))
    if i.get("source") == "manual": continue
    ef = fname(i["path"])
    if not os.path.exists(ef): print("no export for issue", i["path"]); continue
    m = soup(ef).find("main")
    img = m.find("img")
    if img: i["cover"] = img.get("src")
    dl = m.find("a", string=re.compile("PDF")) or next((x for x in m.find_all("a") if "PDF" in x.get_text()), None)
    if dl and dl.get("href"):
        href = dl["href"]
        if href.startswith("http") or os.path.exists(f"{W}/static" + unquote(href)): i["pdf"] = href
    intro = max((p.get_text(" ", strip=True) for p in m.find_all("p") if not p.find_parent("a")), key=len, default="")
    if len(intro) > 80: i["intro"] = intro
    json.dump(i, open(f, "w"), ensure_ascii=False, indent=1); stats["issues"] += 1

# Ku saabsan
ef = f"{EX}/ku-saabsan.html"
if os.path.exists(ef):
    m = soup(ef).find("main")
    h1 = m.find("h1"); h1_text = h1.get_text(" ", strip=True) if h1 else ""
    for t in m.find_all(["h1"]): t.decompose()
    # drop the counters block (numbers are computed by the new site)
    hits = [t.find_parent("div") for t in m.find_all(string=re.compile(r"^(Maqaallo|Cadadyo|Qorayaal)$"))]
    grid = hits[0].find_parent("div") if hits and hits[0] else None
    if grid: grid.decompose()
    body = clean(m)
    json.dump(dict(path="/ku-saabsan", title=h1_text or "Ku saabsan Majaladda Marag", kicker="Ku saabsan",
                   description="Majaladda Marag: fikir madax-bannaan, aragti qoto dheer.", blocks=[["html", body]]),
              open(f"{C}/pages/ku-saabsan.json", "w"), ensure_ascii=False, indent=1)
print(stats)
