import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "Akhri maqaalka oo dhan: maragmagazine.so"
OUT_EN = "Read the full article: maragmagazine.so"
def build(scenes, step):
    return [dict(s, start=i*step, end=(i+1)*step) for i, s in enumerate(scenes)]
V = {}
# ---------- c15-a12 : Jamhuuriyadda Saddexaad ----------
V["c15-a12"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "flag", "kicker": "Siyaasad · C. Dheere", "title": "Jamhuuriyadda Saddexaad: burbur mise bislaansho?", "sub": "Dowladnimada iyo dabeecadda khilaafka", "note": "Khilaaf kastaa ma burbur baa?"},
  {"type": "icons", "kicker": "Muranka maanta", "title": "Waxa dooddu ka dhalato", "items": [["ballot", "Doorashooyinka"], ["scales", "Kala wareejinta awoodda"], ["document", "Heshiisyo aan dhammaystirnayn"], ["warning", "Kalsooni darro"]]},
  {"type": "steps", "kicker": "Dowlad-dhisku waa geeddi-socod", "title": "Ma aha hal mar", "items": [["people", "Muranno siyaasadeed"], ["warning", "Dib-u-dhacyo"], ["scales", "Loollan awoodeed"], ["check", "Dib-u-heshiisiin"]]},
  {"type": "cards", "kicker": "Charles Tilly", "title": "Dagaalka iyo dowladda", "items": [["book", "\"War made the state, and the state made war\""], ["money", "Canshuur joogto ah"], ["flag", "Ciidan rasmi ah"], ["building", "Hay'ado maamul"]]},
  {"type": "compare", "kicker": "Fahan sax ah", "title": "Tilly muxuu ula jeeday?", "left": {"label": "Ma aha", "icon": "cross", "color": "red", "points": ["Talo ah in dagaal la maro", "Rabshad lagu dhiso dowlad", "Sawir qurxin dowladaha"]}, "right": {"label": "Waa", "icon": "check", "color": "green", "points": ["Sharaxaad taariikhi ah", "Maanta: heshiis siyaasadeed", "Hay'ado loo dhan yahay"]}},
  {"type": "cards", "kicker": "Casharrada taariikhda", "title": "Jamhuuriyadahoodu ma dhiman", "items": [["warning", "Kenya: rabshadihii doorashada 2007"], ["building", "Lubnaan: muddo madaxweyne la'aan"], ["globe", "Talyaani: dowlado had iyo jeer dhaca"], ["check", "Hay'adihii iyo heshiiskii guud way sii jireen"]]},
  {"type": "steps", "kicker": "Dulqaadka hay'adaha", "title": "Institutional patience", "items": [["cross", "Guuldarro ma aha burbur nidaam"], ["scales", "Isbeddel gudaha nidaamka"], ["flag", "Dowladnimada ayaa ka weyn danaha kooxda"]]},
  {"type": "icons", "kicker": "Huntington iyo Fukuyama", "title": "Hay'aduhu si tartiib ah ayay u bislaadaan", "items": [["clock", "Waqti ku filan"], ["people", "Dulqaad siyaasadeed"], ["document", "Heshiisyo soo noqnoqda"], ["building", "Hay'ado waara"]]},
  {"type": "hero", "icon": "building", "kicker": "Gunaanad", "title": "Guushu waa maareynta khilaafka", "sub": "Ma aha maqnaanshihiisa", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "flag", "kicker": "Politics · Abdullahi Dhere", "title": "Somalia's Third Republic: collapse or maturing?", "sub": "Statehood and the nature of conflict", "note": "Is every dispute a collapse?"},
  {"type": "icons", "kicker": "Today's disputes", "title": "Where the debate comes from", "items": [["ballot", "Elections"], ["scales", "Transfer of power"], ["document", "Unfinished agreements"], ["warning", "Lack of trust"]]},
  {"type": "steps", "kicker": "State-building is a process", "title": "Not a one-off event", "items": [["people", "Political disputes"], ["warning", "Setbacks"], ["scales", "Power struggles"], ["check", "Reconciliation"]]},
  {"type": "cards", "kicker": "Charles Tilly", "title": "War and the state", "items": [["book", "\"War made the state, and the state made war\""], ["money", "Permanent taxation"], ["flag", "Standing armies"], ["building", "Administrative institutions"]]},
  {"type": "compare", "kicker": "Reading Tilly correctly", "title": "What did he mean?", "left": {"label": "It is not", "icon": "cross", "color": "red", "points": ["Advice to go to war", "Violence to build a state", "Romanticising states"]}, "right": {"label": "It is", "icon": "check", "color": "green", "points": ["A historical explanation", "Today: political agreement", "Inclusive institutions"]}},
  {"type": "cards", "kicker": "History's lessons", "title": "Their republics did not die", "items": [["warning", "Kenya: 2007 election violence"], ["building", "Lebanon: long without a president"], ["globe", "Italy: governments keep falling"], ["check", "Institutions and the shared pact survived"]]},
  {"type": "steps", "kicker": "Institutional patience", "title": "Three things to accept", "items": [["cross", "Losing is not system collapse"], ["scales", "Seek change inside the system"], ["flag", "The state outranks any faction"]]},
  {"type": "icons", "kicker": "Huntington and Fukuyama", "title": "Institutions mature slowly", "items": [["clock", "Enough time"], ["people", "Political patience"], ["document", "Repeated agreements"], ["building", "Lasting institutions"]]},
  {"type": "hero", "icon": "building", "kicker": "Conclusion", "title": "Success means managing conflict", "sub": "Not the absence of conflict", "note": OUT_EN, "outro": True}]},
 0)
