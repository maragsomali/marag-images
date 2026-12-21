import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/tayada-mise-tirada-qiimeyn-ku-saabsan-maalgashiga-tacliinta-sare-ee-soomaaliya-iyo-shaqaal"
UB = "https://maragmagazine.so/garsoorka-iyo-cadaaladda-soomaaliya-kalsooni-darrada-maxkamadaha-iyo-doorka-garsoorka-dhaq"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka19aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"

# ======================= A: Somali =======================
fa = {"issue": "Caddadka 19aad · Oct 2026", "short": "Tacliinta sare · Mohamed Abdiwahid Mohamed", "url": UA, "pages": [
 {"kicker": "Bulsho · Tacliinta sare ee Soomaaliya",
  "title": "Tayada mise tirada? Koritaanka degdegga ah ee jaamacadaha",
  "blocks": [
   {"stats": [["4,000", "arday oo dhigan jirtay jaamacaddii dawladeed ee keliya, dagaalka ka hor"],
              ["50,000+", "arday oo ku jiray ~50 hay'adood oo tacliin sare (HIPS, 2013)"],
              ["126", "jaamacadood oo gaar ah oo ku jira liiska aan rasmiga ahayn ee SIDRA"]]},
   {"h2": "Sidee bay tirada jaamacadaha u kortay?"},
   {"timeline": [
     ["1991<", "Hal jaamacad dawladeed", "Burburka ka hor, Soomaaliya waxay lahayd hal jaamacad oo Muqdisho ku taal."],
     ["2012", "34 hay'adood oo cusub", "44-ta hay'adood ee HIPS baartay, 34 waxaa la aasaasay 2004 ilaa 2012."],
     ["2020", "ODI & SIDRA: 76 jaamacadood", "Lagu sheegay inay Wasaaradda ka diiwaangashan yihiin, balse dukumenti rasmi ah lagu ma xaqiijin."],
     ["Maanta", "Guddiga Qaran (NCHE)", "Wuxuu diiwaangeliyaa, kormeeraa oo qiimeeyaa hay'adaha; xog la isku hallayn karo ayaa la filayaa sanadka cusub.", True]]},
   {"chips": ["Tirada jaamacadaha Soomaaliya waxay ka badan tahay Kenya, Tanzania iyo Itoobiya (xogta ODI/SIDRA)", "Ma jiro nidaam qaran oo si joogto ah u qeexa, u diiwaangeliya una kormeera jaamacadaha"]},
   {"quote": "Koritaankan degdegga ah wuxuu keenay su'aal muhiim ah: ma tayo tacliimeed baa ka dhalatay, mise tiro keliya?", "who": "Mohamed Abdiwahid Mohamed (macne ahaan)"},
   {"note": "Koritaanku keligiis dhibaato ma aha; dhibaatadu waxay bilaabantaa marka tiradu ka dheereyso awoodda lagu hubiyo tayada."}],
  "caption": "🎓 Dagaalka sokeeye ka hor, Soomaaliya waxay lahayd hal jaamacad dawladeed oo qiyaastii 4,000 arday ah. Sannadkii 2013 waxaa jiray ku dhowaad 50 hay'adood oo tacliin sare ah iyo in ka badan 50,000 arday, maanta liisaska qaarna waxay tiriyaan 126 jaamacadood oo gaar ah.\n\nMohamed Abdiwahid Mohamed wuxuu muujinayaa in tirada saxda ah weli aan la isku raacsanayn: warbixinta ODI iyo SIDRA (2020) waxay xustay 76 jaamacadood oo lagu sheegay inay diiwaangashan yihiin, balse aan dukumenti lagu xaqiijin. Guddiga Qaran ee Tacliinta Sare (NCHE) ayaa hadda ka shaqeynaya diiwaangelinta iyo kormeerka.\n\nSu'aasha maqaalku: koritaankan ma wuxuu keenay tayo tacliimeed, mise tiro keliya?" + SO_END},
 {"kicker": "Suuqa shaqada · Tayada waxbarashada",
  "title": "Qalin-jabiyeyaal badan, shaqooyin kooban",
  "blocks": [
   {"stats": [["60%+", "dhallinyarada 15–34 jir ah oo aan shaqo, waxbarasho ama tababar ku jirin (IEA, 2025)"],
              ["34.2%", "shaqo-la'aanta dhallinyarada 15–24 jir ah (World Bank, 2025)"],
              ["80%+", "dadka Soomaaliya oo ka yar 35 sano (UNDP, 2024)"]]},
   {"h2": "Tayada: maxay ka heshay daraasaddii HIPS ee 44 hay'adood?"},
   {"table": {"head": ["Tilmaame", "Xogta", "Macnaha"], "colors": ["navy", "blue", "red"], "rows": [
     ["Macallimiinta (2,501)", "11% PhD · 50% Master's · 39% Bachelor", "Heer aqooneed oo aan ku filnayn"],
     ["Awoodda shaqaalaha", "86% hay'adaha ayaa ka cabtay", "Macallimiin iyo maamul tabar yar"],
     ["Kaabayaasha", "28 maktabad · 32 shaybaar kombiyuutar", "Injineernimo aan shaybaar saynis lahayn"],
     ["Cilmi-baarista", "15 daabacaad sheegay · 0 cilmi-baaris dhab ah", "Aqoon-abuur la'aan"]]}},
   {"quote": "Loo-shaqeeyayaashu waxay ku adkaanayaan inay helaan shaqaale Soomaaliyeed oo xirfad leh, xilli kumannaan qalin-jabiye ah ay shaqo la'aan yihiin.", "who": "IEA Somalia, 2025 (macne ahaan)"},
   {"note": "Xoogga shaqaalaha Soomaaliya: ku dhowaad 3.56 milyan oo qof (2025). Suuqu wuxuu weli ku tiirsan yahay qaybta aan rasmiga ahayn."}],
  "caption": "📊 In ka badan 60% dhallinyarada Soomaaliyeed ee 15–34 jirka ah ma shaqeeyaan, wax ma bartaan, tababarna kuma jiraan (IEA, 2025). Shaqo-la'aanta dhallinyarada 15–24 jirka ah waxay ahayd 34.2% (World Bank, 2025), halka in ka badan 80% dadka dalku ka yar yihiin 35 sano.\n\nTayadu waa meesha ugu daran: daraasaddii HIPS ee 44 hay'adood waxay ogaatay in 2,501 macallin ay 11% keliya haystaan PhD, 86% hay'aduhuna ka cabanayaan awoodda shaqaalaha, keliya 28 ay leeyihiin maktabad, midna uusan samayn cilmi-baaris dhab ah.\n\nNatiijadu: koritaanka jaamacadaha si toos ah uma kordhin fursadaha shaqo." + SO_END},
 {"kicker": "Gunaanad · Tayada ka hor tirada",
  "title": "Jaamacaddu ma soo saartaa shahaado mise xirfad shaqo?",
  "blocks": [
   {"vs": {"left": {"label": "Waxa nidaamku soo saaro", "color": "red", "points": ["Shahaado barnaamij la dhammeeyey", "Takhasusyo badan: Computer Science, Business, Law, Medicine", "Kobac aan ku salaysnayn baahida suuqa"]},
           "right": {"label": "Waxa suuqu u baahan yahay", "color": "green", "points": ["Xallinta dhibaatooyinka iyo falanqaynta xogta", "Tiknooloojiyad, maareyn mashruuc iyo qoris warbixin", "Wada-shaqayn koox iyo la qabsasho isbeddel"]}}},
   {"h2": "Saameynta bulsho ee shaqo la'aanta qalin-jabiyeyaasha"},
   {"chips": ["Niyad-jab iyo kalsooni-darro qiimaha waxbarashada", "Socdaal khatar ah iyo fursado dibadda", "Brain Drain: aqoontii dalka lagu bixiyey oo baxda", "Shaqooyin aan la xiriirin takhasuska"]},
   {"card": ["Saddexda meelood ee dhibaatadu ka muuqato", "Tayo iyo kaabayaal kala duwan · cilmi-baaris iyo aqoon-abuur xaddidan · farqi u dhexeeya xirfadaha la bixiyo iyo baahida suuqa."], "n": "!"},
   {"questions": ["Soomaaliya ma u baahan tahay jaamacado badan, mise jaamacado tayo leh?", "Immisa qalin-jabiye ayaa hela shaqo la xiriirta takhasuskiisa?"]},
   {"author": {"initials": "MM", "name": "Mohamed Abdiwahid Mohamed", "bio": "Cilmi-baare iyo falanqeeye ku takhasusay tirakoobka, xogta iyo siyaasadda dadweynaha; arday BSc Statistics and Planning, SNU."}}],
  "caption": "💡 Shahaadadu waxay caddaynaysaa in qofku dhammeeyey barnaamij, laakiin suuqa shaqadu wuxuu doonayaa qof xalliya dhibaato, adeegsada tiknooloojiyad, falanqeeya xog, maareeya mashruuc oo koox la shaqeeya.\n\nQoraagu wuxuu ka digayaa in qalin-jabiyeyaasha shaqo la'aanta ahi ay u horseedi karto niyad-jab, socdaal khatar ah iyo Brain Drain. Gunaanadkiisu: qiimaha jaamacadda laguma cabbiro tirada ay qalin-jabiso oo keliya, ee waxaa lagu cabbiraa aqoonta, xirfadda iyo cilmi-baarista ay bulshada u keento.\n\nSoomaaliya waxay u baahan tahay in maalgashiga tacliinta sare laga wareejiyo tirada, loona wareejiyo tayada. Adiguna maxaad u aragtaa?" + SO_END},
]}

