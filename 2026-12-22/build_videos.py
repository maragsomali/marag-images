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
# ---------- c16-a06 : Diin iyo Dawlad 3 ----------
V["c16-a06"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Diin · Dr Mohamed Ali", "title": "Kala soocidda diinta iyo siyaasadda: xaggee bay salka ku haysaa?", "sub": "Diin iyo Dawlad, qaybta 3aad", "note": "Marka hore: macnaha erayada Diin iyo Siyaasad"},
  {"type": "compare", "kicker": "Laba aragti", "title": "Diintu meeqa bay gaartaa?", "left": {"label": "Calmaaniyadda", "icon": "lock", "color": "red", "points": ["Qofka iyo Alle oo keliya", "Ka fogayn maaraynta nolosha", "Salka: dhaqan reer Galbeed"]}, "right": {"label": "Qoraaga", "icon": "book", "color": "green", "points": ["Nidaam nololeed dhammaystiran", "Fikir, anshax iyo dhaqan", "Xiriirrada bulshada"]}},
  {"type": "cards", "kicker": "Diin · luqad ahaan", "title": "Saddex macne oo luqadeed", "items": [["gavel", "Xukun, maamul, garsoor iyo isla xisaabtan"], ["check", "U hoggaansamid, adeecid iyo cibaado"], ["lightbulb", "Manhaj iyo hab-nololeed"]]},
  {"type": "icons", "kicker": "Ad-Dayyaan", "title": "Xaakimka iyo Garsooraha", "items": [["scales", "Xukun caddaalad ah"], ["eye", "Isla xisaabtan"], ["check", "Abaalmarin"], ["warning", "Ciqaab"]]},
  {"type": "steps", "kicker": "Quraanka", "title": "Macnayaasha kalmadda Diin", "items": [["check", "Abaal-marin"], ["person", "Daacadnimo"], ["book", "Caqiidada rususha"], ["flag", "Caqiido qolo leedahay"]]},
  {"type": "cards", "kicker": "Siyaasad", "title": "Maamulidda danaha bulshada", "items": [["people", "Asal ahaan: daryeelka masaalixda bulshada"], ["book", "Le Robert: fanka lagu hago bulshooyinka"], ["document", "Qaamuuska sharciga: mabaadi' iyo habraacyo"]]},
  {"type": "icons", "kicker": "Mulki iyo Xukun", "title": "Quraanka iyo hoggaanka", "items": [["person", "Taaluut: boqor"], ["gavel", "Daawuud: mulki iyo xikmad"], ["people", "Boqoradda Saba"], ["warning", "Fircoon: dulmi"]]},
  {"type": "steps", "kicker": "Cumar ibnul Khaddaab", "title": "Waxa hoggaamintu u baahan tahay", "items": [["lightbulb", "Khibrad iyo aqoon bulsho"], ["book", "Faham ku dhisan Siirada"], ["person", "Waayo-aragnimo iyo bisayl siyaasadeed"]]},
  {"type": "hero", "icon": "lightbulb", "kicker": "Gunaanad", "title": "Diintu waa nidaam nololeed buuxa", "sub": "Qaybta xigta: kala soocidda", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Religion · Dr Mohamed Ali", "title": "Separating religion and politics: where does the idea come from?", "sub": "Religion and State, part 3", "note": "First: what do 'religion' and 'politics' mean?"},
  {"type": "compare", "kicker": "Two views", "title": "How far does religion reach?", "left": {"label": "Secularism", "icon": "lock", "color": "red", "points": ["Only the person and God", "Kept out of running life", "Rooted in Western tradition"]}, "right": {"label": "The author", "icon": "book", "color": "green", "points": ["A complete way of life", "Thought, ethics and conduct", "Social relations"]}},
  {"type": "cards", "kicker": "'Din' in Arabic", "title": "Three meanings of the word", "items": [["gavel", "Rule, governance, judgment and accountability"], ["check", "Submission, obedience and worship"], ["lightbulb", "A method and way of life"]]},
  {"type": "icons", "kicker": "Ad-Dayyan", "title": "The Ruler and the Judge", "items": [["scales", "Just judgment"], ["eye", "Accountability"], ["check", "Reward"], ["warning", "Punishment"]]},
  {"type": "steps", "kicker": "The Quran", "title": "Meanings of the word 'din'", "items": [["check", "Recompense"], ["person", "Sincerity"], ["book", "The creed of the prophets"], ["flag", "A people's own creed"]]},
  {"type": "cards", "kicker": "Politics", "title": "Managing the affairs of society", "items": [["people", "At root: caring for the public interest"], ["book", "Le Robert: the art of guiding societies"], ["document", "Legal dictionary: principles and procedures"]]},
  {"type": "icons", "kicker": "Kingship and rule", "title": "The Quran on leadership", "items": [["person", "Talut: a king"], ["gavel", "David: kingship and wisdom"], ["people", "The Queen of Sheba"], ["warning", "Pharaoh: tyranny"]]},
  {"type": "steps", "kicker": "Umar ibn al-Khattab", "title": "What leadership needs", "items": [["lightbulb", "Experience and knowledge of society"], ["book", "Understanding rooted in the Sira"], ["person", "Maturity and political judgment"]]},
  {"type": "hero", "icon": "lightbulb", "kicker": "Conclusion", "title": "Religion is a complete way of life", "sub": "Next: separating the two", "note": OUT_EN, "outro": True}]},
 0)

