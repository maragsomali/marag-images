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
<div class="sub">Dhammaadka Xafiiska QM ee Soomaaliya · Maxamed Xasan Cirro</div></div><div class="pg">{n}/3</div></div>
<div class="body">{body}</div>
<div class="foot"><b>maragmagazine.so</b><span>Caddadka 20aad · Nov 2026</span></div></body></html>"""

P1 = """
<div class="kick">Sooyaalka · 1991 – 2026</div>
<h1>Xafiiska QM ee Soomaaliya: sidee buu ku bilaabmay, sidee buu ku dhammaaday?</h1>
<div class="stats">
 <div class="stat"><b>30+</b><span>sano oo uu xafiisku dalka ka shaqeeyay</span></div>
 <div class="stat"><b>3</b><span>magac: UNPOS → UNSOM → UNTMIS</span></div>
 <div class="stat"><b>2</b><span>sano oo kala-guur ah kadib codsigii xiritaanka</span></div>
</div>
<div class="tl">
 <div class="ev"><div class="yr">1991</div><h3>Dowladdii dhexe way burburtay</h3><p>Hay'adihii dowliga ahaa way baaba'een, dagaal sokeeye oo daba-dheeraaday ayaa qarxay.</p></div>
 <div class="ev"><div class="yr">1992</div><h3>Macaluul iyo Operation Restore Hope</h3><p>Sawirrada gaajada ayaa dunida kiciyey; hawlgal caalami ah ayaa la abaabulay si gargaarku u gaaro dadka.</p></div>
 <div class="ev"><div class="yr">1995</div><h3>Restore Hope wuu dhammaaday, UNPOS waa la furay</h3><p>Xasillooni iyo dowlad lagama gaarin. QM waxay Nairobi ka furtay xafiiska siyaasadda.</p></div>
 <div class="ev"><div class="yr" style="font-size:19px;top:6px">1995–2013</div><h3>Dowlad ku-meel-gaar ah iyo shirarka Garowe</h3><p>Taageero loo fidiyey dowladdii lagu dhisay Kenya, dastuurka ku-meel-gaarka iyo shirarkii Garowe 1, 2 iyo 3.</p></div>
 <div class="ev"><div class="yr">2013</div><h3>Waxaa loo beddelay UNSOM</h3><p>Diiradda: hay'adaha dowladda, nabadaynta, amniga iyo caddaaladda.</p></div>
 <div class="ev hot"><div class="yr">2024</div><h3>Sebtembar: codsiga xiritaanka</h3><p>Dowladda Federaalku waxay warqad u dirtay Guterres; sabab lama sheegin. Xafiisku wuxuu noqday UNTMIS.</p></div>
 <div class="ev hot"><div class="yr">2026</div><h3>31 Oktoobar: si rasmi ah ayaa loo xiray</h3><p>Iyadoo muddadii hay'adaha dowladda dhammaatay, hannaan doorasho oo la isku raacsan yahayna aanu jirin.</p></div>
</div>
"""

P2 = """
<div class="kick">Doorka iyo saamaynta</div>
<h1>Maxuu qabtay xafiisku, maxaase lagu dooday?</h1>
<div class="grid2">
 <div class="card"><h4><span class="num">1</span>Hawlihii rasmiga ahaa</h4><ul>
  <li>La socodka xaaladda siyaasadda iyo amniga</li>
  <li>Isku-duwidda dadaallada caalamiga ah ee heshiiska Soomaalida</li>
  <li>Taageero farsamo oo hay'adaha dowladda la siiyey</li></ul></div>
 <div class="card"><h4><span class="num">2</span>Saamaynta dhabta ah</h4><ul>
  <li>Wakiilladiisu waxay noqdeen dhexdhexaadiyeyaal la isku halleeyo</li>
  <li>Wakiilka gaarka ah ee QM wuxuu saamayn ku yeeshay jihada siyaasadda</li>
  <li>Buundo xilliyada kala-guurka iyo murannada doorashada</li></ul></div>
