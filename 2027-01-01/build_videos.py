import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "Akhri maqaalka oo dhan: maragmagazine.so"
OUT_EN = "Read the full article: maragmagazine.so"
def build(scenes, step):
    return [dict(s, start=i*step, end=(i+1)*step) for i, s in enumerate(scenes)]
V = {}
# ---------- c14-a13 : Garanwaynaye guntu waa tee! ----------
V["c14-a13"] = (
 {"issue": "Cadadka 14-aad · May 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Dhaqan · C. A. Muumin", "title": "Garanwaynaye, guntu waa tee?", "sub": "Erayada 'gun' iyo 'gob' ee afka iyo dhaqanka Soomaalida", "note": "Laba eray oo isku aag ka shaqeeya"},
  {"type": "cards", "kicker": "Adeegsiga afka", "title": "Gun aan maag ahayn", "items": [["globe", "Ceelka guntiisa"], ["globe", "Geedka guntiisa"], ["people", "Haani gun bay ka tolantaa"]]},
  {"type": "steps", "kicker": "Qaamuuska Keenadiid", "title": "Afarta macne ee 'gun'", "items": [["person", "Aan nasab ahayn"], ["people", "Dadweynaha talada haya"], ["building", "Aan reer-magaalnimo lahayn"], ["flag", "Dad la gumeysto"]]},
  {"type": "icons", "kicker": "Macnaha mideeya", "title": "Dhammaan waa 'hoos'", "items": [["chart", "Hoosayn dhalasho"], ["people", "Taliska hoose"], ["warning", "Dhaqan hooseeya"], ["lock", "Gumeysi: hoos la mariyey"]]},
  {"type": "compare", "kicker": "Suugaanta", "title": "Gob iyo gun gabayada", "left": {"label": "Sayid Maxamed", "icon": "megaphone", "color": "blue", "points": ["Gobannimo dhammaanteed", "Cadowga: gun", "Gumeysi-diid"]}, "right": {"label": "Cilmi-carab Cabdi", "icon": "book", "color": "green", "points": ["Gob liciifta ah", "Salaan: gun xoog leh", "Xooggu waa laba maalmood"]}},
  {"type": "cards", "kicker": "Dhibka", "title": "Dhib ka badan dheef", "items": [["warning", "Sheegasho sarrayn dhalasho"], ["money", "Sarrayn dhaqaale iyo dhuleed"], ["cross", "Ismaan-dhaaf iyo colaad"]]},
  {"type": "hero", "icon": "warning", "kicker": "Taariikhda", "title": "Kii ugu horreeyey: Ibliis", "sub": "Wuxuu ku faanay inuu dab ka abuurmay, Aadanna dhoobo", "note": "Gun is-mooday gob"},
  {"type": "steps", "kicker": "Qur'aanka", "title": "Nebiyada iyo kibirka", "items": [["people", "Nuux: raacdayaashiisa gun lagu caayay"], ["lightbulb", "Nebiyada: gob waa ninkii Alle yaqaan"], ["book", "Nebi Maxamed: abtirku falxumada ma hor mariyo"]]},
  {"type": "hero", "icon": "scales", "kicker": "Gunaanad", "title": "Gobtu waa iimaan iyo camal", "sub": "Kala sarraynta dhabta ahi waxay ka dhalataa falsamida, ma aha abtirka", "note": OUT, "outro": True}]},
 {"issue": "Issue 14 · May 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Culture · A. A. Mumin", "title": "Who is truly 'gun'?", "sub": "The Somali words 'gun' (low-born) and 'gob' (noble) in language and culture", "note": "Two words that work side by side"},
  {"type": "cards", "kicker": "In everyday speech", "title": "'Gun' without insult", "items": [["globe", "The bottom of a well"], ["globe", "The base of a tree"], ["people", "A vessel is woven from its base"]]},
  {"type": "steps", "kicker": "Keenadiid's dictionary", "title": "Four meanings of 'gun'", "items": [["person", "Not of noble lineage"], ["people", "The common people who govern"], ["building", "Lacking refined manners"], ["flag", "A colonised people"]]},
  {"type": "icons", "kicker": "One shared root", "title": "All mean 'below'", "items": [["chart", "Lower by birth"], ["people", "Rule from below"], ["warning", "Lower conduct"], ["lock", "Colonised: put under"]]},
  {"type": "compare", "kicker": "In poetry", "title": "Noble and low in verse", "left": {"label": "Sayyid Mohamed", "icon": "megaphone", "color": "blue", "points": ["Claims full nobility", "Calls enemies 'gun'", "Anti-colonial pride"]}, "right": {"label": "Cilmi-carab Cabdi", "icon": "book", "color": "green", "points": ["A weakened noble", "Rival: strong but 'gun'", "Power lasts two days"]}},
  {"type": "cards", "kicker": "The harm", "title": "More harm than good", "items": [["warning", "Claims of superior birth"], ["money", "Economic and land supremacy"], ["cross", "Misunderstanding and conflict"]]},
  {"type": "hero", "icon": "warning", "kicker": "History", "title": "The first to boast: Iblis", "sub": "He claimed to be made of fire and Adam of clay", "note": "A lowly one who thought himself noble"},
  {"type": "steps", "kicker": "The Qur'an", "title": "Prophets vs arrogance", "items": [["people", "Noah: his followers mocked as lowly"], ["lightbulb", "Prophets: noble is who knows God"], ["book", "Muhammad: lineage won't save bad deeds"]]},
  {"type": "hero", "icon": "scales", "kicker": "Conclusion", "title": "Nobility is faith and deeds", "sub": "True rank comes from good conduct, not from lineage", "note": OUT_EN, "outro": True}]},
 0)
