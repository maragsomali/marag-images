import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "Akhri maqaalka oo dhan: maragmagazine.so"
OUT_EN = "Read the full article: maragmagazine.so"

def build(scenes, step):
    res = []
    for i, s in enumerate(scenes):
        s = dict(s); s["start"] = i * step; s["end"] = (i + 1) * step; res.append(s)
    return res

V = {}
# ---------- c16-a09 : Siyaasadda Waxbarashada Puntland 2 (macallinka) ----------
V["c16-a09"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "chalkboard", "kicker": "Waxbarasho · Bashiir Suulay", "title": "Macallinka: halbowlaha waxbarashada Puntland", "sub": "Dhan mise Dhimman? Qaybta 2aad", "note": "Siyaasadda Waxbarashada Puntland (2024)"},
  {"type": "cards", "kicker": "OECD · 2005", "title": "Tayada nidaamku ma dhaafto tayada macallinka", "items": [["book", "Manhaj casri ah"], ["building", "Dugsiyo qurux badan"], ["document", "Buugaag tayo sare leh"], ["warning", "Macallin la'aantii: qoraal dukumenti ku jira"]]},
  {"type": "icons", "kicker": "Cilmi-baaris", "title": "Qodobka ugu saamaynta badan guusha ardayga", "items": [["person", "John Hattie"], ["person", "Linda Darling-Hammond"], ["globe", "UNESCO"]]},
  {"type": "dots", "kicker": "Finland", "title": "Yaa macallin noqda?", "total": 50, "highlight": 5, "big": "<10%", "big_label": "codsadayaasha ayay jaamacadaha qaarkood aqbalaan kulliyadaha waxbarashada"},
  {"type": "steps", "kicker": "Finland", "title": "Waddada macallinka dugsiga hoose", "items": [["check", "Tartan adag oo lagu galo"], ["school", "Mastar kulliyadda waxbarashada"], ["lightbulb", "Cilmi-nafsiga carruurta iyo manhaj"], ["chalkboard", "Tababar dheer oo dugsiyada"], ["eye", "Qiimayn ka hor fasalka"]]},
  {"type": "cards", "kicker": "Waraysi maamule", "title": "Xaqiiqada dugsiyada Puntland", "items": [["person", "Dhallinyaro dhowaan dugsiga sare ka baxay"], ["school", "Qaar aan weli jaamacad dhigan"], ["document", "Halbeeg rasmi ah oo shaqaalaysiin ma jiro"]]},
  {"type": "icons", "kicker": "Caqabadaha", "title": "Maxaa macallimiinta tayada leh ka tagsiiya?", "items": [["money", "Mushahar aad u hooseeya"], ["cross", "Halbeeg qaran la'aan"], ["clock", "Xirfadda kama sii nagaadaan"], ["building", "Shaqooyin kale oo mushahar fiican"]]},
  {"type": "compare", "kicker": "Barbardhig", "title": "Finland iyo Puntland", "left": {"label": "Finland", "icon": "check", "color": "green", "points": ["Mastar waxbarasho", "Xulasho adag", "Tababar iyo qiimayn"]}, "right": {"label": "Puntland", "icon": "warning", "color": "red", "points": ["Qalinjabiyeyaal dugsi sare", "Hab-raac afka ah oo keliya", "Mushahar hooseeya"]}},
  {"type": "hero", "icon": "school", "kicker": "Gunaanad", "title": "Macallimiin si fiican loo xulay", "sub": "Dib-u-habayn xulashada iyo tababarka", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "chalkboard", "kicker": "Education · Bashiir Suulay", "title": "The teacher: the lifeblood of Puntland's education", "sub": "Whole or Broken? Part 2", "note": "Puntland Education Policy (2024)"},
  {"type": "cards", "kicker": "OECD · 2005", "title": "A system can't exceed the quality of its teachers", "items": [["book", "A modern curriculum"], ["building", "Beautiful schools"], ["document", "High-quality textbooks"], ["warning", "Without good teachers: words on paper"]]},
  {"type": "icons", "kicker": "Research", "title": "The biggest factor in student success", "items": [["person", "John Hattie"], ["person", "Linda Darling-Hammond"], ["globe", "UNESCO"]]},
  {"type": "dots", "kicker": "Finland", "title": "Who becomes a teacher?", "total": 50, "highlight": 5, "big": "<10%", "big_label": "of applicants are admitted to education faculties at some universities"},
  {"type": "steps", "kicker": "Finland", "title": "The path to primary teaching", "items": [["check", "A tough entry competition"], ["school", "A Master's in education"], ["lightbulb", "Child psychology and curriculum"], ["chalkboard", "Long training in schools"], ["eye", "Assessed before teaching alone"]]},
  {"type": "cards", "kicker": "A head teacher", "title": "The reality in Puntland's schools", "items": [["person", "Young people just out of secondary school"], ["school", "Some have not started university"], ["document", "No formal hiring standard"]]},
  {"type": "icons", "kicker": "The obstacles", "title": "Why good teachers leave", "items": [["money", "Very low pay"], ["cross", "No national standard"], ["clock", "Few stay in the job"], ["building", "Better-paid work elsewhere"]]},
  {"type": "compare", "kicker": "Comparison", "title": "Finland and Puntland", "left": {"label": "Finland", "icon": "check", "color": "green", "points": ["Master's in education", "Strict selection", "Training and assessment"]}, "right": {"label": "Puntland", "icon": "warning", "color": "red", "points": ["Secondary-school graduates", "Only verbal guidelines", "Low pay"]}},
  {"type": "hero", "icon": "school", "kicker": "Conclusion", "title": "Carefully chosen teachers", "sub": "Reform selection and training", "note": OUT_EN, "outro": True}]},
 0)

