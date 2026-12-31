import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/xigashada-taariikhda-taariikhdu-ma-aha-warin-keliya"
UB = "https://maragmagazine.so/dawladnimo-iyo-awood-barbar-socota-fahamka-kooxaha-hubaysan"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka17aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"
ISO = "Cadadka 17-aad · Aug 2026"
IEN = "Issue 17 · Aug 2026"

AA_SO = {"initials": "AA", "name": "Abdullahi Abdi (Abdullahi Dhere)", "bio": "Xeeldheere Dhaqaalaha Caafimaadka (Health Economist) iyo falanqeeye siyaasadeed; wuxuu si joogto ah u falanqeeyaa dawlad-dhiska, siyaasadda arrimaha dibadda iyo asalka khilaafaadka Soomaaliya."}
AA_EN = {"initials": "AA", "name": "Abdullahi Abdi (Abdullahi Dhere)", "bio": "Health economist and political analyst who writes regularly on state-building, foreign policy and the roots of Somalia's conflicts, linking economics, scientific evidence and public policy."}
AB_SO = {"initials": "CM", "name": "Cabdulaahi Faarax Mire", "bio": "Aqoonyahan muddo dheer ka soo shaqeeyay arrimaha waxbarashada, xubin hore oo ka tirsanaa TPEC, haddana ah xildhibaan ka tirsan Baarlamaanka 11-aad ee JFS."}
AB_EN = {"initials": "AM", "name": "Abdullahi Farah Mire (Cabdulaahi Faarax Mire)", "bio": "Long-time education specialist, former member of TPEC, and now a member of the 11th Parliament of the Federal Republic of Somalia."}

