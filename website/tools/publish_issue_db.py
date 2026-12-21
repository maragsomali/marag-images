"""Publish a monthly issue folder straight into the maragmagazine.so database.

Usage:
  python3 website/tools/publish_issue_db.py cadadyo-cusub/cadadka-21           # write to the site
  python3 website/tools/publish_issue_db.py --check cadadyo-cusub/cadadka-21   # only read and report

The folder format is described in cadadyo-cusub/README.md (cadad.txt, one PDF,
optional jald.jpg, 01-....docx|.md|.txt articles, DIYAAR.txt when ready).

The site (marag-editorial-hub, hosted on Firebase and Lovable) reads everything from
the Lovable Cloud database, so this script writes exactly what the /admin panel writes:
  - authors   (matched by name; created if new, with the bio after "QORAAGA")
  - articles  (one per file; matched by slug)
  - issues    (matched by number) with the PDF and cover uploaded to storage "media"
The English and Arabic translations are queued by the database itself when an
article or issue is published, so nothing else is needed for the three languages.

Without DIYAAR.txt the articles are saved as drafts ("qabyo") without an issue,
so editors can read them in /admin; nothing appears on the public site.
With DIYAAR.txt the issue is created and its articles are published.
A published article is never turned back into a draft, and an issue that was
already published keeps its PDF and cover unless the folder brings new ones.

Environment:
  SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY   public values of the site's database
  MARAG_EDITOR_EMAIL, MARAG_EDITOR_PASSWORD  an /admin account with the rights
      articles.manage, issues.manage, media.manage and authors.manage
Exit code 1 when something required is missing or a write fails."""
import html, json, os, re, sys, time, unicodedata
import urllib.request, urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from import_issue import kv, from_docx, from_text, split_bio, FIELDS, MONTHS, SHORT  # noqa: E402

CATEGORIES = ["Siyaasad", "Bulsho", "Dhaqaale", "Taariikh", "Sharci", "Dhaqanka & Deegaanka",
              "Teknoolojiyad", "Cilmi-baaris", "Caalamka"]


def slugify(s, n=110):
    s = s.replace("’", "").replace("'", "")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:n].strip("-")


def norm_name(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()).strip(" .")


def blocks_to_html(blocks):
    out = []
    for kind, val in blocks:
        if kind == "html": out.append(val)
        elif kind == "p": out.append(f'<p dir="auto">{html.escape(val)}</p>')
        elif kind == "h2": out.append(f'<h2 dir="auto">{html.escape(val)}</h2>')
        elif kind == "h3": out.append(f'<h3 dir="auto">{html.escape(val)}</h3>')
        elif kind == "quote": out.append(f'<blockquote dir="auto">{html.escape(val)}</blockquote>')
        elif kind == "ul": out.append("<ul>" + "".join(f'<li dir="auto">{html.escape(x)}</li>' for x in val) + "</ul>")
    return "\n".join(out)


def category_name(raw):
    for c in CATEGORIES:
        if c.lower() == (raw or "").strip().lower(): return c
    return (raw or "").strip() or None