# ---------- c16-a07 : Jamhuuriyad qabyo ah ----------
V["c16-a07"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "flag", "kicker": "Siyaasad · Cabdulaahi Faarax Mire", "title": "Jamhuuriyad qabyo ah: 66 sano kaddib", "sub": "Xus iyo xasuus is-khilaafsan", "note": "Riyooyin aan rumoobin oo riyaaqooduna aanay dhammaan"},
  {"type": "cards", "kicker": "1 Luulyo 1960", "title": "Baaqii Aadan Cabdulle Cismaan", "items": [["flag", "\"Maanta waxaan helnay dal iyo calan\""], ["ballot", "Dhowra hay'adaha dimuqraadiyadda"], ["warning", "Ka digniin musuqmaasuq iyo maamul xumo"], ["globe", "Nabad iyo saaxiibtinimo dunida"]]},
  {"type": "icons", "kicker": "26 Juun 1960 · Hargeysa", "title": "\"Kaana siib, kanna saar\"", "items": [["megaphone", "Gabaygii Timacadde"], ["flag", "Calankii gumaysiga oo la beddelay"], ["people", "Dareen midnimo iyo Soomaalinimo"]]},
  {"type": "steps", "kicker": "Riyooyin aan rumoobin", "title": "Dimuqraadiyad ilaa burbur", "items": [["ballot", "1960: dimuqraadiyad"], ["lock", "1969: afgembi iyo keli-talis"], ["warning", "1991: burbur iyo dagaal sokeeye"], ["people", "Malaayiin qof oo barakacay"]]},
  {"type": "cards", "kicker": "Soomaali weyn", "title": "Midnimadii aan dhammaystirmin", "items": [["flag", "Jabuuti: dawlad madax-bannaan"], ["globe", "Ogaadeen iyo NFD: Itoobiya iyo Kenya"], ["warning", "Somaliland 1991: go'itaan ku dhawaaqay"]]},
  {"type": "compare", "kicker": "Xasuus is-khilaafsan", "title": "1 Luulyo: farxad mise xanuun?", "left": {"label": "Xafladaha", "icon": "flag", "color": "green", "points": ["Calan-taag saq-dhexe", "Dhoollatus iyo heeso wadani", "Khudbado midnimo"]}, "right": {"label": "Xasuusta qaar", "icon": "warning", "color": "red", "points": ["Jiilka 1991: dagaal iyo tahriib", "Waqooyiga: 26 Juun oo keliya", "Barakacayaal iyo qaxooti"]}},
  {"type": "icons", "kicker": "Reyner · 1960", "title": "Dhibaatooyinkii laga digay", "items": [["building", "Hay'ado jilicsan"], ["money", "Saboolnimo iyo kaabayaal liita"], ["people", "Siyaasad qabiil ku dhisan"], ["globe", "Cadaadis dibadeed"]]},
  {"type": "timeline", "kicker": "Heshiis bulsho oo maqan", "title": "Dastuurro aan dhammaystirmin", "items": [["1961", "Dastuur afti loo qaaday"], ["2000", "Carta: axdi ku meel gaar"], ["2004", "Embagati: TFG"], ["2012", "Dastuur ku meel gaar, weli qabyo"]]},
  {"type": "hero", "icon": "people", "kicker": "Gunaanad", "title": "Heshiis ceelalyo oo cusub", "sub": "\"Markii ceelalyo heshiiso ayey xoolo biyo cabaan\"", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "flag", "kicker": "Politics · Abdullahi Farah Mire", "title": "An unfinished republic: 66 years on", "sub": "Celebrations and memories at odds", "note": "Dreams that never came true, and whose joy never ended"},
  {"type": "cards", "kicker": "1 July 1960", "title": "Aden Abdulle Osman's call", "items": [["flag", "\"Today we have a country and a flag\""], ["ballot", "Protect democratic institutions"], ["warning", "A warning against corruption"], ["globe", "Peace and friendship with the world"]]},
  {"type": "icons", "kicker": "26 June 1960 · Hargeisa", "title": "\"Take this one down, raise this one\"", "items": [["megaphone", "Timacadde's famous poem"], ["flag", "The colonial flag replaced"], ["people", "A feeling of unity"]]},
  {"type": "steps", "kicker": "Dreams unfulfilled", "title": "From democracy to collapse", "items": [["ballot", "1960: democracy"], ["lock", "1969: coup and one-man rule"], ["warning", "1991: collapse and civil war"], ["people", "Millions displaced"]]},
  {"type": "cards", "kicker": "Greater Somalia", "title": "A unity never completed", "items": [["flag", "Djibouti: an independent state"], ["globe", "Ogaden and NFD: Ethiopia and Kenya"], ["warning", "Somaliland 1991: declared secession"]]},
  {"type": "compare", "kicker": "Memories at odds", "title": "1 July: joy or pain?", "left": {"label": "Celebrations", "icon": "flag", "color": "green", "points": ["Midnight flag raising", "Parades and patriotic songs", "Speeches on unity"]}, "right": {"label": "Other memories", "icon": "warning", "color": "red", "points": ["Post-1991 youth: war, migration", "The north: only 26 June", "Displaced people and refugees"]}},
  {"type": "icons", "kicker": "Reyner · 1960", "title": "The problems foreseen", "items": [["building", "Weak institutions"], ["money", "Poverty, poor infrastructure"], ["people", "Clan-based politics"], ["globe", "Outside pressure"]]},
  {"type": "timeline", "kicker": "A missing social contract", "title": "Constitutions never completed", "items": [["1961", "Constitution approved by referendum"], ["2000", "Arta: interim charter"], ["2004", "Mbagathi: the TFG"], ["2012", "Provisional constitution, still unfinished"]]},
  {"type": "hero", "icon": "people", "kicker": "Conclusion", "title": "A new pact at the well", "sub": "\"When the well-sharers agree, the herds drink\"", "note": OUT_EN, "outro": True}]},
 1)

