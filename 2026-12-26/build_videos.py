import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "Akhri maqaalka oo dhan: maragmagazine.so"
OUT_EN = "Read the full article: maragmagazine.so"
def build(scenes, step):
    return [dict(s, start=i*step, end=(i+1)*step) for i, s in enumerate(scenes)]
V = {}
# ---------- c15-a06 : Maarshaalka Garashada ----------
V["c15-a06"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Suugaan · M. Hoorri", "title": "Maarshaalka Garashada", "sub": "Maamuus: Prof. Cabdalla Cumar Mansuur", "note": "Maanso soo baxday 2024"},
  {"type": "cards", "kicker": "Billadsharaf qaran", "title": "Laba khabiir oo la sharfay", "items": [["person", "Prof. Cabdalla Cumar Mansuur"], ["person", "Prof. Annarita Puglielli"], ["flag", "Madaxweyne Xasan Sh. Maxamuud ayaa guddoonsiiyey"]]},
  {"type": "icons", "kicker": "Macnaha billadda", "title": "Maxay ka dhigan tahay?", "items": [["document", "Xurmaynta qalinka"], ["lightbulb", "Tixgelinta aqoonta"], ["eye", "Ilaalinta cilmibaarista"], ["flag", "Garashada daljirka"]]},
  {"type": "cards", "kicker": "Shirka", "title": "Shirkii Cilmibaarista Soomaalida", "items": [["school", "Wasaaradda Waxbarashada"], ["globe", "SSIA: Daraasaadka Soomaalida"], ["building", "Jaamacadda Ummadda Soomaaliyeed"]], "big": "2024", "big_label": "Muqdisho, bishii December"},
  {"type": "compare", "kicker": "Macallinka", "title": "Bulshada iyo baraheeda", "left": {"label": "Bulsho kobacda", "icon": "check", "color": "green", "points": ["Tixgelisa baraheeda", "Gaarta horumar", "Maamuusta aqoonta"]}, "right": {"label": "Bulsho dhacda", "icon": "cross", "color": "red", "points": ["Bahdilsa baraheeda", "Aan maamuusin", "Burbur ku dhacda"]}},
  {"type": "cards", "kicker": "Waxqabadkiisa", "title": "Afka iyo taariikhdiisa", "items": [["book", "Bahda Afafka Kushiitigga"], ["book", "Astaamaha Guud ee Maansada"], ["document", "Diiwaanka Ereybixinta: 3 qayb"], ["globe", "Taariikhda Afka & Bulshada"]]},
  {"type": "cards", "kicker": "Qaamuus iyo naxwe", "title": "Shaqo wadajir ah", "items": [["book", "Barashada Naxwaha (Puglielli)"], ["book", "Qaamuuska af Soomaaliga (Puglielli)"], ["school", "Qaamuuska Dugsiyada (Puglielli)"], ["document", "Seeska Naxwaha (Idiris M. Cali)"]]},
  {"type": "icons", "kicker": "Maansada", "title": "Buuni weeye Mansuur", "items": [["book", "Qaamuuska madiga ah"], ["lightbulb", "Moorada naxwaha"], ["megaphone", "Hirarka gabayga"], ["eye", "Musbaax hanuun"]]},
  {"type": "hero", "icon": "school", "kicker": "Gunaanad", "title": "Qiimee macallinka iyo aqoonyahanka", "sub": "Macallinku waa halbowlaha aqoonta", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Literature · M. Hoorri", "title": "The Marshal of Understanding", "sub": "Honouring Prof. Abdalla Omar Mansur", "note": "A poem published in 2024"},
  {"type": "cards", "kicker": "National medal", "title": "Two scholars honoured", "items": [["person", "Prof. Abdalla Omar Mansur"], ["person", "Prof. Annarita Puglielli"], ["flag", "Awarded by President Hassan Sheikh Mohamud"]]},
  {"type": "icons", "kicker": "What it means", "title": "Why the medal matters", "items": [["document", "Honouring the pen"], ["lightbulb", "Valuing knowledge"], ["eye", "Protecting research"], ["flag", "National recognition"]]},
  {"type": "cards", "kicker": "The conference", "title": "Somali Studies research conference", "items": [["school", "Ministry of Education"], ["globe", "SSIA: Somali Studies Int'l Association"], ["building", "Somali National University"]], "big": "2024", "big_label": "Mogadishu, December"},
  {"type": "compare", "kicker": "The teacher", "title": "Societies and their teachers", "left": {"label": "Societies that rise", "icon": "check", "color": "green", "points": ["Respect their teachers", "Make progress", "Honour knowledge"]}, "right": {"label": "Societies that fall", "icon": "cross", "color": "red", "points": ["Belittle their teachers", "Fail to honour them", "Slide into collapse"]}},
  {"type": "cards", "kicker": "His work", "title": "Language and its history", "items": [["book", "The Cushitic language family"], ["book", "Features of Somali poetry"], ["document", "Somali terminology: 3 volumes"], ["globe", "History of the language & society"]]},
  {"type": "cards", "kicker": "Dictionaries & grammar", "title": "Joint works", "items": [["book", "Learning Somali grammar (Puglielli)"], ["book", "Somali dictionary (Puglielli)"], ["school", "Schools' dictionary (Puglielli)"], ["document", "Grammar basics (Idiris M. Cali)"]]},
  {"type": "icons", "kicker": "The poem", "title": "Mansur, the master", "items": [["book", "A living dictionary"], ["lightbulb", "Master of grammar"], ["megaphone", "Rhythms of verse"], ["eye", "A guiding lamp"]]},
  {"type": "hero", "icon": "school", "kicker": "Conclusion", "title": "Value teachers and scholars", "sub": "The teacher is the lifeline of knowledge", "note": OUT_EN, "outro": True}]},
 0)
