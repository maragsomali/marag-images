import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/bilashada-bariga-iyo-galbashada-galbeedka-isbeddelka-awoodaha-caalamka-iyo-aayaha-dunida-i"
UB = "https://maragmagazine.so/aanooyinka-qabiilka-iyo-raadadka-ay-reebaan"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka18aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"
AA_SO = {"initials": "AB", "name": "Aadan Salaad Maxamuud (Aadan-Badiic)", "bio": "Wuxuu bartay culuumta siyaasadda iyo xiriirka caalamiga; bare jaamacadeed hore, qoraa iyo turjumaan ilaa 8 dhigane leh. Agaasimaha Guud ee Maamulka, Guddiga Doorashooyinka Qaranka & Soohdimaha."}
AA_EN = {"initials": "AB", "name": "Aadan Salaad Maxamuud (Aadan-Badiic)", "bio": "Studied political science and international relations; former university lecturer; writer and translator of some eight books. Director General of Administration at Somalia's national electoral and boundaries commission."}
AB_SO = {"initials": "CD", "name": "Caasha Geele Diiriye", "bio": "Qoraa iyo siyaasiyad rug-caddaa ah, mid ka mid ah aasaasayaashii Puntland, haweeneydii ugu horreysay ee Xildhibaan iyo Wasiir ka noqota Puntland; waxay hoggaamisay Guddiga Dib-u-eegista Dastuurka."}
AB_EN = {"initials": "CD", "name": "Caasha Geele Diiriye", "bio": "Veteran writer and politician, a founder of Puntland and its first woman MP and minister; she chaired Somalia's Independent Constitutional Review Commission."}

