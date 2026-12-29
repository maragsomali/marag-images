import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "Akhri maqaalka oo dhan: maragmagazine.so"
OUT_EN = "Read the full article: maragmagazine.so"
def build(scenes, step):
    return [dict(s, start=i*step, end=(i+1)*step) for i, s in enumerate(scenes)]
V = {}
# ---------- c14-a04 : Qaadka qaybta 2aad ----------
V["c14-a04"] = (
 {"issue": "Cadadka 14-aad · May 2026", "scenes": [
  {"type": "hero", "icon": "warning", "kicker": "Bulsho · Dr. Abdinaasir", "title": "Qaadka: jirka, qoyska iyo dhaqaalaha", "sub": "Dhibaatada taagan iyo baahida wacyigelinta (Qaybta 2aad)", "note": "Cathinone: maaddada maskaxda kicisa"},
  {"type": "icons", "kicker": "Dheefshiidka iyo afka", "title": "Tannins: 7-14% caleenta", "items": [["warning", "Calool istaag iyo baabasiir"], ["cross", "Kansarka afka"], ["clock", "Cunto-diid iyo dharag been ah"]]},
  {"type": "dots", "kicker": "Jaamacadda Sanca, Yaman", "title": "Cirridka iyo ilkaha", "total": 100, "highlight": 35, "big": "35%", "big_label": "dadka qaadka cuna cirridkoodu wuu bararaa, marka la barbardhigo 8% kuwa aan cunin", "items": ["Cirrid barar iyo ilko jajab"], "item_icon": "person"},
  {"type": "cards", "kicker": "Wadnaha iyo qoyska", "title": "Waxyeello kale", "items": [["warning", "Dhiig-kar iyo garaac wadne oo kordha"], ["people", "Bacrin iyo awood jinsi oo hoos u dhacda"], ["person", "Hooyooyin caanuhu ku yaraadaan"], ["cross", "Carruur daciif ah oo dhiig yar"]]},
  {"type": "steps", "kicker": "Hal fadhi gudihiis", "title": "Saddexda marxaladood", "items": [["lightbulb", "Marqaan: farax dhalanteed (3.5 saac kadib)"], ["warning", "Qaadiro: jignaan iyo raadin lacag"], ["clock", "Dubaab: murugo iyo qoomamo"]]},
  {"type": "cards", "kicker": "Waqtiga lumay", "title": "Fadhi 12:00 ilaa 12:00", "big": "50,400", "big_label": "saacadood oo lumay 20 sano gudahood", "items": [["clock", "7.2 saac maalintii"], ["clock", "210 saac bishii"], ["clock", "2,520 saac sannadkii"]]},
  {"type": "cards", "kicker": "Miisaanka qaadka", "title": "320 g maalintii (4 mijin)", "big": "2.3 tan", "big_label": "qaad uu qofku calaashado 20 sano", "items": [["chart", "9,600 g bishii"], ["chart", "115,200 g sannadkii"], ["money", "Lacag iyo hanti lumay"]]},
  {"type": "compare", "kicker": "Shubhooyin iyo xaqiiqo", "title": "Maxaa la yiraahdaa?", "left": {"label": "Sheegasho", "icon": "cross", "color": "red", "points": ["\"Quud awliyo\" weeye", "Qur'aanku ma xarrimin", "Wax dhib ah ma leh"]}, "right": {"label": "Xaqiiqo", "icon": "check", "color": "green", "points": ["Wax kasta oo dhiba waa xaaraan", "Injir iyo cudurro", "Sun cayayaan iyo halis kansar"]}},
  {"type": "hero", "icon": "check", "kicker": "Gunaanad", "title": "Caafimaadku waa taaj aan la iibsan", "sub": "Wacyigelin iyo ku noqosho diinta iyo garashada", "note": OUT, "outro": True}]},
 {"issue": "Issue 14 · May 2026", "scenes": [
  {"type": "hero", "icon": "warning", "kicker": "Society · Dr. Abdinaasir", "title": "Khat: body, family and economy", "sub": "The ongoing harm and the need for awareness (Part 2)", "note": "Cathinone: the brain stimulant"},
  {"type": "icons", "kicker": "Digestion and mouth", "title": "Tannins: 7-14% of the leaf", "items": [["warning", "Constipation and haemorrhoids"], ["cross", "Oral cancer"], ["clock", "Loss of appetite, false fullness"]]},
  {"type": "dots", "kicker": "Sana'a University, Yemen", "title": "Gums and teeth", "total": 100, "highlight": 35, "big": "35%", "big_label": "of khat chewers have swollen gums, against 8% of non-chewers", "items": ["Gum swelling and broken teeth"], "item_icon": "person"},
  {"type": "cards", "kicker": "Heart and family", "title": "More harm", "items": [["warning", "High blood pressure, faster heart rate"], ["people", "Lower fertility and sex drive"], ["person", "Mothers producing less milk"], ["cross", "Weak, anaemic babies"]]},
  {"type": "steps", "kicker": "In a single session", "title": "Three stages", "items": [["lightbulb", "Euphoria: false joy (after 3.5 hours)"], ["warning", "Tension: hunting for money"], ["clock", "Gloom: regret and brooding"]]},
  {"type": "cards", "kicker": "Time lost", "title": "Chewing noon to midnight", "big": "50,400", "big_label": "hours lost over 20 years", "items": [["clock", "7.2 hours a day"], ["clock", "210 hours a month"], ["clock", "2,520 hours a year"]]},
  {"type": "cards", "kicker": "The weight of khat", "title": "320 g a day (4 bundles)", "big": "2.3 tonnes", "big_label": "of khat chewed in 20 years", "items": [["chart", "9,600 g a month"], ["chart", "115,200 g a year"], ["money", "Money and assets lost"]]},
  {"type": "compare", "kicker": "Myths and facts", "title": "What people claim", "left": {"label": "Claim", "icon": "cross", "color": "red", "points": ["\"Food of saints\"", "The Quran never banned it", "It does no harm"]}, "right": {"label": "Fact", "icon": "check", "color": "green", "points": ["Whatever harms is forbidden", "Lice and disease", "Pesticides and cancer risk"]}},
  {"type": "hero", "icon": "check", "kicker": "Conclusion", "title": "Health is a crown money can't buy", "sub": "Awareness, faith and clear thinking", "note": OUT_EN, "outro": True}]},
 0)