# ---------- c16-a10 : Dal qalaad iyo da'yarta 2 ----------
V["c16-a10"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "globe", "kicker": "Bulsho · Cabdiweli Axmed Muumin", "title": "Yaa Soomaalida uga horreeyey Reer Galbeedka?", "sub": "Dal qalaad iyo da'yarta Soomaaliyeed, qaybta 2aad", "note": "Muslimiintii ka horreeyey iyo sababaha socdaalkooda"},
  {"type": "icons", "kicker": "Ka horreeyey", "title": "Muslimiintii hore u yimid", "items": [["globe", "Hindiya"], ["globe", "Pakistan"], ["globe", "Bangladesh"], ["flag", "Nigeria"], ["people", "Waqooyiga Afrika"]]},
  {"type": "cards", "kicker": "Gumaysiga", "title": "Xarig dhaqan iyo af", "items": [["flag", "Dalweynihii Hindiya: gumaysiga Ingiriiska"], ["book", "Waqooyiga Afrika: afka Faransiiska"], ["building", "Xiriir dhaqan-dhaqaale gumaystihii kadib"]]},
  {"type": "steps", "kicker": "Sababaha imaanshaha", "title": "Afar waddo oo ay ku yimaadeen", "items": [["ballot", "Siyaasad: magangalyo iyo hawlgal"], ["school", "Waxbarasho: arday dawlado soo direen"], ["people", "Qaraabo: qoysas sharci ku yimid"], ["globe", "Badmaax iyo askar dagaallada adduunka"]]},
  {"type": "cards", "kicker": "Waxa ay haysteen", "title": "Ilbaxnimo fadhiid ah oo dabadheer", "items": [["building", "Ummado deggan, magaalo iyo kumannaan sano"], ["people", "Wada-shaqayn, isku-tiirsanaan iyo isku-tashi"], ["check", "Ma lumin hidde, diin iyo af"]]},
  {"type": "cards", "kicker": "Soomaalida", "title": "Goormay soo galeen?", "items": [["clock", "1900-aadkii: badmaaxyo dekedaha Ingiriiska"], ["people", "Ka hor 1991: qaxooti tiro yar oo waqooyi galbeed"], ["globe", "1991 kadib: qax ballaaran"]]},
  {"type": "icons", "kicker": "Saddex farqi", "title": "Maxay dadyowgaas uga duwanaayeen?", "items": [["building", "Ilbaxnimo dabadheer"], ["school", "Xulkii dadkooda iyo reer magaal"], ["book", "Afka gumaystaha oo ay yaqaaneen"]]},
  {"type": "compare", "kicker": "Barbardhig", "title": "Iyaga iyo Soomaalida", "left": {"label": "Kuwii hore", "icon": "building", "color": "blue", "points": ["Magaalo jiil jiil", "Af-aqooneed reer Galbeed", "Shaqo iyo waxbarasho fudud"]}, "right": {"label": "Soomaalida", "icon": "people", "color": "red", "points": ["Dhaqan reer-miyi iyo reer-guuraa", "Ugu badnaan 10% magaalo ku dhashay", "Qax 1991 kadib"]}},
  {"type": "hero", "icon": "lightbulb", "kicker": "Qaybta xigta", "title": "Sababta la-qabsiga qurbaha u adkaaday", "sub": "Waxaa lagu furfuri doonaa qaybta dambe", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "globe", "kicker": "Society · Cabdiweli Axmed Muumin", "title": "Who reached the West before the Somalis?", "sub": "A foreign land and Somali youth, part 2", "note": "Earlier Muslim migrants and why they came"},
  {"type": "icons", "kicker": "Those before", "title": "Muslims who came earlier", "items": [["globe", "India"], ["globe", "Pakistan"], ["globe", "Bangladesh"], ["flag", "Nigeria"], ["people", "North Africa"]]},
  {"type": "cards", "kicker": "Colonialism", "title": "Ties of culture and language", "items": [["flag", "The Indian subcontinent: British rule"], ["book", "North Africa: the French language"], ["building", "Cultural and economic links after independence"]]},
  {"type": "steps", "kicker": "Why they came", "title": "Four routes to the West", "items": [["ballot", "Politics: asylum and missions"], ["school", "Study: students sent by governments"], ["people", "Family: relatives who came legally"], ["globe", "Seamen and world-war soldiers"]]},
  {"type": "cards", "kicker": "What they brought", "title": "Long, settled civilisations", "items": [["building", "Settled peoples with thousands of years of towns"], ["people", "Cooperation, mutual support and self-reliance"], ["check", "Kept their heritage, faith and language"]]},
  {"type": "cards", "kicker": "The Somalis", "title": "When did they arrive?", "items": [["clock", "Early 1900s: seamen in British ports"], ["people", "Before 1991: a few refugees from the north-west"], ["globe", "After 1991: mass flight"]]},
  {"type": "icons", "kicker": "Three differences", "title": "How the others differed", "items": [["building", "Ancient civilisations"], ["school", "Their society's elite, urban people"], ["book", "Knew the colonial language"]]},
  {"type": "compare", "kicker": "Comparison", "title": "Them and the Somalis", "left": {"label": "Earlier groups", "icon": "building", "color": "blue", "points": ["Urban for generations", "A Western language of learning", "Easier work and study"]}, "right": {"label": "Somalis", "icon": "people", "color": "red", "points": ["Rural, nomadic culture", "At most ~10% born in towns", "Flight after 1991"]}},
  {"type": "hero", "icon": "lightbulb", "kicker": "Next part", "title": "Why adapting abroad was harder", "sub": "To be explored in the next instalment", "note": OUT_EN, "outro": True}]},
 1)