# ---------- c15-a07 : Qaran-jabkii iyo dhallinyarada ----------
V["c15-a07"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "people", "kicker": "Bulsho · C. Farma", "title": "Qaran-jabkii iyo dhallinyarada", "sub": "Saamaynta 1991 iyo rajada mustaqbalka", "note": "Jiil adkaysi iyo hal-abuur leh"},
  {"type": "compare", "kicker": "Shalay iyo maanta", "title": "Fursadihii lumay", "left": {"label": "Dowladdii dhexe", "icon": "check", "color": "green", "points": ["Deeqo waxbarasho bilaash ah", "Jaamacad tayo caalami leh", "Baasaboor sumcad leh"]}, "right": {"label": "Burburka kadib", "icon": "cross", "color": "red", "points": ["Xayiraad socdaal", "Shahaado aan la aqoonsan", "Waxbarasho aan casri ahayn"]}},
  {"type": "icons", "kicker": "Deeqihii hore", "title": "Halkay wax ku baran jireen", "items": [["globe", "Talyaaniga"], ["globe", "Mareykanka"], ["globe", "Midowgii Sofiyeeti"], ["globe", "Dalal Carbeed"]]},
  {"type": "cards", "kicker": "Dadaal shakhsi", "title": "Dhallinyaro aan quusan", "items": [["building", "Shirkado gaar loo leeyahay"], ["school", "Xarumo waxbarasho"], ["people", "Ururro bulsho"], ["computer", "Xirfado laga bartay internetka"]]},
  {"type": "icons", "kicker": "Doorka maqan", "title": "Waxa dowladdu u qaban lahayd", "items": [["money", "Bangiyo caalamka ku xiran"], ["document", "Aqoonsiga shahaadooyinka"], ["scales", "Heshiisyo laba geesood ah"]]},
  {"type": "cards", "kicker": "Saamaynta nafsiga", "title": "Walaac iyo niyad-jab", "items": [["warning", "Walaac joogto ah (anxiety)"], ["cross", "Niyad-jab ba'an (depression)"], ["globe", "Tahriib badaha iyo saxaraha"], ["book", "Fanon iyo Bauman: Wasted Lives"]]},
  {"type": "compare", "kicker": "Tusaalayaal caalami", "title": "Dalal ka kabtay burbur", "left": {"label": "Rwanda", "icon": "flag", "color": "blue", "points": ["Xasuuqii 1994", "Vision 2020 & 2050", "Kigali Innovation City"]}, "right": {"label": "Koonfurta Kuuriya", "icon": "chart", "color": "green", "points": ["Dagaalkii 1950-1953", "Saemaul Undong", "Samsung & Hyundai"]}},
  {"type": "steps", "kicker": "Xalalka", "title": "Afar tallaabo qaran", "items": [["people", "Siyaasad qaran oo shaqaalayn"], ["person", "Xarumo caafimaadka maskaxda"], ["money", "Ku xirnaan maaliyadda caalamka"], ["computer", "Dhaqaale dhijitaal & remote work"]]},
  {"type": "hero", "icon": "lightbulb", "kicker": "Gunaanad", "title": "Dhallinyaradu waa hormuudka dib-u-dhiska", "sub": "Haddii la helo hoggaan aragti fog leh", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "people", "kicker": "Society · C. Farma", "title": "State collapse and Somali youth", "sub": "The impact of 1991 and hope for the future", "note": "A resilient, creative generation"},
  {"type": "compare", "kicker": "Then and now", "title": "Opportunities lost", "left": {"label": "Under the state", "icon": "check", "color": "green", "points": ["Free study scholarships", "World-standard university", "A respected passport"]}, "right": {"label": "After collapse", "icon": "cross", "color": "red", "points": ["Travel restrictions", "Degrees not recognised", "Outdated education"]}},
  {"type": "icons", "kicker": "Past scholarships", "title": "Where they used to study", "items": [["globe", "Italy"], ["globe", "United States"], ["globe", "Soviet Union"], ["globe", "Arab countries"]]},
  {"type": "cards", "kicker": "Personal effort", "title": "Young people who did not give up", "items": [["building", "Private companies"], ["school", "Education centres"], ["people", "Civil society groups"], ["computer", "Skills learned online"]]},
  {"type": "icons", "kicker": "The missing state", "title": "What a state would provide", "items": [["money", "Banks linked to the world"], ["document", "Recognised degrees"], ["scales", "Bilateral agreements"]]},
  {"type": "cards", "kicker": "Mental toll", "title": "Anxiety and despair", "items": [["warning", "Constant anxiety"], ["cross", "Severe depression"], ["globe", "Risky migration by sea and desert"], ["book", "Fanon and Bauman: Wasted Lives"]]},
  {"type": "compare", "kicker": "Global examples", "title": "Countries that recovered", "left": {"label": "Rwanda", "icon": "flag", "color": "blue", "points": ["1994 genocide", "Vision 2020 & 2050", "Kigali Innovation City"]}, "right": {"label": "South Korea", "icon": "chart", "color": "green", "points": ["1950-1953 war", "Saemaul Undong", "Samsung & Hyundai"]}},
  {"type": "steps", "kicker": "Solutions", "title": "Four national steps", "items": [["people", "A national youth jobs policy"], ["person", "Mental health centres"], ["money", "Link to global finance"], ["computer", "Digital economy & remote work"]]},
  {"type": "hero", "icon": "lightbulb", "kicker": "Conclusion", "title": "Youth can lead the rebuilding", "sub": "Given visionary leadership", "note": OUT_EN, "outro": True}]},
 1)
