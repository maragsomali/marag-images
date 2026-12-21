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
# ---------- c16-a03 : Soomaaliya 66 sano kadib ----------
V["c16-a03"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "flag", "kicker": "Siyaasad · Dr. Maxamuud A. Maxamuud", "title": "Soomaaliya 66 sano kadib: guul mise guuldarro?", "sub": "Rajadii gobannimo-doonka iyo hay'adaha maanta", "note": "Xornimadu waxay ahayd bar-bilow, ee ma ahayn dawladnimo buuxda"},
  {"type": "timeline", "kicker": "66 sano oo isbeddel ah", "title": "Socdaalka dawladnimada", "items": [["1960", "Xornimo iyo midowga labada gobol"], ["1969", "Inqilaabkii milatariga"], ["1991", "Burburka dawladda dhexe"], ["2000", "Jamhuuriyadda Saddexaad, Jabuuti"]]},
  {"type": "cards", "kicker": "Afar marxaladood", "title": "Sidee loo soo maray?", "items": [["ballot", "10 sano: dimuqraadiyad ay qabyaalad hadhaysay"], ["gavel", "21 sano: hantiwadaag milatari iyo keli-talis"], ["warning", "10 sano: dagaal sokeeye"], ["building", "25 sano: dawladnimo maqaarsaar ah"]]},
  {"type": "icons", "kicker": "Midowgii 1960", "title": "Laba gumayste, laba nidaam", "items": [["flag", "Waqooyi: Ingiriis"], ["flag", "Koonfur: Talyaani"], ["gavel", "Qaanuun kala duwan"], ["building", "Maamul iyo adeeg kala duwan"]]},
  {"type": "steps", "kicker": "Kacaankii 1969", "title": "Xoog dushiisa, bolol hoostiisa", "items": [["book", "Qorista af Soomaaliga"], ["building", "Warshado iyo kaabayaal"], ["lock", "Awood ku ururtay tiro yar"], ["cross", "Daacadnimo ayaa beddeshay karti"]]},
  {"type": "cards", "kicker": "Federaalka · 4.5", "title": "Malab iyo murre isku milan", "items": [["document", "Dastuurka oo aan la dhammaystirin"], ["money", "Qaybsiga awoodda, deeqaha iyo khayraadka"], ["ballot", "Nooca doorashada oo lagu muransan yahay"], ["scales", "Maxkamad Dastuuri ah oo maqan"]]},
  {"type": "icons", "kicker": "Dimuqraadiyad maran", "title": "Doorasho keliya ma aha", "items": [["scales", "Maxkamado awood leh"], ["people", "Xisbiyo xooggan"], ["megaphone", "Warbaahin xor ah"], ["document", "Ixtiraamka dastuurka"]]},
  {"type": "compare", "kicker": "Dhaqanka siyaasadeed", "title": "Kursi mise adeeg?", "left": {"label": "Maanta", "icon": "money", "color": "red", "points": ["Tartan xafiis iyo kursi", "Beel iyo taageero shisheeye", "Hay'ad laga macaasho"]}, "right": {"label": "Loo baahan yahay", "icon": "people", "color": "green", "points": ["Mas'uuliyad isbeddel qaran", "Hay'ado bulshada u adeega", "Karti, aqoon iyo xirfad"]}},
  {"type": "hero", "icon": "lightbulb", "kicker": "Gunaanad", "title": "Himilo qaran oo danta guud ka hormarisa", "sub": "Siyaasiyiin, culimo, aqoonyahan, ganacsato, odayaal iyo shacab", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "flag", "kicker": "Politics · Dr. Mahmud A. Mahmud", "title": "Somalia after 66 years: success or failure?", "sub": "The hopes of the independence struggle and today's institutions", "note": "Independence was a starting point, not a finished state"},
  {"type": "timeline", "kicker": "66 years of change", "title": "The journey of the state", "items": [["1960", "Independence and union of north and south"], ["1969", "The military coup"], ["1991", "Collapse of the central state"], ["2000", "Third Republic founded in Djibouti"]]},
  {"type": "cards", "kicker": "Four eras", "title": "How did we get here?", "items": [["ballot", "10 years: democracy shadowed by clan politics"], ["gavel", "21 years: military socialist one-man rule"], ["warning", "10 years: civil war"], ["building", "25 years: a state in name only"]]},
  {"type": "icons", "kicker": "The 1960 union", "title": "Two colonisers, two systems", "items": [["flag", "North: British"], ["flag", "South: Italian"], ["gavel", "Different laws"], ["building", "Different administration and services"]]},
  {"type": "steps", "kicker": "The 1969 revolution", "title": "Strong on top, decaying below", "items": [["book", "Somali language written"], ["building", "Factories and infrastructure"], ["lock", "Power held by a few"], ["cross", "Loyalty replaced competence"]]},
  {"type": "cards", "kicker": "Federalism · 4.5", "title": "Honey mixed with bitterness", "items": [["document", "Constitution still unfinished"], ["money", "Disputes over power, aid and resources"], ["ballot", "No agreed electoral model"], ["scales", "No Constitutional Court"]]},
  {"type": "icons", "kicker": "An empty democracy", "title": "Elections are not enough", "items": [["scales", "Strong courts"], ["people", "Strong political parties"], ["megaphone", "Free media"], ["document", "Respect for the constitution"]]},
  {"type": "compare", "kicker": "Political culture", "title": "Seats or service?", "left": {"label": "Today", "icon": "money", "color": "red", "points": ["A race for office and seats", "Clan and foreign backing", "Institutions used for gain"]}, "right": {"label": "What is needed", "icon": "people", "color": "green", "points": ["Responsibility for national change", "Institutions that serve people", "Competence and skills"]}},
  {"type": "hero", "icon": "lightbulb", "kicker": "Conclusion", "title": "A national vision: the public good first", "sub": "Leaders, scholars, business, elders, citizens", "note": OUT_EN, "outro": True}]},
 0)

