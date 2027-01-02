import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "Akhri maqaalka oo dhan: maragmagazine.so"
OUT_EN = "Read the full article: maragmagazine.so"
def build(scenes, step):
    return [dict(s, start=i*step, end=(i+1)*step) for i, s in enumerate(scenes)]
ISO = "Cadadka 13-aad · Apr 2026"; IEN = "Issue 13 · Apr 2026"
V = {}
# ---------- c13-a04 : fisheries ----------
V["c13-a04"] = (
 {"issue": ISO, "scenes": [
  {"type": "hero", "icon": "globe", "kicker": "Dhaqaale · Ahmed Said Aw-nur", "title": "Kalluunka Soomaaliya: yaa ka faa'iida?", "sub": "Xeebta ugu dheer Afrika, khayraad aan weli si buuxda looga faa'iidaysan", "note": "FAO: ilaa 200,000 tan sannadkii"},
  {"type": "cards", "kicker": "Fursadaha", "title": "Maxaa laga heli karaa?", "items": [["check", "Sugnaanta cuntada"], ["chart", "Haraaga kalluunka: cunto xoolaha"], ["money", "Shaqo-abuur iyo lacag adag"]], "big": "200K", "big_label": "tan sannadkii (FAO)"},
  {"type": "icons", "kicker": "Caqabadaha", "title": "Maxaa hortaagan?", "items": [["warning", "Amni iyo xasillooni"], ["building", "Hay'ado daciif"], ["cross", "Kalluumaysi sharci-darro"], ["lock", "Kaabayaal liita"], ["school", "Aqoon iyo xirfad yar"]]},
  {"type": "compare", "kicker": "Badda Soomaaliya", "title": "Sharci iyo xaqiiqo", "left": {"label": "Sharci ahaan", "icon": "scales", "color": "green", "points": ["Badda waa Soomaaliya", "Aagga dhaqaalaha gaarka ah", "Caalamku wuu aqoonsan"]}, "right": {"label": "Ficil ahaan", "icon": "warning", "color": "red", "points": ["Ciidan badeed daciif", "Burcad-badeed", "Ciidamo shisheeye"]}},
  {"type": "cards", "kicker": "Xuduudaha badda", "title": "Saddex deris", "items": [["gavel", "Kenya: Maxkamadda Adduunka"], ["warning", "Yemen: xuduud aan caddayn"], ["cross", "Jabuuti: lagama wada hadlin"]]},
  {"type": "cards", "kicker": "Tuugada badda", "title": "Kalluunka la xado", "items": [["globe", "Doonyo Yemen: 12-50 mayl"], ["document", "Ruqsad, balse deked lama xiro"], ["people", "Dullaalo Soomaaliyeed"]], "big": "100K+", "big_label": "tan la xado sannadkii: $300-400M (2014)"},
  {"type": "steps", "kicker": "Waxa maqan", "title": "Kaabayaasha", "items": [["building", "Dekedo kalluumaysi"], ["lock", "Qaboojiyayaal"], ["flag", "Goobo kalluun-dejin"], ["computer", "Farsamo iyo doonyo casri ah"], ["money", "Maalgelin"]]},
  {"type": "steps", "kicker": "Xalka", "title": "Maxaa loo baahan yahay?", "items": [["flag", "Amni iyo xasillooni"], ["document", "Siyaasad iyo xeer la isku raacsan"], ["building", "Hay'ado awood leh"], ["check", "Tayo caalami ah"]]},
  {"type": "hero", "icon": "lightbulb", "kicker": "Gunaanad", "title": "Xalku ma aha shirkad shisheeye", "sub": "Puntland way isku dayday; shaqsiyaad ayaa ka faa'iiday. Furaha waa hay'ado Soomaaliyeed", "note": OUT, "outro": True}]},
 {"issue": IEN, "scenes": [
  {"type": "hero", "icon": "globe", "kicker": "Economy · Ahmed Said Aw-nur", "title": "Somalia's fish: who benefits?", "sub": "Africa's longest coastline, a resource still largely untapped", "note": "FAO: up to 200,000 tonnes a year"},
  {"type": "cards", "kicker": "Opportunities", "title": "What it could give", "items": [["check", "Food security"], ["chart", "Fish waste: livestock feed"], ["money", "Jobs and hard currency"]], "big": "200K", "big_label": "tonnes a year (FAO)"},
  {"type": "icons", "kicker": "Obstacles", "title": "What stands in the way?", "items": [["warning", "Insecurity"], ["building", "Weak institutions"], ["cross", "Illegal fishing"], ["lock", "Poor infrastructure"], ["school", "Few skills"]]},
  {"type": "compare", "kicker": "Somalia's sea", "title": "Law versus reality", "left": {"label": "De jure", "icon": "scales", "color": "green", "points": ["The sea is Somalia's", "Exclusive economic zone", "Recognised worldwide"]}, "right": {"label": "De facto", "icon": "warning", "color": "red", "points": ["A weak navy", "Piracy", "Foreign warships"]}},
  {"type": "cards", "kicker": "Sea borders", "title": "Three neighbours", "items": [["gavel", "Kenya: World Court case"], ["warning", "Yemen: border unclear"], ["cross", "Djibouti: never discussed"]]},
  {"type": "cards", "kicker": "Stolen fish", "title": "Illegal fishing", "items": [["globe", "Yemeni boats: 12-50 miles"], ["document", "Licensed, but never dock"], ["people", "Somali middlemen"]], "big": "100K+", "big_label": "tonnes stolen a year: $300-400M (2014)"},
  {"type": "steps", "kicker": "What is missing", "title": "Infrastructure", "items": [["building", "Fishing ports"], ["lock", "Cold storage"], ["flag", "Landing sites"], ["computer", "Modern boats and gear"], ["money", "Investment"]]},
  {"type": "steps", "kicker": "The fix", "title": "What is needed?", "items": [["flag", "Security and stability"], ["document", "An agreed policy and rules"], ["building", "Capable institutions"], ["check", "World quality standards"]]},
  {"type": "hero", "icon": "lightbulb", "kicker": "Conclusion", "title": "Foreign firms are not the answer", "sub": "Puntland tried; only individuals profited. Somali institutions are the key", "note": OUT_EN, "outro": True}]},
 0)