# ------------------------------------------------------------------ reading
def read_folder(folder):
    problems, warnings = [], []
    cf = os.path.join(folder, "cadad.txt")
    if not os.path.exists(cf): raise SystemExit("cadad.txt waa maqan yahay (cadad.txt is missing)")
    im = kv(open(cf, encoding="utf-8-sig").read().split("\n"))
    try: n = int(re.sub(r"\D", "", im.get("lambar", "")))
    except ValueError: raise SystemExit("cadad.txt: 'lambar' waa maqan yahay")
    md = re.match(r"(\d{1,2}) ([A-Za-z]+) (\d{4})", im.get("taariikh", ""))
    if not md or md.group(2) not in MONTHS:
        problems.append("cadad.txt: 'taariikh' waa inay u ekaataa '28 December 2026'")
        date_iso = None
    else:
        date_iso = f"{int(md.group(3)):04d}-{MONTHS.index(md.group(2)) + 1:02d}-{int(md.group(1)):02d}"
    files = os.listdir(folder)
    pdfs = [f for f in files if f.lower().endswith(".pdf")]
    if len(pdfs) != 1: problems.append(f"waa in uu jiraa hal PDF oo keliya (waxaa la helay {len(pdfs)})")
    covers = [f for f in files if f.lower().startswith(("jald", "cover")) and f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]
    if not covers: warnings.append("sawirka jaldiga (jald.jpg) ma jiro; cadadka wuxuu ku bixi doonaa jaldi la'aan")
    arts = []
    for f in sorted(x for x in files if re.match(r"^\d+", x) and x.lower().endswith((".docx", ".md", ".txt"))):
        p = os.path.join(folder, f)
        try:
            meta, blocks = from_docx(p) if f.lower().endswith(".docx") else from_text(p)
        except SystemExit as e:
            problems.append(str(e)); continue
        for need in ("category", "title", "author", "summary"):
            if not meta.get(need):
                problems.append(f"{f}: '{ {v: k for k, v in FIELDS.items()}[need] }' waa maqan yahay")
        blocks, bio = split_bio(blocks)
        body = blocks_to_html(blocks)
        if not re.sub(r"<[^>]+>", "", body).strip(): problems.append(f"{f}: qoraalka maqaalka waa madhan yahay")
        cat = category_name(meta.get("category"))
        if cat and cat not in CATEGORIES:
            warnings.append(f"{f}: qaybta '{cat}' kuma jirto liiska ({', '.join(CATEGORIES)})")
        arts.append(dict(file=f, title=meta.get("title", "").strip(), slug=(meta.get("slug") or slugify(meta.get("title", f))).strip("/").lower(),
                         category=cat, author=meta.get("author", "").strip(), excerpt=meta.get("summary", "").strip(),
                         content_html=body, author_bio=bio.strip()))
    if not arts: problems.append("maqaal la ma helin (01-....docx / .md / .txt)")
    slugs = [a["slug"] for a in arts]
    for s in set(slugs):
        if slugs.count(s) > 1: problems.append(f"laba maqaal ayaa isku url ah: {s}")
    label = f"Caddadka {n}aad" + (f" {SHORT[MONTHS.index(md.group(2))]} {md.group(3)}" if date_iso else "")
    issue = dict(number=n, title=im.get("magac") or label,
                 slug=(im.get("url") or f"caddadka-{n}aad").strip("/").split("/")[-1].lower(),
                 published_at=date_iso, description=im.get("hordhac") or None,
                 pdf=os.path.join(folder, pdfs[0]) if len(pdfs) == 1 else None,
                 cover=os.path.join(folder, covers[0]) if covers else None)
    ready = any(f.upper().startswith("DIYAAR") for f in files)
    return issue, arts, ready, problems, warnings


# ------------------------------------------------------------------ database
class Db:
    def __init__(self, url, key):
        self.url, self.key, self.token = url.rstrip("/"), key, None

    def req(self, method, path, body=None, headers=None, raw=None):
        h = {"apikey": self.key}
        if self.token: h["Authorization"] = f"Bearer {self.token}"
        data = raw
        if body is not None:
            data = json.dumps(body).encode(); h["Content-Type"] = "application/json"
        h.update(headers or {})
        r = urllib.request.Request(self.url + path, data=data, method=method, headers=h)
        try:
            with urllib.request.urlopen(r, timeout=120) as resp:
                txt = resp.read().decode() or "null"
                return json.loads(txt) if txt.strip().startswith(("[", "{", "null")) else txt
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"{method} {path.split('?')[0]} → HTTP {e.code}: {e.read().decode()[:300]}")

    def login(self, email, password):
        res = self.req("POST", "/auth/v1/token?grant_type=password", {"email": email, "password": password})
        self.token = res["access_token"]

    def select(self, table, query):
        return self.req("GET", f"/rest/v1/{table}?{query}")

    def insert(self, table, row):
        return self.req("POST", f"/rest/v1/{table}", row, {"Prefer": "return=representation"})[0]

    def update(self, table, query, row):
        res = self.req("PATCH", f"/rest/v1/{table}?{query}", row, {"Prefer": "return=representation"})
        if not res: raise RuntimeError(f"update {table} {query}: no row changed (permission?)")
        return res[0]

    def upload(self, local, path, mime):
        self.req("POST", f"/storage/v1/object/media/{path}", raw=open(local, "rb").read(),
                 headers={"Content-Type": mime, "x-upsert": "false"})
        url = f"/api/public/media/{path}"
        try:
            self.insert("media", dict(path=path, url=url, filename=os.path.basename(local)[:200], mime_type=mime,
                                      size_bytes=os.path.getsize(local)))
        except RuntimeError as e:
            print(f"  (media list entry not saved: {e})")
        return url


def q(v):
    return urllib.parse.quote(str(v), safe="")


import urllib.parse  # noqa: E402


def find_or_create_author(db, cache, name, bio):
    key = norm_name(name)
    if key in cache: return cache[key]
    row = db.insert("authors", dict(name=name, slug=slugify(name, 80) or f"qoraa-{int(time.time())}", bio=bio or None, is_active=True))
    cache[key] = row
    print(f"  qoraa cusub: {name}")
    return row