# ---------- c16-a04 : Sagaalka qodob ----------
V["c16-a04"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "Taariikh · Dr. Cabduraxman Baadiyow", "title": "Sagaalka qodob ee qaabeeyey bulshada Soomaaliyeed", "sub": "Diin, gumaysi, waddaniyad, dowlad iyo isbeddel", "note": "Marxalad kasta waxay keentay fikrado iyo caqabado cusub"},
  {"type": "dots", "kicker": "Xoogagga taariikhda", "title": "Sagaal isbeddel oo waaweyn", "total": 9, "highlight": 9, "big": "9", "big_label": "xoog oo qaabeeyey aqoonsiga, hoggaaminta iyo siyaasadda Soomaalida"},
  {"type": "cards", "kicker": "1 · Fiditaanka Islaamka", "title": "Culimo, dariiqooyin iyo saldanado", "items": [["book", "Aqoon, qiyam iyo hab-nololeed cusub"], ["people", "Dariiqooyinka Qaadiriyadda iyo Axmadiyadda"], ["building", "Saldanaddii Cadal iyo Ajuuraan"]]},
  {"type": "icons", "kicker": "2 · Gumaysiga", "title": "Dhulka oo shan loo qaybiyey", "items": [["flag", "Ingiriiska"], ["flag", "Faransiiska"], ["flag", "Talyaaniga"], ["flag", "Itoobiya"]]},
  {"type": "timeline", "kicker": "3 – 4 · Waddaniyad iyo dowlad", "title": "Beel ilaa qaran", "items": [["1943", "Aasaaska SYL"], ["1960", "Xornimo iyo Jamhuuriyadda"], ["1991", "Burburka dowladda dhexe"]]},
  {"type": "steps", "kicker": "5 · Dhaqdhaqaaqyada Islaamiga", "title": "Laga soo bilaabo 1960-meeyadii", "items": [["book", "Waxbarasho Islaami ah"], ["check", "Dib-u-habayn akhlaaqeed"], ["scales", "Caddaalad bulsho"], ["school", "Hay'ado diimeed iyo waxbarasho"]]},
  {"type": "compare", "kicker": "6 – 7 · Burburka kadib", "title": "Laba xoog oo bulshada badbaadiyey", "left": {"label": "Qurbo-joogta", "icon": "globe", "color": "blue", "points": ["Xawaalado iyo maalgelin", "Aqoon iyo xirfado cusub", "Dib-u-heshiisiin"]}, "right": {"label": "Bulshada rayidka", "icon": "people", "color": "green", "points": ["Waxbarasho iyo caafimaad", "Gargaar iyo nabadayn", "Difaaca xuquuqda"]}},
  {"type": "cards", "kicker": "8 – 9 · Soomaaliya maanta", "title": "4.5, federaal iyo xagjirnimo", "items": [["ballot", "4.5 (2000): colaad joojiyey, beelaha xoojiyey"], ["building", "Federaal: khilaaf khayraad iyo awood"], ["warning", "Al-Shabaab iyo Daacish"], ["globe", "Faragelin dibadeed iyo musuqmaasuq"]]},
  {"type": "hero", "icon": "lightbulb", "kicker": "Gunaanad", "title": "Casharrada taariikhda ayaa furaha ah", "sub": "Aragti qaran iyo hoggaan karti leh", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "book", "kicker": "History · Dr. Abdurahman Baadiyow", "title": "Nine forces that shaped Somali society", "sub": "Faith, colonialism, nationalism, the state and change", "note": "Each era brought new ideas and new challenges"},
  {"type": "dots", "kicker": "Forces of history", "title": "Nine major shifts", "total": 9, "highlight": 9, "big": "9", "big_label": "forces that shaped Somali identity, leadership and politics"},
  {"type": "cards", "kicker": "1 · The spread of Islam", "title": "Scholars, Sufi orders, sultanates", "items": [["book", "New knowledge, values and way of life"], ["people", "The Qadiriyya and Ahmadiyya orders"], ["building", "The Adal and Ajuran sultanates"]]},
  {"type": "icons", "kicker": "2 · Colonialism", "title": "The land split into five", "items": [["flag", "Britain"], ["flag", "France"], ["flag", "Italy"], ["flag", "Ethiopia"]]},
  {"type": "timeline", "kicker": "3 – 4 · Nationalism and the state", "title": "From clan to nation", "items": [["1943", "Somali Youth League founded"], ["1960", "Independence and the Republic"], ["1991", "Collapse of the central state"]]},
  {"type": "steps", "kicker": "5 · Islamic movements", "title": "From the 1960s onward", "items": [["book", "Islamic education"], ["check", "Moral reform"], ["scales", "Social justice"], ["school", "Religious and school institutions"]]},
  {"type": "compare", "kicker": "6 – 7 · After the collapse", "title": "Two forces that kept society going", "left": {"label": "Diaspora", "icon": "globe", "color": "blue", "points": ["Remittances and investment", "New knowledge and skills", "Reconciliation"]}, "right": {"label": "Civil society", "icon": "people", "color": "green", "points": ["Schools and health care", "Aid and peacebuilding", "Defending rights"]}},
  {"type": "cards", "kicker": "8 – 9 · Somalia today", "title": "4.5, federalism and extremism", "items": [["ballot", "4.5 (2000): ended wars, empowered clans"], ["building", "Federalism: disputes over resources and power"], ["warning", "Al-Shabaab and ISIS"], ["globe", "Foreign interference and corruption"]]},
  {"type": "hero", "icon": "lightbulb", "kicker": "Conclusion", "title": "The lessons of history are the key", "sub": "A national vision and capable leadership", "note": OUT_EN, "outro": True}]},
 1)