# ======================= A: Somali =======================
fa = {"issue": "Caddadka 18aad · Sept 2026", "short": "Caalamka · Aadan-Badiic", "url": UA, "pages": [
 {"kicker": "Caalamka · Juqraafi-siyaasadeed · Qormada 1aad",
  "title": "Bilashada Bariga iyo Galbashada Galbeedka",
  "blocks": [
   {"stats": [["20 sano", "oo kala-dhantaalnaan ku timid nidaamka caalamka"], ["21aad", "qarnigii uu isbeddelku xawli ku galay"], ["1938", "sannadkii oraahda \"Bilashada Bariga\" la curiyey"]]},
   {"h2": "Doodda qormada oo kooban"},
   {"cards": [["Awood wareegaysa", "Awoodda caalamku waxay ka guuraysaa Galbeedka Atlaantigga, waxayna u socotaa Bariga Aasiya/Yuraasiya."],
              ["Shiinaha iyo Ruushka", "Kobaca dhaqaale ee Shiinaha iyo baraarugga diineed iyo qarannimo ee Ruushka ayaa dardar geliyey."],
              ["Dagaalka Yukrayn", "Qoraagu wuxuu qabaa inuu sii dedejin doono socodka isbeddelkan."],
              ["Dunida Islaamka", "Su'aasha dhexe: muxuu isbeddelkani u keenayaa, maxayse ka yeeli kartaa?"]]},
   {"h2": "Halka uu ka yimid magaca"},
   {"timeline": [
     ["1885", "Axmad Xasan Al-Zayaat oo dhashay", "Qoraa Masaari ah oo ka mid ahaa aftahannada Carabiga casriga."],
     ["1938", "Maqaal uu ku difaacayo Falastiin", "Wuxuu ku sheegay in Bari iyo Galbeed ku kulmeen Falastiin xilligii Cumar iyo Salaaxuddiin."],
     ["Maanta", "Erey cusub, macne cusub", "\"Bariga\" halkan waa Bariga Aasiya, gaar ahaan Shiinaha, ee ma aha Bariga Islaamka.", True]]}],
  "caption": "🌏 Awoodda caalamku ma ka guuraysaa Galbeedka, una wareegaysaa Bariga Aasiya? Aadan Salaad Maxamuud (Aadan-Badiic) ayaa bilaabay taxane uu ku soo koobayo kuna turjumayo daraasad uu qoray Maxamed Al-Mukhtaar Ash-Shanqiidi.\n\nQoraagu wuxuu leeyahay: labaatankii sano ee u dambeeyay nidaamka caalamku wuu kala dhantaalmay; isbeddelkuna wuxuu xawli ku galay bilowgii qarnigan, kadib kobacii Shiinaha iyo baraaruggii Ruushka. Dagaalka Yukrayn ayuu u arkaa mid sii dedejinaya.\n\nMagaca \"Bilashada Bariga iyo Galbashada Galbeedka\" wuxuu ka soo amaahday qoraagii Masaariga ahaa Axmad Xasan Al-Zayaat, oo 1938-kii u adeegsaday maqaal uu Falastiin ku difaacayey." + SO_END},
 {"kicker": "Aragtiyaha · Berri iyo bad",
  "title": "Loollanka weligii jiray: quwadaha berriga iyo kuwa badda",
  "blocks": [
   {"vs": {"left": {"label": "Quwadaha berriga (Bari)", "color": "blue", "points": ["Shiinaha oo kobac dhaqaale leh", "Ruushka Putin oo soo kabanaya", "Doonaya inay buuxiyaan firaaqa"]},
           "right": {"label": "Quwadaha badda (Galbeed)", "color": "red", "points": ["Maraykanka iyo Yurub", "Muddo dheer ayay keli ku ahaayeen", "Saamayntoodu way sii hoobanaysaa"]}}},
   {"h2": "Ruushka: jahawareer kadib soo noqosho"},
   {"chips": ["Mikhail Gorbachev (1931–2022)", "Boris Yeltsin (1931–2009)", "Vladimir Putin: soo-noqosho istiraatiiji ah"]},
   {"h2": "Saddex kooxood oo aqoonyahanno ah"},
   {"cards": [["Reer Aasiya", "Kuwo u xamaasadaysan soo bixitaanka dawlad Aasiyaan ah oo ilbaxnimo cusub leh."],
              ["Reer Galbeed walaacsan", "Sida John Mearsheimer oo ka digaya \"duufaanta Shiinaha ee soo kacaysa\"."],
              ["Dhexdhexaadiinta", "Kuwo raadinaya aasaas cusub oo lagu wada noolaado caalamka."],
              ["Waxa ay isku raacsan yihiin", "Kor-u-kaca Aasiya iyo safka hore ee Shiinaha waa wax iman doona."]]},
   {"quote": "Labo-geesoodka juqraafi-siyaasadeed ee weligiis jiraya.", "who": "Alexander Dugin, faylasuuf Ruush ah (sida qormadu u soo xigatay)"}],
  "caption": "⚖️ Qormadu waxay horumarka Shiinaha iyo baraarugga Ruushka u aragtaa wejigii ugu dambeeyay ee loollanka taariikhiga ah ee u dhexeeya quwadaha berriga iyo quwadaha badda. Faylasuufka Ruushka ah Alexander Dugin wuxuu ugu yeeraa \"labo-geesoodka juqraafi-siyaasadeed ee weligiis jiraya\".\n\nRuushku wuxuu soo kabtay xilligii Putin, kadib sannadihii jahawareerka ee Gorbachev iyo Yeltsin.\n\nAqoonyahannadu saddex kooxood bay u qaybsan yihiin: reer Aasiya oo xamaasadaysan, reer Galbeed walaacsan sida John Mearsheimer, iyo dhexdhexaadiin. Dhammaantoodse waxay isku raacsan yihiin in kor-u-kaca Aasiya yahay wax iman doona." + SO_END},
 {"kicker": "Manhajka · Dunida Islaamka · Gunaanad",
  "title": "Dunida Islaamka: dhibbane mise ciyaartoy firfircoon?",
  "blocks": [
   {"table": {"head": ["Aqoonyahan", "Fikradda", "Macnaheeda"], "colors": ["navy", "blue", "green"], "rows": [
     ["Jamaal Xamdaan (1928–1993)", "Juqraafi-siyaasadeedku dawladda wuxuu ku meeleeyaa deegaankeeda dabiiciga ah", "Juqraafiyaddu waa saldhigga joogtada ah ee dawladnimada"],
     ["Nicholas Spykman (1893–1943)", "Wasiirradu way is beddelaan, keligii-taliyayaashu way dhintaan, buuruhuse way negaadaan", "Juqraafiyaddu way ka waaraysaa siyaasiyiinta"],
     ["Maalik Binu Nebi", "Dunida Islaamku waa inay dunida taqaan, nafteeda taqaan, kuna baraysaa dadka kale", "Baahidan waxa la arkay in ka badan 70 sano ka hor"]]}},
   {"card": ["Meesha dunida Islaamku taal", "Ma aha Bari, mana aha Galbeed: waa dhul u dhexeeya labadaas, waana goob ilbaxnimo oo astaamo u gaar ah leh. Faahfaahinta qaybaha dambe ayaa ka hadli doona."], "n": "!"},
   {"chips": ["Galbeedka: weli ku dheggan saamayntiisii, inkasta oo ay wiiqmayso", "Bariga: ku dhiirran inuu buuxiyo firaaqa istiraatiijiga ah"]},
   {"questions": ["Sidee dunida Islaamku uga gudbi kartaa booska dhibbanaha iyo falcelinta?", "Maxay yihiin fursadaha uu isbeddelkani u furayo?"]},
   {"author": AA_SO}],
  "caption": "🧭 Qormadu waxay ku salaysan tahay manhajka juqraafi-siyaasadeedka. Aqoonyahanka Masaariga ah Jamaal Xamdaan wuxuu juqraafiyadda u arkayey saldhigga joogtada ah ee dawladnimada, Nicholas Spykman-na wuxuu xusuusiyey in siyaasiyiintu tagaan, buuruhuse ay negaadaan.\n\nIn ka badan 70 sano ka hor, Maalik Binu Nebi wuxuu yiri dunida Islaamku waa inay dunida iyo nafteeda barataa. Qoraagu wuxuu ku gunaanadayaa in dunida Islaamku u baahan tahay fahan cad oo ku saabsan isle'egyada cusub ee awoodda, si ay uga gudubto booska dhibbanaha una noqoto dhinac firfircoon oo qaabeeya jihada isbeddellada caalamka." + SO_END},
]}