def publish(folder, issue, arts, ready, db):
    year = (issue["published_at"] or time.strftime("%Y-%m-%d"))[:4]
    authors = {norm_name(a["name"]): a for a in db.select("authors", "select=id,name,slug,bio&limit=2000")}
    issue_id = None
    if ready:
        existing = db.select("issues", f"select=id,pdf_url,cover_url,status&number=eq.{issue['number']}")
        row = dict(number=issue["number"], title=issue["title"], slug=issue["slug"], published_at=issue["published_at"],
                   description=issue["description"], status="published")
        stamp = int(time.time() * 1000)
        if issue["pdf"] and not (existing and existing[0].get("pdf_url")):
            row["pdf_url"] = db.upload(issue["pdf"], f"pdf/{year}/{stamp}-cadadka-{issue['number']}.pdf", "application/pdf")
            print(f"  PDF: {row['pdf_url']}")
        if issue["cover"] and not (existing and existing[0].get("cover_url")):
            ext = issue["cover"].rsplit(".", 1)[1].lower()
            mime = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "webp": "image/webp"}[ext]
            row["cover_url"] = db.upload(issue["cover"], f"{year}/{stamp}-jald-cadadka-{issue['number']}.{ext}", mime)
            print(f"  jaldi: {row['cover_url']}")
        if existing:
            issue_id = db.update("issues", f"id=eq.{existing[0]['id']}", row)["id"]; print(f"  cadadka {issue['number']}: la cusboonaysiiyey")
        else:
            issue_id = db.insert("issues", row)["id"]; print(f"  cadadka {issue['number']}: cusub, la daabacay")
    published_at = f"{issue['published_at']}T06:00:00Z" if issue["published_at"] else None
    for i, a in enumerate(arts, 1):
        au = find_or_create_author(db, authors, a["author"], a["author_bio"]) if a["author"] else None
        row = dict(title=a["title"], slug=a["slug"], content_html=a["content_html"], excerpt=a["excerpt"] or None,
                   category=a["category"], author_id=au["id"] if au else None, author_name=au["name"] if au else None)
        old = db.select("articles", f"select=id,status&slug=eq.{q(a['slug'])}")
        if ready:
            row.update(issue_id=issue_id, status="published", scheduled_publish_at=None)
            if published_at: row["published_at"] = published_at
        elif not old or old[0]["status"] != "published":
            row["status"] = "draft"
        else:
            print(f"  {i:02d} {a['slug']}: horey ayuu u daabacnaa, lama taaban (qabyo)"); continue
        if old:
            db.update("articles", f"id=eq.{old[0]['id']}", row); what = "la cusboonaysiiyey"
        else:
            db.insert("articles", row); what = "cusub"
        print(f"  {i:02d} {a['slug']}: {what} · {row.get('status', old[0]['status'] if old else '')}")


def main(argv):
    check = "--check" in argv
    folder = [a for a in argv if not a.startswith("--")][0].rstrip("/")
    issue, arts, ready, problems, warnings = read_folder(folder)
    print(f"Cadadka {issue['number']} · {issue['title']} · {issue['published_at']} · {len(arts)} maqaal · "
          f"{'DIYAAR → website-ka' if ready else 'QABYO → /admin keliya'}")
    for a in arts:
        print(f"  {a['file']}: {a['title']} · {a['author']} · {a['category']} · /{a['slug']}")
    if warnings: print("DIGNIIN:\n- " + "\n- ".join(warnings))
    if problems:
        print("DHIBAATOOYIN (lama daabicin):\n- " + "\n- ".join(problems)); return 1
    if check: return 0
    url, key = os.environ.get("SUPABASE_URL"), os.environ.get("SUPABASE_PUBLISHABLE_KEY")
    email, pw = os.environ.get("MARAG_EDITOR_EMAIL"), os.environ.get("MARAG_EDITOR_PASSWORD")
    if not (url and key and email and pw):
        print("Furayaasha GitHub (MARAG_EDITOR_EMAIL / MARAG_EDITOR_PASSWORD) weli lama gelin; waa la hubiyey oo keliya."); return 1
    db = Db(url, key)
    try:
        db.login(email, pw)
        publish(folder, issue, arts, ready, db)
    except Exception as e:  # noqa: BLE001
        print(f"KHALAD: {e}"); return 1
    print("✅ Dhammaad" + (" — cadadka website-ka ayuu ku jiraa; English iyo Carabi waa la tarjumi doonaa." if ready else " — maqaalladu /admin bay ku jiraan (qabyo)."))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