# ======================= ARTICLE A : SOMALI =======================
fa = {"issue": ISO, "short": "Taariikh · Abdullahi Dhere", "url": UA, "pages": [
 {"kicker": "Taariikh · Qormo",
  "title": "Taariikhdu ma aha warin keliya: sidee loo xigtaa?",
  "blocks": [
   {"stats": [["2", "waji oo taariikhdu leedahay: mid muuqda iyo mid dahsoon (Ibnu Khalduun)"], ["1856", "buugga Burton ee First Footsteps in East Africa"], ["1880", "cilmigu wuxuu xaqiijiyey xiriirka kaneecada iyo duumada"]]},
   {"card": ["Dhibaatada qoraagu tilmaamay", "Dad badan oo Soomaaliyeed waxay ka warramaan dhacdooyinka taariikhda, laakiin warintaasu waxay ku ekaataa tilmaamid (descriptive). Ma jirto falanqayn ka jawaabta su'aalaha aasaasiga ah, duruufihii iyo jawigii ku xeernaa dhacdooyinkuna (historical context) way ka maqan yihiin."], "n": "1"},
   {"h2": "Warin iyo falanqayn: farqiga"},
   {"vs": {"left": {"label": "Warin keliya", "color": "red", "points": ["Maxaa dhacay? oo keliya", "Duruufihii iyo jawigii oo maqan", "Meelo laga aamusay, meelo la buunbuuniyey", "Dano, aragtiyo iyo ujeeddooyin siyaasadeed"]},
           "right": {"label": "Taariikh dhab ah", "color": "green", "points": ["Maxaa dhacay, maxaase sababay?", "Falanqayn iyo sababayn (attribution)", "Xaqiiqooyin + fasiraadda maskaxda aadanaha", "Xog la miisaamay oo dheellitiran"]}}},
   {"chips": ["Xakamaynta iyo qaabaynta taariikhda", "Aamusin ula kac ah", "Buunbuunin xad-dhaaf ah"]},
   {"note": "Taariikhdu ma aha ururin dhacdooyin; waa isku-dar xaqiiqooyinka dhacay iyo fasiraadda aadanaha."}],
  "caption": "📜 Taariikhdu ma aha warin keliya! Abdullahi Abdi (Abdullahi Dhere) wuxuu qormadiisa \"Xigashada Taariikhda\" ku sheegayaa in dad badan oo Soomaaliyeed ay dhacdooyinka taariikhda u sheegaan si tilmaamid ah (descriptive), iyagoo aan ka jawaabin su'aalaha aasaasiga ah: maxaa dhacay, maxaase sababay?\n\nQoraagu wuxuu leeyahay taariikhda noocaas ah waxaa ka maqan duruufihii iyo jawigii ku xeernaa dhacdooyinka. Meelaha qaar si ula kac ah ayaa looga aamusaa, meelo kalena waa la buunbuuniyaa, inta badanna waxaa ka dambeeya dano iyo ujeeddooyin siyaasadeed.\n\nSidaas darteed, taariikhdu ma aha ururin dhacdooyin oo keliya; waa isku-dar u dhexeeya xaqiiqooyinka dhacay iyo fasiraadda maskaxda aadanaha." + SO_END},
 {"kicker": "Fasiraadda iyo ilaha",
  "title": "Ibnu Khalduun, Burton iyo akhriska naqdinta leh",
  "blocks": [
   {"vs": {"left": {"label": "Wajiga muuqda", "color": "blue", "points": ["Diiwaannada dhacdooyinkii hore", "Raadadka dawladihii jiray", "Quruumihii soo maray", "Magacyadii caan baxay"]},
           "right": {"label": "Wajiga dahsoon", "color": "navy", "points": ["Asbaabihii dhabta ahaa", "Sida wax u dhaceen oo isu beddeleen", "Falgalka lakabyada bulshada", "Faragelinta shisheeyaha iyo kala-qaybsanaanta"]}}},
   {"h2": "Afar digniin oo taariikhyahannadu bixiyaan"},
   {"cards": [["Presentism", "Ha lagu akhriyin taariikhda duruufaha iyo waaqica maanta; waxay dhalisaa eex qalloocisa fahamka."], ["Buunbuunin iyo aamusin", "Dhacdooyin la weyneeyo iyo kuwo laga aamuso sababo dano siyaasadeed ama kooxeed."], ["Isbarbardhig aan hab lahayn", "Waqti, deegaan iyo dhaqan kala duwan oo la isbarbardhigo iyadoo aan la raacin hab-raac cilmiyeed."], ["Ilaha gumaysiga", "Dalmareenno iyo saraakiil gumaysi oo wax ku qiimeeyey cabbirrada dhaqankooda iyo danahooda."]]},
   {"timeline": [["1856", "Burton: \"khuraafaad\"", "Soomaalidu waxay aaminsanaayeen in qaniinyada kaneecadu keento xummad halis ah; Burton wuxuu u arkay isku-beegmid."], ["1880", "Cilmiga caafimaadka", "Cilmi-baaris ayaa xaqiijisay in duumadu ka dhasho qaniinyada kaneecada Anopheles.", True]]}],
  "caption": "🔍 Ibnu Khalduun wuxuu xusay in taariikhdu leedahay laba waji: mid muuqda (diiwaannada, dawladihii iyo magacyadii caan baxay) iyo mid dahsoon (asbaabihii dhabta ahaa, falgalka bulshada iyo faragelinta shisheeyaha). Qoraagu wuxuu leeyahay khatarta ugu weyni waa leexinta fasiraadda, maadaama ay qaabayso xusuusta iyo aqoonsiga bulshada.\n\nWuxuu ka digayaa presentism, buunbuunin iyo aamusin, iyo isbarbardhig aan hab-raac cilmiyeed lahayn. Qoraallada dalmareennada iyo saraakiisha gumaysiga (Imperial historiography) waa in loo akhriyo indho naqdin leh, laguna barbar dhigo taariikh-qorista gumaysi-ka-dib.\n\nTusaale: 1856 Burton wuxuu \"khuraafaad\" ku tilmaamay aqoonta Soomaalida ee kaneecada iyo xummadda; 1880 cilmigu wuxuu xaqiijiyey in duumada ay keento kaneecada Anopheles." + SO_END},
 {"kicker": "Xusuusta iyo masuuliyadda",
  "title": "Taariikhda xanuunka leh: sidee loola dhaqmaa?",
  "blocks": [
   {"table": {"head": ["Bulshada", "Dhacdada", "Habka loola dhaqmay"], "colors": ["navy", "red", "green"], "rows": [
     ["Spain", "Dagaalkii sokeeye (1936–1939) iyo xukunkii Franco (1939–1975)", "Hilmaanka Taariikhda (Pact of Forgetting): murannadii hore dib looma furin"],
     ["Northern Ireland", "Colaad bulsho oo dheer", "Looguma yeero dagaal sokeeye; waxaa la yiraahdaa The Troubles"],
     ["Bulshooyin kale", "Dhaawacyo iyo raadad xanuun badan", "Kayd (archives) ayaa lagu hayaa, manhajka lagama dhigo"]]}},
   {"note": "Ujeeddadu waa in laga fogaado in dhaawacyadii hore dib u kiciyaan kala-qaybsanaan iyo colaado cusub."},
   {"h2": "Masuuliyadda qofka xiganaya taariikhda"},
   {"chips": ["Ka madax-bannaanow dagaalladii shalay", "Ka fogow dib-u-qorista taariikhda", "Bogsiinta bulshada", "Dib-u-heshiisiin", "Mustaqbal dan-wadaag ah", "Duruus iyo cibro"]},
   {"questions": ["Taariikhda Soomaaliyeed ee aan maanta xiganno, ma waxay bogsiisaa bulshada mise waxay dib u furtaa nabarradii?"]},
   {"author": AA_SO}],
  "caption": "🕊️ Bulshooyinka qaar si taxaddar leh ayay ula dhaqmaan taariikhda xanuunka leh: way kaydiyaan, balse manhajka kuma daraan. Spain, kaddib dagaalkii sokeeye (1936–1939) iyo xukunkii Franco (1939–1975), waxaa la isla qaatay \"Hilmaanka Taariikhda\" (Pact of Forgetting) si loogu gudbo dimuqraadiyad nabad ah.\n\nNorthern Ireland, colaaddii waxaa loogu yeeraa \"The Troubles\" halkii dagaal sokeeye, si looga fogaado eray-bixin sii hurisa kala qaybsanaanta.\n\nAbdullahi Dhere wuxuu ku gunaanadayaa in qofka xiganaya taariikhda uu ka madax-bannaanaado dagaalladii shalay, ka fogaado dib-u-qorista taariikhda, uuna hiigsado bogsiin, dib-u-heshiisiin iyo mustaqbal dan-wadaag ah." + SO_END}]}