# ---------- c13-a05 : qaad part 1 ----------
V["c13-a05"] = (
 {"issue": ISO, "scenes": [
  {"type": "hero", "icon": "warning", "kicker": "Bulsho · Qaybta 1aad", "title": "Qaadka: dhibaatada taagan", "sub": "Caafimaad, bulsho iyo dhaqaale: baahida wacyigelin", "note": "Qeexitaanno, astaamo iyo noocyo"},
  {"type": "icons", "kicker": "Saamaynta", "title": "Maxaa uu taabtaa?", "items": [["person", "Caafimaadka jirka"], ["lightbulb", "Maskaxda"], ["money", "Dhaqaalaha qoyska"], ["chart", "Wax-soo-saarka"]]},
  {"type": "timeline", "kicker": "Aqoonyahannada", "title": "Sidee loo qeexay?", "items": [["1952", "Peters: waa la qaayibi karaa"], ["1976", "Keenadiid: maanka doorsha"], ["1983", "Zahraan: ka sun badan khamri"], ["1988", "Yalaxow: caqliga qaaday"]]},
  {"type": "cards", "kicker": "Maxaa ku jira?", "title": "Maaddooyinka", "items": [["warning", "Cathine (kaathiin)"], ["cross", "Tannins: dheefshiidka"], ["clock", "Hurdo la'aan (araq)"]]},
  {"type": "steps", "kicker": "Qaayibka", "title": "Astaamaha lagu garto", "items": [["person", "Dadka ka fogaansho"], ["cross", "Is-daryeel la'aan"], ["clock", "Wahsi joogta ah"], ["warning", "Faro gariir, dhidid"], ["megaphone", "Xanaaq degdeg ah"], ["money", "Alaab la iibiyo"]]},
  {"type": "cards", "kicker": "Noocyada", "title": "Magacyada qaadka", "items": [["book", "Catha edulis iyo Catha spinosa"], ["globe", "Harari, Miirow, Baga, Gangeti"], ["warning", "Giza-bomb: aad loogu wareero"]]},
  {"type": "icons", "kicker": "Halka uu ka baxo", "title": "Dalalka", "items": [["flag", "Itoobiya: Harar"], ["flag", "Kenya"], ["flag", "Yaman"], ["flag", "Soomaaliya: wax yar"]]},
  {"type": "compare", "kicker": "Aragtida", "title": "Dhaqan mise dhib?", "left": {"label": "Qaar", "icon": "people", "color": "blue", "points": ["Dhaqan maalinle ah", "Madadaalo", "Kulan bulsho"]}, "right": {"label": "Xaqiiqda", "icon": "warning", "color": "red", "points": ["Dhib caafimaad", "Culays dhaqaale", "Horumar la'aan"]}},
  {"type": "hero", "icon": "megaphone", "kicker": "Gunaanad", "title": "Waqtigu waa wacyigelin", "sub": "Dood cilmi ah iyo dib-u-eegis dhab ah oo mustaqbalka jiilasha soo koraya", "note": OUT, "outro": True}]},
 {"issue": IEN, "scenes": [
  {"type": "hero", "icon": "warning", "kicker": "Society · Part 1", "title": "Khat: a standing crisis", "sub": "Health, society and money: the need for awareness", "note": "Definitions, signs and types"},
  {"type": "icons", "kicker": "The impact", "title": "What it harms", "items": [["person", "Physical health"], ["lightbulb", "The mind"], ["money", "Family finances"], ["chart", "Productivity"]]},
  {"type": "timeline", "kicker": "The scholars", "title": "How it was defined", "items": [["1952", "Peters: addictive"], ["1976", "Keenadiid: mind-altering"], ["1983", "Zahraan: worse than alcohol"], ["1988", "Yalaxow: robs the mind"]]},
  {"type": "cards", "kicker": "What is in it?", "title": "Its substances", "items": [["warning", "Cathine"], ["cross", "Tannins: hurt digestion"], ["clock", "Sleeplessness"]]},
  {"type": "steps", "kicker": "Addiction", "title": "Warning signs", "items": [["person", "Withdrawing from people"], ["cross", "Neglecting hygiene"], ["clock", "Constant lethargy"], ["warning", "Shaking, sweating"], ["megaphone", "Quick temper"], ["money", "Selling valuables"]]},
  {"type": "cards", "kicker": "Types", "title": "Names of khat", "items": [["book", "Catha edulis and Catha spinosa"], ["globe", "Harari, Miraa, Baga, Gangeti"], ["warning", "Giza-bomb: very intoxicating"]]},
  {"type": "icons", "kicker": "Where it grows", "title": "The countries", "items": [["flag", "Ethiopia: Harar"], ["flag", "Kenya"], ["flag", "Yemen"], ["flag", "Somalia: a little"]]},
  {"type": "compare", "kicker": "Two views", "title": "Culture or harm?", "left": {"label": "Some say", "icon": "people", "color": "blue", "points": ["Daily custom", "Entertainment", "Social gathering"]}, "right": {"label": "The reality", "icon": "warning", "color": "red", "points": ["Health damage", "Financial burden", "Lost progress"]}},
  {"type": "hero", "icon": "megaphone", "kicker": "Conclusion", "title": "Time for awareness", "sub": "A serious, evidence-based debate for the sake of the next generations", "note": OUT_EN, "outro": True}]},
 1)
