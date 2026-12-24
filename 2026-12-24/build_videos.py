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
# ---------- c16-a12 : Baqdaadey Salaamaad ----------
V["c16-a12"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "globe", "kicker": "Dhaqan · Maxamuud Hoorri", "title": "Baqdaadey Salaamaad", "sub": "Hoyga dhaqanka, fanka iyo ilbaxnimada", "note": "Safar iyo maanso ku saabsan Ciraaq"},
  {"type": "cards", "kicker": "Safarka", "title": "Sababta loo tegay Baqdaad", "items": [["people", "Wafdi ka socday Soomaaliya"], ["megaphone", "Madal masraxa waddada ee Carabta"], ["document", "Maansada oo curatay 29.12.2023"]]},
  {"type": "icons", "kicker": "Baqdaad", "title": "Astaanta aqoonta iyo garashada", "items": [["book", "Cilmiga"], ["lightbulb", "Falsafadda"], ["chalkboard", "Suugaanta"], ["eye", "Fanka"], ["scales", "Fiqiga"]]},
  {"type": "compare", "kicker": "Ciraaq", "title": "Mugdi kadib, dib-u-kabasho", "left": {"label": "Marxaladdii mugdiga", "icon": "warning", "color": "red", "points": ["Colaado iyo xagjirnimo", "Qax iyo burbur bulsho", "Gaajo iyo macaluul"]}, "right": {"label": "Maanta", "icon": "check", "color": "green", "points": ["Dib-u-kabasho dhaqaale", "Siyaasad la saxay", "Waxbarasho tayo leh"]}},
  {"type": "steps", "kicker": "Booqashada", "title": "Goobaha uu qoraagu tegay", "items": [["globe", "Webiga Dijla"], ["building", "Madxafka Ciraaq"], ["people", "Hoyga Fanaaniinta"], ["book", "Shaarica Al-Mutanabbi"], ["school", "Jaamacadda Baqdaad"], ["building", "Jaamica Sh. Cabdulqaadir Jeylaani"]]},
  {"type": "cards", "kicker": "Afka iyo haybta", "title": "Afku waa hayb", "items": [["person", "Qof aan hayb lahayn astaan qaran ma leh"], ["check", "Ka muuqo meesha aad joogto adoo adiga ah"], ["book", "Baqdaad waxay ilaashatay fankeeda iyo hiddaheeda"]]},
  {"type": "icons", "kicker": "Bulshada Baqdaad", "title": "Waxa uu qoraagu ku arkay", "items": [["people", "Bulsho midaysan"], ["school", "Jiil aqoon ku hubaysan"], ["book", "Af iyo dhaqan badbaaday"], ["building", "Aasaar la ilaaliyo"]]},
  {"type": "cards", "kicker": "Maansada", "title": "Baqdaadey Salaamaad", "items": [["megaphone", "Halku-dheg: Baqdaadey salaamaad"], ["lightbulb", "Cilmi, saynis iyo cirbixin"], ["book", "Qur'aanka, siirada iyo culimada"], ["flag", "Nabad, xornimo iyo gobannimo"]]},
  {"type": "hero", "icon": "globe", "kicker": "Gunaanad", "title": "Ciraaq: hoyga ilbaxnimada aadanaha", "sub": "Baqdaadey salaamaad", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "globe", "kicker": "Culture · Maxamuud Hoorri", "title": "Greetings, Baghdad", "sub": "Home of culture, art and civilisation", "note": "A journey and a poem about Iraq"},
  {"type": "cards", "kicker": "The journey", "title": "Why he went to Baghdad", "items": [["people", "A delegation from Somalia"], ["megaphone", "An Arab street theatre festival"], ["document", "The poem was written on 29.12.2023"]]},
  {"type": "icons", "kicker": "Baghdad", "title": "A symbol of learning and wisdom", "items": [["book", "Science"], ["lightbulb", "Philosophy"], ["chalkboard", "Literature"], ["eye", "Art"], ["scales", "Jurisprudence"]]},
  {"type": "compare", "kicker": "Iraq", "title": "After darkness, recovery", "left": {"label": "The dark years", "icon": "warning", "color": "red", "points": ["Conflict and extremism", "Displacement, social collapse", "Hunger and famine"]}, "right": {"label": "Today", "icon": "check", "color": "green", "points": ["Economic recovery", "Politics put right", "Quality education"]}},
  {"type": "steps", "kicker": "The visit", "title": "Places the author saw", "items": [["globe", "The Tigris river"], ["building", "The Iraq Museum"], ["people", "The Artists' Syndicate"], ["book", "Al-Mutanabbi Street"], ["school", "University of Baghdad"], ["building", "Sheikh Abdulqadir al-Jilani mosque"]]},
  {"type": "cards", "kicker": "Language and identity", "title": "Language is identity", "items": [["person", "Without identity, no national emblem"], ["check", "Wherever you are, be seen as yourself"], ["book", "Baghdad kept its art and heritage"]]},
  {"type": "icons", "kicker": "Baghdad's people", "title": "What the author found", "items": [["people", "A united society"], ["school", "A generation armed with knowledge"], ["book", "Language and culture preserved"], ["building", "Heritage protected"]]},
  {"type": "cards", "kicker": "The poem", "title": "Greetings, Baghdad", "items": [["megaphone", "Refrain: Baqdaadey salaamaad"], ["lightbulb", "Science and astronomy"], ["book", "The Qur'an, the Prophet's life, scholars"], ["flag", "Peace, freedom and dignity"]]},
  {"type": "hero", "icon": "globe", "kicker": "Conclusion", "title": "Iraq: a home of human civilisation", "sub": "Greetings, Baghdad", "note": OUT_EN, "outro": True}]},
 0)