# ======================= ARTICLE A : ENGLISH =======================
xa = {"issue": IEN, "short": "History · Abdullahi Dhere", "url": UA, "pages": [
 {"kicker": "History · Essay",
  "title": "History is more than storytelling: how should we cite it?",
  "blocks": [
   {"stats": [["2", "faces of history: the visible and the hidden (Ibn Khaldun)"], ["1856", "Burton's book First Footsteps in East Africa"], ["1880", "science confirmed the mosquito–malaria link"]]},
   {"card": ["The problem the author sees", "Many Somalis recount events from their history, but the telling stays descriptive. It rarely answers history's basic questions, and the circumstances and atmosphere around the events (historical context) are missing."], "n": "1"},
   {"h2": "Narration vs analysis"},
   {"vs": {"left": {"label": "Narration only", "color": "red", "points": ["Only 'what happened?'", "Context and conditions missing", "Some parts silenced, others inflated", "Driven by interests and political aims"]},
           "right": {"label": "Real history", "color": "green", "points": ["What happened, and why?", "Analysis and attribution", "Facts plus human interpretation", "Weighed, balanced evidence"]}}},
   {"chips": ["Blocking and shaping history", "Deliberate silence", "Excessive exaggeration"]},
   {"note": "History is not a pile of events; it combines what happened with how the human mind interprets it."}],
  "caption": "Many Somalis retell history descriptively, never asking why events happened or in what context, says Abdullahi Dhere. Some parts are silenced, others inflated. History is facts plus interpretation." + EN_END},
 {"kicker": "Interpretation and sources",
  "title": "Ibn Khaldun, Burton and reading sources critically",
  "blocks": [
   {"vs": {"left": {"label": "The visible face", "color": "blue", "points": ["Records of past events", "Traces of former states", "Nations that came and went", "Famous names of the era"]},
           "right": {"label": "The hidden face", "color": "navy", "points": ["The real causes", "How things happened and changed", "Interplay of social layers", "Foreign meddling and internal division"]}}},
   {"h2": "Four warnings from historians"},
   {"cards": [["Presentism", "Don't read the past through today's conditions; it breeds bias that warps understanding."], ["Inflating and silencing", "Some events magnified, others ignored, for political or group interests."], ["Comparison without method", "Comparing different eras, places and cultures without comparative-history methodology."], ["Colonial sources", "Travellers and colonial officers judged by their own culture's standards and their states' interests."]]},
   {"timeline": [["1856", "Burton: \"superstition\"", "Somalis believed mosquito bites caused dangerous fever; Burton dismissed it as coincidence."], ["1880", "Medical science", "Research confirmed that malaria comes from the bite of the Anopheles mosquito.", True]]}],
  "caption": "Ibn Khaldun saw two faces of history: the visible record and the hidden causes. Burton (1856) called Somali knowledge of mosquito-borne fever superstition; science proved it in 1880. Read sources critically." + EN_END},
 {"kicker": "Memory and responsibility",
  "title": "Painful history: how do societies handle it?",
  "blocks": [
   {"table": {"head": ["Society", "Event", "How it was handled"], "colors": ["navy", "red", "green"], "rows": [
     ["Spain", "Civil war (1936–1939) and Franco's rule (1939–1975)", "The Pact of Forgetting: old disputes were not reopened"],
     ["Northern Ireland", "A long communal conflict", "Not called a civil war but 'The Troubles'"],
     ["Other societies", "Painful wounds and scars", "Kept in archives, left out of the curriculum"]]}},
   {"h2": "The responsibility of whoever cites history"},
   {"chips": ["Stay independent of yesterday's wars", "Avoid rewriting history", "Heal society", "Reconciliation", "A shared future", "Lessons for planning"]},
   {"card": ["Colonial sources: critique, don't discard", "The point is not to reject them entirely, but to read them critically and compare them with other sources and with postcolonial historiography."], "n": "2"},
   {"questions": ["When we cite Somali history today, does it heal society or reopen old wounds?"]},
   {"author": AA_EN}],
  "caption": "Spain chose a 'Pact of Forgetting' after Franco; Northern Ireland speaks of 'The Troubles'. Whoever cites history, says Abdullahi Dhere, must stay free of yesterday's wars and aim at healing." + EN_END}]}