# ======================= B: Somali =======================
fb = {"issue": "Caddadka 18aad · Sept 2026", "short": "Bulsho · Caasha Geele Diiriye", "url": UB, "pages": [
 {"kicker": "Bulsho · Nabad iyo caddaalad",
  "title": "Aanooyinka qabiilka: maxay yihiin, maxaase sababa?",
  "blocks": [
   {"card": ["Aano waa maxay?", "Khilaaf laba qabiil ama reer oo aan xal loo helin, ilaa qoladii qofka laga dilay ay ugaarsato reerka dilaaga, oo aysan raadin dilaaga keliya."], "n": "?"},
   {"stats": [["9", "sababood oo aanooyinka sii huriya"], ["6", "caqabadood oo dowladda horyaalla"], ["6", "talooyin lagu yareyn karo"]]},
   {"timeline": [
     ["1", "Qof ayaa la dilaa", "Reerka dilaaga ayaa inta badan gabbaad u noqda."],
     ["2", "Aargoosi qof aan waxba galabsan", "Waxaa la doortaa qofka ugu magaca dheer reerka dilaaga."],
     ["3", "Silsilad aan dhammaanayn", "Qisaasta khaldani waxay sii murjisaa dilalka birmagaydada.", True]]},
   {"h2": "Diintu maxay ka leedahay?"},
   {"cards": [["Nafuhu waa siman yihiin", "Taajir, madax iyo faqiir midna kama qiimo badna kan kale."],
              ["Qisaas: dilaaga keliya", "Haddii labada dhinac aysan mag ku heshiin, waxaa la qisaasaa dilaaga keliya."],
              ["Xadgudub waa dambi", "Aargoosi ka badan dhibkii la geystay waa dambi kale."],
              ["Jahli iyo caado", "Aargoosiga birmagaydadu wuxuu ka dhashay jahli iyo caado soo jireen ah."]]}],
  "caption": "⚠️ Aano waa marka khilaaf u dhexeeya laba qabiil ama laba reer aan xal loo helin, kadibna qoladii qofka laga dilay ay ugaarsato qof kale oo reerka dilaaga ka mid ah, inta badan kan ugu magaca dheer, halkii laga raadin lahaa gacan-ku-dhiiglaha.\n\nCaasha Geele Diiriye waxay xusuusinaysaa in diintu nafaha u sinaysay, qisaastuna ay ku eg tahay dilaaga keliya haddii aan mag lagu heshiin. In qof aan waxba galabsan loo aaro waa xaaraan.\n\nQoraaga ayaa sheegaysa in aargoosiga birmagaydadu ka dhashay jahli iyo caado soo jireen ah, qisaasta khaldanina ay sii murjisay dilalka deegaannada Soomaalida." + SO_END},
 {"kicker": "Sababaha · Culimada iyo hoggaanka dhaqanka",
  "title": "Maxaa aanooyinka huriya, maxaase daciifiyey xalliyayaashii?",
  "blocks": [
   {"h2": "Sababaha ugu waaweyn"},
   {"cards": [["Cabsida daciifnimada", "Reerka laga dilay wuxuu ka baqaa in loo arko reer aan aarsan karin."],
              ["Gabbaadsiinta dilaaga", "Reerka dilay ma dhiibo dilaaga, si uu awood u muujiyo; qaarna dalka ayay ka saaraan."],
              ["Heshiis qisaas la'aan", "Qabaa'ilka iyo dowladda ma dhexeeyo heshiis lagu soo qabto dilaaga."],
              ["Dowlad awood yar", "Dowladda federaalka iyo dowlad-goboleedyadu ma awoodaan inay qabtaan dhammaan dilaayaasha."],
              ["Tirada qabiilka", "Qabiilka tirada badan wuxuu u arkaa ihaano inuu dilaagiisa dhiibo."],
              ["Dhallinyarada", "Balwad, hub gacanta ku jira iyo shaqo la'aan ayaa dilka fududeeya."]]},
   {"h2": "Maxaa daciifiyey culimada iyo hoggaanka dhaqanka?"},
   {"chips": ["Awoodda odayaasha qabiilka dhexdiisa way wiiqantay: siyaasad iyo magaalo-joognimo", "Qaar waxay dilaaga u arkaan geesiga reerka", "Odayaasha qabaa'ilka waaweyn qaar ayaa ka cagajiida heshiis guud"]},
   {"quote": "Qabaa'illada badankood, qabiilnimadu waxay uga weyn tahay ku-dhaqanka diinta.", "who": "Mid ka mid ah sababaha uu maqaalku xusay (soo koobid)"}],
  "caption": "🔍 Maxaa aanooyinka qabiilka sii huriya? Qoraagu waxay tilmaamaysaa sagaal sababood, oo ay ka mid yihiin: cabsida in reerku u muuqdo mid daciif ah oo aan aarsan karin, gabbaadsiinta gacan-ku-dhiiglayaasha, heshiis qisaas oo aan ka dhexeyn qabaa'ilka iyo dowladda, iyo balwadaha, hubka iyo shaqo la'aanta dhallinyarada.\n\nCulimada iyo hoggaanka dhaqanka, oo shaqadoodu tahay inay dulmiga suulaan, kaalintooda si dhab ah uma gudan: odayaashu awooddoodii qabiilka dhexdiisa way wiiqantay, qabaa'ilka qaarna dilaaga waxay u arkaan geesi aan la dhiibin." + SO_END},
 {"kicker": "Dowladda · Xalka · Gunaanad",
  "title": "Sidee loo yareyn karaa aanooyinka qabiilka?",
  "blocks": [
   {"table": {"head": ["Caqabadda dowladda", "Xalka la soo jeediyey"], "colors": ["red", "green"], "rows": [
     ["Qabaa'il hub la eg kan dowladda haysta", "Heshiis dhammaystiran oo dowladda u oggolaanaya inay sharciga mariso dilaaga"],
     ["Heshiis dowlad iyo qabiil ma jiro", "Heshiis qisaas ah oo ay saxiixaan qabaa'ilka maamul kasta"],
     ["Ciidan iyo hub-ka-dhigis aan ku filnayn", "Isimada, nabaddoonada iyo culimada oo hormuud u noqda"],
     ["Dib-u-heshiisiin iyo is-celin dambiile la'aan", "Heshiisyo dambiile-is-celin ah oo maamullada iyo gobollada dhexmara"]]}},
   {"card": ["Wacyigelin", "Culimada, ururrada bulshada iyo indheergaradku ha ka shaqeeyaan wacyigelinta, hana fududeeyaan wada-shaqaynta dowladda iyo hoggaanka dhaqanka."], "n": "✓"},
   {"chips": ["Joojin buuxda: dowlad dhexe iyo dowlad-goboleedyo wada shaqeeya", "Inta laga gaarayo: maamul kasta ha hirgeliyo"]},
   {"note": "Afeef qoraaga: waa fikirkeeda, mana aha xal dhammaystiran; qof kasta waa inuu gacan ka geystaa joojinta aanooyinka."},
   {"author": AB_SO}],
  "caption": "🤝 Qoraagu waxay sheegaysaa in aanooyinka si buuxda loo joojin karin ilaa la helo dowlad dhexe iyo dowlad-goboleedyo si wadajir ah u shaqeeya. Dowladda waxaa horyaalla qabaa'il hub la eg kan dowladda haysta, heshiis la'aan, iyo dib-u-heshiisiin aan ku filnayn.\n\nInta laga gaarayo, waxay soo jeedinaysaa: heshiis qisaas ah oo qabaa'ilka iyo dowladdu saxiixaan, in dilaayaasha la soo qabto sharcigana la mariyo, in isimada iyo culimadu hormuud noqdaan, heshiisyo dambiile-is-celin ah oo gobollada dhexmara, iyo wacyigelin bulsheed." + SO_END},
]}