# ---------- c16-a13 : 28 sano kadib Puntland ----------
V["c16-a13"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "flag", "kicker": "Siyaasad · Zakaria Rabiica", "title": "28 sano kadib: Ballantii Garoowe", "sub": "Xisaabta taariikhda Puntland", "note": "Axdiga aasaaska: 15 May 1998"},
  {"type": "cards", "kicker": "1998", "title": "Himiladii aasaaska", "items": [["building", "Maamul daboola amniga iyo maamulka"], ["flag", "Tusaale dowladnimo oo Soomaaliya oo dhan ah"], ["scales", "Federaal: nabad, caddaalad, awood-qaybsi"]]},
  {"type": "steps", "kicker": "Guulaha", "title": "Waxa la gaaray 28 sano", "items": [["check", "Xasillooni siyaasadeed iyo amni"], ["building", "Hay'ado dowladeed"], ["document", "Nidaam maamul oo sii shaqeeyey"], ["flag", "Door dib-u-dhiska Soomaaliya"]]},
  {"type": "compare", "kicker": "Caqabadda ugu weyn", "title": "Hay'ado mise shaqsiyaad?", "left": {"label": "Hay'ado xooggan", "icon": "check", "color": "green", "points": ["Sharci iyo nidaam", "Madax-bannaani", "Way waaraan"]}, "right": {"label": "Shaqsiyaad", "icon": "warning", "color": "red", "points": ["Awood urursan", "Oggolaansho siyaasadeed", "Daciifa marka la is beddelo"]}},
  {"type": "icons", "kicker": "Isla xisaabtan", "title": "Hay'adaha u baahan xoojin", "items": [["gavel", "Garsoorka"], ["scales", "Xeer Ilaalinta Guud"], ["eye", "Hanti-dhawrka Guud"], ["money", "Xisaabiyaha Guud"]]},
  {"type": "cards", "kicker": "Musuqmaasuqa", "title": "Halkee buu ka dhashaa?", "items": [["money", "Ma aha lacag lunta oo keliya"], ["building", "Hay'ado daciif ah"], ["eye", "Kormeer aan si buuxda u shaqaynayn"]]},
  {"type": "cards", "kicker": "Ballanta Axdiga", "title": "Baahinta maamulka iyo federaalka", "items": [["ballot", "Is-maamulka gobollada iyo degmooyinka"], ["clock", "Magacaabistu waxay ahayd ku-meelgaar"], ["people", "Ka qaybgal iyo kalsooni bulsho"], ["globe", "Aragti federaal oo cad"]]},
  {"type": "compare", "kicker": "Jiilasha", "title": "Hawshii hore iyo tan maanta", "left": {"label": "Jiilkii 1998", "icon": "flag", "color": "blue", "points": ["Maamul la abuuray", "Xasillooni la helay", "Duruuf aad u adag"]}, "right": {"label": "Jiilka maanta", "icon": "building", "color": "green", "points": ["Hay'ado xooggan", "Maaliyad hufan", "Siyaasad bisil"]}},
  {"type": "hero", "icon": "flag", "kicker": "Gunaanad", "title": "Puntland: xaggee u socotaa?", "sub": "Xisaabta dhabta ah ee Ballantii Garoowe", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "flag", "kicker": "Politics · Zakaria Rabiica", "title": "28 years on: the Garowe promise", "sub": "Puntland's account with history", "note": "Founding charter: 15 May 1998"},
  {"type": "cards", "kicker": "1998", "title": "The founding vision", "items": [["building", "Security and administration for the region"], ["flag", "A model of statehood for all Somalia"], ["scales", "Federal: peace, justice, power-sharing"]]},
  {"type": "steps", "kicker": "The gains", "title": "What 28 years achieved", "items": [["check", "Political and security stability"], ["building", "Government institutions"], ["document", "A lasting system of administration"], ["flag", "A role in rebuilding Somalia"]]},
  {"type": "compare", "kicker": "The biggest challenge", "title": "Institutions or individuals?", "left": {"label": "Strong institutions", "icon": "check", "color": "green", "points": ["Law and order", "Independence", "They endure"]}, "right": {"label": "Individuals", "icon": "warning", "color": "red", "points": ["Concentrated power", "Political permission", "Weak when leaders change"]}},
  {"type": "icons", "kicker": "Accountability", "title": "Institutions to strengthen", "items": [["gavel", "The judiciary"], ["scales", "Attorney General"], ["eye", "Auditor General"], ["money", "Accountant General"]]},
  {"type": "cards", "kicker": "Corruption", "title": "Where does it come from?", "items": [["money", "Not just stolen money"], ["building", "Weak institutions"], ["eye", "Oversight that doesn't fully work"]]},
  {"type": "cards", "kicker": "The charter's promise", "title": "Devolution and federalism", "items": [["ballot", "Self-rule for regions and districts"], ["clock", "Appointments were meant to be temporary"], ["people", "Public participation and trust"], ["globe", "A clear federal vision"]]},
  {"type": "compare", "kicker": "Generations", "title": "The first task and today's", "left": {"label": "The 1998 generation", "icon": "flag", "color": "blue", "points": ["Built an administration", "Achieved stability", "In very hard times"]}, "right": {"label": "Today's generation", "icon": "building", "color": "green", "points": ["Strong institutions", "Transparent finances", "Mature politics"]}},
  {"type": "hero", "icon": "flag", "kicker": "Conclusion", "title": "Puntland: where is it heading?", "sub": "The real account of the Garowe promise", "note": OUT_EN, "outro": True}]},
 1)