# ---------- c13-a02 : Isku-dhafka waxbarashada iyo tiknoolajiyadda ----------
V["c13-a02"] = (
 {"issue": "Cadadka 13-aad · Apr 2026", "scenes": [
  {"type": "hero", "icon": "computer", "kicker": "Bulsho · C. M. Saciid", "title": "Waxbarasho iyo tiknoolajiyad", "sub": "Qaab-dhismeed lagu horumarin karo waxbarasho wax-ku-ool ah", "note": "Ka baxsan shaashadaha oo keliya"},
  {"type": "icons", "kicker": "Qeexid", "title": "Maxay tahay isku-dhafku?", "items": [["globe", "NFES: qalab maalinle ah"], ["school", "Dugsi iyo jaamacad"], ["lightbulb", "ISTE: qayb dabiici ah"], ["check", "Xallinta dhibaatooyinka"]]},
  {"type": "steps", "kicker": "Aragtida TPACK", "title": "Saddex aqoon", "items": [["book", "Maaddada (Content)"], ["chalkboard", "Habka baridda (Pedagogy)"], ["computer", "Tiknoolajiyadda (Technology)"]]},
  {"type": "compare", "kicker": "Soomaaliya maanta", "title": "Aasaasi iyo horumarsan", "left": {"label": "Sare", "icon": "check", "color": "green", "points": ["Projector-ka", "Software-ka xafiiska", "Qalab aasaasi ah"]}, "right": {"label": "Hooseeya", "icon": "warning", "color": "red", "points": ["Barid casri ah", "Tiknoolajiyad horumarsan", "Isticmaal xeeladaysan"]}},
  {"type": "cards", "kicker": "Caqabadaha", "title": "Saddexda ugu waaweyn", "items": [["person", "Farqiga xirfadda"], ["warning", "Kaabayaal aan deggenayn"], ["document", "Qorshe istaraatiiji la'aan"]]},
  {"type": "icons", "kicker": "Faa'iidooyinka", "title": "Maxaa laga helayaa?", "items": [["people", "Barasho firfircoon"], ["lightbulb", "Fikir falanqayn"], ["globe", "Miyi iyo magaalo"], ["scales", "Waxbarasho loo siman yahay"]]},
  {"type": "steps", "kicker": "Qaabka RIPPLES", "title": "Isbeddel nidaamsan", "items": [["money", "Maalgelin joogto ah"], ["building", "Kaabayaal"], ["chalkboard", "Tababar"], ["document", "Siyaasado cad"], ["eye", "Qiimeyn"]]},
  {"type": "cards", "kicker": "Talo-bixin", "title": "Waxa loo baahan yahay", "items": [["chalkboard", "Macallimiinta: TPACK"], ["globe", "Internet iyo koronto miyiga"], ["document", "Imtixaan xirfad dijitaal"], ["robot", "AI si anshax leh"]]},
  {"type": "hero", "icon": "chalkboard", "kicker": "Gunaanad", "title": "Macallinka ayaa hoggaamiya", "sub": "Tiknoolajiyaddu waa qalab; isbeddelka waxaa wada macallin la taageeray", "note": OUT, "outro": True}]},
 {"issue": "Issue 13 · Apr 2026", "scenes": [
  {"type": "hero", "icon": "computer", "kicker": "Society · A. M. Said", "title": "Education meets technology", "sub": "A framework for more effective learning in Somalia", "note": "More than just screens"},
  {"type": "icons", "kicker": "Definition", "title": "What is integration?", "items": [["globe", "NFES: everyday tools"], ["school", "Schools and universities"], ["lightbulb", "ISTE: a natural part"], ["check", "Solving problems"]]},
  {"type": "steps", "kicker": "The TPACK model", "title": "Three kinds of knowledge", "items": [["book", "Content"], ["chalkboard", "Pedagogy"], ["computer", "Technology"]]},
  {"type": "compare", "kicker": "Somalia today", "title": "Basic vs advanced", "left": {"label": "High", "icon": "check", "color": "green", "points": ["Projectors", "Office software", "Basic tools"]}, "right": {"label": "Low", "icon": "warning", "color": "red", "points": ["Modern teaching", "Advanced technology", "Strategic use"]}},
  {"type": "cards", "kicker": "Obstacles", "title": "The big three", "items": [["person", "Skills gap"], ["warning", "Unstable infrastructure"], ["document", "No strategic plan"]]},
  {"type": "icons", "kicker": "Benefits", "title": "What it offers", "items": [["people", "Active learning"], ["lightbulb", "Critical thinking"], ["globe", "Rural-urban gap narrows"], ["scales", "Equitable learning"]]},
  {"type": "steps", "kicker": "The RIPPLES model", "title": "Systemic change", "items": [["money", "Steady funding"], ["building", "Infrastructure"], ["chalkboard", "Training"], ["document", "Clear policies"], ["eye", "Evaluation"]]},
  {"type": "cards", "kicker": "Recommendations", "title": "What is needed", "items": [["chalkboard", "Train teachers in TPACK"], ["globe", "Rural internet and power"], ["document", "Test digital skills"], ["robot", "Use AI ethically"]]},
  {"type": "hero", "icon": "chalkboard", "kicker": "Conclusion", "title": "Teachers lead the change", "sub": "Technology is a tool; supported teachers turn it into learning", "note": OUT_EN, "outro": True}]},
 1)