# ======================= A: English =======================
xa = {"issue": "Issue 18 · Sept 2026", "short": "World · Aadan-Badiic", "url": UA, "pages": [
 {"kicker": "World · Geopolitics · Part 1",
  "title": "The Rising East and the Setting West",
  "blocks": [
   {"stats": [["20 yrs", "of growing fragmentation in the world order"], ["21st", "century: when the shift sped up"], ["1938", "the year the phrase was coined"]]},
   {"h2": "The argument in brief"},
   {"cards": [["Power is moving", "Global power is shifting from the Atlantic West to East Asia and Eurasia."],
              ["China and Russia", "China's economic growth and Russia's religious and national revival drove it."],
              ["The war in Ukraine", "The author expects it to speed the shift up further."],
              ["The Islamic world", "The key question: what does this change mean for it, and what can it do?"]]},
   {"h2": "Where the name comes from"},
   {"timeline": [
     ["1885", "Ahmad Hasan al-Zayyat is born", "An Egyptian writer, one of modern Arabic's great stylists."],
     ["1938", "An article defending Palestine", "He wrote that East and West met there under Umar and under Saladin."],
     ["Today", "Old phrase, new meaning", "\"East\" here means East Asia, above all China, not the Islamic East.", True]]}],
  "caption": "Is global power moving from the West to East Asia? Aadan-Badiic starts a series summarising Mohamed El-Mokhtar Shinqiti's study: China's growth, Russia's revival and the Ukraine war are speeding up the shift." + EN_END},
 {"kicker": "Theories · Land and sea",
  "title": "The age-old contest: land powers versus sea powers",
  "blocks": [
   {"vs": {"left": {"label": "Land powers (East)", "color": "blue", "points": ["China's economic rise", "Putin's Russia recovering", "Ready to fill the vacuum"]},
           "right": {"label": "Sea powers (West)", "color": "red", "points": ["The US and Europe", "Long held sole influence", "Influence now declining"]}}},
   {"h2": "Russia: from confusion to comeback"},
   {"chips": ["Mikhail Gorbachev (1931–2022)", "Boris Yeltsin (1931–2009)", "Vladimir Putin: a strategic return"]},
   {"h2": "Three camps of scholars"},
   {"cards": [["Asian enthusiasts", "Eager to see an Asian state rise with a new civilisation."],
              ["Worried Westerners", "Like John Mearsheimer, warning of China's \"gathering storm\"."],
              ["The neutral camp", "Seeking new foundations for global coexistence."],
              ["What they all agree on", "Asia's rise and China's move to the front rank are inevitable."]]},
   {"quote": "The eternal geopolitical duality.", "who": "Alexander Dugin, Russian philosopher (as cited in the article)"}],
  "caption": "China's rise and Russia's revival are the latest round of the old contest between land and sea powers. Scholars split three ways, but all agree Asia's rise is inevitable." + EN_END},
 {"kicker": "Method · The Islamic world · Conclusion",
  "title": "The Islamic world: bystander or active player?",
  "blocks": [
   {"table": {"head": ["Thinker", "The idea", "What it means"], "colors": ["navy", "blue", "green"], "rows": [
     ["Jamal Hamdan (1928–1993)", "Geopolitics places the state within its natural setting", "Geography is the permanent base of statehood"],
     ["Nicholas Spykman (1893–1943)", "Ministers change, even dictators die, but mountains stay", "Geography outlasts politicians"],
     ["Malek Bennabi", "The Islamic world must know the world, know itself and make itself known", "A need seen more than 70 years ago"]]}},
   {"card": ["Where the Islamic world sits", "Neither East nor West: a region between the two, a civilisation with its own features. Later parts will explain this in detail."], "n": "!"},
   {"chips": ["The West: clinging to its old influence even as it weakens", "The East: eager to fill the strategic vacuum and inherit that influence"]},
   {"questions": ["How can the Islamic world move beyond being a victim that only reacts?", "What opportunities does this shift open up?"]},
   {"author": AA_EN}],
  "caption": "The study uses geopolitics as its method. Its conclusion: the Islamic world must understand the new balance of power so it can move from victim to active shaper of global change." + EN_END},
]}