</div>
<div class="quote"><p>Xafiisku awoodaha ayuu wareejiyey iyadoo Soomaaliya ay weli wajahayso caqabado amni, siyaasadeed iyo dhismaha hay'adaha. QM waxay doonaysaa inay qaab kale ku sii taageerto horumarka.</p>
<div class="who">George Conway · Isuduwaha QM ee Soomaaliya (macnaha hadalkiisa)</div></div>
<h2>Xiritaanku ma wuxuu ahaa hawl la dhammeeyay?</h2>
<div class="vs">
 <div class="side blue"><h4>Aragtida beesha caalamka</h4><ul>
  <li>Wuxuu taageeray dhismaha hay'adaha dowladda</li>
  <li>Nabadayn iyo kalsooni-dhis</li>
  <li>Ilaalinta xuquuqda aadanaha</li></ul></div>
 <div class="vsb">VS</div>
 <div class="side red"><h4>Aragtida qayb Soomaali ah</h4><ul>
  <li>Mashruuc dano gaar ah laga leeyahay</li>
  <li>Tuhun ah inuu sii huriyey kala qaybsanaanta</li>
  <li>Si baahida dhexdhexaadintiisa u sii jirto</li></ul></div>
</div>
<p class="note">Qoraagu: tuhunkaas caddayn ayuu u baahan yahay, balse wuxuu dhaawacay kalsoonida. QM si buuxda kuma qancin codsiga, haddana way ixtiraantay.</p>
"""

P3 = """
<div class="kick">Isbarbardhig iyo gunaanad</div>
<h1>Markii la furay iyo markii la xiray: Soomaaliya ma isku filnaatay?</h1>
<table>
 <tr><th class="navy">Arrinta</th><th class="green">1995: markii la furay</th><th class="red">2026: markii la xiray</th></tr>
 <tr><td>Khilaafaadka</td><td>Way ka yaraayeen kuwa maanta</td><td>Way sii qoto dheereeyeen</td></tr>
 <tr><td>Is-aaminka</td><td>Rajo ah in Soomaalidu isu iman karto</td><td>Is-aaminkii wada-hadalka wuu lumay</td></tr>
 <tr><td>Xalinta</td><td>Dhinacyadu way xallin karaan khilaafkooda</td><td>Dhinac kasta garab shisheeye ayuu raadsadaa</td></tr>
 <tr><td>Hadafka</td><td>Dowlad cagaheeda isku taagta</td><td>Hadafkaas lama gaarin</td></tr>
</table>
<h2 style="margin-top:14px">Xaaladda dalka maalintii la xiray</h2>
<div class="chips">
 <div class="chip">Muddadii sharciga ahayd ee hay'adaha dowladda way dhammaatay</div>
 <div class="chip">Hannaan doorasho oo heshiis guud lagu yahay ma jiro</div>
 <div class="chip">Muran ku saabsan wax-ka-beddelka dastuurka</div>
</div>
<h2 style="margin-top:18px">Su'aalaha uu qoraagu akhristaha u daayay</h2>
<div class="qs">
 <div class="q"><b>?</b>Maxay Soomaalidu ka baran kartaa 30 sano oo xafiiskan ah?</div>
 <div class="q"><b>?</b>Ma ka maarmi kartaa Soomaaliya, mise wuu soo laaban doonaa?</div>
</div>
<div class="author"><div class="av">MC</div><p><b>Maxamed Xasan Cirro</b> · Guddoomiyihii guddiga hirgelinta doorashooyinka dadban ee heer federaal (FEIT), 2021–2022. Qoraaga buugga "Garsoore Garoon aan Sharci ka Jirin".</p></div>
"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
    for i, body in enumerate([P1, P2, P3], 1):
        pg.set_content(page(i, body)); pg.wait_for_timeout(300)
        over = pg.evaluate("""() => { const f=document.querySelector('.foot').getBoundingClientRect().top;
           let m=0; document.querySelectorAll('.body *').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)}); return [m,f]; }""")
        print(i, over)
        pg.screenshot(path=f"{OUT}/big_0{i}.png")
    b.close()