# ---------- c16-a05 : Qaadku waa maandooriye ----------
V["c16-a05"] = (
 {"issue": "Cadadka 16-aad · Jul 2026", "scenes": [
  {"type": "hero", "icon": "warning", "kicker": "Bulsho · Dr. Abdinaasir Jaamac", "title": "Qaadku waa maandooriye", "sub": "Cilmiga, mamnuucidda caalamiga iyo shareecada", "note": "Qaybta ugu dambaysa ee taxanaha \"Qaadka iyo Dhibaatooyinkiisa\""},
  {"type": "timeline", "kicker": "Caddeymaha sayniska", "title": "Sidee loo ogaaday?", "items": [["1887", "Flückiger iyo Gerock: Cathine"], ["1965", "WHO: qaybta \"Khat Type\""], ["1974", "Baaritaan UN: Cathinone"]]},
  {"type": "compare", "kicker": "Cathinone", "title": "Qaraabada amphetamine", "left": {"label": "Amphetamine", "icon": "warning", "color": "red", "points": ["Kiciya neerfaha", "Yareeya hurdada iyo daalka", "Kordhiya garaaca wadnaha"]}, "right": {"label": "Cathinone (qaad)", "icon": "warning", "color": "blue", "points": ["Kiimiko ahaan aad ugu dhow", "Isla saamaynta neerfaha", "Dhiig-kar iyo hurdo la'aan"]}},
  {"type": "icons", "kicker": "Saamaynta caafimaad", "title": "Waxa qaadku keeno", "items": [["clock", "Hurdo la'aan"], ["warning", "Walwal iyo niyad-jab"], ["chart", "Dhiig-kar iyo garaac wadne"], ["eye", "Dhalanteed mararka qaar"]]},
  {"type": "cards", "kicker": "Mamnuucidda", "title": "Dalalka mamnuucay", "items": [["globe", "Masar iyo Sacuudi Carabiya"], ["flag", "Sweden (1989), Norway, Denmark"], ["flag", "Canada"], ["gavel", "Maraykanka: walax la kontoroolo"]]},
  {"type": "steps", "kicker": "Maraykanka", "title": "La dagaallanka tahriibinta", "items": [["document", "Hagayaal loo diyaariyey kastamka"], ["eye", "Qabasho: garoonka Dulles"], ["building", "New York, Washington DC, Detroit"]]},
  {"type": "cards", "kicker": "Maqaasidka shareecada", "title": "Daruuriyaadka uu dhaawaco", "big": "6", "big_label": "diinta, nafta, caqliga, nasabka, maalka iyo cirdiga", "items": [["lightbulb", "Caqliga: Cathinone wuxuu saameeyaa go'aan qaadashada"], ["money", "Maalka: lacag caleen ku baxda"]]},
  {"type": "icons", "kicker": "Fatwooyinka", "title": "Golayaasha xaaraanta ku xukumay", "items": [["document", "Guddiga Fatwada Sacuudiga"], ["scales", "Golaha Culimada Waaweyn: Go'aanka 138"], ["people", "Shirweynaha Madiina, 1402 H"], ["book", "Al-Azhar, 2012"]]},
  {"type": "hero", "icon": "check", "kicker": "Gunaanad", "title": "Qaadku ma aha madadaalo bulsho", "sub": "Waa maandooriye leh saamayn caafimaad, dhaqaale iyo bulsho", "note": OUT, "outro": True}]},
 {"issue": "Issue 16 · Jul 2026", "scenes": [
  {"type": "hero", "icon": "warning", "kicker": "Society · Dr. Abdinasir Jama Warsame", "title": "Khat is a drug", "sub": "The science, global bans and Islamic law", "note": "The final part of the series \"Khat and its harms\""},
  {"type": "timeline", "kicker": "The scientific evidence", "title": "How was it discovered?", "items": [["1887", "Flückiger and Gerock: cathine"], ["1965", "WHO: a \"Khat Type\" class"], ["1974", "UN-funded study: cathinone"]]},
  {"type": "compare", "kicker": "Cathinone", "title": "A relative of amphetamine", "left": {"label": "Amphetamine", "icon": "warning", "color": "red", "points": ["Stimulates the nerves", "Reduces sleep and tiredness", "Raises heart rate"]}, "right": {"label": "Cathinone (khat)", "icon": "warning", "color": "blue", "points": ["Chemically very close", "Same effect on the nerves", "Blood pressure, sleeplessness"]}},
  {"type": "icons", "kicker": "Health effects", "title": "What khat causes", "items": [["clock", "Sleeplessness"], ["warning", "Anxiety and depression"], ["chart", "Blood pressure and heart rate"], ["eye", "Sometimes hallucinations"]]},
  {"type": "cards", "kicker": "The bans", "title": "Countries that banned it", "items": [["globe", "Egypt and Saudi Arabia"], ["flag", "Sweden (1989), Norway, Denmark"], ["flag", "Canada"], ["gavel", "USA: a controlled substance"]]},
  {"type": "steps", "kicker": "United States", "title": "Fighting smuggling", "items": [["document", "Guides for customs officers"], ["eye", "Seizures at Dulles airport"], ["building", "New York, Washington DC, Detroit"]]},
  {"type": "cards", "kicker": "Aims of Islamic law", "title": "The essentials it harms", "big": "6", "big_label": "faith, life, mind, lineage, wealth and honour", "items": [["lightbulb", "Mind: cathinone affects decision-making"], ["money", "Wealth: money spent on a leaf"]]},
  {"type": "icons", "kicker": "Fatwas", "title": "Councils that ruled it forbidden", "items": [["document", "Saudi Fatwa Committee"], ["scales", "Council of Senior Scholars: Decision 138"], ["people", "Madinah conference, 1402 AH"], ["book", "Al-Azhar, 2012"]]},
  {"type": "hero", "icon": "check", "kicker": "Conclusion", "title": "Khat is not just a social pastime", "sub": "It is a drug with health, economic and social harm", "note": OUT_EN, "outro": True}]},
 2)

for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
