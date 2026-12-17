"""Static site generator for maragmagazine.so (hosted on Firebase Hosting).
Usage: python3 website/build.py            -> writes website/public/
Content: website/content/issues/*.json, website/content/articles/*.json, website/content/pages/*.json
Static files (logo, covers, PDFs, images): website/static/ (copied as-is, keeping their paths).
Every page is written as <path>.html; firebase.json uses cleanUrls so /<path> serves it."""
import glob, html, json, os, re, shutil, unicodedata
from datetime import date

W = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(W, "public")
SITE = "https://maragmagazine.so"
e = lambda s: html.escape(str(s or ""), quote=True)

# ---------------------------------------------------------------- content
PREVIEW = os.environ.get("MARAG_PREVIEW") == "1"   # preview builds include draft issues
issues = sorted((i for i in (json.load(open(f)) for f in glob.glob(f"{W}/content/issues/*.json")) if PREVIEW or not i.get("draft")),
                key=lambda i: -i["number"])
if PREVIEW: OUT = os.path.join(W, "public-preview")
arts = {}
_inc = {p for i in issues for p in i["articles"]}
for f in glob.glob(f"{W}/content/articles/*.json"):
    a = json.load(open(f))
    if a["path"] in _inc: arts[a["path"]] = a
AUTH = {json.load(open(f))["slug"]: json.load(open(f)) for f in glob.glob(f"{W}/content/authors/*.json")}
pages = {json.load(open(f))["path"]: json.load(open(f)) for f in glob.glob(f"{W}/content/pages/*.json")}
issue_by_n = {i["number"]: i for i in issues}
ordered = []  # newest issue first, then issue order
for iss in issues:
    for p in iss["articles"]:
        if p in arts and arts[p] not in ordered:
            arts[p]["issue"] = iss["number"]; ordered.append(arts[p])

def fix_caps(a):
    """Titles typed in ALL CAPS -> sentence case, keeping words the article itself capitalises (names, places, acronyms)."""
    t = a["title"]
    def caps(x):
        L = [c for c in x if c.isalpha()]; return bool(L) and sum(c.isupper() for c in L) / len(L) >= 0.7
    if not caps(t):
        if ":" in t and caps(t.split(":")[0]):
            head, tail = t.split(":", 1)
            return fix_caps(dict(a, title=head + ":")) + tail
        return t
    text = a["summary"] + " " + " ".join(b[1] if isinstance(b[1], str) else " ".join(b[1]) for b in a["blocks"])
    proper = {}
    for w in re.findall(r"[^\W\d_][\w’'\-]*", text):
        k = w.lower()
        if w[0].isupper(): proper[k] = proper.get(k, 0) + 1
        else: proper[k] = proper.get(k, 0) - 1
    acr = set(w for w in re.findall(r"\b[A-Z]{2,5}\b", text))
    out = []
    for i, w in enumerate(re.split(r"(\s+)", t)):
        core = re.sub(r"[^\w’'\-]", "", w)
        if core in acr and proper.get(core.lower(), 0) > -3: out.append(w); continue
        lw = w.lower()
        if proper.get(core.lower(), 0) > 0 or i == 0 or (out and re.search(r"[:?!.]\s*$", "".join(out))):
            lw = re.sub(r"[^\W\d_]", lambda m: m.group(0).upper(), lw, count=1)
        out.append(lw)
    return "".join(out)

for _a in arts.values(): _a["title"] = fix_caps(_a)

def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def initials(name):
    w = [x for x in re.split(r"[\s.()]+", name) if x and x[0].isalpha() and x.lower() not in ("dr", "prof", "eng")]
    return ((w[0][0] + (w[1][0] if len(w) > 1 else "")) if w else "M").upper()

CAT_SLUG = {}
for a in ordered:
    a["cat_slug"] = CAT_SLUG.setdefault(a["category"], slugify(a["category"].replace("&", "iyo")))
    a["author_slug"] = a.get("author_slug") or slugify(a["author"]) or "marag"
authors = {}
for a in ordered:
    _ad = AUTH.get(a["author_slug"], {})
    au = authors.setdefault(a["author_slug"], {"name": _ad.get("name") or a["author"], "bio": _ad.get("bio", ""), "photo": _ad.get("photo"), "arts": []})
    au["arts"].append(a)
    if len(a.get("author_bio", "")) > len(au["bio"]): au["bio"] = a["author_bio"]