# ======================= B: English =======================
xb = {"issue": "Issue 18 · Sept 2026", "short": "Society · Caasha Geele Diiriye", "url": UB, "pages": [
 {"kicker": "Society · Peace and justice",
  "title": "Clan revenge feuds: what they are and why they happen",
  "blocks": [
   {"card": ["What is an \"aano\" feud?", "An unresolved dispute between two clans or families that reaches the point where the victim's side hunts the killer's family, not just the person who killed."], "n": "?"},
   {"stats": [["9", "causes that keep feuds burning"], ["6", "obstacles facing governments"], ["6", "proposals to reduce them"]]},
   {"h2": "How a wrongful revenge unfolds"},
   {"timeline": [
     ["1", "Someone is killed", "The killer's clan often shelters him."],
     ["2", "Revenge on an innocent person", "The most prominent member of the killer's family is targeted."],
     ["3", "An endless chain", "Misapplied retribution multiplies killings of innocent people.", True]]},
   {"h2": "What does the faith say?"},
   {"cards": [["All lives are equal", "Rich, leader or poor: no life is worth more than another."],
              ["Retribution: the killer only", "Unless both sides agree on blood money, only the killer faces justice."],
              ["Excess is a crime", "Revenge beyond the original harm is itself a new crime."],
              ["Ignorance and custom", "Killing innocents in revenge comes from ignorance and old custom."]]}],
  "caption": "In a clan feud, the victim's side often targets an innocent member of the killer's family. Caasha Geele Diiriye notes that Islam treats all lives as equal and limits retribution to the killer alone." + EN_END},
 {"kicker": "Causes · Religious and traditional leaders",
  "title": "What fuels feuds, and why the peacemakers grew weak",
  "blocks": [
   {"h2": "The main causes"},
   {"cards": [["Fear of looking weak", "The victim's family fears being seen as unable to avenge."],
              ["Sheltering killers", "Clans refuse to hand killers over to show strength; some send them abroad."],
              ["No retribution pact", "No agreement between clans and the state to arrest killers."],
              ["Weak governments", "Federal and state governments cannot arrest every killer."],
              ["Clan size", "Larger clans see handing over their killer as humiliation."],
              ["Young men", "Drug habits, guns at hand and unemployment make killing easy."]]},
   {"h2": "Why did religious and traditional leaders weaken?"},
   {"chips": ["Elders lost authority inside the clan: politics and urban life", "Some clans see the killer as the clan's hero", "Some leaders of big clans shy away from a general peace pact"]},
   {"quote": "For most clans, clan loyalty outweighs practising the faith.", "who": "One of the causes the article lists (summary)"}],
  "caption": "Why do clan feuds keep going? Fear of looking weak, clans sheltering killers, weak governments, and young men with guns and no jobs. Elders and religious leaders have also lost their grip." + EN_END},
 {"kicker": "The state · Solutions · Conclusion",
  "title": "How can clan revenge feuds be reduced?",
  "blocks": [
   {"table": {"head": ["Obstacle for the state", "Proposed remedy"], "colors": ["red", "green"], "rows": [
     ["Clans as well armed as the state", "A full agreement letting the state bring killers to justice"],
     ["No state–clan agreement", "A retribution pact signed by all clans in each administration"],
     ["Not enough forces or disarmament", "Clan chiefs, peace elders and scholars leading the way"],
     ["Weak reconciliation, no extradition", "Pacts between regions to hand suspects back"]]}},
   {"card": ["Awareness", "Scholars, civil society and intellectuals should raise awareness and help the state and traditional leaders work together."], "n": "✓"},
   {"chips": ["Full end: only when federal and state governments work together", "Until then: every administration can apply these steps"]},
   {"note": "The author's disclaimer: this is her view, not a complete solution; everyone must help stop the feuds."},
   {"author": AB_EN}],
  "caption": "Feuds won't fully end until federal and state governments work together, the author argues. Until then: retribution pacts, arresting and trying killers, extradition between regions, and awareness." + EN_END},
]}

for obj, sub in [(fa, "fb-big/a"), (fb, "fb-big/b"), (xa, "x-big/a"), (xb, "x-big/b")]:
    os.makedirs(os.path.join(D, sub), exist_ok=True)
    json.dump(obj, open(os.path.join(D, sub, "big.json"), "w"), ensure_ascii=False, indent=1)
    for p in obj["pages"]:
        c = p["caption"]
        if sub.startswith("x"):
            print(sub, len(c)); assert len(c) <= 270, sub
        assert "http" not in c and "maragmagazine" not in c and "link" not in c.lower(), sub