# ---------- c16-a11 : Dib-u-eegis dowlad-dhiska ----------
V["c16-a11"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "building", "kicker": "Siyaasad · Caasha Geele Diiriye", "title": "Dowlad-dhiska Soomaaliya: guulo, caqabado, talooyin", "sub": "Dib-u-eegis 1960 ilaa maanta", "note": "Dhexeeyn, burbur iyo awood-daadejin"},
  {"type": "timeline", "kicker": "Taariikh", "title": "Laba dowladood oo waaweyn", "items": [["1960", "Xorriyad iyo dowlad rayid ah"], ["1969", "Dowladdii milateriga"], ["1991", "Burbur iyo dagaal sokeeye"], ["2012", "Dastuurka ku-meelgaarka ah"]]},
  {"type": "compare", "kicker": "Xukunkii milateriga", "title": "Bilow iyo dhammaad", "left": {"label": "Bilowgii", "icon": "check", "color": "green", "points": ["Warshado iyo beero", "Waxbarasho bilaash ah", "Akhris-qoraal miyiga"]}, "right": {"label": "Dhammaadkii", "icon": "warning", "color": "red", "points": ["Awood gacmo gaar ah", "Musuqmaasuq iyo maskax-guur", "Jabhado iyo kala shaki"]}},
  {"type": "icons", "kicker": "Dagaalka kadib", "title": "Bulshadu waxay buuxisay kaalintii dowladda", "items": [["school", "Waxbarasho iyo caafimaad"], ["gavel", "Maxkamado deegaan"], ["people", "Hoggaanka dhaqanka"], ["building", "Maamullo yaryar"]]},
  {"type": "cards", "kicker": "Dhaxalka", "title": "Caqabadaha weli jira", "items": [["scales", "Caddaaladdii oo daciiftay"], ["warning", "Dawooyin, cunto dhacday iyo hub sharci-darro ah"], ["globe", "Ku tiirsanaan kaalmo iyo ciidamo shisheeye"], ["money", "Khayraad aan si hufan looga faa'iidaysan"]]},
  {"type": "steps", "kicker": "Guulaha", "title": "Waxa la gaaray", "items": [["building", "Dowladda federaalka iyo shan dowlad-goboleed"], ["document", "Dastuurka ku-meelgaarka 2012"], ["check", "Ka bixidda xilligii ku-meelgaarka"], ["people", "Hoggaamiyeyaal is xigxigay"], ["chart", "Mashaariic horumarineed"]]},
  {"type": "cards", "kicker": "Gaabisyada", "title": "Meelaha laga gaabiyey", "items": [["people", "Dib-u-heshiisiin dhab ah lama gelin"], ["document", "Dastuurrada lama isla oggolaan"], ["ballot", "Xulashada qabiilka lagama guurin"], ["flag", "Ciidan federaal oo loo siman yahay ma jiro"]]},
  {"type": "steps", "kicker": "Talooyin", "title": "Waddada hore", "items": [["people", "Dib-u-heshiisiin tuulo-tuulo"], ["document", "Shuruuc lagu heshiiyey"], ["flag", "Ciidan federaal oo siman"], ["gavel", "Maxkamadeynta gabood-falka"], ["eye", "Bulshada rayidka oo xisaabtanta"]]},
  {"type": "hero", "icon": "scales", "kicker": "Gunaanad", "title": "Dawadu waa heshiis iyo isa saamax", "sub": "Casharrada dagaalladii sokeeye", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "building", "kicker": "Politics · Caasha Geele Diiriye", "title": "Somalia's state-building: gains, obstacles, advice", "sub": "A review from 1960 to today", "note": "Centralisation, collapse and devolution"},
  {"type": "timeline", "kicker": "History", "title": "Two major governments", "items": [["1960", "Independence and civilian rule"], ["1969", "The military government"], ["1991", "Collapse and civil war"], ["2012", "The provisional constitution"]]},
  {"type": "compare", "kicker": "Military rule", "title": "Its start and its end", "left": {"label": "Early years", "icon": "check", "color": "green", "points": ["Factories and farming", "Free education", "Rural literacy"]}, "right": {"label": "Final years", "icon": "warning", "color": "red", "points": ["Power in few hands", "Corruption, brain drain", "Rebels and mistrust"]}},
  {"type": "icons", "kicker": "After the war", "title": "Society filled the state's role", "items": [["school", "Schools and health care"], ["gavel", "Local courts"], ["people", "Traditional leaders"], ["building", "Small local administrations"]]},
  {"type": "cards", "kicker": "The legacy", "title": "Problems that remain", "items": [["scales", "A weakened justice system"], ["warning", "Expired medicine and food, illegal arms"], ["globe", "Reliance on foreign aid and troops"], ["money", "Resources not managed transparently"]]},
  {"type": "steps", "kicker": "The gains", "title": "What has been achieved", "items": [["building", "A federal government and five states"], ["document", "The 2012 provisional constitution"], ["check", "The end of the transitional period"], ["people", "Successive leaders"], ["chart", "Development projects"]]},
  {"type": "cards", "kicker": "The shortfalls", "title": "Where they fell short", "items": [["people", "No genuine reconciliation"], ["document", "Constitutions not agreed"], ["ballot", "Clan-based selection remains"], ["flag", "No equally shared federal army"]]},
  {"type": "steps", "kicker": "Recommendations", "title": "The way forward", "items": [["people", "Village-by-village reconciliation"], ["document", "Laws agreed by all"], ["flag", "An equally shared federal army"], ["gavel", "Prosecute abuses"], ["eye", "Civil society holding power to account"]]},
  {"type": "hero", "icon": "scales", "kicker": "Conclusion", "title": "The cure: agreement and forgiveness", "sub": "Lessons of the civil wars", "note": OUT_EN, "outro": True}]},
 2)

for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
