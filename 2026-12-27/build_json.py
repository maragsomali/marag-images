import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/cibaado-badan-akhlaaq-yar-maxaa-innaga-qaldan"
UB = "https://maragmagazine.so/qurxinta-magaaloyinka-mise-qurxinta-nolosha-banii-aadamka"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka18aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"
AA_SO = {"initials": "CB", "name": "Dr. Cabduraxman Baadiyow", "bio": "Aqoonyahan Soomaaliyeed, bare jaamacadeed iyo cilmi-baare ku takhasusay siyaasadda, taariikhda Islaamka iyo dowlad-dhiska; qoraa buugaag iyo maqaallo cilmiyeed badan."}
AA_EN = {"initials": "CB", "name": "Dr. Abdurahman Baadiyow", "bio": "Somali scholar, university lecturer and researcher in politics, Islamic history and state-building; author of many books and academic papers."}
AB_SO = {"initials": "CS", "name": "Cabdinur C. Soofe", "bio": "Qoraa, cilmi-baare iyo bare sare oo la soo shaqeeyey hay'adaha dowladda, maamulayna waxbarashada sare; wuxuu ka qoraa bulshada, waxbarashada, caafimaadka iyo maamul wanaagga."}
AB_EN = {"initials": "CS", "name": "Cabdinur C. Soofe", "bio": "Writer, researcher and senior lecturer who has worked with government bodies and led higher education; he writes on society, education, health and good governance."}