# ---------- c16-a08 : Samagaradnimo ----------
V["c16-a08"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "lightbulb", "kicker": "Falsafad · Mansuur Mukhtaar Nurre", "title": "Samagaradnimo iyo Sijiragaradnimo", "sub": "Aragti ku saabsan horusocodka siyaasadeed", "note": "Isbeddel kastaa wanaag ma dhalo"},
  {"type": "icons", "kicker": "Bulshaysiga aadanaha", "title": "Sidee ilbaxnimadu u dhalataa?", "items": [["person", "Qofku waa noole bulsheed"], ["people", "Wada noolaansho: bulsho"], ["building", "Qaran, dawlad, magaalo"], ["document", "Xeerar iyo hay'ado"]]},
  {"type": "steps", "kicker": "Ilbaxnimadu waa geeddi-socod", "title": "Nidaamku guul iyo boog buu dhalaa", "items": [["building", "Nidaam gaar ah"], ["check", "Guulo iyo faa'iidooyin"], ["warning", "Tabashooyin qarsoon"], ["clock", "Dayac iyo is-biirsasho"], ["cross", "Boogo bulsheed"]]},
  {"type": "cards", "kicker": "Horusocod", "title": "Nidaam cusub oo aan la tijaabin", "items": [["warning", "Dhibaatadu waxay ku jirtaa nidaamka"], ["lightbulb", "Xalka mustaqbalka ayaa laga raadiyaa"], ["scales", "Ma aha wanaag iyo xumaan toona"]]},
  {"type": "compare", "kicker": "Doodda", "title": "Horusocod iyo Dibusocod", "left": {"label": "Horusocod", "icon": "lightbulb", "color": "blue", "points": ["Nidaamka jira waa dhibaatada", "U guur nidaam cusub", "Mar walba wanaag ma aha"]}, "right": {"label": "Dibusocod", "icon": "clock", "color": "red", "points": ["Isbeddelku waa khatar", "Meel aan la garanayn", "Mar walba xumaan ma aha"]}},
  {"type": "cards", "kicker": "Samagaradnimo", "title": "Garashada isha boogaha", "items": [["eye", "Samo: garashada isha boogaha iyo dawadooda"], ["warning", "Isha: gumowga garaadka iyo aqoon baadiyowday"], ["cross", "Qiimaha qofka oo lagu xiro hoosaynta qof kale"]]},
  {"type": "icons", "kicker": "Samagaradka", "title": "Xuquuq aan lagu dhisin duudsiga cid kale", "items": [["check", "Nolol"], ["lock", "Amni"], ["flag", "Xorriyad"], ["scales", "Caddaalad"], ["people", "Karaamo"]]},
  {"type": "compare", "kicker": "Labada fikradood", "title": "Samagarad iyo Sijiragarad", "left": {"label": "Samagarad", "icon": "lightbulb", "color": "green", "points": ["Garta isha boogaha", "Isbeddel daweeya bulshada", "Nooc horusocod ah"]}, "right": {"label": "Sijiragarad", "icon": "lock", "color": "red", "points": ["Ilaaliya waxa jira", "Diida isbeddelka daweynta", "Ku dheggan nidaam aan xal lahayn"]}},
  {"type": "hero", "icon": "scales", "kicker": "Gunaanad", "title": "Qiimee tayada isbeddelka", "sub": "Ee ha isku qabqabsan isbeddelka laftiisa", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "lightbulb", "kicker": "Philosophy · Mansuur Mukhtaar Nurre", "title": "Samagaradnimo and Sijiragaradnimo", "sub": "A view of political progressivism", "note": "Not every change brings good"},
  {"type": "icons", "kicker": "Humans in society", "title": "How is civilisation born?", "items": [["person", "Humans are social beings"], ["people", "Living together: society"], ["building", "Nation, state, city"], ["document", "Rules and institutions"]]},
  {"type": "steps", "kicker": "Civilisation is a process", "title": "Every system brings gains and wounds", "items": [["building", "A particular system"], ["check", "Successes and benefits"], ["warning", "Hidden grievances"], ["clock", "Neglect and build-up"], ["cross", "Social wounds"]]},
  {"type": "cards", "kicker": "Progressivism", "title": "A new, untried system", "items": [["warning", "The problem lies in the system itself"], ["lightbulb", "Solutions are sought in the future"], ["scales", "Neither good nor bad in itself"]]},
  {"type": "compare", "kicker": "The debate", "title": "Progress and regress", "left": {"label": "Progressive", "icon": "lightbulb", "color": "blue", "points": ["The system is the problem", "Move to a new system", "Not always good"]}, "right": {"label": "Regressive", "icon": "clock", "color": "red", "points": ["Change is a risk", "Heading into the unknown", "Not always bad"]}},
  {"type": "cards", "kicker": "Samagaradnimo", "title": "Knowing the source of the wounds", "items": [["eye", "Good means: finding the wounds' source and cure"], ["warning", "The source: stunted reasoning, lost knowledge"], ["cross", "Worth tied to putting others down"]]},
  {"type": "icons", "kicker": "The 'samagarad'", "title": "Rights not built on denying others", "items": [["check", "Life"], ["lock", "Security"], ["flag", "Freedom"], ["scales", "Justice"], ["people", "Dignity"]]},
  {"type": "compare", "kicker": "The two ideas", "title": "Samagarad vs Sijiragarad", "left": {"label": "Samagarad", "icon": "lightbulb", "color": "green", "points": ["Sees the wounds' source", "Change that heals society", "A kind of progress"]}, "right": {"label": "Sijiragarad", "icon": "lock", "color": "red", "points": ["Guards what exists", "Rejects healing change", "Clings to a failing system"]}},
  {"type": "hero", "icon": "scales", "kicker": "Conclusion", "title": "Judge the quality of change", "sub": "Not just whether there is change", "note": OUT_EN, "outro": True}]},
 2)

for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
