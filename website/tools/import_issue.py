"""Import a new monthly issue from a folder into the website content.

Usage: python3 website/tools/import_issue.py cadadyo-cusub/cadadka-21

The folder contains (see cadadyo-cusub/README.md):
  cadad.txt          lambar / magac / taariikh  (issue number, label, date)
  *.pdf              the issue PDF (one file)
  jald.jpg|png       optional cover image
  01-....docx|.md|.txt   one file per article, the number gives the order
Each article file starts with header lines, then a line '---', then the body:
  qayb: Siyaasad
  cinwaan: Title of the article
  qoraa: Author name
  soo-koobid: One or two sentence summary
  url: optional-custom-url-slug
  ---
  body ...  (in .md/.txt: '## ' heading, '- ' list item, '> ' quote, blank line between paragraphs)
  QORAAGA            optional: everything after this line is the author's bio
In .docx files Word heading styles, bullet lists, bold and italic are kept.
Prints a report and exits with code 1 if something required is missing."""
import html, json, os, re, shutil, sys, unicodedata

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = {"qayb": "category", "cinwaan": "title", "qoraa": "author", "soo-koobid": "summary", "sookoobid": "summary", "url": "slug"}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
SHORT = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sept", "Oct", "Nov", "Dec"]

def slugify(s, n=110):
    s = s.replace("’", "").replace("'", "")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:n].strip("-")

def kv(lines):
    meta = {}
    for l in lines:
        m = re.match(r"\s*([A-Za-z\-]+)\s*:\s*(.*)$", l)
        if m and m.group(1).lower() in FIELDS: meta[FIELDS[m.group(1).lower()]] = m.group(2).strip()
        elif m: meta[m.group(1).lower()] = m.group(2).strip()
    return meta

def split_bio(blocks):
    for i, b in enumerate(blocks):
        txt = b[1] if isinstance(b[1], str) else ""
        if re.sub(r"<[^>]+>", "", txt).strip().upper() in ("QORAAGA", "QORAAGA:", "## QORAAGA"):
            bio = "\n\n".join(re.sub(r"<[^>]+>", "", x[1]) for x in blocks[i + 1:] if isinstance(x[1], str))
            return blocks[:i], bio
    return blocks, ""

def from_text(path):
    raw = open(path, encoding="utf-8-sig").read().replace("\r\n", "\n")
    head, _, body = raw.partition("\n---")
    meta = kv(head.split("\n"))
    blocks, para, lst = [], [], []
    def flush():
        if para: blocks.append(["p", " ".join(para)]); para.clear()
        if lst: blocks.append(["ul", lst[:]]); lst.clear()
    for l in body.split("\n")[1:]:
        s = l.strip()
        if not s: flush(); continue
        if s.startswith("### "): flush(); blocks.append(["h3", s[4:]])
        elif s.startswith("## ") or s.startswith("# "): flush(); blocks.append(["h2", s.lstrip("#").strip()])
        elif s.upper() == "QORAAGA": flush(); blocks.append(["p", "QORAAGA"])
        elif re.match(r"^[-*•]\s+", s):
            if para: blocks.append(["p", " ".join(para)]); para.clear()
            lst.append(re.sub(r"^[-*•]\s+", "", s))
        elif s.startswith("> "): flush(); blocks.append(["quote", s[2:]])
        else:
            if lst: blocks.append(["ul", lst[:]]); lst.clear()
            para.append(s)
    flush()
    return meta, blocks

def from_docx(path):
    import docx
    d = docx.Document(path)
    paras = list(d.paragraphs)
    k = next((i for i, p in enumerate(paras) if p.text.strip() == "---"), None)
    if k is None: raise SystemExit(f"{path}: line '---' after the header is missing")
    meta = kv([p.text for p in paras[:k]])
    blocks, lst = [], []
    def runs_html(p):
        out = []
        for r in p.runs:
            t = html.escape(r.text)
            if not t: continue
            if r.bold: t = f"<strong>{t}</strong>"
            if r.italic: t = f"<em>{t}</em>"
            out.append(t)
        return "".join(out).strip()
    for p in paras[k + 1:]:
        txt = p.text.strip(); style = (p.style.name or "").lower()
        if not txt:
            continue
        is_list = "list" in style or p._p.pPr is not None and p._p.pPr.numPr is not None
        if is_list:
            lst.append(runs_html(p)); continue
        if lst: blocks.append(["html", "<ul>" + "".join(f'<li dir="auto">{x}</li>' for x in lst) + "</ul>"]); lst = []
        if txt.upper() == "QORAAGA": blocks.append(["p", "QORAAGA"])
        elif style.startswith("heading 1") or style.startswith("heading 2") or style == "title": blocks.append(["h2", txt])
        elif style.startswith("heading"): blocks.append(["h3", txt])
        elif "quote" in style: blocks.append(["html", f'<blockquote dir="auto">{runs_html(p)}</blockquote>'])
        else: blocks.append(["html", f'<p dir="auto">{runs_html(p)}</p>'])
    if lst: blocks.append(["html", "<ul>" + "".join(f'<li dir="auto">{x}</li>' for x in lst) + "</ul>"])
    return meta, blocks