# ======================= A: Somali =======================
fa = {"issue": "Caddadka 18aad · Sept 2026", "short": "Bulsho · Dr. Baadiyow", "url": UA, "pages": [
 {"kicker": "Bulsho · Diinta iyo dhaqanka",
  "title": "Cibaado badan, akhlaaq yar: maxaa innaga qaldan?",
  "blocks": [
   {"stats": [["30+", "sano oo burbur, colaad iyo dawlad-darro ah"], ["Kumanaan", "Soomaali ah oo sannad walba u ambabaxa Xajka iyo Cumrada"], ["Malaayiin", "qof oo ku nool gargaar bani'aadamnimo"]]},
   {"card": ["Su'aasha culus", "Sidee bulsho si qoto dheer diinteeda ugu dhegan ay in ka badan soddon sano ugu jiri kartaa burbur, kala-qaybsanaan, saboolnimo iyo maamul-xumo? Hoggaamiyeyaashu marar badan waxay soo celiyeen dhaqankii horseeday burburka dawladda."], "n": "?"},
   {"h2": "Waxa muuqda iyo waxa ka dhalanaya"},
   {"vs": {"left": {"label": "Muuqaalka diinta", "color": "green", "points": ["Masaajid buuxa, safaf dheer", "Soonka Ramadaanka iyo salaadaha", "Xijaab si weyn loo ilaaliyo", "Xaj iyo Cumro sannad kasta"]},
           "right": {"label": "Xaaladda qaranka", "color": "red", "points": ["Heshiis la'aan iyo colaad", "Musuqmaasuq iyo dan gaar ah", "Saboolnimo iyo gargaar", "Dawlad aan shaqaynayn"]}}},
   {"chips": ["Dhul ballaaran iyo bad hodan ah", "Xoolo badan iyo khayraad dabiici ah", "Dad badan iyo goob istiraatiiji ah"]},
   {"note": "Haddana marar badan nafteenna si ku filan uma quudin karno."},
   {"questions": ["Ma cibaado yar baa dhibka?", "Mise cibaadada ayaan u fahannay dhammaad, halkii ay waddo ahaan lahayd?"]}],
  "caption": "🕌 Cibaado badan, akhlaaq yar: maxaa innaga qaldan? Dr. Cabduraxman Baadiyow wuxuu maqaalkan ku weydiinayaa su'aal culus: sidee bulsho diinteeda si qoto dheer ugu dhegan ay in ka badan 30 sano ugu jiri kartaa burbur, colaad iyo dawlad-darro?\n\nMasaajiddu way buuxaan, Ramadaanka waa la soomaa, kumanaan qofna sannad walba waxay u ambabaxaan Xajka iyo Cumrada. Haddana heshiis, caddaalad iyo dawlad shaqaynaysa lama gaarin, malaayiin qofna waxay ku nool yihiin gargaar, iyadoo dalku leeyahay dhul ballaaran, bad hodan ah iyo khayraad badan.\n\nQoraagu wuxuu isweydiinayaa: ma cibaado yar baa dhibka, mise waxaan cibaadada u fahannay dhammaad halkii ay ahayd waddo lagu dhiso qof iyo bulsho wanaagsan?" + SO_END},
 {"kicker": "Islaamka · Iimaan, cibaado iyo akhlaaq",
  "title": "Cibaadadu waa tababar nafeed, ma aha dhammaad",
  "blocks": [
   {"cards": [
     ["Salaadda", "Waa inay qofka ka reebto xumaanta iyo dulmiga."],
     ["Soonka", "Waa inuu dhaliyo is-xakamayn iyo taqwo."],
     ["Sakada", "Waa inay dhaliso naxariis iyo garasho bulsheed."],
     ["Xajka", "Waa inuu xoojiyo walaaltinimo, sinnaan iyo isu-dulqaad."]]},
   {"quote": "Cibaado aan akhlaaq dhalin waa sida caano la ruxay oo aan subag laga helin.", "who": "Tusaalaha qoraaga (soo koobid)"},
   {"vs": {"left": {"label": "Sida aan u cabbirno", "color": "navy", "points": ["Inta jeer ee aan tukanno", "Inta aan soomno", "Inta Xaj iyo Cumro aan tagno"]},
           "right": {"label": "Sida loo cabbiri lahaa", "color": "blue", "points": ["Ma daacad baan nahay?", "Ma caddaalad baan leenahay?", "Ma nala aamini karaa?"]}}},
   {"chips": ["Qur'aan 68:4: Nabiga waxaa lagu ammaanay akhlaaqdiisa weyn", "Qur'aan 3:110: ummadda khayrka ah waxay amartaa wanaagga, xumaantana way reebtaa"]},
   {"card": ["Diinta mise innaga?", "Kan masaajidka kula safan ayaa berri xaqaaga qaadan kara. Qoraaga: dhibku ma aha Islaamka, waa farqiga u dhexeeya waxa aan rumaysannahay iyo waxa aan ku dhaqanno."], "n": "!"}],
  "caption": "📿 Islaamku wuxuu ku dhisan yahay iimaan, cibaado iyo akhlaaq. Dr. Baadiyow wuxuu xusuusinayaa in cibaado kastaa tahay tababar nafeed: salaaddu waa inay xumaanta ka reebto, soonku is-xakamayn, sakadu naxariis, Xajkuna walaaltinimo iyo sinnaan.\n\nCibaado aan akhlaaq dhalin waxay la mid tahay caano la ruxay oo aan subag laga helin. Nabiga waxaa Qur'aanku ku ammaanay akhlaaqdiisa weyn, haddana badanaa diinnimadeenna waxaan ku cabbirnaa inta aan tukanno ama Xajinno, halkii aan isweydiin lahayn: ma daacad baan nahay, ma caddaalad baan leenahay?\n\nQoraagu wuxuu leeyahay: dhibku ma aha Islaamka, waa farqiga u dhexeeya waxa aan rumaysannahay iyo waxa aan ku dhaqanno." + SO_END},
 {"kicker": "Hoggaanka · Gunaanad",
  "title": "Hoggaan iimaanka u beddela ficil iyo dawlad",
  "blocks": [
   {"table": {"head": ["Arrinta", "Kuma filna", "Waxa loo baahan yahay"], "colors": ["navy", "red", "green"], "rows": [
     ["Dadka", "Dad badan oo cibaadaysta", "Hoggaamiyeyaal akhlaaq leh"],
     ["Hay'adaha", "Hay'ado badan", "Hoggaan si caddaalad ah u shaqaysiiya"],
     ["Heshiisiinta", "Shirar dib-u-heshiisiin", "Hoggaan abuura cafis, caddaalad iyo kalsooni"],
     ["Khayraadka", "Khayraad dabiici ah", "Hoggaan u beddela horumar danta guud"]]}},
   {"h2": "Silsiladda hoggaanka dhabta ah"},
   {"chips": ["Iimaan → akhlaaq", "Akhlaaq → ficil iyo daacadnimo", "Ficil → hay'ado", "Hay'ado → dawlad shaqaynaysa"]},
   {"note": "Kursigu waa masuuliyad, awooddu waa amaano, hantida dadkuna waa xuquuq aan la taaban karin."},
   {"questions": ["Islaamku ma ina beddelay?", "Cibaadadeennu ma inoo horseedaysaa badbaado adduun iyo aakhiro?"]},
   {"author": AA_SO}],
  "caption": "🧭 Hoggaanka ayaa ah xiriirka naga maqan. Dr. Baadiyow wuxuu leeyahay Soomaaliya kuma filna dad badan oo cibaadaysta, hay'ado badan ama shirar dib-u-heshiisiin; waxay u baahan tahay hoggaamiyeyaal akhlaaq leh oo iimaanka u beddela akhlaaq, akhlaaqda ficil, ficilka hay'ado, hay'adahana dawlad shaqaynaysa.\n\nWuxuu ku baaqayaa in mudnaanta koowaad la siiyo raadinta hoggaan heer sare ah: kursigu waa masuuliyad, awooddu waa amaano, caddaaladduna waa waajib aan laga gorgortamin.\n\nGunaanad: su'aashu ma aha \"Ma Muslimiin baan nahay?\" ee waa \"Islaamku ma ina beddelay?\" Isbeddelku waxaa laga yaabaa inuu ka bilaabmo qalbiga qofka iyo akhlaaqda hoggaamiyaha, ee uusan ka bilaabman shir ama doorasho kale." + SO_END}]}