# ======================= B: Somali =======================
fb = {"issue": "Caddadka 19aad · Oct 2026", "short": "Garsoorka · Fartuun Saalax Axmed", "url": UB, "pages": [
 {"kicker": "Sharci · Kalsoonida maxkamadaha",
  "title": "Garsoorka Soomaaliya: maxaa dadka ka fogeeyey maxkamadaha?",
  "blocks": [
   {"stats": [["3", "nidaam garsoor oo dalka ka wada shaqeeya, is barbar socda"], ["5", "arrimood oo dhaawacay kalsoonida maxkamadaha"], ["5", "tallaabo oo kalsoonida dib u dhisi kara"]]},
   {"h2": "Saddexda nidaam ee garsoorka Soomaaliya"},
   {"cards": [["Maxkamadaha rasmiga ah", "Dawladdu ayaa maamusha; waa inay noqdaan meel qof kasta, hodan iyo faqiirba, si siman xaqiisa uga raadsado."],
              ["Garsoorka dhaqanka", "Odayaasha ayaa door weyn ku leh; muddo dheer ayuu qayb ka ahaa xallinta khilaafaadka bulshada."],
              ["Hababka Shareecada", "Culimada iyo maxkamadaha ku dhisan Shareecada Islaamka, oo bulshadu ku kalsoon tahay."],
              ["Su'aasha maqaalka", "Maxaa dad badan ugu raadsada xal meel ka baxsan maxkamadaha ay dawladdu maamusho?"]]},
   {"h2": "Shanta arrimood ee kalsoonida dhaawacay"},
   {"chips": ["Dacwado dib u dhaca", "Kharash aan la awoodin", "Musuqmaasuq laga shakiyo", "Faragelin siyaasadeed", "Saamaynta xiriirka qabiilka"]},
   {"quote": "Dadku sharciga aqoon la'aantiis keliya ma aha dhibaatadu; maxkamaduhu waa inay muujiyaan hufnaan, dhexdhexaadnimo iyo adeeg la isku hallayn karo.", "who": "Fartuun Saalax Axmed (macne ahaan)"},
   ],
  "caption": "⚖️ Soomaaliya waxaa ka wada shaqeeya saddex nidaam garsoor: maxkamadaha rasmiga ah, garsoorka dhaqanka ee odayaasha iyo hababka ku dhisan Shareecada. Haddaba maxaa dad badan uga leexda maxkamadaha dawladda?\n\nSharci-yaqaan Fartuun Saalax Axmed waxay tilmaamaysaa shan arrimood oo dhaawacay kalsoonida: dacwadaha oo dib u dhaca, kharashka, musuqmaasuq laga shakiyo, faragelin siyaasadeed iyo saamaynta qabiilka.\n\nKalsoonidu kuma dhisna sharci iyo dhismayaal keliya; waxay ku xiran tahay sida caddaaladda dhab ahaan loo fuliyo." + SO_END},
 {"kicker": "Doodda · Dhaqan iyo Shareeco",
  "title": "Maxaa dadka u dhoweeya odayaasha iyo culimada?",
  "blocks": [
   {"table": {"head": ["Nidaamka", "Waxa dadka soo jiita", "Xaddidaadda"], "colors": ["navy", "green", "red"], "rows": [
     ["Dhaqanka (odayaasha)", "U dhowaansho, habraac fudud, kharash yar iyo xiriirka bulshada oo la ilaaliyo", "Sinnaanta dhinacyada lama dammaanad qaado, gaar ahaan qofka tabarta yar"],
     ["Shareecada (culimada)", "Aqoonta diinta, qiyamka bulshada iyo xal waafaqsan mabaadi'da Islaamka", "Magaca Shareecada keligiis ma xaqiijiyo in habraac kasta caddaalad yahay"],
     ["Maxkamadaha rasmiga", "Sharci qoran iyo awood dawladeed", "Dib-u-dhac, kharash, shaki musuqmaasuq iyo faragelin"]]}},
   {"quote": "Heshiis ka dhashay rabitaan xor ah iyo heshiis ka dhashay cadaadis bulsheed isku mid ma aha.", "who": "Fartuun Saalax Axmed (macne ahaan)"},
   {"vs": {"left": {"label": "Maxkamadaha Shareecada ee sharciyeysan", "color": "blue", "points": ["Qayb ka ah nidaam sharci oo la aqoonsan yahay", "Waa inay dhowraan xuquuqda dhinacyada"]},
           "right": {"label": "Dhexdhexaadin iyo hay'ado aan rasmi ahayn", "color": "navy", "points": ["Culimo dhexdhexaadin sameeya", "Hay'ado ka baxsan nidaamka rasmiga ah"]}}},
   {"chips": ["Dhexdhexaadnimo", "Xuquuqda labada dhinac", "Xaqa qofka ee cabashada"]},
   {"note": "Odayaashu badanaa waxay yaqaannaan duruufaha dhinacyada iyo xiriirka bulshada, taas oo fududayn karta heshiis ay labada dhinac aqbalaan."}],
  "caption": "🤝 Dad badan waxay u jeestaan odayaasha iyo culimada sababo la fahmi karo: way u dhow yihiin, habraacoodu waa fudud yahay, kharashkuna inta badan waa yar yahay, iyagoo ilaaliya xiriirka bulshada iyo qiyamka diinta.\n\nLaakiin qoraagu waxay ka digaysaa in nidaamka dhaqanku aanu mar walba dammaanad qaadin sinnaanta, gaar ahaan qofka aan taageero bulsheed lahayn, iyo in magaca Shareecada keligiis aanu caddaalad xaqiijin haddii aan la dhowrin dhexdhexaadnimada iyo xuquuqda dhinacyada.\n\nWaxay sidoo kale ku baaqaysaa in la kala saaro maxkamadaha Shareecada ee sharciyeysan iyo dhexdhexaadinta aan rasmiga ahayn." + SO_END},
 {"kicker": "Xalka · Dib-u-dhiska kalsoonida",
  "title": "Shan tallaabo oo kalsoonida maxkamadaha dib u soo celin kara",
  "blocks": [
   {"cards": [["Madax-bannaani", "Garsoor madax-bannaan oo go'aamadiisa ku saleeya sharci iyo caddeyn."],
              ["Hufnaan", "La dagaallan musuqmaasuqa iyo hannaan hufan oo cabashooyinka lagu baaro."],
              ["Degdeg iyo kharash yar", "Dacwadaha la dedejiyo, caqabadaha kharashka iyo habraacyadana la yareeyo."],
              ["Xirfad", "Aqoonta iyo xirfadda garsoorayaasha iyo shaqaalaha maxkamadaha oo la xoojiyo."]]},
   {"card": ["Iskaashiga saddexda nidaam", "Maxkamadaha rasmiga ah, odayaasha dhaqanka iyo culimada oo wada shaqeeya, iyadoo la dhowrayo xuquuqda aasaasiga ah ee muwaadinka."], "n": 5},
   {"quote": "Kalsoonidu kuma timaaddo baaqyo; waxay ka timaaddaa caddaalad la arki karo, hufnaan iyo xuquuq qof walba loo ilaaliyo.", "who": "Fartuun Saalax Axmed (macne ahaan)"},
   {"questions": ["Sidee loo dhisi karaa maxkamado uu muwaadin kastaa si siman u heli karo?", "Dhaqanka iyo Shareecadu sidee bay u kaabi karaan maxkamadaha, iska horna u imaan waayaan?"]},
   {"author": {"initials": "FA", "name": "Fartuun Saalax Axmed", "bio": "Sharci-yaqaan, qoraa iyo u doode u taagan aqoonta, xuquuqda iyo awood-siinta haweenka."}}],
  "caption": "✅ Sidee dib loogu dhisi karaa kalsoonida maxkamadaha? Qoraagu waxay soo jeedinaysaa shan tallaabo: garsoor madax-bannaan oo sharci iyo caddeyn ku dhisan, la dagaallanka musuqmaasuqa, dacwado degdeg ah oo kharash yar, garsoorayaal xirfad leh, iyo iskaashi dhexmara maxkamadaha, odayaasha iyo culimada.\n\nGunaanadkeedu: xalka waara ma aha in nidaamyada la iska hor keeno, ee waa in la fahmo waxa bulshadu ka filayso caddaaladda, lana dhiso maxkamado hufan oo si siman ugu adeega muwaadin kasta.\n\nAdiguna: maxkamadaha ma ku kalsoon tahay?" + SO_END},
]}