# ---------- c15-a02 : Siriqda siyaasadda Soomaaliya ----------
V["c15-a02"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "ballot", "kicker": "Siyaasad · Maxamed Cirro", "title": "Siriqda siyaasadda Soomaaliya", "sub": "Maxaa doorashooyinka dib u dhiga?", "note": "Muddo-xileed iyo murannada doorashada"},
  {"type": "timeline", "kicker": "Taariikh", "title": "Doorashooyin had iyo jeer dib u dhaca", "items": [["2004", "Dowladda federaalka oo la dhisay"], ["2021", "Doorashadii 2021–2022"], ["2026", "Muddo-xileedka oo dhammaaday 15 May"]]},
  {"type": "dots", "kicker": "Dastuurka: doorasho 4tii sano", "title": "Shan madaxweyne tan 2004", "total": 5, "highlight": 5, "big": "0/5", "big_label": "ayaa doorasho ku qabtay waqtigii dastuurka"},
  {"type": "icons", "kicker": "Cawaaqibka", "title": "Waxa ka dhasha dib-u-dhaca", "items": [["warning", "Firaaq dastuuri"], ["scales", "Muran siyaasadeed"], ["cross", "Isku dhacyo hubaysan"], ["people", "Utuno qabiil"]]},
  {"type": "cards", "kicker": "Guddiga doorashada", "title": "Maxaa lagu dhaliilay?", "items": [["building", "Dowladda ayaa magacowday xubnaha"], ["cross", "Mucaaradka badankiis waa qaadacay"], ["ballot", "Banaadir iyo Koonfur Galbeed: eedeymo"], ["eye", "Natiijada oo la sii sheegi jiray"]]},
  {"type": "compare", "kicker": "Is-haysiga", "title": "Dowladda iyo mucaaradka", "left": {"label": "Dowladda", "icon": "building", "color": "blue", "points": ["Xasan Shiikh Maxamuud", "Guddi ay magacowday", "Doorashooyin ay qabatay"]}, "right": {"label": "Golaha Mustaqbalka", "icon": "people", "color": "red", "points": ["Siyaasiyiin iyo maamullo", "Guddiga waa qaadaceen", "Mucaaradka ugu weyn"]}},
  {"type": "steps", "kicker": "Dhexdhexaadin", "title": "Dadaalka Turkiga", "items": [["globe", "Turkiga oo hormuud ah"], ["document", "Xog-ururin saldhigga khilaafka"], ["people", "Wada-tashiyo Istanbul"], ["check", "Guddi farsamo oo wadajir ah"]]},
  {"type": "cards", "kicker": "Xalka qoraaga", "title": "Laba waddo oo doorasho", "items": [["people", "Guddiyo bulshada ka yimid"], ["lightbulb", "Lagu xulo karti iyo hufnaan"], ["ballot", "Qabaa'ilka ha soo xulaan xubnahooda"], ["flag", "Isimo, culimo, ganacsato oo hoggaamiya"]]},
  {"type": "hero", "icon": "scales", "kicker": "Gunaanad", "title": "Hannaan doorasho oo loo dhan yahay", "sub": "Furaha kalsoonida dowlad-dhiska", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "ballot", "kicker": "Politics · Maxamed Cirro", "title": "The crack in Somali politics", "sub": "Why do elections keep slipping?", "note": "Mandates and election disputes"},
  {"type": "timeline", "kicker": "History", "title": "Elections that always run late", "items": [["2004", "The federal government is formed"], ["2021", "The 2021–2022 election"], ["2026", "The mandate ended on 15 May"]]},
  {"type": "dots", "kicker": "Constitution: vote every 4 years", "title": "Five presidents since 2004", "total": 5, "highlight": 5, "big": "0/5", "big_label": "held elections on the constitutional schedule"},
  {"type": "icons", "kicker": "Consequences", "title": "What delays lead to", "items": [["warning", "Constitutional vacuum"], ["scales", "Political disputes"], ["cross", "Armed clashes"], ["people", "Clan grievances"]]},
  {"type": "cards", "kicker": "The electoral commission", "title": "Why is it criticised?", "items": [["building", "Members appointed by the government"], ["cross", "Boycotted by most of the opposition"], ["ballot", "Banadir and South West: allegations"], ["eye", "Winners known in advance"]]},
  {"type": "compare", "kicker": "The stand-off", "title": "Government and opposition", "left": {"label": "Government", "icon": "building", "color": "blue", "points": ["Hassan Sheikh Mohamud", "A commission it appointed", "Elections it organised"]}, "right": {"label": "Somali Future Council", "icon": "people", "color": "red", "points": ["Politicians and states", "Boycotted the commission", "The main opposition"]}},
  {"type": "steps", "kicker": "Mediation", "title": "Turkey's effort", "items": [["globe", "Turkey takes the lead"], ["document", "Mapping the dispute"], ["people", "Talks in Istanbul"], ["check", "A joint technical committee"]]},
  {"type": "cards", "kicker": "The author's remedy", "title": "Two ways to fix elections", "items": [["people", "Commissions drawn from society"], ["lightbulb", "Chosen for skill and integrity"], ["ballot", "Clans select their own members"], ["flag", "Led by elders, scholars, business"]]},
  {"type": "hero", "icon": "scales", "kicker": "Conclusion", "title": "An electoral process all accept", "sub": "The key to trust in state-building", "note": OUT_EN, "outro": True}]},
 2)

for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