# ======================= A: English =======================
xa = {"issue": "Issue 18 · Sept 2026", "short": "Society · Dr. Baadiyow", "url": UA, "pages": [
 {"kicker": "Society · Faith and conduct",
  "title": "Much worship, little character: what is wrong with us?",
  "blocks": [
   {"stats": [["30+", "years of collapse, conflict and statelessness"], ["Thousands", "of Somalis travel for Hajj and Umrah every year"], ["Millions", "of people living on humanitarian aid"]]},
   {"card": ["The hard question", "How can a society so deeply attached to its faith spend more than thirty years in collapse, division, poverty and misrule? Somali leaders have repeatedly revived the very political habits that brought the state down."], "n": "?"},
   {"h2": "What we see, and what it produces"},
   {"vs": {"left": {"label": "Visible faith", "color": "green", "points": ["Full mosques, long prayer rows", "Ramadan fasting and daily prayers", "The hijab widely observed", "Hajj and Umrah every year"]},
           "right": {"label": "The state of the nation", "color": "red", "points": ["No agreement, ongoing conflict", "Corruption and private interest", "Poverty and aid dependence", "A state that does not work"]}}},
   {"chips": ["Vast land and a rich sea", "Plentiful livestock and natural resources", "A large population and a strategic location"]},
   {"note": "Yet we often cannot feed ourselves."},
   {"questions": ["Is the problem too little worship?", "Or have we treated worship as an end, not a path?"]}],
  "caption": "Full mosques, Ramadan fasting, thousands on Hajj every year, yet 30+ years of collapse and millions on aid. Dr. Abdurahman Baadiyow asks: is the problem too little worship, or worship that never becomes character?" + EN_END},
 {"kicker": "Islam · Faith, worship and character",
  "title": "Worship is training for the soul, not an end in itself",
  "blocks": [
   {"cards": [
     ["Prayer", "Should keep a person away from wrongdoing and injustice."],
     ["Fasting", "Should build self-control and God-consciousness."],
     ["Zakat", "Should produce compassion and social awareness."],
     ["Hajj", "Should strengthen brotherhood, equality and tolerance."]]},
   {"quote": "Worship that produces no character is like churning milk and getting no butter.", "who": "The author's analogy (paraphrased)"},
   {"vs": {"left": {"label": "How we measure faith", "color": "navy", "points": ["How often we pray", "How much we fast", "How many Hajj and Umrah trips"]},
           "right": {"label": "How we should measure it", "color": "blue", "points": ["Are we honest?", "Are we just and merciful?", "Can we be trusted?"]}}},
   {"chips": ["Qur'an 68:4: the Prophet is praised for his great character", "Qur'an 3:110: the best community enjoins good and forbids wrong"]},
   {"card": ["Has faith failed, or have we?", "The man beside you in the mosque may take your rights tomorrow. The author's view: the problem is not Islam but the gap between what we believe and how we live."], "n": "!"}],
  "caption": "Prayer should curb wrongdoing, fasting build self-control, zakat compassion, Hajj equality. Worship without character, says Dr. Baadiyow, is like churning milk and getting no butter. The gap is belief vs practice." + EN_END},
 {"kicker": "Leadership · Conclusion",
  "title": "Leaders who turn faith into action and a working state",
  "blocks": [
   {"table": {"head": ["Area", "Not enough", "What is needed"], "colors": ["navy", "red", "green"], "rows": [
     ["People", "Many who worship", "Leaders of real integrity"],
     ["Institutions", "Many institutions", "Leaders who run them fairly"],
     ["Reconciliation", "Reconciliation conferences", "Leaders who build forgiveness, justice and trust"],
     ["Resources", "Natural wealth", "Leaders who turn it into public progress"]]}},
   {"h2": "The chain of genuine leadership"},
   {"chips": ["Faith → character", "Character → action and honesty", "Action → institutions", "Institutions → a working state"]},
   {"note": "Office is a responsibility, power is a trust, and public property is a right that must not be touched."},
   {"questions": ["Has Islam actually changed us?", "Is our worship leading us to success in this life and the next?"]},
   {"author": AA_EN}],
  "caption": "Somalia needs more than worshippers or peace conferences, argues Dr. Baadiyow: it needs leaders whose faith becomes character, action, institutions and a working state. The real question: has Islam changed us?" + EN_END}]}