def avatar(slug, name, big=False):
    ph = authors.get(slug, {}).get("photo")
    if ph: return f'<img class="av{" big" if big else ""}" src="{e(ph)}" alt="{e(name)}" loading="lazy">'
    return f'<span class="av{" big" if big else ""}">{initials(name)}</span>'

def issue_short(n):
    return f"Cadadka {n}aad"

# ---------------------------------------------------------------- templates
NAV = [("/", "Bogga hore"), ("/maqaallo", "Maqaallo"), ("/cadadyo", "Cadadyo"), ("/qorayaal", "Qorayaal"), ("/ku-saabsan", "Ku saabsan")]

def layout(path, title, body, desc="", og_type="website", active=""):
    t = f"{title} · Majaladda Marag" if title else "Majaladda Marag"
    d = e(desc or "Majaladda Marag: maqaallo siyaasadeed, bulsho, taariikh iyo dhaqaale oo Soomaali ah, cadad cusub bil kasta.")
    nav = "".join(f'<a href="{h}"{" class=on" if active == h else ""}>{l}</a>' for h, l in NAV)
    return f"""<!doctype html><html lang="so"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{d}">
<link rel="canonical" href="{SITE}{e(path)}">
<meta property="og:title" content="{e(title or 'Majaladda Marag')}"><meta property="og:description" content="{d}">
<meta property="og:type" content="{og_type}"><meta property="og:url" content="{SITE}{e(path)}">
<meta property="og:image" content="{SITE}/assets/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/logo.jpg">
<link rel="preload" href="/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css"></head><body>
<header class="top"><div class="wrap topin">
<a class="brand" href="/"><img src="/assets/logo.jpg" alt=""><span>MAJALADDA <b>MARAG</b></span></a>
<nav class="nav" id="nav">{nav}</nav>
<a class="srch" href="/raadi" aria-label="Raadi"><svg viewBox="0 0 24 24" width="22" height="22"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></a>
<button class="burger" aria-label="Menu" onclick="document.body.classList.toggle('open')"><span></span><span></span><span></span></button>
</div></header>
<main>{body}</main>
<footer class="foot"><div class="wrap footin">
<div><a class="brand" href="/"><img src="/assets/logo.jpg" alt=""><span>MAJALADDA <b>MARAG</b></span></a>
<p>Majallad Soomaaliyeed oo soo baxda bil kasta. Fikirka, falanqaynta iyo doodda bulshada.</p></div>
<div class="fl"><b>Bogagga</b>{''.join(f'<a href="{h}">{l}</a>' for h, l in NAV[1:])}<a href="/raadi">Raadi</a></div>
<div class="fl"><b>Qaybaha</b>{''.join(f'<a href="/maqaallo?qayb={s}">{e(c.title())}</a>' for c, s in list(CAT_SLUG.items())[:8])}</div>
</div><div class="wrap copy">© {date.today().year} Majaladda Marag · maragmagazine.so</div></footer>
<script src="/assets/site.js" defer></script></body></html>"""

def cover(iss, big=False):
    if iss.get("cover"):
        return f'<img class="cv-img" src="{e(iss["cover"])}" alt="{e(iss["label"])}" loading="lazy">'
    lab = re.sub(r"^\S+\s+", "", iss["label"])
    return f"""<div class="cv{' big' if big else ''}"><div class="cv-t">MAJALADDA<br><b>MARAG</b></div>
<div class="cv-n">{iss['number']}</div><div class="cv-l">{e(lab)}</div></div>"""

def card(a, show_issue=True):
    iss = f' · <a href="{e(issue_by_n[a["issue"]]["path"])}">{issue_short(a["issue"])}</a>' if show_issue and a["issue"] in issue_by_n else ""
    img = f'<a class="thumb" href="{e(a["path"])}"><img src="{e(a["image"])}" alt="" loading="lazy"></a>' if a.get("image") else ""
    return f"""<article class="card" data-cat="{a['cat_slug']}">{img}<a class="cat" href="/maqaallo?qayb={a['cat_slug']}">{e(a['category'])}</a>
<h3><a href="{e(a['path'])}">{e(a['title'])}</a></h3><p>{e(a['summary'])}</p>
<div class="meta"><a href="/qoraa/{a['author_slug']}">{e(a['author'])}</a> · {e(a['date'])}{iss}</div></article>"""

