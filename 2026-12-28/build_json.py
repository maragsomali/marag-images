import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/dhallinyarada-iyo-dowladnimada-soomaaliya-jiil-fursad-la-aan-ah-iyo-heshiis-bulsho-oo-daci"
UB = "https://maragmagazine.so/dheelliga-ilbaxnimada-aadanaha-qaybta-2aad"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka18aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"
AA_SO = {"initials": "AO", "name": "Abdikariim Hassan Osman", "bio": "Qoraa iyo aqoonyahan bartay cilmiga siyaasadda iyo bulshada; wuxuu danaynayaa dowlad-dhisidda, siyaasadda Soomaaliya, dhallinyarada iyo arrimaha bulshada."}
AA_EN = {"initials": "AO", "name": "Abdikariim Hassan Osman", "bio": "Writer and scholar trained in political science and sociology, focused on state-building, Somali politics, youth and social affairs."}
AB_SO = {"initials": "MN", "name": "Mansuur Mukhtaar Nurre (Garyaqaan Masalasheege)", "bio": "Qoraa iyo faalleeye ka faallooda arrimaha bulshada, siyaasadda iyo falsafadda ilbaxnimada aadanaha; wuxuu daabacaa maqaallo aqooneed oo taxane ah."}
AB_EN = {"initials": "MN", "name": "Mansuur Mukhtaar Nurre (Garyaqaan Masalasheege)", "bio": "Writer and commentator on society, politics and the philosophy of human civilisation; he publishes a series of analytical essays."}