# ======================= B: Somali =======================
fb = {"issue": "Caddadka 18aad · Sept 2026", "short": "Bulsho · C. Soofe", "url": UB, "pages": [
 {"kicker": "Bulsho · Magaalooyinka",
  "title": "Qurxinta magaalooyinka mise qurxinta nolosha dadka?",
  "blocks": [
   {"stats": [["7", "tallaabo oo ay tahay inay ka horreeyaan mashruuc kasta"], ["2019", "Tilmaamaha Qaranka ee ka-saarista guryaha"], ["SDG 11", "magaalooyin loo dhan yahay, ammaan ah oo waara"]]},
   {"card": ["Dhibaato soo noqnoqota", "Duminta guryaha, meheradaha iyo xaafadaha ayaa ku badatay magaalooyinka kobcaya sida Muqdisho iyo Boosaaso. Hagaajinta magaaladu waa lama huraan, laakiin su'aashu waa: muuqaalka magaalada mise nolosha dadka ayaa mudnaanta koowaad leh?"], "n": "?"},
   {"chips": ["Ballaarinta waddooyinka", "Bilicda magaalada", "Qorshaynta magaalooyinka", "Kaabayaasha danta guud"]},
   {"note": "Magacyadan maqalka u qurux badan ayaa badanaa loogu wanqalaa duminta."},
   {"h2": "Meherad yar = silsilad dhaqaale"},
   {"cards": [
     ["Qoyska", "Dakhliga meheradda yar ayaa lagu bixiyaa kirada, cuntada, caafimaadka iyo waxbarashada carruurta."],
     ["Silsiladda", "Waxay ku xiran tahay ganacsatada jumlada, gaadiidleyda, shaqaalaha iyo macaamiisha."],
     ["Khasaaraha", "Dumin lama filaan ah kuma eka hal ganacsade; wuxuu gaaraa qoysas badan iyo dhaqaalaha gudaha."],
     ["Daraasadaha", "World Bank (2017): ganacsiyada yaryar iyo dhexe ayaa door weyn ku leh shaqo-abuurka."]]}],
  "caption": "🏙️ Qurxinta magaalooyinka mise qurxinta nolosha dadka? Cabdinur C. Soofe wuxuu maqaalkan ku falanqaynayaa duminta guryaha iyo meheradaha ee ku badatay magaalooyinka kobcaya sida Muqdisho iyo Boosaaso, iyadoo loogu wanqalo ballaarinta waddooyinka iyo bilicda magaalada.\n\nHagaajinta magaaladu waa lama huraan, laakiin meherad yar ma aha hal qof dakhligiis: qoys dhan ayaa ku nool, waxayna ku xiran tahay ganacsatada jumlada, gaadiidleyda iyo shaqaalaha. Markaa marka meherado badan si lama filaan ah loo dumiyo, khasaaruhu wuxuu gaaraa qoysas badan iyo dhaqaalaha gudaha.\n\nSu'aasha qoraagu: mudnaanta koowaad ma muuqaalka magaalada baa, mise nolosha dadka ku nool?" + SO_END},
 {"kicker": "Hoyga · Barakicinta · Danaha",
  "title": "Guri la dumiyey mise nolol la dumiyey?",
  "blocks": [
   {"chips": ["Hoy", "Goob ganacsi", "Meel shaqo", "Xarunta nolosha qoyska"]},
   {"note": "Danyarta, hal aqal yar ayaa mararka qaar isku mar u ah intaas oo dhan; qiimihiisu waa dhaqaale, bulsho iyo nafsiyeed."},
   {"vs": {"left": {"label": "Hagaajin magaalo", "color": "green", "points": ["Dadka waa la ilaaliyaa", "Hoy beddel ah oo diyaar ah", "Ganacsadaha meel uu ka shaqeeyo"]},
           "right": {"label": "Barakicin", "color": "red", "points": ["Dadka nugul waa laga saaraa", "Guri la dumiyo, meel loo raro ma jirto", "Horumar isu beddela qasaare"]}}},
   {"cards": [
     ["Housing First · Finland", "Hoy xasilloon ayaa tiir u ah la dagaallanka saboolnimada iyo nuglaanta bulshada."],
     ["Dood: dhul sharci-darro", "Dowladdu way nidaamin kartaa dhulka, laakiin ilaalinta dadka marka la rarayo waa arrin kale."]]},
   {"card": ["Maxaa dhiirrigeliya burburinta?", "Soomaaliya waa dal nugul oo ay ka jiraan musuqmaasuq iyo isla-xisaabtan la'aan. Arrinta laguma fasiri karo aqoon-darro madaxda oo keliya; waa in la baaro haddii dano gaar ah ay ka faa'iidaysanayaan awoodda dowladda. Haddii dhulka danyarta laga qaado oo dabadeed ganacsato loo fududeeyo, waxaa la isweydiinayaa cidda dowladdu matasho."], "n": "!"},
   {"quote": "Magac qurux badan sida casriyeyn ama qurxin ma beddeli karo xaqiiqda haddii habka la marayo uu dulmi abuuro.", "who": "Fikradda qoraaga (soo koobid)"}],
  "caption": "🏚️ Guri la dumiyey mise nolol la dumiyey? Qoyska danyarta ah, hal aqal yar ayaa mararka qaar isku mar u ah hoy, goob ganacsi, meel shaqo iyo xarunta nolosha. Qiimihiisu ma aha dhismaha oo keliya; waa qiime dhaqaale, bulsho iyo nafsiyeed.\n\nQoraagu wuxuu kala saarayaa hagaajinta magaalada oo dadka ilaalisa iyo barakicinta oo dadka nugul ka saarta goobahoodii. Tusaalaha Housing First ee Finland wuxuu muujiyey in hoy xasilloon yahay tiirka la dagaallanka saboolnimada.\n\nWuxuu sidoo kale weydiinayaa maxaa dhiirrigeliya burburinta: dal ay ka jiraan musuqmaasuq iyo isla-xisaabtan la'aan, waa in la baaro haddii dano gaar ah ay ka dambeeyaan. Yaa ka faa'iidaya, yaase khasaaraya?" + SO_END},
 {"kicker": "Sharciga · Talooyin · Gunaanad",
  "title": "Horumar aan dadka nugul looga tegin",
  "blocks": [
   {"table": {"head": ["Ilaha", "Sannad", "Waxa uu adkeeyo"], "colors": ["navy", "blue", "green"], "rows": [
     ["Cernea", "2000", "Hoyga iyo ilaha nololeed lama lumin karo magdhaw la'aan"],
     ["IFC PS5", "2012", "Qaadashada dhulka iyo dib-u-dejinta qasabka ah"],
     ["Tilmaamaha Qaranka", "2019", "Ka-hortagga ka-saarista aan loo meel dayin"],
     ["SDG 11 · UN-Habitat", "2015-16", "Magaalooyin loo dhan yahay oo waara"]]}},
   {"h2": "7-da shardi ee ka horreeya mashruuc kasta"},
   {"chips": ["Qiimeyn saameyn bulsho iyo dhaqaale", "Qiimeyn madax-bannaan oo hantida", "La-tashi bulsho oo dhab ah", "Ogeysiis ku filan", "Qorshe dib-u-dejin oo cad", "Goobo beddel ah oo ganacsatada", "Taageero gaar ah oo danyarta"]},
   {"questions": ["Sidee loo qurxiyaa magaalo iyadoo aan nolosha dadka la dhaawicin?", "Ma qurxinaynaa magaalada mise nolosha banii'aadamka?"]},
   {"author": AB_SO}],
  "caption": "⚖️ Burburintu waa inay ku dhisnaataa sharci, ogeysiis hore, qiimeyn madax-bannaan, magdhaw caddaalad ah iyo nidaam racfaan. Qoraagu wuxuu tixraacayaa mabaadi'da Cernea (2000), IFC (2012), Tilmaamaha Qaranka ee ka-saarista (2019) iyo SDG 11.\n\nWuxuu soo jeedinayaa 7 shardi oo ka horreeya mashruuc kasta: qiimeyn saameyn, qiimeyn hanti, la-tashi dhab ah, ogeysiis ku filan, qorshe dib-u-dejin, goobo beddel ah iyo taageero danyarta. Hay'adaha xeer-dejinta, hanti-dhowrka, xuquuqul insaanka iyo garsoorka waa inay gutaan waajibkooda.\n\nGunaanad: horumar dhab ahi waa waddo ballaaran, ganacsi shaqaynaya, qoys hoygiisa haysta iyo carruur waxbaranaysa." + SO_END}]}