# ======================= ARTICLE B : SOMALI =======================
fb = {"issue": ISO, "short": "Siyaasad · Cabdulaahi F. Mire", "url": UB, "pages": [
 {"kicker": "Siyaasad · Dowlad-dhis",
  "title": "Dawladnimo iyo awood barbar socota: fahamka kooxaha hubaysan",
  "blocks": [
   {"stats": [["6", "nooc oo awood ah oo Soomaaliya ka dhex jira, kana tartama amniga iyo siyaasadda"], ["3", "astaamood ee kooxaha hubaysan ee isku-dhafan (Hybrid Actors)"], ["1", "xal: dawladnimo sharci ku dhisan oo awood kasta hoos timaaddo"]]},
   {"h2": "Awoodaha is barbar socda"},
   {"chips": ["Dowladda Federaalka", "Dowlad-goboleedyada", "Kooxaha hubaysan", "Maleeshiyaadka beelaha", "Ganacsatada", "Shabakadaha siyaasadeed (deegaan, dhaqaale, qabiil)"]},
   {"card": ["Mushkiladda dhabta ah", "Dhibaatadu ma aha oo keliya daciifnimada hay'adaha dowladda. Waxa muhiim ah in la fahmo sida awooddu u baahsan tahay, u kala qaybsan tahay, iyo sida kooxuhu ugu tartamaan ama ula falgalaan dowladda."], "n": "1"},
   {"vs": {"left": {"label": "Mar la shaqeeya dowladda", "color": "green", "points": ["Buuxiya meelaha dowladdu ka gaabiso", "Amniga iyo xasilloonida deegaanka", "La shaqeeya hay'adaha dowliga ah"]},
           "right": {"label": "Mar la tartama", "color": "red", "points": ["Ilaashada madax-bannaanidooda", "Aan u hoggaansamin sarreynta sharciga", "Loollan awood iyo isla-xisaabtan la'aan"]}}},
   {"note": "Kooxahan si buuxda kama soo horjeedaan dowladnimada, misena si buuxda ugama hoggaansamaan."}],
  "caption": "⚖️ Soomaaliya waxaa ka jira awoodo badan oo is barbar socda: Dowladda Federaalka, dowlad-goboleedyada, kooxaha hubaysan, maleeshiyaadka beelaha, ganacsatada iyo shabakado siyaasadeed oo ku dhisan dano deegaan, dhaqaale iyo qabiil.\n\nCabdulaahi Faarax Mire wuxuu leeyahay mushkiladdu ma aha daciifnimada hay'adaha oo keliya; waa sida awooddu u kala daadsan tahay. Maqaalku wuxuu diiradda saarayaa kooxaha hubaysan ee aan si buuxda uga soo horjeedin dowladnimada, laakiin aan si buuxda ugu hoggaansamin sharciga.\n\nKooxahaasi mar way la shaqeeyaan dowladda oo waxay buuxiyaan meelaha ay ka gaabiso, sida amniga; mar kalena way la tartamaan, taas oo dhalisa loollan awoodeed, isla-xisaabtan la'aan iyo ku-takri-fal." + SO_END},
 {"kicker": "Fikradda Hybrid Actors",
  "title": "Jilayaasha isku-dhafan: maxay yihiin, xaggeese ka yimaadaan?",
  "blocks": [
   {"card": ["Buugga Hybrid Actors", "Buuggu wuxuu leeyahay kooxaha hubaysan laguma qeexi karo \"kooxo aan dawli ahayn\" oo keliya; qaar badan waxay gutaan shaqooyin dawli ah."], "n": "2"},
   {"h2": "Saddexda astaamood"},
   {"cards": [["Taageerayaal daacad ah", "Saldhig bulsho oo u daacad ah kooxda."], ["Xiriir adag", "Xiriir la leh dawladda ama maamullada ay heshiiska yihiin."], ["Dano siyaasadeed", "Aragti ama ajende siyaasadeed oo ay difaacaan."], ["Saddex garab", "Garab hubaysan, siyaasadeed iyo bulsho oo isku xiran."]]},
   {"timeline": [["1", "Dawladdu way gaabisaa", "Adeegga, amniga iyo garsoorka oo la waayo."], ["2", "Kooxdu way buuxisaa", "Waxay dhistaa taageero bulsho, awood dhaqaale iyo matelaad siyaasadeed."], ["3", "Hubka oo la siyaasadeeyo", "Qoriga oo noqda ajende siyaasadeed; awood barbar socota dawladda.", True]]},
   {"quote": "Dagaalka dhabta ahi ma aha mid ciidan oo keliya; waa cidda leh awoodda sharciyadeed ee xukunka.", "who": "Fikradda qoraaga (soo koobid)"}],
  "caption": "📘 Qoraagu wuxuu ku tiirsan yahay buugga \"Hybrid Actors: Armed Groups and State Fragmentation in the Middle East\". Buuggu wuxuu leeyahay kooxaha hubaysan qaarkood ma aha \"kooxo aan dawli ahayn\" oo keliya; waxay gutaan shaqooyin dawli ah, mar way la shaqeeyaan dawladda, marna way la tartamaan.\n\nKooxahaasi waxay ka soo baxaan meelaha ay dawladdu ka gaabiso adeegga, amniga iyo garsoorka. Saddexda astaamood ee ay leeyihiin waa: taageerayaal daacad ah, xiriir adag oo ay la leeyihiin dawladda ama maamullada ay heshiiska yihiin, iyo dano siyaasadeed oo ay difaacaan.\n\nMarka Soomaaliya lagu dabaqo, hay'adaha rasmigu way jiraan, laakiin awoodda fulinta, amniga iyo adeegyadu way kala firdheen. Dagaalka dhabta ahi waa kan ku saabsan cidda leh awoodda sharciyadeed ee xukunka." + SO_END},
 {"kicker": "Khatarta iyo xalka",
  "title": "Siyaasaynta hubka: khatarta iyo xalka waara",
  "blocks": [
   {"table": {"head": ["Isha hubka", "Sida ay u dhalato", "Khatarta"], "colors": ["navy", "blue", "red"], "rows": [
     ["Dagaalka argagixisada", "Ciidamo laga dhaxlay dagaalka lagula jiro argagixisada", "Ciidan xambaarsan ajende siyaasadeed"],
     ["Madax xilka ka degta", "Haraadiga hubka ee reerahooda lagu hubeeyo", "Cudud qabiil oo la siyaasadeeyo"],
     ["Colaadaha dalka", "Hub ka dhasha colaadaha kala duwan", "Khal-khal amni iyo dagaal sokeeye"]]}},
   {"card": ["Casharka Suudaan", "Ciidamada Dacmi Sariic (RSF) waxay yeesheen taageero bulsho iyo dhaqaale, kaddibna ajende siyaasadeed oo ay la tartameen dawladda dhexe. Natiijadu waxay noqotay dagaal sokeeye, qax, khasaare nafeed iyo burbur dhaqaale."], "n": "3"},
   {"h2": "Xalka: dawladnimo la saadaalin karo"},
   {"chips": ["Dhowridda heshiisyada bulshada", "Hab-dhaqan siyaasadeed la saadaalin karo", "Doorashooyin waqtigooda ku dhaca", "Awood loo adeegsado si sharci ah", "Caddaalad loo dhan yahay"]},
   {"note": "Dagaal keliya ama heshiis lagu qaboojiyo midna xal waara ma keeni karo."},
   {"author": AB_SO}],
  "caption": "🛑 Hubka beeluhu haystaan waa xaqiiqo Soomaaliya muddo dheer la nooleyd, waxaana lagu maareeyaa heshiisyo iyo xeer. Khatartu waxay timaaddaa marka hubka la siyaasadeeyo: ciidamo laga dhaxlay dagaalka argagixisada, hub ay reerahooda ku hubeeyaan madax xilka ka degta, iyo hub ka dhasha colaadaha.\n\nQoraagu wuxuu tusaale u soo qaatay Suudaan: ciidamada Dacmi Sariic waxay yeesheen taageero bulsho iyo dhaqaale, kaddibna ajende siyaasadeed, taas oo keentay dagaal sokeeye, qax iyo burbur.\n\nXalku ma aha dagaal keliya ama heshiis lagu qaboojiyo; waa dawladnimo dhowrta heshiisyada bulshada, la saadaalin karo, doorashooyinka waqtigooda qabta, awoodda si sharci ah u adeegsata, caddaaladna loo dhan yahay." + SO_END}]}