# ======================= A: Somali =======================
fa = {"issue": "Caddadka 18aad · Sept 2026", "short": "Siyaasad · A. H. Osman", "url": UA, "pages": [
 {"kicker": "Siyaasad · Dhallinyarada",
  "title": "Jiil fursad la'aan ah iyo heshiis bulsho oo daciifay",
  "blocks": [
   {"stats": [["500,000", "qof oo sannad kasta soo gala suuqa shaqada (World Bank)"], ["4", "caqabad oo wiiqaysa kalsoonida dhallinyarada"], ["1", "su'aal: maxaa u dhexeeya muwaadinka iyo dowladdiisa?"]]},
   {"card": ["Jiil badan, fursad yar", "Soomaaliya waxay leedahay jiil dhallinyaro ah oo tiro ahaan aad u badan, kuwaas oo noqon kara xoogga ugu weyn ee dhaqaalaha, siyaasadda iyo horumarka. Haddana qaar badan weli ma helin fursad iyo awood ay kaga qaybqaataan mustaqbalka dalka."], "n": "?"},
   {"h2": "Afarta caqabadood"},
   {"cards": [
     ["Shaqo la'aan", "Fursadaha shaqo ee la abuuro aad bay uga yar yihiin tirada sannad walba suuqa soo gasha."],
     ["Adeegyo liita", "Waxbarasho iyo caafimaad aan si siman loo heli karin."],
     ["Musuqmaasuq", "Fursado lagu qaybiyo xiriir iyo awood, ee aan lagu qaybin karti."],
     ["Cod yar", "Ka-qaybgal siyaasadeed oo xaddidan oo go'aamada laga fogeeyo."]]},
   {"note": "Qoraagu wuxuu leeyahay: tani ma aha oo keliya dhibaatada dhallinyarada; waa dhibaatada dowladnimada."},
   {"chips": ["Dhallinyarada: xoogga dhaqaalaha", "Dhallinyarada: xoogga siyaasadda", "Dhallinyarada: xoogga horumarka"]}],
  "caption": "👥 Jiil fursad la'aan ah iyo heshiis bulsho oo daciifay. Abdikariim Hassan Osman wuxuu maqaalkan ku falanqaynayaa sababta dhallinyarada Soomaaliyeed, oo ah jiilka ugu badan dalka, ay u lumiyeen kalsoonida ay ku qabaan dowladnimada.\n\nBankiga Adduunka wuxuu sheegay in qiyaastii 500,000 qof ay sannad kasta soo galaan suuqa shaqada, halka fursadaha la abuuraa ay aad uga yar yihiin. Shaqo la'aanta waxaa weheliya waxbarasho iyo caafimaad aan si siman loo helin, musuqmaasuq iyo cod siyaasadeed oo xaddidan.\n\nQoraagu wuxuu leeyahay: arrintani ma aha oo keliya dhibaatada dhallinyarada, waa dhibaatada dowladnimada lafteeda. Marka dowladdu bixin weydo shaqo, adeeg, amni iyo caddaalad, waxaa la isweydiiyaa: maxaa ka dhexeeya muwaadinka iyo dowladdiisa?" + SO_END},
 {"kicker": "Heshiiska bulshada · Kalsoonida",
  "title": "Marka dowladdu fulin weydo qaybteeda heshiiska",
  "blocks": [
   {"vs": {"left": {"label": "Muwaadinku wuxuu filaa", "color": "blue", "points": ["Amni", "Adeegyo aasaasi ah", "Caddaalad", "Fursado"]},
           "right": {"label": "Dowladdu waxay filaysaa", "color": "navy", "points": ["Ixtiraamka sharciga", "Gudashada waajibaadka", "Ka-qaybgalka nolosha qaranka"]}}},
   {"note": "Social Contract Theory: laba dhinac oo leh waajibaad is-dhaafsi ah. Marka hal dhinac si joogto ah u guuldarreysto, xiriirku wuu daciifaa."},
   {"cards": [
     ["Shaqo la'aanta", "Ka weyn dakhli la'aan: waxay taabataa kalsoonida qofka, madaxbannaanidiisa iyo rajadiisa."],
     ["Adeegyada", "Waxbarasho, caafimaad, amni, waddooyin iyo caddaalad: halkaas ayaa dowladnimada lagu dareemaa."],
     ["Musuqmaasuqa", "Haddii fursadda lagu helo xiriir halkii karti, kalsoonida nidaamka ayaa dhaawacanta."],
     ["Khatarta", "Dhallinyaro aan fursad helin waxay u nuglaadaan saboolnimo, niyad-jab iyo ka fogaanshaha nidaamka."]]},
   {"quote": "La-dagaallanka musuqmaasuqu ma aha ilaalinta hantida dowladda oo keliya; waa ilaalinta rajada iyo kalsoonida muwaadinka.", "who": "Fikradda qoraaga (soo koobid)"}],
  "caption": "⚖️ Heshiiska bulshada (Social Contract Theory) wuxuu dowladda iyo muwaadinka u arkaa laba dhinac oo leh waajibaad is-dhaafsi ah: muwaadinku wuxuu filaa amni, adeeg, caddaalad iyo fursado; dowladduna waxay filaysaa ixtiraamka sharciga iyo gudashada waajibaadka.\n\nMarka dowladdu si joogto ah u guuldarreysato, xiriirkaas ayaa daciifa. Shaqo la'aantu waxay taabataa kalsoonida iyo rajada qofka; adeegyo liita waxay yareeyaan dareenka ah in dowladdu tahay tooda; musuqmaasuquna marka fursadaha lagu qaybiyo xiriir halkii karti, wuxuu dhaawacaa kalsoonida nidaamka.\n\nQoraagu wuxuu leeyahay: la-dagaallanka musuqmaasuqu waa ilaalinta rajada muwaadinka, ma aha oo keliya hantida dowladda." + SO_END},
 {"kicker": "Xalka · Gunaanad",
  "title": "Siyaasad qaran oo dhallinyarada ka dhigta awoodda dalka",
  "blocks": [
   {"h2": "Afar tallaabo oo qoraagu soo jeediyey"},
   {"cards": [
     ["Shaqo-abuur", "Taageer ganacsiga gaarka loo leeyahay, maalgashiga iyo tababarrada xirfadaha."],
     ["Waxbarasho iyo caafimaad", "Xoojin si dhallinyaradu u helaan aqoonta iyo raasumaalka aadanaha ee suuqa shaqadu u baahan yahay."],
     ["Hufnaan", "Adkee isla-xisaabtanka iyo la-dagaallanka musuqmaasuqa."],
     ["Cod dhab ah", "Sii dhallinyarada meel ay ka qaybqaataan go'aamada mustaqbalka dalka."]]},
   {"note": "Xalku ma aha mashaariic yar-yar oo muddo kooban socda."},
   {"chips": ["World Bank (2024): ganacsiga gaarka ah iyo koboc adkaysi leh", "UNFPA Somalia (2024): dhallinyarada iyo doorashooyinka", "UNDP Somalia (2026): siyaasad loo dhan yahay"]},
   {"questions": ["Maxay dowladnimadu u qaban la'dahay jiilka ugu badan ee dalka?", "Dowlad xooggan: xafiisyo mise mid muwaadinku noloshiisa ka dareemo?"]},
   {"author": AA_SO}],
  "caption": "🧭 Xalku ma aha mashaariic yar-yar oo muddo kooban socda. Qoraagu wuxuu ku baaqayaa siyaasad qaran oo dhallinyarada u aragta qayb ka mid ah awoodda dalka: shaqo-abuur iyadoo la taageerayo ganacsiga gaarka ah iyo tababarka xirfadaha, waxbarasho iyo caafimaad la xoojiyey, hufnaan iyo isla-xisaabtan, iyo cod dhab ah oo go'aamada.\n\nGunaanadka: lagama eedeyn karo dhallinyarada inay shaqayn la'yihiin ama aysan danayn siyaasadda. Su'aashu waa in la rogo: maxay dowladnimadu u qaban la'dahay jiilka ugu badan ee dalka?\n\nDowlad xooggani waa mid muwaadinku ka dareemo noloshiisa. Haddii dhallinyarada maanta laga reebo dowlad-dhisidda, waxaa lumaya mustaqbalka dowladnimada Soomaaliya lafteeda." + SO_END}]}