# ======================= B: English =======================
xb = {"issue": "Issue 18 · Sept 2026", "short": "Society · C. Soofe", "url": UB, "pages": [
 {"kicker": "Society · Cities",
  "title": "Beautifying cities, or beautifying people's lives?",
  "blocks": [
   {"stats": [["7", "steps that must come before any project"], ["2019", "Somalia's National Eviction Guidelines"], ["SDG 11", "inclusive, safe, resilient, sustainable cities"]]},
   {"card": ["A recurring problem", "Demolitions of homes, businesses and neighbourhoods keep happening in growing Somali cities such as Mogadishu and Bosaso. Improving cities is essential, but which comes first: how the city looks, or the lives of the people in it?"], "n": "?"},
   {"chips": ["Widening roads", "City beautification", "Urban planning", "Public infrastructure"]},
   {"note": "These attractive labels are often used to justify demolitions."},
   {"h2": "A small shop = an economic chain"},
   {"cards": [
     ["The family", "A small shop's income pays the rent, food, healthcare and children's schooling."],
     ["The chain", "It links wholesalers, transporters, workers and customers."],
     ["The damage", "Sudden demolitions hit many families and part of the local economy, not one trader."],
     ["The evidence", "World Bank (2017): small and medium firms are central to job creation."]]}],
  "caption": "Demolitions in Mogadishu, Bosaso and other cities are sold as road widening and beautification. Cabdinur C. Soofe asks what matters more: how a city looks, or the families whose small shops feed a whole economic chain?" + EN_END},
 {"kicker": "Housing · Displacement · Interests",
  "title": "A house demolished, or a life demolished?",
  "blocks": [
   {"chips": ["Home", "Business premises", "Workplace", "Centre of family life"]},
   {"note": "For poor families, one small house can be all of these at once; its value is economic, social and psychological."},
   {"vs": {"left": {"label": "Urban improvement", "color": "green", "points": ["Residents are protected", "Alternative housing is ready", "Traders get a new place to work"]},
           "right": {"label": "Urban displacement", "color": "red", "points": ["Vulnerable people are pushed out", "Homes razed, nowhere to go", "Progress becomes a loss"]}}},
   {"cards": [
     ["Housing First · Finland", "Stable housing is a pillar in fighting poverty and vulnerability."],
     ["The legality argument", "The state may regulate illegally occupied land, but protecting residents is a separate duty."]]},
   {"card": ["What drives the demolitions?", "Somalia is a fragile state with corruption and weak accountability. Ignorance among officials is not the only explanation: we must ask whether private interests are using state power. If land is taken from the poor and then eased to businesses, who does the state really represent?"], "n": "!"},
   {"quote": "A beautiful label such as modernisation or beautification cannot change the reality if the process creates injustice.", "who": "The author's view (paraphrased)"}],
  "caption": "For a poor family one small house can be home, shop, workplace and centre of life. Soofe separates urban improvement from displacement, cites Finland's Housing First, and asks who really benefits when land is cleared." + EN_END},
 {"kicker": "Law · Recommendations · Conclusion",
  "title": "Development that leaves no vulnerable person behind",
  "blocks": [
   {"table": {"head": ["Source", "Year", "What it stresses"], "colors": ["navy", "blue", "green"], "rows": [
     ["Cernea", "2000", "No loss of home or livelihood without compensation"],
     ["IFC PS5", "2012", "Land acquisition and involuntary resettlement"],
     ["National Guidelines", "2019", "Preventing evictions with nowhere to go"],
     ["SDG 11 · UN-Habitat", "2015-16", "Inclusive, sustainable cities"]]}},
   {"h2": "7 conditions before any project"},
   {"chips": ["Social and economic impact study", "Independent property valuation", "Genuine community consultation", "Adequate notice", "A clear resettlement plan", "Alternative sites for traders", "Special support for the poor"]},
   {"questions": ["How can a city be beautified without harming people's lives?", "Are we beautifying the city, or human lives?"]},
   {"author": AB_EN}],
  "caption": "Demolition must follow the law: notice, independent valuation, fair compensation, appeal. Soofe lists 7 conditions for any project. Real progress: a wide road plus working shops, housed families and children in school." + EN_END}]}

for path, cfg in [("fb-big/a", fa), ("x-big/a", xa), ("fb-big/b", fb), ("x-big/b", xb)]:
    os.makedirs(f"{D}/{path}", exist_ok=True)
    json.dump(cfg, open(f"{D}/{path}/big.json", "w"), ensure_ascii=False, indent=1)
for c in (xa, xb):
    for p in c["pages"]: print(len(p["caption"]))
