import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "Akhri maqaalka oo dhan: maragmagazine.so"
OUT_EN = "Read the full article: maragmagazine.so"
def build(scenes, step):
    return [dict(s, start=i*step, end=(i+1)*step) for i, s in enumerate(scenes)]
V = {}
# ---------- c14-a10 : Dhuxul dambas huwan ----------
V["c14-a10"] = (
 {"issue": "Cadadka 14-aad · May 2026", "scenes": [
  {"type": "hero", "icon": "ballot", "kicker": "Siyaasad · M. M. Cabdi", "title": "Dhuxul dambas huwan", "sub": "Doorashooyinka Soomaalida: shuluggii reerka oo isu rogay kelitalis", "note": "Dimuqraadiyad maqaarsaar ah"},
  {"type": "icons", "kicker": "Tiirarka dowladnimada", "title": "Marka la helo", "items": [["globe", "Dhul iyo dad"], ["building", "Hay'ado iyo xukuumad"], ["flag", "Ciidan"], ["document", "Dastuur hagaya"]]},
  {"type": "compare", "kicker": "Sharciga iyo waaqica", "title": "Qoraal iyo dhaqan", "left": {"label": "Dastuurka", "icon": "document", "color": "green", "points": ["Jamhuuriyad federaal ah", "Nidaam dimuqraaddi ah", "Awood la xaddiday"]}, "right": {"label": "Waaqica", "icon": "warning", "color": "red", "points": ["Hal qof oo talada haya", "Hay'ado fadhiid ah", "Kelitalisnimo dhab ah"]}},
  {"type": "cards", "kicker": "Fariid Sakariya", "title": "Mustaqbalka Xorriyadda", "items": [["ballot", "Illiberal Democracy"], ["check", "Heshiis maalinta codeynta oo keliya"], ["person", "Maalinta xigta: sidii uu doono"], ["money", "Kursiga oo noqda \"qayb-libaax\""]]},
  {"type": "cards", "kicker": "Alexis de Tocqueville", "title": "Kelitalisnimada debecsan", "items": [["people", "Sad-bursiga aqlabiyadda"], ["megaphone", "Magaca dimuqraadiyadda oo dan gaar ah loo adeegsado"], ["lock", "Bulshada oo la curyaamiyo"]]},
  {"type": "steps", "kicker": "Shanta astaan", "title": "Kelitalisnimada Soomaalida", "items": [["ballot", "Dimuqraadiyad maqaarsaar ah"], ["document", "Beddelka dastuurka"], ["cross", "Aamusinta mucaaradka"], ["megaphone", "Iibshada saxaafadda"], ["warning", "Bahalogelinta mucaaradka"]]},
  {"type": "icons", "kicker": "Tusaalooyinka qoraaga", "title": "Dastuurka iyo saxaafadda", "items": [["document", "Deni: Puntland"], ["document", "Xasan Sheekh: beddelka dastuurka 2012"], ["megaphone", "Dasparaani Media la xiray"], ["money", "Wariyeyaal la iibsaday"]]},
  {"type": "compare", "kicker": "Kacaankii iyo maanta", "title": "Farqi keliya", "left": {"label": "Kacaankii", "icon": "flag", "color": "red", "points": ["Afgambi iyo qori", "Talo hal qof", "Hay'ado curyaan ah"]}, "right": {"label": "Maanta", "icon": "ballot", "color": "blue", "points": ["Doorasho wadar-oggol", "Talo hal qof", "Hay'ado curyaan ah"]}},
  {"type": "hero", "icon": "people", "kicker": "Gunaanad", "title": "Daawadu waa baraarugga shacabka", "sub": "Inta qabyaaladdu halbeeg tahay, kursiga waa la kala boobayaa", "note": OUT, "outro": True}]},
 {"issue": "Issue 14 · May 2026", "scenes": [
  {"type": "hero", "icon": "ballot", "kicker": "Politics · M. M. Abdi", "title": "Embers under the ashes", "sub": "Somali elections: clan consensus turned into one-man rule", "note": "Democracy as a thin coat"},
  {"type": "icons", "kicker": "Pillars of statehood", "title": "When you have", "items": [["globe", "Land and people"], ["building", "Institutions and a government"], ["flag", "An army"], ["document", "A guiding constitution"]]},
  {"type": "compare", "kicker": "Law vs reality", "title": "Text and practice", "left": {"label": "The constitution", "icon": "document", "color": "green", "points": ["A federal republic", "A democratic system", "Limited power"]}, "right": {"label": "Reality", "icon": "warning", "color": "red", "points": ["One person in charge", "Idle institutions", "Real authoritarianism"]}},
  {"type": "cards", "kicker": "Fareed Zakaria", "title": "The Future of Freedom", "items": [["ballot", "Illiberal democracy"], ["check", "Consensus on voting day only"], ["person", "Next day: rule as he pleases"], ["money", "The seat as a \"lion's share\""]]},
  {"type": "cards", "kicker": "Alexis de Tocqueville", "title": "Soft despotism", "items": [["people", "Tyranny of the majority"], ["megaphone", "Democracy's name used for private ends"], ["lock", "Society crippled"]]},
  {"type": "steps", "kicker": "Five signs", "title": "Somali authoritarianism", "items": [["ballot", "Democracy as a veneer"], ["document", "Rewriting the constitution"], ["cross", "Silencing the opposition"], ["megaphone", "Buying the press"], ["warning", "Demonising opponents"]]},
  {"type": "icons", "kicker": "The author's examples", "title": "Constitution and press", "items": [["document", "Deni in Puntland"], ["document", "Hassan Sheikh: 2012 charter changes"], ["megaphone", "Dasparaani Media shut"], ["money", "Journalists bought"]]},
  {"type": "compare", "kicker": "The revolution vs today", "title": "One difference", "left": {"label": "Revolution era", "icon": "flag", "color": "red", "points": ["Coup and the gun", "One-man rule", "Crippled institutions"]}, "right": {"label": "Today", "icon": "ballot", "color": "blue", "points": ["Consensus election", "One-man rule", "Crippled institutions"]}},
  {"type": "hero", "icon": "people", "kicker": "Conclusion", "title": "The cure is an awake public", "sub": "While clan is the only yardstick, the seat will be grabbed", "note": OUT_EN, "outro": True}]},
 0)