# ---------- c15-a08 : Qaadka Q3 ----------
V["c15-a08"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "money", "kicker": "Dhaqaale · Dr. Abdinaasir", "title": "Qaadka iyo dhaqaalaha", "sub": "Qaybta 3aad: saamaynta dhaqaale", "note": "Qofka, qoyska iyo qaranka"},
  {"type": "timeline", "kicker": "Taxanaha", "title": "Saddexda qaybood", "items": [["13", "Cadadka 13: taariikhda qaadka"], ["14", "Cadadka 14: dhibaatada caafimaad"], ["15", "Cadadka 15: saamaynta dhaqaale"]]},
  {"type": "compare", "kicker": "Laba aragtiyood", "title": "Cilmiga iyo nidaamka dhaqaalaha", "left": {"label": "Galbeedka", "icon": "building", "color": "blue", "points": ["Adam Smith: hodantinimo", "The Wealth of Nations", "Diinta oo laga saaro"]}, "right": {"label": "Islaamka", "icon": "book", "color": "green", "points": ["Caddaalad & mas'uuliyad", "In ka badan 14 qarni", "Kasbasho & bixin xalaal"]}},
  {"type": "cards", "kicker": "Mabaadi'da", "title": "Qur'aanka iyo dhaqaalaha", "items": [["book", "Shaqo iyo ganacsi xalaal ah"], ["scales", "Israaf iyo bakhayl la'aan"], ["person", "Ash-Shinqiidi: kasbasho iyo bixin"], ["document", "Al-Khaalidi: nidaam sharciyeed"]]},
  {"type": "icons", "kicker": "Waqtiga", "title": "Saacado shaqo oo luma", "items": [["clock", "Fadhi qaad"], ["chart", "Wax-soo-saar hoos u dhaca"], ["school", "Waxbarasho & xirfad la'aan"]]},
  {"type": "cards", "kicker": "Lacagta baxda", "title": "Maalin kasta, sannad kasta", "items": [["money", "Qaad ka badan $1 milyan maalintii"], ["globe", "Boqollaal milyan sannadkii"], ["warning", "Xog sax ah way adag tahay"]], "big": "$1M+", "big_label": "qaadka maalinle ah ee Soomaaliya"},
  {"type": "icons", "kicker": "Suuqyada", "title": "Ma aha hal magaalo", "items": [["building", "Muqdisho: suuqa ugu weyn"], ["building", "Hargeysa"], ["globe", "Boosaaso, Garoowe, Gaalkacyo"], ["globe", "Baydhabo, Kismaayo, Jigjiga"]]},
  {"type": "compare", "kicker": "Qoyska & qaranka", "title": "Halka lacagtu aadi lahayd", "left": {"label": "Qoyska", "icon": "warning", "color": "red", "points": ["Mushaharka oo qaad ku dhammaada", "Carruur dayacan, nafaqo-darro", "Deyn iyo khilaaf qoys"]}, "right": {"label": "Maalgelin", "icon": "chart", "color": "green", "points": ["Beeraha & kalluumaysiga", "Warshado yaryar", "Waxbarasho & caafimaad"]}},
  {"type": "hero", "icon": "warning", "kicker": "Gunaanad", "title": "Qaadku waa caqabad dhaqaale", "sub": "Wuxuu hor taagan yahay horumarka qoyska iyo qaranka", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "money", "kicker": "Economy · Dr. Abdinaasir", "title": "Khat and the economy", "sub": "Part 3: the economic impact", "note": "Individuals, families and the nation"},
  {"type": "timeline", "kicker": "The series", "title": "Three parts", "items": [["13", "Issue 13: history of khat"], ["14", "Issue 14: the health damage"], ["15", "Issue 15: the economic cost"]]},
  {"type": "compare", "kicker": "Two views", "title": "Economics and economic systems", "left": {"label": "Western", "icon": "building", "color": "blue", "points": ["Adam Smith: wealth of nations", "The Wealth of Nations", "Religion kept apart"]}, "right": {"label": "Islamic", "icon": "book", "color": "green", "points": ["Justice & responsibility", "Over 14 centuries old", "Lawful earning & spending"]}},
  {"type": "cards", "kicker": "Principles", "title": "The Qur'an and the economy", "items": [["book", "Work and lawful trade"], ["scales", "No waste, no miserliness"], ["person", "Al-Shinqiti: earning and spending"], ["document", "Al-Khalidi: a legal system"]]},
  {"type": "icons", "kicker": "Time", "title": "Lost working hours", "items": [["clock", "Khat sessions"], ["chart", "Falling output"], ["school", "Less study & skills"]]},
  {"type": "cards", "kicker": "Money drain", "title": "Every day, every year", "items": [["money", "Over $1 million of khat a day"], ["globe", "Hundreds of millions a year"], ["warning", "Exact data is hard to get"]], "big": "$1M+", "big_label": "of khat sold in Somalia daily"},
  {"type": "icons", "kicker": "Markets", "title": "Not just one city", "items": [["building", "Mogadishu: biggest market"], ["building", "Hargeisa"], ["globe", "Bosaso, Garowe, Galkayo"], ["globe", "Baidoa, Kismayo, Jigjiga"]]},
  {"type": "compare", "kicker": "Family & nation", "title": "Where the money could go", "left": {"label": "The family", "icon": "warning", "color": "red", "points": ["Salaries spent on khat", "Neglected, malnourished children", "Debt and family conflict"]}, "right": {"label": "Investment", "icon": "chart", "color": "green", "points": ["Farming & fishing", "Small factories", "Education & health"]}},
  {"type": "hero", "icon": "warning", "kicker": "Conclusion", "title": "Khat is an economic obstacle", "sub": "It holds back families and the nation", "note": OUT_EN, "outro": True}]},
 2)
for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