# ---------- c14-a05 : Yaan Suleekho kaa dhiman ----------
V["c14-a05"] = (
 {"issue": "Cadadka 14-aad · May 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Suugaan · M. C. Hoorri", "title": "Yaan Suleekho kaa dhiman!", "sub": "Maanso guubaabo u ah dhallinyarada Sanaag", "note": "2022"},
  {"type": "icons", "kicker": "Sanaag", "title": "Gobol irmaan oo dihin", "items": [["money", "Macdan"], ["globe", "Xoolo iyo daaq"], ["book", "Sooyaal iyo taariikh"], ["flag", "Gobannimo"]]},
  {"type": "cards", "kicker": "Su'aalaha maansada", "title": "Yaa wax ka og?", "items": [["eye", "Taariikhdaas maanta yaa og?"], ["people", "Yaa xoolo ku dhaqda Moon iyo Mash-caleed?"], ["globe", "Laasqoray xaggee ku dambaysay?"], ["lightbulb", "Ma garanaysaa waxa aad haysato?"]]},
  {"type": "icons", "kicker": "Meelaha la xusay", "title": "Dhulka maansada", "items": [["flag", "Ragaad"], ["flag", "Xidid"], ["flag", "Saaqood"], ["flag", "Galgala"], ["flag", "Guud-Cayow"]]},
  {"type": "steps", "kicker": "Hiddaha la xasuusinayo", "title": "Waxa la dayacay", "items": [["book", "Culimada iyo kutubta"], ["school", "Fiqiga iyo siirada"], ["eye", "Xiddigiska (burjiga)"], ["people", "Sooryada iyo martisoorka"]]},
  {"type": "cards", "kicker": "Halyeeyada la xusay", "title": "Sooyaalka gobolka", "items": [["flag", "Ciise Dhiif, sarkaalkii"], ["person", "Ina-Shire, suldaankii"], ["book", "Aw-Siciid"]]},
  {"type": "compare", "kicker": "Digniinta", "title": "Hurdo mise baraarug?", "left": {"label": "Hurdo iyo dayac", "icon": "cross", "color": "red", "points": ["Sacab iyo suuq fadhi", "Dhaqan iyo diin la'aan", "Qaafil aan summad lahayn"]}, "right": {"label": "Baraarug", "icon": "check", "color": "green", "points": ["Garo dhaqankaaga", "Ilaali khayraadkaaga", "Baro taariikhdaada"]}},
  {"type": "cards", "kicker": "Su'aalo culus", "title": "Yaa kaa qaaday?", "items": [["document", "Yaa dhaqankaaga kuu qoray?"], ["money", "Yaa saboolka kaa dhigay?"], ["warning", "Sahaydaada yaa qubay?"]]},
  {"type": "hero", "icon": "flag", "kicker": "Gunaanad", "title": "Baraarug, hiddahaaga garo", "sub": "Yaan Suleekho kaa dhiman!", "note": OUT, "outro": True}]},
 {"issue": "Issue 14 · May 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Poetry · M. C. Hoorri", "title": "Don't let Suleekho die on you!", "sub": "A poem rousing the youth of Sanaag", "note": "2022"},
  {"type": "icons", "kicker": "Sanaag", "title": "A rich, untouched region", "items": [["money", "Minerals"], ["globe", "Livestock and pasture"], ["book", "Heritage and history"], ["flag", "Pride and freedom"]]},
  {"type": "cards", "kicker": "The poem's questions", "title": "Who still knows?", "items": [["eye", "Who knows this history today?"], ["people", "Who herds in Moon and Mash-caleed?"], ["globe", "What became of Laasqoray?"], ["lightbulb", "Do you know what you have?"]]},
  {"type": "icons", "kicker": "Places named", "title": "The poem's landscape", "items": [["flag", "Ragaad"], ["flag", "Xidid"], ["flag", "Saaqood"], ["flag", "Galgala"], ["flag", "Guud-Cayow"]]},
  {"type": "steps", "kicker": "Heritage recalled", "title": "What was neglected", "items": [["book", "Scholars and books"], ["school", "Jurisprudence and the Prophet's life"], ["eye", "Star lore"], ["people", "Hospitality to travellers"]]},
  {"type": "cards", "kicker": "Figures recalled", "title": "The region's past", "items": [["flag", "Ciise Dhiif, the officer"], ["person", "Sultan Ina-Shire"], ["book", "Aw-Siciid"]]},
  {"type": "compare", "kicker": "The warning", "title": "Asleep or awake?", "left": {"label": "Sleep and neglect", "icon": "cross", "color": "red", "points": ["Clapping, idling in the market", "Cut off from culture and faith", "Heedless, without a mark"]}, "right": {"label": "Awakening", "icon": "check", "color": "green", "points": ["Know your culture", "Guard your resources", "Learn your history"]}},
  {"type": "cards", "kicker": "Hard questions", "title": "Who took it from you?", "items": [["document", "Who wrote your culture for you?"], ["money", "Who made you poor?"], ["warning", "Who spilled your provisions?"]]},
  {"type": "hero", "icon": "flag", "kicker": "Conclusion", "title": "Wake up and know your heritage", "sub": "Don't let Suleekho die on you!", "note": OUT_EN, "outro": True}]},
 1)