# ---------- c14-a11 : Diin iyo Dawlad 1 ----------
V["c14-a11"] = (
 {"issue": "Cadadka 14-aad · May 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Siyaasad · Dr Mohamed Ali", "title": "Diin iyo Dawlad", "sub": "Qaybta 1aad: calmaaniyadda, bilowgeedii iyo kobceeda", "note": "Bilowga taxane cusub"},
  {"type": "cards", "kicker": "Sababta taxanaha", "title": "Doodo soo ifbaxay", "items": [["people", "Aqoonyahanno Soomaaliyeed oo ku baaqaya"], ["school", "Dhallinyaro wax bartay oo ku qancay"], ["megaphone", "\"Wadaadku masaajidkiisa ha joogo\""]]},
  {"type": "timeline", "kicker": "Asalka doodda", "title": "Boqol sano ka hor", "items": [["1869", "Gandhi (1869-1948): hadalkiisa ayaa la xigtaa"], ["1925", "Cali Cabdirisaaq: Islaamka iyo Usuusha Xukunka"], ["2021", "Buugga: Siyaasad aan Sixir lahayn"]]},
  {"type": "compare", "kicker": "Erayga iyo macnaha", "title": "Calmaaniyad", "left": {"label": "Ma aha", "icon": "cross", "color": "red", "points": ["Cilmi (science)", "Horumar aqooneed", "Xadaarad keliya"]}, "right": {"label": "Waa", "icon": "check", "color": "green", "points": ["Secularism: adduun", "La-diineednimo", "Diin iyo dawlad kala sooc"]}},
  {"type": "steps", "kicker": "Saddexda raad", "title": "Xadaaradda Galbeedka", "items": [["lightbulb", "Falsafadda Giriigga"], ["scales", "Xukunka Roomaanka"], ["book", "Diinta Masiixiyadda"]]},
  {"type": "steps", "kicker": "Sida ay u faaftay", "title": "Yurub ilaa Bariga", "items": [["globe", "Qarnigii 17aad: Yurub"], ["flag", "Qarnigii 19aad: Masar, Turkiga, Iiraan"], ["building", "Qarnigii 20aad: dalalka Carabta"]]},
  {"type": "steps", "kicker": "Kaniisadda iyo boqorka", "title": "Sida ay u dhalatay", "items": [["scales", "Laba awood oo is-ixtiraama"], ["building", "Kaniisadda oo labada isku darsatay"], ["warning", "Xaqa Eebbe ee boqorka"], ["flag", "Kacaanka calmaaniyadda"]]},
  {"type": "icons", "kicker": "Falaasifada la xusay", "title": "Ilaah waa abuuraha, laakiin...", "items": [["person", "Hobbes"], ["person", "Locke"], ["person", "Leibniz"], ["person", "Rousseau"]]},
  {"type": "hero", "icon": "book", "kicker": "Gunaanad", "title": "Fikrad Galbeedka laga soo minguuriyey", "sub": "Diinta iyo nolosha oo la kala fogeeyo, caqliga iyo danta oo marjic laga dhigo", "note": OUT, "outro": True}]},
 {"issue": "Issue 14 · May 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Politics · Dr Mohamed Ali", "title": "Religion and State", "sub": "Part 1: secularism, its origins and growth", "note": "The start of a new series"},
  {"type": "cards", "kicker": "Why this series", "title": "A rising debate", "items": [["people", "Somali intellectuals calling for it"], ["school", "Educated youth persuaded"], ["megaphone", "\"Let the cleric stay in his mosque\""]]},
  {"type": "timeline", "kicker": "Roots of the debate", "title": "A century ago", "items": [["1869", "Gandhi (1869-1948): his words are quoted"], ["1925", "Ali Abdel Raziq: Islam and the Foundations of Rule"], ["2021", "Book: Siyaasad aan Sixir lahayn"]]},
  {"type": "compare", "kicker": "The word and its meaning", "title": "Secularism", "left": {"label": "It is not", "icon": "cross", "color": "red", "points": ["From 'science'", "Scientific progress", "Just civilisation"]}, "right": {"label": "It is", "icon": "check", "color": "green", "points": ["Worldly, of this world", "Non-religiousness", "Separating faith and state"]}},
  {"type": "steps", "kicker": "Three influences", "title": "Western civilisation", "items": [["lightbulb", "Greek philosophy"], ["scales", "Roman rule and law"], ["book", "Christianity"]]},
  {"type": "steps", "kicker": "How it spread", "title": "From Europe to the East", "items": [["globe", "17th century: Europe"], ["flag", "19th century: Egypt, Turkey, Iran"], ["building", "20th century: Arab states"]]},
  {"type": "steps", "kicker": "Church and king", "title": "How it was born", "items": [["scales", "Two powers respecting each other"], ["building", "The Church took both"], ["warning", "Divine right of kings"], ["flag", "The secular revolution"]]},
  {"type": "icons", "kicker": "Philosophers cited", "title": "God created, but...", "items": [["person", "Hobbes"], ["person", "Locke"], ["person", "Leibniz"], ["person", "Rousseau"]]},
  {"type": "hero", "icon": "book", "kicker": "Conclusion", "title": "An idea imported from the West", "sub": "Faith kept apart from life; reason and interest made the reference", "note": OUT_EN, "outro": True}]},
 1)