# ---------- c14-a02 : Xaaji Faarax Oomaar ----------
V["c14-a02"] = (
 {"issue": "Cadadka 14-aad · May 2026", "scenes": [
  {"type": "hero", "icon": "gavel", "kicker": "Taariikh · Dr. Baadiyow", "title": "Xaaji Faarax Oomaar Ileeye", "sub": "Waddani adag iyo qareenkii ugu horreeyay ee Soomaaliyeed", "note": "1879 - 1949"},
  {"type": "timeline", "kicker": "Waxbarashadii", "title": "Hagal ilaa Cadan", "items": [["1879", "Ku dhashay Hagal, gobolka Saaxil"], ["1886", "Berbera: 11-kii arday ee ugu horreeyay"], ["1891", "Cadan: Dugsiga Kaniisadda Mary"], ["1904", "Dalka ku soo laabtay, 25 jir"]]},
  {"type": "compare", "kicker": "Camel Corps", "title": "Sinnaan ayuu dalbaday", "left": {"label": "Su'aasha", "icon": "money", "color": "blue", "points": ["Mushaharka askari madow", "Hoyga askari madow", "Maxaa la siinayaa?"]}, "right": {"label": "Jawaabtiisa", "icon": "scales", "color": "green", "points": ["La mid kan caddaanka", "Shaqo laga hakiyey", "1911: waa laga eryay"]}},
  {"type": "cards", "kicker": "Aligarh, Hindiya", "title": "Cilmiga sharciga", "items": [["school", "Jaamacadda Muslimiinta ee Aligarh"], ["people", "Gandhi, Nehru iyo Jinnah"], ["lightbulb", "Iska caabbin aan rabshad lahayn"], ["book", "Al-Afghani, Arslan, Zaghloul"]]},
  {"type": "icons", "kicker": "Qareenkii ugu horreeyay", "title": "Ku laabashadii Hargeysa", "items": [["gavel", "Soomaaligii ugu horreeyay ee sharci barta"], ["building", "Xafiiskii qareennimo ee ugu horreeyay"], ["scales", "Difaaca xuquuqda dadka"]]},
  {"type": "steps", "kicker": "Cadan iyo London", "title": "Bulshada rayidka", "items": [["building", "1925: u guuray Cadan"], ["people", "Ururka Islaamiga ah ee Soomaalida"], ["megaphone", "London: khudbado iyo maqaallo"], ["flag", "1938: afhayeen, dalka ku laabtay"]]},
  {"type": "steps", "kicker": "Masaafurin", "title": "Qiimihii halganka", "items": [["lock", "Jasiiradda Socotra ilaa 1945"], ["warning", "Caafimaad liita"], ["globe", "Harar: lix bilood"], ["building", "Hargeysa: halgan ilaa geeri"]]},
  {"type": "cards", "kicker": "Erayadiisii ugu dambeeyay", "title": "Farriin midnimo", "items": [["flag", "\"Dalkaygu aad buu u yar yahay si aan dadkiisa loo kala qaybin karin\""], ["people", "Cashar u ah jiilka maanta"]]},
  {"type": "hero", "icon": "flag", "kicker": "Gunaanad", "title": "Dhaxal adkaysi, geesinimo iyo caddaalad", "sub": "Halyey mudan in la xasuusto", "note": OUT, "outro": True}]},
 {"issue": "Issue 14 · May 2026", "scenes": [
  {"type": "hero", "icon": "gavel", "kicker": "History · Dr. Baadiyow", "title": "Haji Farah Omar Ileye", "sub": "A steadfast patriot and the first Somali lawyer", "note": "1879 - 1949"},
  {"type": "timeline", "kicker": "His schooling", "title": "From Hagal to Aden", "items": [["1879", "Born in Hagal, Sahil region"], ["1886", "Berbera: one of the first 11 pupils"], ["1891", "Aden: St Mary's church school"], ["1904", "Returned home aged 25"]]},
  {"type": "compare", "kicker": "Camel Corps", "title": "He demanded equality", "left": {"label": "The question", "icon": "money", "color": "blue", "points": ["Pay for a black soldier", "Housing for a black soldier", "What should he get?"]}, "right": {"label": "His answer", "icon": "scales", "color": "green", "points": ["The same as a white soldier", "Suspended from duty", "1911: dismissed"]}},
  {"type": "cards", "kicker": "Aligarh, India", "title": "Studying law", "items": [["school", "Aligarh Muslim University"], ["people", "Gandhi, Nehru and Jinnah"], ["lightbulb", "Non-violent resistance"], ["book", "Al-Afghani, Arslan, Zaghloul"]]},
  {"type": "icons", "kicker": "The first Somali lawyer", "title": "Back in Hargeisa", "items": [["gavel", "First Somali law graduate"], ["building", "First law office in the Protectorate"], ["scales", "Defending people's rights"]]},
  {"type": "steps", "kicker": "Aden and London", "title": "Civil society", "items": [["building", "1925: moved to Aden"], ["people", "Somali Islamic Association"], ["megaphone", "London: speeches and articles"], ["flag", "1938: home as a community spokesman"]]},
  {"type": "steps", "kicker": "Exile", "title": "The price of the struggle", "items": [["lock", "Socotra island until 1945"], ["warning", "Failing health"], ["globe", "Harar: six months"], ["building", "Hargeisa: struggle until death"]]},
  {"type": "cards", "kicker": "His last words", "title": "A message of unity", "items": [["flag", "\"My country is too small for its people to be divided\""], ["people", "A lesson for today's generation"]]},
  {"type": "hero", "icon": "flag", "kicker": "Conclusion", "title": "A legacy of resilience, courage and justice", "sub": "A hero worth remembering", "note": OUT_EN, "outro": True}]},
 1)
