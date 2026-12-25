import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "Akhri maqaalka oo dhan: maragmagazine.so"
OUT_EN = "Read the full article: maragmagazine.so"
def build(scenes, step):
    return [dict(s, start=i*step, end=(i+1)*step) for i, s in enumerate(scenes)]
V = {}
# ---------- c15-a03 : Shiikh Madar ----------
V["c15-a03"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Taariikh · Dr. Baadiyow", "title": "Shiikh Madar Axmed Shirwac", "sub": "1825–1918: culimo, nabad iyo beero", "note": "Aasaasihii Hargeysa"},
  {"type": "timeline", "kicker": "Qaadiriyada", "title": "Sidee ay u gaartay Soomaaliya?", "items": [["1166", "Sh. Cabdulqaadir Jeylaani oo geeriyooday"], ["1502", "Al-Caydaruus oo faafiyey"], ["1887", "Itoobiya oo qabsatay Harar"]]},
  {"type": "cards", "kicker": "Harar", "title": "Xaruntii cilmiga Geeska Afrika", "items": [["people", "1855: ~2,500 Soomaali ah ayaa ku noolaa"], ["book", "Laba ka mid ah 3da shiikh ee ugu waaweyn: Soomaali"], ["money", "Ardaygu wuxuu iska bixin jiray kharashka"]], "big": "20+", "big_label": "sano ayuu wax ku bartay Harar"},
  {"type": "steps", "kicker": "Noloshiisa", "title": "Dhalashadii ilaa Harar", "items": [["person", "Ku dhashay Hedayta, u dhow Berbera"], ["book", "Qur'aan ku xafiday dugsi guurguura"], ["money", "Aabbihii ganacsade ayaa maalgeliyey"], ["school", "Caalim iyo hoggaamiye Qaadiri"]]},
  {"type": "timeline", "kicker": "Hargeysa", "title": "Xarunta iyo masaajidka", "items": [["1860", "Xarunta Jamaac Al-Kabiir (1860-meeyadii)"], ["1883", "Masaajidka weyn ee Hargeysa"], ["2026", "Masaajidku weli wuu taagan yahay"]]},
  {"type": "icons", "kicker": "Dib-u-habaynta", "title": "Saddex tallaabo oo waaweyn", "items": [["building", "Dejinta reer guuraaga"], ["people", "Midnimada bulshada"], ["lightbulb", "Dhiirrigelinta beeraha"]]},
  {"type": "cards", "kicker": "Beeraha", "title": "Bulshooyin deggan oo wax soo saar leh", "items": [["globe", "Hargeysa"], ["globe", "Gebiley"], ["globe", "Boorama"], ["check", "Sugnaanta cuntada iyo koboc"]]},
  {"type": "compare", "kicker": "1887 kadib", "title": "Laba khatarood", "left": {"label": "Itoobiya", "icon": "warning", "color": "red", "points": ["Qabsatay Harar", "Xoolaha ayay dhaci jirtay", "Ballaarin galbeed"]}, "right": {"label": "Ingiriiska", "icon": "flag", "color": "blue", "points": ["Codsigii wuu dhego-tiray", "Suuq xoolo Berbera", "Loo arkay dhib yar"]}},
  {"type": "hero", "icon": "book", "kicker": "Gunaanad", "title": "Ilbaxnimadu waxay ka bilaabataa deganaansho", "sub": "Dhaxalka Shiikh Madar: Hargeysa", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "History · Dr. Baadiyow", "title": "Sheikh Madar Ahmed Shirwac", "sub": "1825–1918: learning, peace and farming", "note": "Founder of Hargeisa"},
  {"type": "timeline", "kicker": "The Qadiriyya", "title": "How it reached Somalia", "items": [["1166", "Sheikh Abdulqadir al-Jilani dies"], ["1502", "Al-Aydarus spreads the order"], ["1887", "Ethiopia captures Harar"]]},
  {"type": "cards", "kicker": "Harar", "title": "The Horn's centre of learning", "items": [["people", "1855: about 2,500 Somalis lived there"], ["book", "2 of its 3 top sheikhs were Somali"], ["money", "Students paid their own costs"]], "big": "20+", "big_label": "years he studied in Harar"},
  {"type": "steps", "kicker": "His life", "title": "From birth to Harar", "items": [["person", "Born at Hedayta, near Berbera"], ["book", "Learned the Qur'an at a nomadic school"], ["money", "Funded by his trader father"], ["school", "Became a Qadiri scholar and leader"]]},
  {"type": "timeline", "kicker": "Hargeisa", "title": "The centre and the mosque", "items": [["1860", "Jama'a al-Kabir founded (1860s)"], ["1883", "Hargeisa's great mosque built"], ["2026", "The mosque still stands"]]},
  {"type": "icons", "kicker": "His reforms", "title": "Three big steps", "items": [["building", "Settling nomads"], ["people", "Uniting society"], ["lightbulb", "Promoting farming"]]},
  {"type": "cards", "kicker": "Farming", "title": "Settled, productive communities", "items": [["globe", "Hargeisa"], ["globe", "Gabiley"], ["globe", "Borama"], ["check", "Food security and growth"]]},
  {"type": "compare", "kicker": "After 1887", "title": "Two threats", "left": {"label": "Ethiopia", "icon": "warning", "color": "red", "points": ["Captured Harar", "Raided Somali livestock", "Expanding west"]}, "right": {"label": "Britain", "icon": "flag", "color": "blue", "points": ["Ignored his appeal", "Livestock market at Berbera", "Seen as the lesser harm"]}},
  {"type": "hero", "icon": "book", "kicker": "Conclusion", "title": "Civilisation begins with settling", "sub": "Sheikh Madar's legacy: Hargeisa", "note": OUT_EN, "outro": True}]},
 0)
