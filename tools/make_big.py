"""Large, information-dense infographics (1080x1350 at 2x = 2160x2700).

Usage: python3 tools/make_big.py BIG.json tools/logo.jpg OUTDIR
Writes OUTDIR/big_01.png ... and prints an OVERFLOW warning if content runs into the footer.

BIG.json: {"issue": "Caddadka 19aad · Oct 2026", "short": "Topic · Author", "url": "...",
           "pages": [{"kicker": "...", "title": "...", "blocks": [BLOCK, ...], "caption": "..."}]}
BLOCK types:
  {"stats": [["30+", "label"], ...]}                       2-3 dark stat tiles
  {"timeline": [["1991", "Heading", "one sentence", hot?], ...]}  hot=true -> red dot
  {"cards": [["Heading", "text"], ...]}                    numbered 2-column cards
  {"card": ["Heading", "text"], "n": 5}                    one full-width numbered card
  {"quote": "text", "who": "Name · role"}
  {"vs": {"left": {"label","color","points"}, "right": {...}}}   color: green/red/blue/navy
  {"table": {"head": [c1,c2,c3], "colors": ["navy","green","red"], "rows": [[...], ...]}}
  {"chips": ["text", ...]}                                 yellow fact chips
  {"questions": ["text", ...]}                             dark "?" boxes
  {"author": {"initials": "MC", "name": "...", "bio": "..."}}
  {"h2": "Section heading"}   {"note": "italic note"}
"""
import base64, html, json, sys
from playwright.sync_api import sync_playwright