def issue_tile(iss):
    return f'<a class="itile" href="{e(iss["path"])}">{cover(iss)}<b>{e(iss["label"])}</b><span>{len(iss["articles"])} maqaal</span></a>'

def render_blocks(blocks):
    out = []
    for kind, val in blocks:
        if kind == "html": out.append(val)
        elif kind == "ul": out.append("<ul>" + "".join(f'<li dir="auto">{e(i)}</li>' for i in val) + "</ul>")
        elif kind == "quote": out.append(f'<blockquote dir="auto">{e(val)}</blockquote>')
        elif kind in ("h2", "h3"): out.append(f"<{kind}>{e(val)}</{kind}>")
        elif kind == "img": out.append(f'<figure><img src="{e(val)}" alt="" loading="lazy"></figure>')
        else: out.append(f'<p dir="auto">{e(val)}</p>')
    return "\n".join(out)

# ---------------------------------------------------------------- pages
def write(path, doc):
    fn = OUT + ("/index.html" if path == "/" else path + ".html")
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, "w").write(doc)

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(f"{W}/static", OUT) if os.path.exists(f"{W}/static") else os.makedirs(OUT)
    shutil.copytree(f"{W}/assets", f"{OUT}/assets", dirs_exist_ok=True)
    latest = issues[0]
    # home
    la = [arts[p] for p in latest["articles"] if p in arts]
    lead, rest = la[0], la[1:]
    body = f"""<section class="hero"><div class="wrap heroin">
<a class="hero-cv" href="{e(latest['path'])}">{cover(latest, True)}</a>
<div class="hero-tx"><div class="kick">Cadadka cusub · {e(latest['label'])}</div>
<h1><a href="{e(lead['path'])}">{e(lead['title'])}</a></h1><p class="lead">{e(lead['summary'])}</p>
<div class="meta"><a href="/qoraa/{lead['author_slug']}">{e(lead['author'])}</a> · {e(lead['date'])}</div>
<div class="btns"><a class="btn" href="{e(latest['path'])}">Akhri cadadka</a><a class="btn ghost" href="{e(latest['pdf'])}" target="_blank" rel="noopener">Soo deji PDF</a></div></div></div></section>
<section class="wrap sec"><div class="sech"><h2>Maqaallada cadadkan</h2><a href="{e(latest['path'])}">Dhammaan →</a></div>
<div class="grid">{''.join(card(a, False) for a in rest)}</div></section>
<section class="band"><div class="wrap sec"><div class="sech"><h2>Cadadyadii hore</h2><a href="/cadadyo">Dhammaan cadadyada →</a></div>
<div class="igrid">{''.join(issue_tile(i) for i in issues[1:9])}</div></div></section>
<section class="wrap sec"><div class="sech"><h2>Qaybaha</h2></div><div class="chips">
{''.join(f'<a class="chip" href="/maqaallo?qayb={s}">{e(c.title())} <span>{sum(1 for a in ordered if a["category"] == c)}</span></a>' for c, s in CAT_SLUG.items())}</div></section>"""
    write("/", layout("/", "", body, active="/"))
    # articles index
    chips = '<button class="chip on" data-f="">Dhammaan</button>' + "".join(f'<button class="chip" data-f="{s}">{e(c.title())}</button>' for c, s in CAT_SLUG.items())
    body = f"""<section class="wrap sec"><div class="ph"><div class="kick">Maqaallo</div><h1>Dhammaan maqaallada</h1>
<p>{len(ordered)} maqaal oo ka soo baxay {len(issues)} cadad.</p></div>
<div class="chips filt">{chips}</div><div class="grid" id="list">{''.join(card(a) for a in ordered)}</div></section>"""
    write("/maqaallo", layout("/maqaallo", "Maqaallo", body, active="/maqaallo"))
    # issues index + issue pages
    body = f"""<section class="wrap sec"><div class="ph"><div class="kick">Cadadyo</div><h1>Dhammaan cadadyada</h1>
<p>Cadad cusub ayaa soo baxa bil kasta. Akhri online ama soo deji PDF-ka.</p></div>
<div class="igrid">{''.join(issue_tile(i) for i in issues)}</div></section>"""
    doc = layout("/cadadyo", "Cadadyo", body, active="/cadadyo")
    write("/cadadyo", doc); write("/cadadyo/index", doc)   # both, so /cadadyo works whichever Firebase prefers
    for iss in issues:
        ia = [arts[p] for p in iss["articles"] if p in arts]
        nav = []
        if iss["number"] + 1 in issue_by_n: nav.append(f'<a href="{e(issue_by_n[iss["number"] + 1]["path"])}">← Cadadka {iss["number"] + 1}aad</a>')
        if iss["number"] - 1 in issue_by_n: nav.append(f'<a href="{e(issue_by_n[iss["number"] - 1]["path"])}">Cadadka {iss["number"] - 1}aad →</a>')
        toc = "".join(f'<li><span class="no">{k:02d}</span><div><a class="cat" href="/maqaallo?qayb={a["cat_slug"]}">{e(a["category"])}</a><h3><a href="{e(a["path"])}">{e(a["title"])}</a></h3><p>{e(a["summary"])}</p><div class="meta">{e(a["author"])}</div></div></li>' for k, a in enumerate(ia, 1))
        body = f"""<section class="ihead"><div class="wrap heroin"><div class="hero-cv">{cover(iss, True)}</div>
<div class="hero-tx"><div class="kick">Cadad</div><h1>{e(iss['label'])}</h1>
{f'<p class="lead">{e(iss["intro"])}</p>' if iss.get('intro') else ''}<p class="lead">{len(ia)} maqaal oo ku saabsan siyaasadda, bulshada, taariikhda iyo in ka badan.</p>
<div class="btns"><a class="btn" href="{e(iss['pdf'])}" target="_blank" rel="noopener">Soo deji PDF</a></div></div></div></section>
<section class="wrap sec"><div class="sech"><h2>Tusmada cadadka</h2></div><ol class="toc">{toc}</ol>
<div class="pn">{''.join(nav)}</div></section>"""
        write(iss["path"], layout(iss["path"], iss["label"], body, f"{iss['label']} ee Majaladda Marag: {len(ia)} maqaal.", active="/cadadyo"))
    # article pages
    for iss in issues:
        ia = [arts[p] for p in iss["articles"] if p in arts]
        for k, a in enumerate(ia):
            u = SITE + a["path"]
            from urllib.parse import quote
            q = quote(u, safe=":/"); tq = quote(a["title"])
            share = f"""<div class="share"><span>La wadaag</span>
<a href="https://www.facebook.com/sharer/sharer.php?u={q}" target="_blank" rel="noopener">Facebook</a>
<a href="https://x.com/intent/post?url={q}&text={tq}" target="_blank" rel="noopener">X</a>
<a href="https://wa.me/?text={tq}%20{q}" target="_blank" rel="noopener">WhatsApp</a>
<a href="https://www.linkedin.com/sharing/share-offsite/?url={q}" target="_blank" rel="noopener">LinkedIn</a>
<button data-copy="{e(u)}">Koobi garee</button></div>"""
            au = authors[a["author_slug"]]
            bio = "".join(f"<p>{e(x)}</p>" for x in (a.get("author_bio") or au["bio"]).split("\n\n") if x)
            prev_ = f'<a href="{e(ia[k - 1]["path"])}"><small>Maqaalkii hore</small>{e(ia[k - 1]["title"])}</a>' if k > 0 else "<span></span>"
            next_ = f'<a class="r" href="{e(ia[k + 1]["path"])}"><small>Maqaalka xiga</small>{e(ia[k + 1]["title"])}</a>' if k + 1 < len(ia) else "<span></span>"
            rel = [x for x in ordered if x["category"] == a["category"] and x is not a][:3]
            body = f"""<article class="art"><header class="wrap ah"><a class="cat" href="/maqaallo?qayb={a['cat_slug']}">{e(a['category'])}</a>
<h1>{e(a['title'])}</h1><p class="lead">{e(a['summary'])}</p>
<div class="byline">{avatar(a['author_slug'], a['author'])}<div><a href="/qoraa/{a['author_slug']}"><b>{e(a['author'])}</b></a><br>
{e(a['date'])} · <a href="{e(iss['path'])}">{e(iss['label'])}</a></div></div></header>
{f'<div class="wrap fimg"><img src="{e(a["image"])}" alt="" fetchpriority="high"></div>' if a.get("image") else ''}
<div class="wrap body">{render_blocks(a['blocks'])}
{share}
<aside class="abox">{avatar(a['author_slug'], a['author'])}<div><div class="kick">Qoraaga</div><h3><a href="/qoraa/{a['author_slug']}">{e(a['author'])}</a></h3>{bio}
<a class="more" href="/qoraa/{a['author_slug']}">Akhri qoraallada qoraaga →</a></div></aside>
<nav class="pnx">{prev_}{next_}</nav></div></article>
{f'<section class="band"><div class="wrap sec"><div class="sech"><h2>Maqaallo la xiriira</h2></div><div class="grid">{"".join(card(x) for x in rel)}</div></div></section>' if rel else ''}"""
            write(a["path"], layout(a["path"], a["title"], body, a["summary"], "article"))
    # authors
    al = sorted(authors.items(), key=lambda kv: (-len(kv[1]["arts"]), kv[1]["name"]))
    body = f"""<section class="wrap sec"><div class="ph"><div class="kick">Qorayaal</div><h1>Qorayaasha Marag</h1><p>{len(al)} qoraa.</p></div>
<div class="agrid">{''.join(f'<a class="acard" href="/qoraa/{s}">{avatar(s, v["name"])}<b>{e(v["name"])}</b><span>{len(v["arts"])} maqaal</span></a>' for s, v in al)}</div></section>"""
    write("/qorayaal", layout("/qorayaal", "Qorayaal", body, active="/qorayaal"))
    for s, v in al:
        bio = "".join(f"<p>{e(x)}</p>" for x in v["bio"].split("\n\n") if x)
        body = f"""<section class="wrap sec"><div class="aprof">{avatar(s, v['name'], True)}<div><div class="kick">Qoraa</div><h1>{e(v['name'])}</h1>{bio}</div></div>
<div class="sech"><h2>Maqaallada ({len(v['arts'])})</h2></div><div class="grid">{''.join(card(a) for a in v['arts'])}</div></section>"""
        write(f"/qoraa/{s}", layout(f"/qoraa/{s}", v["name"], body, v["bio"][:160], active="/qorayaal"))
    # static pages
    for path, pg in pages.items():
        body = f'<section class="wrap sec narrow"><div class="ph"><div class="kick">{e(pg.get("kicker", ""))}</div><h1>{e(pg["title"])}</h1></div><div class="body">{render_blocks(pg["blocks"])}</div></section>'
        write(path, layout(path, pg["title"], body, pg.get("description", ""), active=path))
    body = """<section class="wrap sec narrow"><div class="ph"><div class="kick">Raadi</div><h1>Raadi maqaal</h1></div>
<input id="q" class="q" type="search" placeholder="Qor cinwaan, qoraa ama mawduuc…" autofocus><div id="res" class="grid"></div></section>"""
    write("/raadi", layout("/raadi", "Raadi", body))
    write("/404", layout("/404", "Bogga lama helin", '<section class="wrap sec narrow"><div class="ph"><div class="kick">404</div><h1>Bogga lama helin</h1><p>Waxaa laga yaabaa in bogga la raray. Isku day <a href="/raadi">raadinta</a> ama <a href="/">bogga hore</a>.</p></div></section>'))
    # search index, sitemap, robots
    json.dump([{"t": a["title"], "a": a["author"], "c": a["category"], "s": a["summary"], "p": a["path"], "i": a["issue"], "d": a["date"]} for a in ordered],
              open(f"{OUT}/search.json", "w"), ensure_ascii=False)
    from urllib.parse import quote
    urls = ["/", "/maqaallo", "/cadadyo", "/qorayaal"] + [i["path"] for i in issues] + [a["path"] for a in ordered] + list(pages)
    open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{e(SITE + quote(u))}</loc></url>" for u in urls) + "</urlset>")
    open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(issues), "issues", len(ordered), "articles", len(authors), "authors")

if __name__ == "__main__":
    build()