# ---------- c14-a06 : Jiil dhaxli doona burbur ----------
V["c14-a06"] = (
 {"issue": "Cadadka 14-aad · May 2026", "scenes": [
  {"type": "hero", "icon": "people", "kicker": "Siyaasad · Dr. M. A. Maxamuud", "title": "Jiil dhaxli doona burbur mise yagleeli doona jamhuuriyad?", "sub": "Go'doonka siyaasadeed ee dhallinyarada", "note": "Aamusnaantoodu waa farriin"},
  {"type": "icons", "kicker": "Nabarrada muuqda", "title": "Waxa laga hadlo", "items": [["warning", "Amniga koonfurta"], ["building", "Federaal aan dhammaystirnayn"], ["scales", "Xiisadda Muqdisho iyo maamullada"], ["ballot", "Shaki doorasho"]]},
  {"type": "cards", "kicker": "Political Alienation", "title": "Halka uu ka dhashay", "items": [["chart", "Farqiga rajada iyo xaqiiqada"], ["building", "Fashil hay'adeed"], ["money", "Musuqmaasuq caadi noqday"], ["people", "Qabiil iyo kooxaysi"]]},
  {"type": "steps", "kicker": "Meerto is-quudisa", "title": "30+ sano", "items": [["warning", "Maamulku wuu xumaadaa"], ["person", "Dadka wanaagsan way ka fariistaan"], ["cross", "Kuwa liita ayaa buuxiya"], ["chart", "Maamulku wuu ka sii daraa"]]},
  {"type": "compare", "kicker": "Calaamad mise cudur?", "title": "Xal meel aan jirin", "left": {"label": "Calaamadaha", "icon": "cross", "color": "red", "points": ["Kooto dhallinyaro", "La-tashi iyo shaqaalaysiin", "Hadal baraha bulshada"]}, "right": {"label": "Cudurka dhabta ah", "icon": "check", "color": "green", "points": ["Dareen waxtar-la'aan", "Miis go'aan oo aan dhab ahayn", "Jiil nidaamka beddela"]}},
  {"type": "cards", "kicker": "Saddexda dood", "title": "Maxay dhallinyaradu ogaadaan?", "items": [["scales", "Kala sooc siyaasadda iyo siyaasiyiinta"], ["lightbulb", "Tamarta u jihee waxa aad qaban karto"], ["flag", "Firaaqu waa fursad hoggaan"]]},
  {"type": "icons", "kicker": "Jiilka aasaasayaasha", "title": "Way nool yihiin maanta", "items": [["school", "Fasallada Muqdisho, Hargeysa, Garoowe"], ["globe", "Qurbaha: Minneapolis, London, Nairobi"], ["money", "Ganacsiyo yaryar"], ["chalkboard", "Macallimiin dadaal badan"]]},
  {"type": "cards", "kicker": "Loolanka fog", "title": "Rwanda, Georgia, Estonia, Botswana", "items": [["school", "Maalgashi waxbarasho"], ["check", "Kartida (merit) oo hay'ad laga dhigay"], ["building", "Hay'ado ka cimri dheer hoggaamiyaha"], ["clock", "Khasaare dhow, faa'iido fog"]]},
  {"type": "hero", "icon": "building", "kicker": "Gunaanad", "title": "Dawladnimada lama dhaxlo, waa la dhisaa", "sub": "Ha xagal-daacinnina jiilka soo koraya", "note": OUT, "outro": True}]},
 {"issue": "Issue 14 · May 2026", "scenes": [
  {"type": "hero", "icon": "people", "kicker": "Politics · Dr. M. A. Mohamud", "title": "Heirs to collapse, or builders of a republic?", "sub": "The political alienation of Somali youth", "note": "Their silence is a message"},
  {"type": "icons", "kicker": "The visible wounds", "title": "What dominates debate", "items": [["warning", "Security in the south"], ["building", "An unfinished federal system"], ["scales", "Mogadishu vs member states"], ["ballot", "Doubts about elections"]]},
  {"type": "cards", "kicker": "Political alienation", "title": "Where it comes from", "items": [["chart", "The gap between hope and reality"], ["building", "Institutional failure"], ["money", "Normalised corruption"], ["people", "Clan and faction politics"]]},
  {"type": "steps", "kicker": "A self-feeding cycle", "title": "For 30+ years", "items": [["warning", "Governance gets worse"], ["person", "The best people withdraw"], ["cross", "The least able fill the gap"], ["chart", "Governance gets worse still"]]},
  {"type": "compare", "kicker": "Symptom or disease?", "title": "Cures in the wrong place", "left": {"label": "Symptoms treated", "icon": "cross", "color": "red", "points": ["Youth quotas", "Consultations and hiring", "Social media outreach"]}, "right": {"label": "The real disease", "icon": "check", "color": "green", "points": ["A sense of futility", "No real decisions at the table", "Need a generation to change it"]}},
  {"type": "cards", "kicker": "Three arguments", "title": "What youth must grasp", "items": [["scales", "Separate politics from politicians"], ["lightbulb", "Aim energy at what you control"], ["flag", "The vacuum is a chance to lead"]]},
  {"type": "icons", "kicker": "The founding generation", "title": "They are alive today", "items": [["school", "Classrooms in Mogadishu, Hargeisa, Garowe"], ["globe", "Diaspora: Minneapolis, London, Nairobi"], ["money", "Small businesses"], ["chalkboard", "Teachers doing more with less"]]},
  {"type": "cards", "kicker": "The long game", "title": "Rwanda, Georgia, Estonia, Botswana", "items": [["school", "Invested in education"], ["check", "Institutionalised merit"], ["building", "Systems outliving leaders"], ["clock", "Short-term pain, long-term gain"]]},
  {"type": "hero", "icon": "building", "kicker": "Conclusion", "title": "Statehood is not inherited; it is built", "sub": "Don't stand in the next generation's way", "note": OUT_EN, "outro": True}]},
 2)
for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