# ---------- c15-a04 : Garsoorka saddexda tiir ----------
V["c15-a04"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "scales", "kicker": "Sharci · Maxamuud Bashiir", "title": "Garsoorka Soomaaliya: saddex tiir", "sub": "Shareeco, xeer iyo qaanuun", "note": "Sidee loo iswaafajin karaa?"},
  {"type": "icons", "kicker": "Saddexda nidaam", "title": "Hal dal, saddex sharci", "items": [["book", "Shareecada Islaamka"], ["people", "Xeer Dhaqameedka"], ["gavel", "Qaanuunka Dowladda"]]},
  {"type": "cards", "kicker": "Shareecada", "title": "Saldhigga ugu sarreeya", "items": [["document", "Dastuurka, Qodobka 4aad"], ["book", "Sharci ka hor imaanaya lama samayn karo"], ["people", "Culimada ayaa murannada xalliya"]], "big": "4aad", "big_label": "qodobka dastuurka ee shareecada"},
  {"type": "cards", "kicker": "Xeer Dhaqameedka", "title": "Dhaxal soo jireen ah", "items": [["people", "Odayaasha iyo cuqaasha"], ["scales", "Magta iyo heshiisiinta"], ["clock", "Xal degdeg ah oo lagu qanco"], ["check", "Wuxuu u baahan yahay dib-u-eegis"]]},
  {"type": "steps", "kicker": "Qaanuunka", "title": "Saddexda laamood ee dowladda", "items": [["building", "Sharci-dejinta: way dejisaa"], ["gavel", "Garsoorka: wuu fasiraa"], ["flag", "Fulinta: way fulisaa"]]},
  {"type": "icons", "kicker": "Caqabadaha", "title": "Maxaa qaanuunka dib u dhigay?", "items": [["warning", "Wacyi la'aan"], ["document", "Maxkamado kakan"], ["clock", "Dacwado daahay"], ["money", "Kharash garsoor"], ["cross", "Kalsooni darro"]]},
  {"type": "compare", "kicker": "Goobaha", "title": "Halka mid kasta ku xooggan yahay", "left": {"label": "Shareeco & Xeer", "icon": "people", "color": "green", "points": ["Guur, furriin, dhaxal", "Nabadayn", "Dib-u-heshiisiin"]}, "right": {"label": "Qaanuunka", "icon": "building", "color": "blue", "points": ["Maamulka guud", "Kala dambaynta", "Amniga iyo siyaasadda"]}},
  {"type": "steps", "kicker": "Jidka horumarka", "title": "Iswaafajin iyo isku-dheelitirnaan", "items": [["book", "Shareecada oo hagta"], ["people", "Xeerka oo la casriyeeyo"], ["lightbulb", "Wacyigelin sharciyeed"], ["clock", "Dacwado la dedejiyo"], ["scales", "Caddaalad siman"]]},
  {"type": "hero", "icon": "scales", "kicker": "Gunaanad", "title": "Saddex tiir oo is kaaba", "sub": "Caddaalad, xasillooni iyo dowladnimo waarta", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "scales", "kicker": "Law · Maxamuud Bashiir", "title": "Somalia's justice: three pillars", "sub": "Sharia, customary law, state law", "note": "How can they work together?"},
  {"type": "icons", "kicker": "Three systems", "title": "One country, three laws", "items": [["book", "Islamic Sharia"], ["people", "Customary Xeer"], ["gavel", "State law"]]},
  {"type": "cards", "kicker": "Sharia", "title": "The highest legal foundation", "items": [["document", "Provisional Constitution, Article 4"], ["book", "No law may contradict it"], ["people", "Scholars help settle disputes"]], "big": "Art. 4", "big_label": "of the constitution makes Sharia supreme"},
  {"type": "cards", "kicker": "Customary Xeer", "title": "An age-old legal heritage", "items": [["people", "Elders and traditional chiefs"], ["scales", "Blood money and reconciliation"], ["clock", "Fast, accepted solutions"], ["check", "Needs review and reform"]]},
  {"type": "steps", "kicker": "State law", "title": "Three branches of government", "items": [["building", "Legislature: makes it"], ["gavel", "Judiciary: interprets it"], ["flag", "Executive: carries it out"]]},
  {"type": "icons", "kicker": "Obstacles", "title": "What holds state law back?", "items": [["warning", "Low awareness"], ["document", "Complex courts"], ["clock", "Long delays"], ["money", "Legal costs"], ["cross", "Low trust"]]},
  {"type": "compare", "kicker": "Strengths", "title": "Where each one leads", "left": {"label": "Sharia & Xeer", "icon": "people", "color": "green", "points": ["Marriage, divorce, inheritance", "Peacemaking", "Reconciliation"]}, "right": {"label": "State law", "icon": "building", "color": "blue", "points": ["General administration", "Public order", "Security and politics"]}},
  {"type": "steps", "kicker": "The way forward", "title": "Harmony and balance", "items": [["book", "Sharia as the guide"], ["people", "Modernise the Xeer"], ["lightbulb", "Legal awareness"], ["clock", "Faster court cases"], ["scales", "Equal justice"]]},
  {"type": "hero", "icon": "scales", "kicker": "Conclusion", "title": "Three pillars that support each other", "sub": "Justice, stability and lasting statehood", "note": OUT_EN, "outro": True}]},
 1)