# ======================= A: English =======================
xa = {"issue": "Issue 18 · Sept 2026", "short": "Politics · A. H. Osman", "url": UA, "pages": [
 {"kicker": "Politics · Youth",
  "title": "A generation without opportunity, a social contract worn thin",
  "blocks": [
   {"stats": [["500,000", "people enter Somalia's job market every year (World Bank)"], ["4", "barriers eroding young people's trust"], ["1", "question: what binds citizen and state?"]]},
   {"card": ["Many young people, few chances", "Somalia has a very large youth population that could be the main engine of its economy, politics and development. Yet many still lack the opportunity and means to take part in shaping the country's future."], "n": "?"},
   {"h2": "The four barriers"},
   {"cards": [
     ["Unemployment", "Far fewer jobs are created than the number of people entering the market each year."],
     ["Poor services", "Education and healthcare that are not equally available."],
     ["Corruption", "Chances handed out through connections and power, not merit."],
     ["Little voice", "Limited political participation and distance from decisions."]]},
   {"note": "The author's point: this is not just a youth problem; it is a problem of statehood."},
   {"chips": ["Youth: the engine of the economy", "Youth: the engine of politics", "Youth: the engine of development"]}],
  "caption": "About 500,000 people enter Somalia's job market each year (World Bank), but jobs lag far behind. Abdikariim Hassan Osman argues youth joblessness, poor services, corruption and little voice are a crisis of statehood." + EN_END},
 {"kicker": "Social contract · Trust",
  "title": "When the state fails its side of the bargain",
  "blocks": [
   {"vs": {"left": {"label": "Citizens expect", "color": "blue", "points": ["Security", "Basic services", "Justice", "Opportunity"]},
           "right": {"label": "The state expects", "color": "navy", "points": ["Respect for the law", "Duties fulfilled", "Participation in national life"]}}},
   {"note": "Social contract theory: two sides with mutual obligations. When one side keeps failing, the bond weakens."},
   {"cards": [
     ["Joblessness", "More than lost income: it hits a person's confidence, independence and hope."],
     ["Services", "Schools, clinics, security, roads and justice are where people feel the state."],
     ["Corruption", "If jobs come through connections rather than skill, trust in the system breaks."],
     ["The risk", "Youth without chances drift toward poverty, despair and away from formal institutions."]]},
   {"quote": "Fighting corruption is not only about protecting public money; it protects citizens' hope and trust.", "who": "The author's view (paraphrased)"}],
  "caption": "Citizens expect security, services, justice and opportunity; the state expects respect for law. When the state keeps failing, says Osman, joblessness and jobs-by-connection erode young people's trust and hope." + EN_END},
 {"kicker": "Solutions · Conclusion",
  "title": "A national policy that treats youth as the country's strength",
  "blocks": [
   {"h2": "Four steps the author proposes"},
   {"cards": [
     ["Job creation", "Back the private sector, investment and vocational training."],
     ["Education and health", "Strengthen both so young people gain the skills and human capital the job market needs."],
     ["Transparency", "Tighten accountability and the fight against corruption."],
     ["A real voice", "Give youth a genuine seat in decisions about the country's future."]]},
   {"note": "Small short-term projects are not the answer."},
   {"chips": ["World Bank (2024): private sector and resilient growth", "UNFPA Somalia (2024): youth, elections and democratisation", "UNDP Somalia (2026): inclusive politics"]},
   {"questions": ["Why is the state failing its largest generation?", "A strong state: offices, or one citizens feel in their lives?"]},
   {"author": AA_EN}],
  "caption": "Don't blame young Somalis for apathy, Osman says; ask why the state fails its largest generation. His plan: jobs, better schools and health, accountability and a real youth voice in decisions." + EN_END}]}

