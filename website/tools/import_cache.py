"""Build website/content/ (structured JSON) from the daily site mirror in cache/.
Usage: python3 website/tools/import_cache.py
Each article: content/articles/<key>.json  {path, title, category, summary, author, date, issue,
              blocks:[["p"|"h2"|"h3"|"ul"|"quote", text or [items]]], author_bio}
Each issue:   content/issues/<NN>.json  {number, label, month, year, path, pdf, articles:[paths]}
Existing article files that have "source": "manual" or "export" are never overwritten."""
import json, os, re, sys
from urllib.parse import urlparse, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = os.path.join(ROOT, "website", "content")
os.makedirs(f"{C}/articles", exist_ok=True); os.makedirs(f"{C}/issues", exist_ok=True)

def cache_slug(url):
    return re.sub(r"[^A-Za-z0-9\-]+", "-", unquote(urlparse(url).path).strip("/"))[:150]

def key(path):
    return re.sub(r"[^A-Za-z0-9\-]+", "-", path.strip("/"))[:150]

MONTHS = {"Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6, "Jul": 7, "Aug": 8, "Sept": 9, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12}
STOP = ("QORAAGA", "LA WADAAG", "FAALLOOYINKA", "MAQAALLO LA XIRIIRA")

def blocks_from(lines):
    out, buf = [], []
    def flush():
        if not buf: return
        items = [re.sub(r"^[Ø•·▪\-–]\s*", "", l).strip() for l in buf]
        items = [i for i in items if i]
        if len(items) == 1:
            t = items[0]
            short = len(t) <= 90 and not re.search(r"[.,;!?…”\"']$", t)
            if (short and len(t.split()) <= 14) or (t.endswith("?") and len(t.split()) <= 9 and len(t) <= 80):
                out.append(["h3" if t.endswith(":") or len(t) > 60 else "h2", t.rstrip(":") if not t.endswith(":") else t])
            elif t.startswith(("“", "\"")) and len(t) < 400:
                out.append(["quote", t])
            else:
                out.append(["p", t])
        else:
            # a heading line followed directly by text lines
            if len(items[0]) <= 70 and not re.search(r"[.,;:!?]$", items[0]) and all(len(i) > 120 for i in items[1:]):
                out.append(["h2", items[0]]); out.extend(["p", i] for i in items[1:])
            elif all(len(i) > 220 for i in items):
                out.extend(["p", i] for i in items)
            else:
                out.append(["ul", items])
        buf.clear()
    for l in lines:
        if l.strip() == "": flush()
        else: buf.append(l.strip())
    flush()
    return out

def parse(text):
    L = text.split("\n")
    cat, title = L[0].strip(), L[1].strip()
    try: xi = L.index("Xigo qormadan")
    except ValueError: xi = 8
    head = [l.strip() for l in L[2:xi] if l.strip()]
    # head = [summary..., author, date, issue label]
    di = next((k for k, l in enumerate(head) if re.fullmatch(r"\d{1,2} [A-Z][a-z]+ \d{4}", l)), len(head) - 2)
    date = head[di] if di < len(head) else ""
    issue_label = head[di + 1] if di + 1 < len(head) else ""
    if di >= 2: summary, author = " ".join(head[:di - 1]), head[di - 1]
    else: summary, author = " ".join(head[:di]), ""
    author = author or "Tifaftirka Marag"
    end = len(L)
    for s in STOP:
        if s in L[xi + 1:]:
            end = min(end, L.index(s, xi + 1))
    body = blocks_from(L[xi + 1:end])
    bio = ""
    if "QORAAGA" in L:
        qi = L.index("QORAAGA"); rest = []
        for l in L[qi + 1:]:
            if l.startswith("Akhri Qoraallada") or l == "LA WADAAG": break
            rest.append(l.strip())
        rest = [r for r in rest if r]
        if rest and rest[0] == author: rest = rest[1:]
        bio = "\n\n".join(rest)
    return dict(category=cat, title=title, summary=summary, author=author, date=date, issue_label=issue_label, blocks=body, author_bio=bio)

def main():
    issues = json.load(open(f"{ROOT}/cache/issues.json"))
    n_art = 0
    for iss in issues:
        m = re.search(r"([A-Z][a-z]+)\s+(\d{4})", iss["label"])
        month, year = (MONTHS.get(m.group(1), 0), int(m.group(2))) if m else (0, 0)
        paths, pdf = [], None
        for u in iss["articles"]:
            p = unquote(urlparse(u).path)
            if p.endswith(".pdf"): pdf = p; continue
            paths.append(p)
            fn = f"{C}/articles/{key(p)}.json"
            if os.path.exists(fn) and json.load(open(fn)).get("source") in ("manual", "export"): continue
            src = f"{ROOT}/cache/articles/{cache_slug(u)}.json"
            if not os.path.exists(src): print("missing", u); continue
            d = parse(json.load(open(src))["text"])
            d.update(path=p, issue=iss["number"], source="cache")
            json.dump(d, open(fn, "w"), ensure_ascii=False, indent=1); n_art += 1
        if not pdf: pdf = f"/api/public/media/pdf/issues/issue-{iss['number']}.pdf"
        out = dict(number=iss["number"], label=iss["label"], month=month, year=year,
                   path=unquote(urlparse(iss["url"]).path), pdf=pdf, articles=paths)
        fn = f"{C}/issues/{iss['number']:02d}.json"
        if os.path.exists(fn):
            old = json.load(open(fn))
            if old.get("source") == "manual": continue
            for k in ("cover", "intro"):
                if old.get(k): out[k] = old[k]
        json.dump(out, open(fn, "w"), ensure_ascii=False, indent=1)
    print("issues", len(issues), "articles", n_art)

if __name__ == "__main__":
    main()