# ---------- c13-a03 : Dhitadu waa dhallinyarada ----------
V["c13-a03"] = (
 {"issue": "Cadadka 13-aad · Apr 2026", "scenes": [
  {"type": "hero", "icon": "people", "kicker": "Bulsho · C. A. Muumin", "title": "Dhitadu waa dhallinyarada", "sub": "Faya-dhowrka faca soo aaddan ee suugaanta Soomaaliyeed", "note": "Maahmaah, gabay iyo taariikh"},
  {"type": "cards", "kicker": "Maahmaahda", "title": "Xoolo iyo dad", "items": [["money", "Ninkuu xoolo la maago"], ["people", "Dadkeeduu siiyaa"], ["warning", "Waayeel aan dhaxle lahayn: guri madow"]]},
  {"type": "icons", "kicker": "Dulucda", "title": "Dhallinyaradu waa", "items": [["lock", "Ilaalada xoolaha"], ["clock", "Mustaqbalka beesha"], ["person", "Dhaxalka qoyska"]]},
  {"type": "timeline", "kicker": "Silsiladda Guba", "title": "Maxamed Fiin iyo Cali Dhuux", "items": [["1930", "Guba waa bilaabmay"], ["Fiin", "Reer Cali waa 'gaasir'"], ["1950", "Silsiladdu way dhammaatay"]]},
  {"type": "compare", "kicker": "Waayeelka hore", "title": "Doorsoonka da'yarta", "left": {"label": "Korriimo", "icon": "check", "color": "green", "points": ["Dhallinyaro hanaqaad ah", "Aayo la sugo", "Beesha oo xoogaysata"]}, "right": {"label": "Bayr", "icon": "cross", "color": "red", "points": ["'Dadkeenna ma aha'", "Caqiido beddelantay", "Cid kale u jooga"]}},
  {"type": "steps", "kicker": "Gumeysiga", "title": "1900-aadkii kadib", "items": [["flag", "Gumeystuhu wuu yimid"], ["school", "Dhallinyaro la laylyey"], ["warning", "Doorsoon dhaqan iyo diin"]]},
  {"type": "cards", "kicker": "Sayid Maxamed", "title": "Digniinta Daraawiishta", "items": [["megaphone", "U digay dhallinyarada"], ["book", "Diinta gaalada la baray"], ["check", "Dariiqa Rasuulka ha ka leexanina"]]},
  {"type": "cards", "kicker": "Gobannimada kadib", "title": "Indheergaradka", "items": [["person", "Guhaad Cabdi-Gahayr"], ["eye", "Gaalkii wuu tagay, dhaqankiisii ma guurin"], ["person", "Axmed Ismaaciil Qaasin"]]},
  {"type": "hero", "icon": "people", "kicker": "Gunaanad", "title": "Da'yartu waa mustaqbalka", "sub": "Soomaalidu waxay u dhug lahayd dhawrista iyo korriimada faca soo aaddan", "note": OUT, "outro": True}]},
 {"issue": "Issue 13 · Apr 2026", "scenes": [
  {"type": "hero", "icon": "people", "kicker": "Society · A. A. Mumin", "title": "Youth are the lifeblood", "sub": "Protecting the next generation in Somali poetry and proverbs", "note": "Proverbs, poems and history"},
  {"type": "cards", "kicker": "The proverb", "title": "Livestock and people", "items": [["money", "Whom God gives livestock"], ["people", "He also gives the people to herd it"], ["warning", "Elders with no heirs: a dark home"]]},
  {"type": "icons", "kicker": "The meaning", "title": "Young people are", "items": [["lock", "Guardians of the herds"], ["clock", "The clan's future"], ["person", "The family's heirs"]]},
  {"type": "timeline", "kicker": "The Guba poem chain", "title": "Mohamed Fiin vs Cali Dhuux", "items": [["1930", "The Guba chain begins"], ["Fiin", "Reer Cali's future is dark"], ["1950", "The chain ends"]]},
  {"type": "compare", "kicker": "The old elders", "title": "Youth who change", "left": {"label": "Growth", "icon": "check", "color": "green", "points": ["Youth who mature", "A hopeful future", "A stronger clan"]}, "right": {"label": "Drift", "icon": "cross", "color": "red", "points": ["'Not one of us'", "Changed beliefs", "Loyal to others"]}},
  {"type": "steps", "kicker": "Colonialism", "title": "From the 1900s", "items": [["flag", "The colonisers arrive"], ["school", "Youth trained by them"], ["warning", "Cultural and religious shift"]]},
  {"type": "cards", "kicker": "Sayyid Mohamed", "title": "The Dervish warning", "items": [["megaphone", "Warned the young"], ["book", "Taught the colonisers' creed"], ["check", "Don't stray from the Prophet's path"]]},
  {"type": "cards", "kicker": "After independence", "title": "The thinkers", "items": [["person", "Guhaad Cabdi-Gahayr"], ["eye", "The coloniser left, his ways stayed"], ["person", "Axmed Ismaaciil Qaasin"]]},
  {"type": "hero", "icon": "people", "kicker": "Conclusion", "title": "Youth are the future", "sub": "Somalis always cared about raising and protecting the next generation", "note": OUT_EN, "outro": True}]},
 2)
for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