# ======================= A: English =======================
xa = {"issue": "Issue 19 · Oct 2026", "short": "Higher education · Mohamed Abdiwahid Mohamed", "url": UA, "pages": [
 {"kicker": "Society · Higher education in Somalia",
  "title": "Quality or quantity? The rapid growth of Somali universities",
  "blocks": [
   {"stats": [["4,000", "students at the single state university before the civil war"],
              ["50,000+", "students in about 50 higher-education institutions (HIPS, 2013)"],
              ["126", "private universities on SIDRA's unofficial list"]]},
   {"h2": "How did the number of universities grow?"},
   {"timeline": [
     ["1991<", "One state university", "Before the collapse, Somalia had a single university, in Mogadishu."],
     ["2012", "34 new institutions", "Of the 44 institutions HIPS surveyed, 34 were founded between 2004 and 2012."],
     ["2020", "ODI & SIDRA: 76 universities", "Reported as registered with the ministry, but not confirmed by official documents."],
     ["Today", "National Commission (NCHE)", "Registers, monitors and assesses institutions; reliable data is expected early in the new year.", True]]},
   {"chips": ["Somalia has more universities than Kenya, Tanzania or Ethiopia (ODI/SIDRA data)", "No national system consistently defines, registers and monitors universities"]},
   {"quote": "This rapid growth raises a key question: has it produced quality education, or only numbers?", "who": "Mohamed Abdiwahid Mohamed (paraphrased)"},
   {"note": "Growth itself is not the problem; the problem starts when numbers outrun the capacity to ensure quality."}],
  "caption": "Before the war Somalia had one state university with about 4,000 students. By 2013: ~50 institutions and 50,000+ students; one list now counts 126 private universities. Growth, or just numbers?" + EN_END},
 {"kicker": "Jobs market · Quality of teaching",
  "title": "Many graduates, few jobs",
  "blocks": [
   {"stats": [["60%+", "of Somalis aged 15–34 not in work, education or training (IEA, 2025)"],
              ["34.2%", "youth unemployment, ages 15–24 (World Bank, 2025)"],
              ["80%+", "of Somalia's population is under 35 (UNDP, 2024)"]]},
   {"h2": "Quality: what did the HIPS survey of 44 institutions find?"},
   {"table": {"head": ["Indicator", "Data", "What it means"], "colors": ["navy", "blue", "red"], "rows": [
     ["Lecturers (2,501)", "11% PhD · 50% Master's · 39% Bachelor's", "Academic level not high enough"],
     ["Staff capacity", "86% of institutions complained", "Weak teaching and admin staff"],
     ["Facilities", "28 libraries · 32 computer labs", "Engineering without science labs"],
     ["Research", "15 reported publications · 0 real research", "Little new knowledge created"]]}},
   {"quote": "Employers struggle to find Somali workers with the skills they need, while thousands of graduates are jobless.", "who": "IEA Somalia, 2025 (paraphrased)"},
   {"note": "Somalia's labour force: about 3.56 million people (2025). The market still relies mostly on the informal sector."}],
  "caption": "Over 60% of Somalis aged 15–34 are not in work, education or training. Only 11% of lecturers held a PhD and none of 44 institutions surveyed did real research. More universities have not meant more jobs." + EN_END},
 {"kicker": "Conclusion · Quality before quantity",
  "title": "Do universities produce degrees or job-ready skills?",
  "blocks": [
   {"vs": {"left": {"label": "What the system produces", "color": "red", "points": ["A certificate for finishing a programme", "Many fields: Computer Science, Business, Law, Medicine", "Growth not based on labour-market needs"]},
           "right": {"label": "What the market needs", "color": "green", "points": ["Problem solving and data analysis", "Technology, project management, report writing", "Teamwork and adapting to change"]}}},
   {"h2": "The social cost of jobless graduates"},
   {"chips": ["Frustration and loss of faith in education", "Dangerous migration and the search for chances abroad", "Brain drain: skills paid for at home leave the country", "Jobs unrelated to what graduates studied"]},
   {"card": ["Where the real problem lies", "Uneven quality and facilities · limited research and knowledge creation · a gap between the skills taught and the skills the market needs."], "n": "!"},
   {"questions": ["Does Somalia need more universities, or better ones?", "How many graduates find work related to their field?"]},
   {"author": {"initials": "MM", "name": "Mohamed Abdiwahid Mohamed", "bio": "Researcher and analyst in statistics, data and public policy; BSc Statistics and Planning student, SNU."}}],
  "caption": "A degree shows you finished a course; employers want people who solve problems, use data and work in teams. Jobless graduates fuel frustration, risky migration and brain drain. The call: quality over quantity." + EN_END},
]}