# ======================= ARTICLE B : ENGLISH =======================
xb = {"issue": IEN, "short": "Politics · Abdullahi F. Mire", "url": UB, "pages": [
 {"kicker": "Politics · State-building",
  "title": "Statehood and parallel power: understanding armed groups",
  "blocks": [
   {"stats": [["6", "kinds of power operating side by side in Somalia, shaping security and politics"], ["3", "traits of hybrid armed groups (Hybrid Actors)"], ["1", "answer: a state of law to which all power is subject"]]},
   {"h2": "Powers running in parallel"},
   {"chips": ["Federal Government", "Federal member states", "Armed groups", "Clan militias", "Business people", "Political networks (local, economic, clan)"]},
   {"card": ["The real problem", "It is not only weak state institutions. What matters is how power is spread out and divided, and how groups compete or interact with the state."], "n": "1"},
   {"vs": {"left": {"label": "Sometimes working with the state", "color": "green", "points": ["Filling gaps the state leaves", "Local security and stability", "Cooperating with state bodies"]},
           "right": {"label": "Sometimes competing", "color": "red", "points": ["Guarding their autonomy", "Not bound by the rule of law", "Power rivalry, no accountability"]}}},
   {"note": "These groups neither fully oppose statehood nor fully submit to it."}],
  "caption": "Somalia's governments share the stage with armed groups, clan militias, business and political networks. Abdullahi Farah Mire looks at armed groups that sometimes work with the state, sometimes rival it." + EN_END},
 {"kicker": "The Hybrid Actors idea",
  "title": "Hybrid actors: what are they and where do they come from?",
  "blocks": [
   {"card": ["The book Hybrid Actors", "The book argues that armed groups can't be defined simply as \"non-state\": many perform state functions and draw on state power when allied, without being fully bound by its rules."], "n": "2"},
   {"h2": "Three defining traits"},
   {"cards": [["Loyal supporters", "A social base that is loyal to the group."], ["Strong ties", "Close links with the state or the administrations they are allied with."], ["Political interests", "A political view or agenda that they defend."], ["Three wings", "Armed, political and social wings, all linked together."]]},
   {"timeline": [["1", "The state falls short", "Services, security and justice are not delivered."], ["2", "The group fills the gap", "It builds social support, economic power and political representation."], ["3", "Arms are politicised", "The gun becomes a political agenda: a power parallel to the state.", True]]},
   {"quote": "The real war is not only military; it is about who holds the legal authority to rule.", "who": "The author's view (paraphrased)"}],
  "caption": "Drawing on the book Hybrid Actors, the author shows how armed groups grow where the state fails, building loyal supporters, state ties and a political agenda. The real fight: who may legally rule." + EN_END},
 {"kicker": "The danger and the cure",
  "title": "Politicised weapons: the risk and a lasting solution",
  "blocks": [
   {"table": {"head": ["Source of arms", "How it arises", "The risk"], "colors": ["navy", "blue", "red"], "rows": [
     ["Counter-terror war", "Forces inherited from the war on terrorism", "Troops carrying a political agenda"],
     ["Departing leaders", "Leftover weapons used to arm their clans", "Clan force turned political"],
     ["Domestic conflicts", "Arms produced by the country's many conflicts", "Insecurity and civil war"]]}},
   {"card": ["The lesson of Sudan", "The Rapid Support Forces (RSF) built social and economic backing, then a political agenda that rivalled the central government. The result was civil war, displacement, loss of life and economic ruin."], "n": "3"},
   {"h2": "The cure: a predictable state"},
   {"chips": ["Honour social agreements", "Predictable political conduct", "Elections held on time", "Power used within the law", "Justice for everyone"]},
   {"note": "Neither war alone nor a deal that merely cools things down brings a lasting solution."},
   {"author": AB_EN}],
  "caption": "Arms from the war on terror, departing leaders and local conflicts can turn political, as Sudan's RSF did. The fix: a state of law that honours social pacts, holds elections on time and delivers justice." + EN_END}]}

for path, cfg in [("fb-big/a", fa), ("x-big/a", xa), ("fb-big/b", fb), ("x-big/b", xb)]:
    os.makedirs(f"{D}/{path}", exist_ok=True)
    json.dump(cfg, open(f"{D}/{path}/big.json", "w"), ensure_ascii=False, indent=1)
for c in (xa, xb):
    for p in c["pages"]: print(len(p["caption"]))