def main(folder):
    problems = []
    cf = os.path.join(folder, "cadad.txt")
    if not os.path.exists(cf): raise SystemExit("cadad.txt is missing")
    im = kv(open(cf, encoding="utf-8-sig").read().split("\n"))
    try: n = int(re.sub(r"\D", "", im.get("lambar", "")))
    except ValueError: raise SystemExit("cadad.txt: 'lambar' (issue number) is missing")
    date = im.get("taariikh", "")
    md = re.match(r"(\d{1,2}) ([A-Za-z]+) (\d{4})", date)
    if not md: problems.append("cadad.txt: taariikh should look like '28 December 2026'")
    mon = MONTHS.index(md.group(2)) + 1 if md and md.group(2) in MONTHS else 0
    year = int(md.group(3)) if md else 0
    label = im.get("magac") or f"Caddadka {n}aad {SHORT[mon - 1] if mon else ''} {year or ''}".strip()
    issue_path = im.get("url") or f"/cadadyo/caddadka-{n}aad"
    # PDF and cover
    pdfs = [f for f in os.listdir(folder) if f.lower().endswith(".pdf")]
    pdf_path = f"/api/public/media/pdf/issues/issue-{n}.pdf"
    if len(pdfs) == 1:
        dest = os.path.join(W, "static", pdf_path.lstrip("/")); os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copy(os.path.join(folder, pdfs[0]), dest)
    else: problems.append(f"expected exactly one PDF, found {len(pdfs)}")
    cover = None
    for f in os.listdir(folder):
        if f.lower().startswith(("jald", "cover")) and f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            ext = f.rsplit(".", 1)[1].lower(); cover = f"/assets/covers/issue-{n}.{ext}"
            dest = os.path.join(W, "static", cover.lstrip("/")); os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy(os.path.join(folder, f), dest)
    # articles
    files = sorted(f for f in os.listdir(folder) if re.match(r"^\d+", f) and f.lower().endswith((".docx", ".md", ".txt")))
    if not files: problems.append("no article files (01-....docx / .md / .txt)")
    paths = []
    for f in files:
        p = os.path.join(folder, f)
        meta, blocks = from_docx(p) if f.lower().endswith(".docx") else from_text(p)
        for need in ("category", "title", "author", "summary"):
            if not meta.get(need): problems.append(f"{f}: '{ {v: k for k, v in FIELDS.items()}[need] }' is missing")
        blocks, bio = split_bio(blocks)
        path = "/" + (meta.get("slug") or slugify(meta.get("title", f)))
        art = dict(path=path, title=meta.get("title", ""), category=meta.get("category", "").upper(), summary=meta.get("summary", ""),
                   author=meta.get("author", ""), date=date, issue=n, issue_label=label, blocks=blocks, author_bio=bio, source="manual")
        key = re.sub(r"[^A-Za-z0-9\-]+", "-", path.strip("/"))[:150]
        json.dump(art, open(os.path.join(W, "content", "articles", key + ".json"), "w"), ensure_ascii=False, indent=1)
        paths.append(path); print(f"article {len(paths):02d}: {path}  ({len(blocks)} blocks)")
    iss = dict(number=n, label=label, month=mon, year=year, path=issue_path, pdf=pdf_path, articles=paths, source="manual")
    if cover: iss["cover"] = cover
    ready = any(f.upper().startswith("DIYAAR") for f in os.listdir(folder))
    if not ready: iss["draft"] = True
    if im.get("hordhac"): iss["intro"] = im["hordhac"]
    json.dump(iss, open(os.path.join(W, "content", "issues", f"{n:02d}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"issue {n}: {label} · {'DIYAAR (live)' if ready else 'DRAFT (preview only)'} · {len(paths)} articles · pdf {'ok' if len(pdfs) == 1 else 'MISSING'} · cover {'ok' if cover else 'none (a designed cover is used)'}")
    if problems:
        print("PROBLEMS:\n- " + "\n- ".join(problems)); sys.exit(1)

if __name__ == "__main__":
    main(sys.argv[1].rstrip("/"))