# ---------- c14-a12 : Waxbarashada Puntland ----------
V["c14-a12"] = (
 {"issue": "Cadadka 14-aad · May 2026", "scenes": [
  {"type": "hero", "icon": "school", "kicker": "Bulsho · Muxsin Mowliid", "title": "Waxbarashada Puntland ee maanta", "sub": "Caqabadaha jira iyo fursadaha isbeddelka", "note": "~30 sano oo burbur kadib"},
  {"type": "icons", "kicker": "Saddexda tiir", "title": "Lagu cabbiro waxbarashada", "items": [["school", "Helitaanka (access)"], ["check", "Tayada (quality)"], ["building", "Maamulka (governance)"]]},
  {"type": "dots", "kicker": "Helitaanka", "title": "Dugsiga hoose/dhexe", "total": 100, "highlight": 40, "big": "40%", "big_label": "carruurta da'da gaartay ayaa dhigta; dugsiga sare waa 10% keliya", "items": ["3+ milyan carruur ah oo dugsiyada ka maqan (UNICEF)"], "item_icon": "person"},
  {"type": "cards", "kicker": "Aqoonta aasaasiga ah", "title": "Tirooyinka", "items": [["book", "45% dhallinyarada ayaa wax akhriya"], ["people", "65% dadka waaweyn: waxbarasho rasmi ah ma helin"], ["warning", "90% faqriga aqooneed"]]},
  {"type": "cards", "kicker": "Human Capital Index", "title": "Wax-soo-saarka 18 sano", "big": "13%", "big_label": "carruurta Soomaaliyeed ayaa gaara wax-soo-saar buuxa", "items": [["chart", "Maraykan: 75%"], ["chart", "Yurub: 70%"], ["chart", "Afrikada dhexe: 50%"]]},
  {"type": "icons", "kicker": "Caqabadaha", "title": "Afarta ugu waaweyn", "items": [["chalkboard", "40% macallimiin tababaran"], ["warning", "Tayo hooseysa"], ["document", "Manhaj daciif ah"], ["computer", "STEM oo liita"]]},
  {"type": "compare", "kicker": "Isbeddelka loo baahan yahay", "title": "Shahaado mise karti?", "left": {"label": "Hadda", "icon": "document", "color": "red", "points": ["Shahaado ku salaysan", "Xifdin", "Aqoon aragtiyeed"]}, "right": {"label": "Mustaqbalka", "icon": "check", "color": "green", "points": ["Karti iyo xirfad", "Waxa ardaygu qaban karo", "Qiimeyn waxqabad"]}},
  {"type": "steps", "kicker": "Soo-jeedinta", "title": "Xalal waara", "items": [["check", "Competence-based education"], ["money", "Miisaaniyad 7% ilaa 20%"], ["eye", "Kormeer iyo tayayn"], ["globe", "Qurba-joogta: aqoon iyo maal"]]},
  {"type": "hero", "icon": "school", "kicker": "Gunaanad", "title": "Fursado ka weyn caqabadaha", "sub": "Dhallinyaro badan, qurba-joog firfircoon iyo xiise sii kordhaya", "note": OUT, "outro": True}]},
 {"issue": "Issue 14 · May 2026", "scenes": [
  {"type": "hero", "icon": "school", "kicker": "Society · Muhsin Mowlid", "title": "Puntland's education today", "sub": "Challenges and chances for change", "note": "After ~30 years of collapse"},
  {"type": "icons", "kicker": "Three pillars", "title": "How education is measured", "items": [["school", "Access"], ["check", "Quality"], ["building", "Governance"]]},
  {"type": "dots", "kicker": "Access", "title": "Primary/middle school", "total": 100, "highlight": 40, "big": "40%", "big_label": "of school-age children attend; only 10% reach secondary", "items": ["3m+ children out of school (UNICEF)"], "item_icon": "person"},
  {"type": "cards", "kicker": "Basic literacy", "title": "The numbers", "items": [["book", "45% of youth can read and write"], ["people", "65% of adults never had formal schooling"], ["warning", "90% learning poverty"]]},
  {"type": "cards", "kicker": "Human Capital Index", "title": "Productivity at 18", "big": "13%", "big_label": "of Somali children reach full productivity", "items": [["chart", "USA: 75%"], ["chart", "Europe: 70%"], ["chart", "Central Africa: 50%"]]},
  {"type": "icons", "kicker": "The challenges", "title": "The big four", "items": [["chalkboard", "Only 40% of teachers trained"], ["warning", "Low quality"], ["document", "Weak curriculum"], ["computer", "Poor STEM results"]]},
  {"type": "compare", "kicker": "The shift needed", "title": "Certificates or competence?", "left": {"label": "Now", "icon": "document", "color": "red", "points": ["Certificate-based", "Memorising", "Theory only"]}, "right": {"label": "Future", "icon": "check", "color": "green", "points": ["Skills and competence", "What students can do", "Performance-based tests"]}},
  {"type": "steps", "kicker": "Recommendations", "title": "Lasting solutions", "items": [["check", "Competence-based education"], ["money", "Budget from 7% to 20%"], ["eye", "Monitoring and quality"], ["globe", "Diaspora: skills and funds"]]},
  {"type": "hero", "icon": "school", "kicker": "Conclusion", "title": "Opportunities beat obstacles", "sub": "Many young people, an active diaspora and growing interest", "note": OUT_EN, "outro": True}]},
 2)
for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