# ======================= B: Somali =======================
fb = {"issue": "Caddadka 18aad · Sept 2026", "short": "Bulsho · M. M. Nurre", "url": UB, "pages": [
 {"kicker": "Falsafad · Qaybta 2aad",
  "title": "Dheelliga Ilbaxnimada: awood ka hor xigmad",
  "blocks": [
   {"stats": [["3", "tiir: garasho, awood iyo anshax"], ["1", "cudur: farqiga awoodda iyo xigmadda"], ["Qaybta 2", "taxanaha Dheelliga Ilbaxnimada"]]},
   {"h2": "Muuqaal taariikhda soo noqnoqday"},
   {"timeline": [
     ["Dab", "Waan shidnay", "Ka hor intaynaan si buuxda u fahmin sida loo xakameeyo."],
     ["Bir", "Waan farsamaynay", "Ka hor intaynaan ku heshiin xadka loo adeegsan karo."],
     ["Atom", "Waan kala jebinnay", "Haddana weli lagama saarin dunida cabsida hubka nukliyeerka.", True],
     ["AI", "Garaad macmal ah", "Awooddiisu maalin walba way korodhaa; doodda anshaxa iyo sharciga ayaa daba socota.", True]]},
   {"quote": "Ilbaxnimo kasta waxay ku taagan tahay garasho, awood iyo anshax; badbaadadeeduna waxay ku xiran tahay sida saddexdaas isu dheellitiraan, ee kuma xirna mid kasta kaligiis.", "who": "Mabda'a Dheelliga Ilbaxnimada (soo koobid)"},
   {"card": ["Dhibku ma aha tiknoolajiyadda", "Kuwani ma aha dhacdooyin kala go'an. Dhibta ugu weyn waa xawaaraha ay tiknoolajiyaddu ku korto marka loo eego xawaaraha ay ku koraan xigmadda iyo anshaxu."], "n": "!"}],
  "caption": "🔥 Waxaan barannay dabka ka hor intaynaan xakamayn, birta ka hor intaynaan xadkeeda ku heshiin, atomka ka hor intaynaan cabsida nukliyeerka ka bixin. Maantana garaad macmal ah ayaan dhisaynaa iyadoo doodda anshaxa iyo sharcigu daba socoto.\n\nMansuur Mukhtaar Nurre (Garyaqaan Masalasheege) wuxuu qaybtan labaad ku soo bandhigayaa mabda'a uu ugu yeero Dheelliga Ilbaxnimada (The Asymmetry of Civilization): dhibku ma aha tiknoolajiyadda lafteeda, ee waa xawaaraha ay ku korto marka loo eego xigmadda iyo anshaxa.\n\nIlbaxnimo kasta waxay ku taagan tahay saddex tiir: garasho, awood iyo anshax. Badbaadadeedu kuma xirna mid kasta kaligiis, waxay ku xiran tahay sida ay saddexdubaa isu dheellitiraan." + SO_END},
 {"kicker": "Saddexda tiir · Xawaaraha",
  "title": "Garasho, awood iyo anshax: isku xawaare ma koraan",
  "blocks": [
   {"table": {"head": ["Tiirka", "Waa maxay", "Su'aasha uu ka jawaabo"], "colors": ["navy", "blue", "green"], "rows": [
     ["Garasho", "Saynis, waayo-aragnimo, cilmi-baaris", "Maxaan ognahay?"],
     ["Awood", "Tiknoolajiyad, dhaqaale, warshado, hub", "Maxaan samayn karnaa?"],
     ["Anshax", "Mabaadi'da hagta labada kale", "Maxaa nala gudboon inaan samayno?"]]}},
   {"vs": {"left": {"label": "Si degdeg ah u kora", "color": "blue", "points": ["Garashadu way korodhaa", "Aqoon kastaa waxay dhashaa qalab cusub", "Awooddu waxay ka dhalataa garashada"]},
           "right": {"label": "Si gaabis ah u kora", "color": "red", "points": ["Anshaxa", "Wuxuu u baahan yahay waqti iyo dood", "Waayo-aragnimo, mararka qaar xanuun"]}}},
   {"h2": "Astaamaha dheelliga"},
   {"chips": ["Hub badan", "Wasakhow kordhaya", "Burbur deegaan", "Hal go'aan oo malaayiin waxyeelleeya", "Awood wax lagu baabi'iyo"]},
   {"note": "Dheelligu horay uma muuqdo; natiijooyinkiisa ayaa had iyo jeer soo muuqda."},
   {"card": ["Halka ilbaxnimadu istaagto", "Ilbaxnimadu marar badan waxay gaartaa heer ay haysato awood aysan weli u bislayn inay maamusho. Awood wax lagu abuuro ayaa korodha, isla markaana awoodda wax lagu baabi'iyo ayaa korodha."], "n": "!"}],
  "caption": "⚖️ Saddexda tiir ee ilbaxnimada: garashada (maxaan ognahay?), awoodda (maxaan samayn karnaa?) iyo anshaxa (maxaa nala gudboon inaan samayno?). Qofku wuu ogaan karaa sida wax loo sameeyo, awoodna wuu u yeelan karaa, haddana su'aasha ugu dambaysa way taagan tahay: ma habboon tahay?\n\nQoraagu wuxuu muujinayaa in saddexdaasi aysan isku xawaare ku korin. Garashadu way korodhaa, awooddu way ka dhalataa, laakiin anshaxu wuxuu u baahan yahay waqti, dood, waayo-aragnimo iyo mararka qaar xanuun.\n\nMarka awooddu ka horayso xigmadda, ilbaxnimadu way dheellidaa. Natiijooyinku waa hub badan, wasakhow, burbur deegaan iyo awood hal go'aan lagu waxyeelleeyo malaayiin qof." + SO_END},
 {"kicker": "Cudurka iyo astaamaha · Gunaanad",
  "title": "Ha la dagaallamin astaanta kaliya; daawee cudurka",
  "blocks": [
   {"vs": {"left": {"label": "Astaamaha (waxa la arko)", "color": "red", "points": ["Hubka nukliyeerka", "Isbeddelka cimilada", "Garaadka macmalka ah"]},
           "right": {"label": "Cudurka (sababta)", "color": "green", "points": ["Kala fogaanshaha awoodda iyo xigmadda", "Khatar kastaa waa muuqaal cusub oo isla cudurkaas ah"]}}},
   {"card": ["Khaladka doodda mustaqbalka", "Mar walba waxaan isku mashquulinnaa magaca khatarta soo socota, laakiin isma weydiinno sababta ay khatarahaasi mar walba uga dhex dhashaan ilbaxnimada lafteeda. Xalku ma noqon karo la dagaallanka khatar kasta goonideeda."], "n": "!"},
   {"quote": "Cudurka kaa gala fardaha, haddii laga gubo dameer, dawada lama gaarayo.", "who": "Hal-abuur Soomaaliyeed oo qoraagu tixraacay"},
   {"questions": ["Khataraha ugu waaweyn miyaanay ka dhalan dheelliga ilbaxnimada gudaheeda?", "Haddii haa: ma xeer guud baa sharxaya sababta awooddu u noqoto khatar jiritaan?"]},
   {"author": AB_SO}],
  "caption": "🩺 Waxaan isku mashquulinnaa magacyada khataraha: mar hub nukliyeer, mar isbeddel cimilo, mar garaad macmal ah. Qoraagu wuxuu leeyahay kuwani waa astaamo, ma aha cudurka; cudurku waa kala fogaanshaha awoodda iyo xigmadda.\n\nSidaas darteed xalku ma noqon karo la dagaallanka khatar kasta goonideeda. Wuxuu tixraacayaa hal-abuurka Soomaaliyeed: cudurka fardaha ku dhaca haddii dameer laga gubo, dawada lama gaarayo.\n\nSu'aasha uu ku gunaanadayo: miyaanay khataraha ugu waaweyn ka dhalan dheelliga garashada, awoodda iyo anshaxa? Haddii haa, Dheelliga Ilbaxnimadu wuxuu noqonayaa xeer guud oo sharxaya sababta awoodda ilbaxnimo u noqon karto khatarta ugu weyn ee jiritaankeeda." + SO_END}]}

