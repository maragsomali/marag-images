import base64, sys
from playwright.sync_api import sync_playwright

OUT = sys.argv[1]
logo = base64.b64encode(open("/home/claude/marag-images/tools/logo.jpg", "rb").read()).decode()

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
.quote{background:#123456;color:#fff;border-radius:18px;padding:24px 28px;margin:20px 0;position:relative}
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

def page(n, body):
    return f"""<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><img src="data:image/jpeg;base64,{logo}"><div><div class="brand">MAJALADDA MARAG</div>
<div class="sub">Dib-u-habaynta xeerarka Soomaaliya · Maxamuud Bashiir Jaamac</div></div><div class="pg">{n}/3</div></div>
<div class="body">{body}</div>
<div class="foot"><b>maragmagazine.so</b><span>Caddadka 19aad · Oct 2026</span></div></body></html>"""


P1 = """
<div class="kick">Sharci · Sidee loo tayayn karaa xeerarka?</div>
<h1>Soomaaliya waxay u baahan tahay dib-u-habayn sharci: lix tallaabo</h1>
<div class="stats">
 <div class="stat"><b>3</b><span>heer dowladeed: federaal, maamul-goboleed, dowladda hoose</span></div>
 <div class="stat"><b>3</b><span>laamood: sharci-dajin, garsoor iyo fulin</span></div>
 <div class="stat"><b>6</b><span>tallaabo oo qoraagu soo jeedinayo</span></div>
</div>
<div class="grid2">
 <div class="card"><h4><span class="num">1</span>Dib-u-eegis joogto ah</h4><ul><li>Sharciyada la waafajiyo isbeddellada bulshada</li></ul></div>
 <div class="card"><h4><span class="num">2</span>Garsoor madax-bannaan</h4><ul><li>Madax-bannaani maaliyadeed iyo mid shaqo, iyadoo la dhisayo Golaha Sare ee Garsoorka</li></ul></div>
 <div class="card"><h4><span class="num">3</span>Waxbarasho iyo tababar</h4><ul><li>Garsoorayaal, xeer-ilaaliyeyaal, qareenno iyo booliis</li></ul></div>
 <div class="card"><h4><span class="num">4</span>Tiknoolajiyad</h4><ul><li>Kaydinta xogta, maamulka dacwadaha iyo baahinta xukunnada</li></ul></div>
 <div class="card"><h4><span class="num">5</span>Ka qaybgalka bulshada</h4><ul><li>Xeerar ka tarjumaya baahiyaha shacabka iyo dhaqanka</li></ul></div>
 <div class="card"><h4><span class="num">6</span>Heshiisyada caalamiga</h4><ul><li>Sharciyada la waafajiyo heshiisyada ay Soomaaliya qaybta ka tahay</li></ul></div>
</div>
<p class="note">Qoraagu: horumarinta sharcigu waxay u baahan tahay iskaashi joogto ah oo dhex mara heerarka dowladda, laamaheeda, aqoonyahannada iyo bulshada rayidka.</p>
"""

P2 = """
<div class="kick">Astaamaha iyo caqabadaha</div>
<h1>Waa maxay xeer tayo leh, maxaase hor istaagay?</h1>
<div class="vs">
 <div class="side green"><h4>Sarreynta sharciga (Rule of Law)</h4><ul>
  <li>Ilaaliya xuquuqda iyo xorriyadaha muwaadinka</li>
  <li>Caddaalad, sinnaan iyo isla-xisaabtan</li>
  <li>Cad, la fahmi karo, loo siman yahay</li>
  <li>Dhisa hay'ado hirgeliya dastuurka</li></ul></div>
 <div class="vsb">VS</div>
 <div class="side red"><h4>Sarreynta shakhsiga (Rule by Law)</h4><ul>
  <li>Sharcigu wuxuu u adeegaa awood shakhsi</li>
  <li>Xeer aan cadayn oo aan loo sinnayn</li>
  <li>Kalsoonida bulshada ayuu wiiqaa</li></ul></div>
</div>
<h2 style="margin-top:22px">Shanta caqabadood ee ugu waaweyn</h2>
<div class="grid2">
 <div class="card"><h4><span class="num">1</span>Dhaqan-gelin la'aan</h4><ul><li>Sharciyo soo baxa balse aan la fulin</li></ul></div>
 <div class="card"><h4><span class="num">2</span>Musuqmaasuq</h4><ul><li>Wiiqa hay'adaha, dhaawaca kalsoonida</li></ul></div>
 <div class="card"><h4><span class="num">3</span>Faragelin siyaasadeed</h4><ul><li>Dhaawacda madax-bannaanida garsoorka</li></ul></div>
 <div class="card"><h4><span class="num">4</span>Hay'ado awood yar</h4><ul><li>Dhaqaale-yari, qalab la'aan iyo farsamo xaddidan</li></ul></div>
</div>
<div class="card" style="margin-top:18px"><h4><span class="num">5</span>Isku-dhaca ilaha sharciga</h4><ul><li>Xeer-dhaqameedka, sharciga dawliga ah iyo Shareecada Islaamka oo mararka qaar is khilaafa, iyo xeerar duugoobay</li></ul></div>
"""

P3 = """
<div class="kick">Xeerar duugoobay iyo talooyin</div>
<h1>Xeerarka maanta lagu shaqeeyo: kuwee, goorma la sameeyay?</h1>
<div class="stats">
 <div class="stat"><b>1962</b><span>sannadka uu soo baxay xeerka ciqaabta ee weli lagu shaqeeyo</span></div>
 <div class="stat" style="flex:2"><span style="font-size:20px;margin:0">1962 · Xeerka Ciqaabta iyo Xeerka Nidaamka Garsoorka<br>1963 · Xeerka Habka Ciqaabta<br>1973 · Xeerka Madaniga<br>1974 · Habka Madaniga</span></div>
</div>
<p class="note" style="margin:-10px 0 14px">Qoraagu: xeerarkaas kama tarjumi karaan baahida bulshada maanta, lamana jaanqaadi karaan tiknoolajiyadda casriga ah.</p>
<h2>Shanta talo ee qoraaga</h2>
<table>
 <tr><td>1 · Dib-u-habayn</td><td>Sharciyada duugoobay, bulshaduna si daah-furan uga qayb qaadato</td></tr>
 <tr><td>2 · Garsoorka</td><td>Madax-bannaani la xoojiyo, miisaaniyadda caddaaladdana la kordhiyo</td></tr>
 <tr><td>3 · Tababar</td><td>Shaqaalaha sharci-dajinta, garsoorka iyo fulinta</td></tr>
 <tr><td>4 · Dijitaal</td><td>Nidaamyo casri ah, wacyigelin iyo door bulshada rayidka</td></tr>
 <tr><td>5 · Musuqmaasuq</td><td>Si adag loola dagaallamo, xeer kastana laga dhex eego</td></tr>
</table>
<div class="author"><div class="av">MB</div><p><b>Maxamuud Bashiir Jaamac (Maaweel)</b> · Sharci-yaqaan da'yar, arday cilmiga sharciga ka barta Jaamacadda Ummadda Soomaaliyeed.</p></div>
"""
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
    for i, body in enumerate([P1, P2, P3], 1):
        pg.set_content(page(i, body)); pg.wait_for_timeout(300)
        over = pg.evaluate("""() => { const f=document.querySelector('.foot').getBoundingClientRect().top;
           let m=0; document.querySelectorAll('.body *').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)}); return [m,f]; }""")
        print(i, over)
        pg.screenshot(path=f"{OUT}/b2_0{i}.png")
    b.close()