# ---------- c13-a06 : Puntland institutions ----------
V["c13-a06"] = (
 {"issue": ISO, "scenes": [
  {"type": "hero", "icon": "building", "kicker": "Siyaasad · Zakaria Rabiica", "title": "Puntland: qabiil mise hay'ado?", "sub": "Caqabadaha hortaagan dawladnimo ku dhisan hay'ado", "note": "Rubuc qarni kadib aasaaskii"},
  {"type": "compare", "kicker": "25+ sano", "title": "Guul iyo dhib", "left": {"label": "Horumar", "icon": "check", "color": "green", "points": ["Amni", "Maamul", "Xasillooni"]}, "right": {"label": "Dhibaato", "icon": "cross", "color": "red", "points": ["Hay'ado daciif", "Musuqmaasuq", "Kalsooni yar"]}},
  {"type": "cards", "kicker": "Institutionalization", "title": "Waa maxay?", "items": [["building", "Hay'aduhu way ka awood badan yihiin"], ["person", "Shakhsiyaadka"], ["people", "Iyo qabaa'ilka"]]},
  {"type": "compare", "kicker": "Isku dhac", "title": "Laba nidaam", "left": {"label": "Qabiil", "icon": "people", "color": "blue", "points": ["Xaqiiqo bulsheed", "Maareyn khilaaf", "Is-difaac"]}, "right": {"label": "Dawlad casri ah", "icon": "scales", "color": "green", "points": ["Sinnaan", "Caddaalad", "Hufnaan"]}},
  {"type": "icons", "kicker": "Kooxaysi", "title": "Magaca beesha", "items": [["people", "Kooxo yar"], ["money", "Xakameeya kheyraadka"], ["lock", "Gaashaan xisaabtan"], ["warning", "Jago aan karti ahayn"]]},
  {"type": "steps", "kicker": "Hay'adaha", "title": "Maamul-xumada", "items": [["gavel", "Garsoor aan madax-bannaanayn"], ["building", "Fulin dano gaar ah"], ["scales", "Sharci la kala doorto"], ["money", "Qandaraas eex ah"]]},
  {"type": "cards", "kicker": "Siyaasadda", "title": "Tartan qabiil", "items": [["people", "Isbahaysiyo qabiil"], ["megaphone", "'Yaa matalaya?' halkii barnaamij"], ["eye", "Xisaabtan yar"]]},
  {"type": "steps", "kicker": "Jidka xalka", "title": "Dib-u-habayn", "items": [["megaphone", "Wacyigelin bulsho"], ["ballot", "Doorashooyin hufan"], ["school", "Shaqaale karti ku yimid"], ["gavel", "Garsoor madax-bannaan"], ["lock", "La dagaal musuqmaasuq"]]},
  {"type": "hero", "icon": "people", "kicker": "Gunaanad", "title": "Jiil jebiya wareegga", "sub": "Dhalinyarada iyo aqoonyahanku waa inay ka gudbaan xayndaabka qabiilka", "note": OUT, "outro": True}]},
 {"issue": IEN, "scenes": [
  {"type": "hero", "icon": "building", "kicker": "Politics · Zakaria Rabiica", "title": "Puntland: clan or institutions?", "sub": "What blocks a state built on working institutions", "note": "A quarter century after its founding"},
  {"type": "compare", "kicker": "25+ years", "title": "Gains and problems", "left": {"label": "Progress", "icon": "check", "color": "green", "points": ["Security", "Administration", "Stability"]}, "right": {"label": "Problems", "icon": "cross", "color": "red", "points": ["Weak institutions", "Corruption", "Low trust"]}},
  {"type": "cards", "kicker": "Institutionalization", "title": "What is it?", "items": [["building", "Institutions stronger than"], ["person", "Individuals"], ["people", "And clans"]]},
  {"type": "compare", "kicker": "A clash", "title": "Two systems", "left": {"label": "Clan", "icon": "people", "color": "blue", "points": ["A social reality", "Settles disputes", "Self-defence"]}, "right": {"label": "Modern state", "icon": "scales", "color": "green", "points": ["Equality", "Justice", "Transparency"]}},
  {"type": "icons", "kicker": "Cliques", "title": "In the clan's name", "items": [["people", "Small groups"], ["money", "Control resources"], ["lock", "Shield from scrutiny"], ["warning", "Jobs without merit"]]},
  {"type": "steps", "kicker": "Institutions", "title": "Poor governance", "items": [["gavel", "A judiciary not independent"], ["building", "Executive serving interests"], ["scales", "Law applied selectively"], ["money", "Contracts by favour"]]},
  {"type": "cards", "kicker": "Politics", "title": "A clan contest", "items": [["people", "Clan alliances"], ["megaphone", "'Who represents?' not policy"], ["eye", "Little accountability"]]},
  {"type": "steps", "kicker": "The way out", "title": "Reform", "items": [["megaphone", "Public awareness"], ["ballot", "Fair elections"], ["school", "A merit-based civil service"], ["gavel", "An independent judiciary"], ["lock", "Fight corruption"]]},
  {"type": "hero", "icon": "people", "kicker": "Conclusion", "title": "A generation to break the cycle", "sub": "Youth and intellectuals must rise above the clan's boundaries", "note": OUT_EN, "outro": True}]},
 2)
for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