cfg = json.load(open(sys.argv[1])); logo = base64.b64encode(open(sys.argv[2], "rb").read()).decode(); OUT = sys.argv[3]
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:'Inter',sans-serif;background:#f4f8fc;color:#12344f;overflow:hidden}
.top{height:150px;background:#123456;display:flex;align-items:center;padding:0 48px;gap:22px;position:relative}
.top img{width:92px;height:92px;border-radius:50%;object-fit:cover;object-position:center;border:3px solid #fff}
.brand{color:#fff;font-weight:900;font-size:30px;letter-spacing:1px}
.sub{color:#bcd6ee;font-weight:500;font-size:21px;margin-top:4px}
.pg{position:absolute;right:48px;top:50px;color:#fff;background:#2c7fc0;border-radius:30px;padding:8px 20px;font-weight:800;font-size:24px}
.body{padding:34px 48px 0}
.kick{color:#2c7fc0;font-weight:800;font-size:22px;letter-spacing:2px;text-transform:uppercase}
h1{font-weight:900;font-size:50px;line-height:1.08;margin:8px 0 22px;color:#0f2d47}
.stats{display:flex;gap:16px;margin-bottom:26px}
.stat{flex:1;background:#123456;color:#fff;border-radius:18px;padding:16px 18px}
.stat b{display:block;font-size:46px;font-weight:900;color:#ffc845;line-height:1}
.stat span{font-size:18px;font-weight:600;color:#d7e7f6;display:block;margin-top:6px;line-height:1.25}
.tl{position:relative;padding-left:150px}
.tl:before{content:'';position:absolute;left:118px;top:8px;bottom:8px;width:4px;background:#2c7fc0;border-radius:2px}
.ev{position:relative;margin-bottom:20px}
.ev .yr{position:absolute;left:-150px;width:100px;text-align:right;font-weight:900;font-size:27px;color:#2c7fc0;top:2px}
.ev:before{content:'';position:absolute;left:-41px;top:9px;width:18px;height:18px;border-radius:50%;background:#fff;border:4px solid #2c7fc0}
.ev.hot:before{background:#e4572e;border-color:#e4572e}
.ev.hot .yr{color:#e4572e}
.ev h3{font-size:24px;font-weight:800;color:#0f2d47}
.ev p{font-size:20px;font-weight:500;color:#3d5a73;line-height:1.32;margin-top:2px}
.foot{position:absolute;bottom:0;left:0;right:0;height:62px;border-top:2px solid #dbe7f2;display:flex;align-items:center;justify-content:space-between;padding:0 48px;font-size:19px;color:#6b8299;font-weight:600;background:#fff}
.foot b{color:#2c7fc0}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.card{background:#fff;border-radius:18px;padding:20px 22px;box-shadow:0 2px 0 #dbe7f2}
.card h4{font-size:22px;font-weight:800;margin-bottom:10px;display:flex;align-items:center;gap:10px}
.num{display:inline-flex;width:34px;height:34px;border-radius:50%;background:#2c7fc0;color:#fff;font-size:18px;font-weight:900;align-items:center;justify-content:center;flex:none}
.card ul{list-style:none}
.card li{font-size:21px;line-height:1.32;color:#3d5a73;font-weight:500;padding-left:18px;position:relative;margin-bottom:6px}
.card li:before{content:'';position:absolute;left:0;top:10px;width:8px;height:8px;border-radius:2px;background:#2c7fc0}
.quote{background:#123456;color:#fff;border-radius:18px;padding:24px 100px 24px 28px;margin:20px 0;position:relative}
.quote p{font-size:25px;line-height:1.38;font-weight:600}
.quote .who{margin-top:10px;font-size:18px;color:#ffc845;font-weight:700}
.quote:before{content:'\\201C';position:absolute;right:26px;top:-14px;font-size:120px;color:#2c7fc0;font-weight:900}
.vs{display:grid;grid-template-columns:1fr 70px 1fr;align-items:stretch}
.side{border-radius:18px;padding:20px 22px;color:#fff}
.side h4{font-size:22px;font-weight:800;margin-bottom:10px}
.side li{list-style:none;font-size:21px;line-height:1.32;margin-bottom:7px;font-weight:500}
.vsb{display:flex;align-items:center;justify-content:center;font-weight:900;font-size:26px;color:#2c7fc0}
.blue{background:#2c7fc0}.red{background:#c4463a}.green{background:#2e8b57}.navy{background:#123456}
.note{font-size:18px;color:#6b8299;font-weight:600;margin-top:12px;font-style:italic}
table{width:100%;border-collapse:separate;border-spacing:0 8px}
th{font-size:20px;font-weight:800;color:#fff;padding:12px 16px;text-align:left}
th:first-child{border-radius:14px 0 0 14px}th:last-child{border-radius:0 14px 14px 0}
td{background:#fff;font-size:21px;font-weight:500;color:#3d5a73;padding:13px 16px;line-height:1.3;vertical-align:top}
td:first-child{font-weight:800;color:#0f2d47;border-radius:14px 0 0 14px;width:24%}
td:last-child{border-radius:0 14px 14px 0}
.chips{display:flex;gap:12px;flex-wrap:wrap}
.chip{background:#fff3d6;border:2px solid #ffc845;color:#5a4300;border-radius:14px;padding:10px 16px;font-size:19px;font-weight:700;flex:1;min-width:280px;line-height:1.28}
.qs{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:6px}
.q{background:#123456;color:#fff;border-radius:16px;padding:20px 22px;font-size:22px;font-weight:700;line-height:1.3}
.q b{color:#ffc845;font-size:30px;display:block;line-height:1}
.author{display:flex;gap:16px;align-items:center;background:#fff;border-radius:16px;padding:14px 20px;margin-top:16px}
.author .av{width:58px;height:58px;border-radius:50%;background:#2c7fc0;color:#fff;font-weight:900;font-size:24px;display:flex;align-items:center;justify-content:center;flex:none}
.author p{font-size:18px;color:#3d5a73;font-weight:500;line-height:1.3}
.author b{color:#0f2d47}
h2{font-size:26px;font-weight:900;color:#0f2d47;margin:4px 0 12px}
"""

e = lambda t: html.escape(str(t))

def block(b):
    if "stats" in b:
        return '<div class="stats">' + "".join(f'<div class="stat"><b>{e(x)}</b><span>{e(y)}</span></div>' for x, y in b["stats"]) + "</div>"
    if "timeline" in b:
        out = []
        for it in b["timeline"]:
            yr, h, p = it[0], it[1], it[2]; hot = len(it) > 3 and it[3]
            st = ' style="font-size:19px;top:6px"' if len(str(yr)) > 5 else ""
            out.append(f'<div class="ev{" hot" if hot else ""}"><div class="yr"{st}>{e(yr)}</div><h3>{e(h)}</h3><p>{e(p)}</p></div>')
        return '<div class="tl">' + "".join(out) + "</div>"
    if "cards" in b:
        return '<div class="grid2" style="margin-bottom:14px">' + "".join(
            f'<div class="card"><h4><span class="num">{i}</span>{e(h)}</h4><ul><li>{e(t)}</li></ul></div>' for i, (h, t) in enumerate(b["cards"], 1)) + "</div>"
    if "card" in b:
        h, t = b["card"]
        return f'<div class="card" style="margin-bottom:14px"><h4><span class="num">{e(b.get("n", "!"))}</span>{e(h)}</h4><ul><li>{e(t)}</li></ul></div>'
    if "quote" in b:
        return f'<div class="quote"><p>{e(b["quote"])}</p><div class="who">{e(b.get("who", ""))}</div></div>'
    if "vs" in b:
        side = lambda s: f'<div class="side {e(s.get("color","blue"))}"><h4>{e(s["label"])}</h4><ul>' + "".join(f"<li>{e(p)}</li>" for p in s["points"]) + "</ul></div>"
        return '<div class="vs" style="margin-bottom:14px">' + side(b["vs"]["left"]) + '<div class="vsb">VS</div>' + side(b["vs"]["right"]) + "</div>"
    if "table" in b:
        t = b["table"]; cols = t.get("colors", ["navy", "green", "red"])
        head = "<tr>" + "".join(f'<th class="{cols[i % len(cols)]}">{e(h)}</th>' for i, h in enumerate(t["head"])) + "</tr>"
        rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in t["rows"])
        return f"<table>{head}{rows}</table>"
    if "chips" in b:
        return '<div class="chips" style="margin-bottom:14px">' + "".join(f'<div class="chip">{e(c)}</div>' for c in b["chips"]) + "</div>"
    if "questions" in b:
        return '<div class="qs">' + "".join(f'<div class="q"><b>?</b>{e(q)}</div>' for q in b["questions"]) + "</div>"
    if "author" in b:
        a = b["author"]
        return f'<div class="author"><div class="av">{e(a["initials"])}</div><p><b>{e(a["name"])}</b> · {e(a["bio"])}</p></div>'
    if "h2" in b: return f'<h2 style="margin-top:10px">{e(b["h2"])}</h2>'
    if "note" in b: return f'<p class="note" style="margin-bottom:12px">{e(b["note"])}</p>'
    raise ValueError(f"unknown block {b}")

n = len(cfg["pages"])
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
    for i, page in enumerate(cfg["pages"], 1):
        body = f'<div class="kick">{e(page["kicker"])}</div><h1>{e(page["title"])}</h1>' + "".join(block(b) for b in page["blocks"])
        doc = f"""<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><img src="data:image/jpeg;base64,{logo}"><div><div class="brand">MAJALADDA MARAG</div>
<div class="sub">{e(cfg["short"])}</div></div><div class="pg">{i}/{n}</div></div>
<div class="body">{body}</div><div class="foot"><b>maragmagazine.so</b><span>{e(cfg["issue"])}</span></div></body></html>"""
        pg.set_content(doc); pg.wait_for_timeout(200)
        bottom, foot = pg.evaluate("""() => { const f=document.querySelector('.foot').getBoundingClientRect().top;
            let m=0; document.querySelectorAll('.body *').forEach(x=>{m=Math.max(m,x.getBoundingClientRect().bottom)}); return [m,f]; }""")
        if bottom > foot - 8: print(f"OVERFLOW page {i}: {bottom:.0f} > {foot - 8:.0f}")
        pg.screenshot(path=f"{OUT}/big_{i:02d}.png")
    br.close()
print("done", n)