# ======================= B: English =======================
xb = {"issue": "Issue 19 · Oct 2026", "short": "Justice · Fartuun Saalax Axmed", "url": UB, "pages": [
 {"kicker": "Law · Trust in the courts",
  "title": "Justice in Somalia: why do people avoid the courts?",
  "blocks": [
   {"stats": [["3", "justice systems working side by side in Somalia"], ["5", "factors that have damaged trust in the courts"], ["5", "steps that could rebuild that trust"]]},
   {"h2": "Somalia's three justice systems"},
   {"cards": [["Formal courts", "Run by the state; they should let anyone, rich or poor, seek their rights on equal terms."],
              ["Customary justice", "Elders play a big role; it has long been part of how Somalis settle disputes."],
              ["Sharia-based justice", "Scholars and courts based on Islamic law, which society trusts."],
              ["The article's question", "Why do so many people seek solutions outside the state-run courts?"]]},
   {"h2": "Five factors that damaged trust"},
   {"chips": ["Slow cases", "Costs people cannot afford", "Suspected corruption", "Political interference", "Influence of clan ties"]},
   {"quote": "The problem is not only that people do not know the law; courts must show transparency, impartiality and reliable service.", "who": "Fartuun Saalax Axmed (paraphrased)"},
   {"note": "When citizens feel money or connections can decide a case, they lose trust in the whole system."}],
  "caption": "Somalia has three justice systems: state courts, elders' customary justice and Sharia-based forums. Lawyer Fartuun Saalax Axmed names five things eroding trust in courts: delays, cost, corruption, politics, clan." + EN_END},
 {"kicker": "The debate · Custom and Sharia",
  "title": "What draws people to elders and religious scholars?",
  "blocks": [
   {"table": {"head": ["System", "What attracts people", "The limits"], "colors": ["navy", "green", "red"], "rows": [
     ["Customary (elders)", "Close to people, simple process, low cost, keeps social ties intact", "Equality of the parties is not guaranteed, especially for the weak"],
     ["Sharia (scholars)", "Religious knowledge, shared values, solutions in line with Islam", "The Sharia label alone does not make every process fair"],
     ["Formal courts", "Written law and state authority", "Delays, cost, suspected corruption and interference"]]}},
   {"quote": "A settlement reached by free will and one produced by social pressure are not the same thing.", "who": "Fartuun Saalax Axmed (paraphrased)"},
   {"vs": {"left": {"label": "Formal Sharia courts", "color": "blue", "points": ["Part of a recognised legal system", "Must protect both parties' rights"]},
           "right": {"label": "Informal mediation", "color": "navy", "points": ["Scholars acting as mediators", "Bodies outside the formal system"]}}},
   {"chips": ["Impartiality", "Rights of both parties", "The right to be heard"]},
   {"note": "Elders usually know the parties' circumstances and social ties, which can make it easier to reach a settlement both sides accept."}],
  "caption": "Elders and scholars are close, simple and cheap, and they protect social ties. But custom does not always treat the weak equally, and a Sharia label alone does not guarantee fairness, the author warns." + EN_END},
 {"kicker": "The way forward · Rebuilding trust",
  "title": "Five steps to win back trust in the courts",
  "blocks": [
   {"cards": [["Independence", "An independent judiciary whose rulings rest on law and evidence."],
              ["Transparency", "Fight corruption and set up a clear process to investigate complaints."],
              ["Speed and low cost", "Faster cases, with fewer cost and procedural barriers."],
              ["Skills", "Stronger knowledge and training for judges and court staff."]]},
   {"card": ["Cooperation between the three systems", "Formal courts, customary elders and religious scholars working together while protecting every citizen's basic rights."], "n": 5},
   {"quote": "Trust is not won by appeals; it comes from visible justice, transparency and protecting everyone's rights.", "who": "Fartuun Saalax Axmed (paraphrased)"},
   {"questions": ["How can courts be built that every citizen can reach equally?", "How can custom and Sharia support the courts instead of competing with them?"]},
   {"author": {"initials": "FA", "name": "Fartuun Saalax Axmed", "bio": "Lawyer, writer and advocate for women's knowledge, rights and empowerment."}}],
  "caption": "Five steps to rebuild trust in Somalia's courts: independence, fighting corruption, faster and cheaper cases, skilled judges, and cooperation with elders and scholars. The goal: fair courts for all." + EN_END},
]}

for obj, sub in [(fa, "fb-big/a"), (fb, "fb-big/b"), (xa, "x-big/a"), (xb, "x-big/b")]:
    os.makedirs(os.path.join(D, sub), exist_ok=True)
    json.dump(obj, open(os.path.join(D, sub, "big.json"), "w"), ensure_ascii=False, indent=1)
    for p in obj["pages"]:
        c = p["caption"]
        if sub.startswith("x"):
            print(sub, len(c)); assert len(c) <= 270, sub
        assert "http" not in c and "maragmagazine" not in c and "link" not in c.lower(), sub