# ---------- c14-a03 : Siyaasadda qarashaadka caafimaadka Puntland ----------
V["c14-a03"] = (
 {"issue": "Cadadka 14-aad · May 2026", "scenes": [
  {"type": "hero", "icon": "money", "kicker": "Caafimaad · C. C. Soofe", "title": "Lacagaynta adeegga caafimaadka Puntland", "sub": "Gorfeyn siyaasadda cusub", "note": "Golaha wasiirada ayaa ansixiyey"},
  {"type": "cards", "kicker": "Sababta", "title": "Maxaa keenay siyaasadda?", "items": [["chart", "Taageerada deeq-bixiyeyaasha oo hoos u dhacday"], ["building", "Wada shaqaynta dowladda dhexe oo yaraatay"], ["money", "Baahi dhaqaale oo gudaha ka timaada"]]},
  {"type": "compare", "kicker": "Waxa ay dhigayso", "title": "Bilaash iyo lacag", "left": {"label": "Bilaash", "icon": "check", "color": "green", "points": ["Tallaalka", "Daryeelka dhalmada", "Qorsheynta qoyska"]}, "right": {"label": "Khidmad (user fees)", "icon": "money", "color": "red", "points": ["Heerka labaad", "Heerka saddexaad", "Suurtagal: heer kasta"]}},
  {"type": "compare", "kicker": "Iska-hor-imaad", "title": "Laba aragti oo is khilaafsan", "left": {"label": "UHC", "icon": "people", "color": "blue", "points": ["Caafimaad dadka wada gaara", "Culays dhaqaale la'aan"]}, "right": {"label": "Khidmadda bukaanka", "icon": "money", "color": "red", "points": ["Lacag toos ah oo korodha", "Saboolku way imaan waayaan"]}},
  {"type": "cards", "kicker": "Goldaloolooyin", "title": "Waxa ka maqan", "items": [["person", "Lama qeexin cidda sabool ah"], ["building", "Xarumaha yaryar ma heli karaan dakhli"], ["document", "Khidmadaha iyo habraacyadu ma cadda"], ["chart", "Xog iyo cilmi-baaris yar"]]},
  {"type": "icons", "kicker": "Khatar kale", "title": "Hirgelin iyo maamul", "items": [["eye", "Dabagal la'aan"], ["megaphone", "Cabasho bukaan ma jirto"], ["building", "Ku wareejin shirkado gaar ah (PPP)"]]},
  {"type": "steps", "kicker": "Talooyinka 1", "title": "Ilo kale oo dhaqaale", "items": [["chart", "Kordhi miisaaniyadda caafimaadka"], ["warning", "Canshuur: qaad, sigaar, tubaako"], ["people", "Caymis bulsho"], ["money", "0.01-0.05% lacagaha danabaysan"]]},
  {"type": "steps", "kicker": "Talooyinka 2", "title": "Hagaajinta nidaamka", "items": [["building", "Xarumo yar oo tayo leh"], ["globe", "Ambulance iyo gargaar degdeg"], ["document", "Caymis shaqaale oo qasab ah"], ["eye", "Xafiis dabagal iyo cabasho"]]},
  {"type": "hero", "icon": "scales", "kicker": "Gunaanad", "title": "Caafimaad loo siman yahay", "sub": "Khidmaddu ma aha xal buuxa", "note": OUT, "outro": True}]},
 {"issue": "Issue 14 · May 2026", "scenes": [
  {"type": "hero", "icon": "money", "kicker": "Health · C. C. Soofe", "title": "Charging for health care in Puntland", "sub": "A review of the new policy", "note": "Approved by the cabinet"},
  {"type": "cards", "kicker": "The reasons", "title": "Why this policy?", "items": [["chart", "Falling donor support"], ["building", "Less cooperation with the federal government"], ["money", "Need for home-grown funding"]]},
  {"type": "compare", "kicker": "What it sets out", "title": "Free and paid", "left": {"label": "Free", "icon": "check", "color": "green", "points": ["Vaccination", "Maternity care", "Family planning"]}, "right": {"label": "User fees", "icon": "money", "color": "red", "points": ["Secondary care", "Tertiary care", "Possibly every level"]}},
  {"type": "compare", "kicker": "A contradiction", "title": "Two clashing ideas", "left": {"label": "UHC", "icon": "people", "color": "blue", "points": ["Care that reaches everyone", "No financial hardship"]}, "right": {"label": "Patient fees", "icon": "money", "color": "red", "points": ["More out-of-pocket costs", "The poor stay away"]}},
  {"type": "cards", "kicker": "Gaps", "title": "What is missing", "items": [["person", "No definition of who is poor"], ["building", "Small-town clinics earn little"], ["document", "Fees and procedures unclear"], ["chart", "Little local data or research"]]},
  {"type": "icons", "kicker": "More risks", "title": "Implementation and governance", "items": [["eye", "No monitoring"], ["megaphone", "No patient complaints channel"], ["building", "Handover to private firms (PPP)"]]},
  {"type": "steps", "kicker": "Recommendations 1", "title": "Other sources of money", "items": [["chart", "Raise the health budget"], ["warning", "Sin tax: khat, cigarettes, tobacco"], ["people", "Community health insurance"], ["money", "0.01-0.05% mobile money levy"]]},
  {"type": "steps", "kicker": "Recommendations 2", "title": "Fixing the system", "items": [["building", "Fewer, better facilities"], ["globe", "Ambulances and emergency care"], ["document", "Mandatory employee insurance"], ["eye", "Monitoring and complaints office"]]},
  {"type": "hero", "icon": "scales", "kicker": "Conclusion", "title": "Health care for all, fairly", "sub": "Patient fees are not the full answer", "note": OUT_EN, "outro": True}]},
 2)
for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