# ---------- c15-a05 : Sababaha calmaaniyadda Q2 ----------
V["c15-a05"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "building", "kicker": "Taariikh · Dr. Maxamed Cali", "title": "Sababaha dhaliyay Calmaaniyadda", "sub": "Qaybtii 2aad: Kaniisadda Yurub", "note": "Sidee bay Yurub diinta uga fogaatay?"},
  {"type": "icons", "kicker": "Saddex sababood", "title": "Waxa qoraagu xusay", "items": [["warning", "Xad-gudubka kaniisadda"], ["lightbulb", "Lagdanka cilmiga"], ["flag", "Kacaankii Faransiiska"]]},
  {"type": "cards", "kicker": "Diinta", "title": "Shirarkii beddelay xalaal iyo xaaraan", "items": [["cross", "Gudniin: waajib, kadib xaaraan"], ["people", "Guurka wadaaddada: bannaan, kadib mamnuuc"], ["money", "Canshuur: la canaanto, kadib waajib"]], "big": "325", "big_label": "Golaha Nicaea: Masiixiyadda rasmiga ah"},
  {"type": "cards", "kicker": "Ciqaabta kaniisadda", "title": "Cayrin, habaar iyo eedeyn", "items": [["person", "Boqorro: Henry IV, Henry III"], ["book", "Culimo: Arius ilaa Martin Luther"], ["lightbulb", "Mufakiriin: Giordano Bruno"]]},
  {"type": "compare", "kicker": "Siyaasadda", "title": "Boqorrada iyo Baadariga", "left": {"label": "Kaniisadda", "icon": "building", "color": "red", "points": ["Baadarigu waa madaxa ugu sarreeya", "Nicholas I", "Boqorradu waa hoos yimaadaan"]}, "right": {"label": "Boqorrada", "icon": "flag", "color": "blue", "points": ["Edward I (Ingiriis)", "Philip IV (Faransiis)", "Faragelin la'aan"]}},
  {"type": "cards", "kicker": "Maaliyadda", "title": "Tacliintii iyo dhaqankii", "items": [["book", "Injiilku wuxuu ka digay urursiga maalka"], ["money", "Kaniisaddu canshuur ayay ku khasabtay"], ["building", "Hanti ka badan feudal-ka"]]},
  {"type": "steps", "kicker": "Cilmiga", "title": "Lagdanka kaniisadda iyo sayniska", "items": [["globe", "Dagaallada Saliibiyiinta"], ["school", "Reer Yurub oo wax ku bartay dunida Islaamka"], ["lightbulb", "Daahfurro cilmiyeed"], ["gavel", "Maxkamadaha Inquisition"], ["cross", "Kaniisadda oo laga fogeeyey dawladda"]]},
  {"type": "compare", "kicker": "Qoraagu wuxuu leeyahay", "title": "Kaniisad iyo saynis, ma aha diin iyo saynis", "left": {"label": "Halka cilmigu ka adkaaday", "icon": "lightbulb", "color": "green", "points": ["Caqliga", "Xaqiiqada", "Daahfurka"]}, "right": {"label": "Halka diintu ku adkaysatay", "icon": "book", "color": "blue", "points": ["Caqiidada", "Qiyamka", "Macnaha nolosha"]}},
  {"type": "hero", "icon": "lightbulb", "kicker": "Gunaanad", "title": "Waayo-aragnimo Yurub ku gaar ahayd", "sub": "Si guud looma dabaqi karo bulsho kasta", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "building", "kicker": "History · Dr. Mohamed Ali", "title": "What gave rise to secularism", "sub": "Part 2: the Church in Europe", "note": "How Europe moved away from religion"},
  {"type": "icons", "kicker": "Three causes", "title": "What the author lists", "items": [["warning", "Church excesses"], ["lightbulb", "Conflict with science"], ["flag", "The French Revolution"]]},
  {"type": "cards", "kicker": "Doctrine", "title": "Councils that reversed the rules", "items": [["cross", "Circumcision: required, then banned"], ["people", "Clergy marriage: allowed, then banned"], ["money", "Church taxes: frowned on, then compulsory"]], "big": "325", "big_label": "Council of Nicaea: official Christianity"},
  {"type": "cards", "kicker": "Church punishment", "title": "Excommunication and condemnation", "items": [["person", "Kings: Henry IV, Henry III"], ["book", "Clerics: from Arius to Martin Luther"], ["lightbulb", "Thinkers: Giordano Bruno"]]},
  {"type": "compare", "kicker": "Politics", "title": "Kings versus the Pope", "left": {"label": "The Church", "icon": "building", "color": "red", "points": ["The Pope is supreme", "Pope Nicholas I", "Kings must submit"]}, "right": {"label": "The kings", "icon": "flag", "color": "blue", "points": ["Edward I (England)", "Philip IV (France)", "No interference"]}},
  {"type": "cards", "kicker": "Money", "title": "Teaching versus practice", "items": [["book", "The Gospels warned against hoarding"], ["money", "Church taxes became compulsory"], ["building", "Richer than feudal lords"]]},
  {"type": "steps", "kicker": "Science", "title": "The Church against science", "items": [["globe", "The Crusades"], ["school", "Europeans studied in Muslim lands"], ["lightbulb", "Scientific discoveries"], ["gavel", "The Inquisition"], ["cross", "Church pushed out of the state"]]},
  {"type": "compare", "kicker": "The author's view", "title": "Church versus science, not faith", "left": {"label": "Where science won", "icon": "lightbulb", "color": "green", "points": ["Reason", "Facts", "Discovery"]}, "right": {"label": "Where faith held", "icon": "book", "color": "blue", "points": ["Belief", "Values", "Meaning of life"]}},
  {"type": "hero", "icon": "lightbulb", "kicker": "Conclusion", "title": "A uniquely European experience", "sub": "Not to be applied to every society", "note": OUT_EN, "outro": True}]},
 2)
for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