# ======================= B: English =======================
xb = {"issue": "Issue 18 · Sept 2026", "short": "Society · M. M. Nurre", "url": UB, "pages": [
 {"kicker": "Philosophy · Part 2",
  "title": "The Asymmetry of Civilisation: power before wisdom",
  "blocks": [
   {"stats": [["3", "pillars: knowledge, power and ethics"], ["1", "disease: the gap between power and wisdom"], ["Part 2", "of the Asymmetry of Civilisation series"]]},
   {"h2": "A pattern that keeps repeating"},
   {"timeline": [
     ["Fire", "We lit it", "Before we fully understood how to control it."],
     ["Iron", "We forged it", "Before we agreed on the limits of its use."],
     ["Atom", "We split it", "Yet the world still lives in fear of nuclear weapons.", True],
     ["AI", "Artificial minds", "Their power grows daily while ethics and law lag behind.", True]]},
   {"quote": "Every civilisation stands on knowledge, power and ethics; its survival depends on how the three balance, not on any one of them alone.", "who": "The principle of the Asymmetry of Civilisation (paraphrased)"},
   {"card": ["The problem is not technology", "These are not isolated events. The deepest problem is the speed at which technology grows compared with the speed at which wisdom and ethics grow."], "n": "!"}],
  "caption": "We lit fire before we could control it, split the atom before we could escape nuclear fear, and now build AI while ethics lags. Mansuur Mukhtaar Nurre's 'Asymmetry of Civilisation': power keeps outrunning wisdom." + EN_END},
 {"kicker": "Three pillars · Speed",
  "title": "Knowledge, power and ethics do not grow at the same pace",
  "blocks": [
   {"table": {"head": ["Pillar", "What it is", "The question it answers"], "colors": ["navy", "blue", "green"], "rows": [
     ["Knowledge", "Science, experience, research", "What do we know?"],
     ["Power", "Technology, economy, industry, weapons", "What can we do?"],
     ["Ethics", "The principles that guide the other two", "What ought we to do?"]]}},
   {"vs": {"left": {"label": "Grows fast", "color": "blue", "points": ["Knowledge keeps expanding", "Each discovery breeds new tools", "Power grows out of knowledge"]},
           "right": {"label": "Grows slowly", "color": "red", "points": ["Ethics", "Needs time and debate", "Experience, sometimes pain"]}}},
   {"h2": "Symptoms of the imbalance"},
   {"chips": ["More weapons", "Rising pollution", "Environmental destruction", "One decision can harm millions", "Greater power to destroy"]},
   {"note": "The imbalance is rarely visible in advance; its consequences always are."},
   {"card": ["Where civilisation gets stuck", "Civilisation often reaches a point where it holds power it is not yet mature enough to manage. The power to create grows, and so does the power to destroy."], "n": "!"}],
  "caption": "Knowledge asks what we know, power what we can do, ethics what we ought to do. Knowledge and power race ahead; ethics needs time, debate and sometimes pain. The result: more weapons, pollution and power to destroy." + EN_END},
 {"kicker": "Disease vs symptoms · Conclusion",
  "title": "Don't just fight the symptoms; treat the disease",
  "blocks": [
   {"vs": {"left": {"label": "Symptoms (what we see)", "color": "red", "points": ["Nuclear weapons", "Climate change", "Artificial intelligence"]},
           "right": {"label": "The disease (the cause)", "color": "green", "points": ["The gap between power and wisdom", "Each threat is a new face of the same illness"]}}},
   {"card": ["The mistake in our debate", "We keep naming the next threat, but rarely ask why such threats keep arising from within civilisation itself. The answer cannot be fighting each danger separately."], "n": "!"},
   {"quote": "If your horses fall ill and you treat the donkey, the cure will never arrive.", "who": "Somali verse cited by the author (paraphrased)"},
   {"questions": ["Do our greatest dangers come from imbalance within civilisation?", "If so, is this a general law of why power becomes an existential threat?"]},
   {"author": AB_EN}],
  "caption": "Nuclear arms, climate change, AI: symptoms, not the disease, argues Nurre. The disease is the gap between power and wisdom; fighting each threat alone fails. Somali verse: don't treat the donkey for the horse's illness." + EN_END}]}

for path, cfg in [("fb-big/a", fa), ("x-big/a", xa), ("fb-big/b", fb), ("x-big/b", xb)]:
    os.makedirs(f"{D}/{path}", exist_ok=True)
    json.dump(cfg, open(f"{D}/{path}/big.json", "w"), ensure_ascii=False, indent=1)
for c in (xa, xb):
    for p in c["pages"]: print(len(p["caption"]))
