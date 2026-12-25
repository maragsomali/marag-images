import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/dal-qalaad-iyo-da-yarta-soomaaliyeed-dugulka-soomaali-baad-mooddaa-misna-waa-duul-kale-qay"
UB = "https://maragmagazine.so/falanqayn-daacish-iyo-al-shabaab-sidee-ayay-xeeladahoodu-isu-beddelayaan"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka18aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"
AA_SO = {"initials": "CM", "name": "Cabdiweli Axmed Muumin", "bio": "Qoraa Soomaaliyeed oo caan ku ah maqaallada iyo faallooyinka joornaallada iyo majalladaha aqooneed; wuxuu ka qoraa arrimaha bulshada, barbaarinta faca cusub iyo saamaynta isbeddellada bulsho iyo kuwa dibadeed."}
AA_EN = {"initials": "CM", "name": "Cabdiweli Axmed Muumin", "bio": "Somali writer known for his essays and commentary in the country's academic journals and magazines; he writes on society, raising the new generation, and the impact of social and outside change."}
AB_SO = {"initials": "MF", "name": "Mustafe Cismaan Faarax", "bio": "Cilmi-baare amni, falanqeeye siyaasadeed iyo khabiir arrimaha Geeska Afrika; Ku-xigeenka Agaasimaha iyo Madaxa Hawlgallada machadka Balqiis Insights. Wuxuu haystaa shahaadada koowaad ee Sharciga Caalamiga ah."}
AB_EN = {"initials": "MF", "name": "Mustafe Cismaan Faarax", "bio": "Security researcher, political analyst and Horn of Africa specialist; Deputy Director and Head of Operations at the Balqiis Insights research institute. He holds a degree in international law."}

# ======================= A: Somali =======================
fa = {"issue": "Caddadka 18aad · Sept 2026", "short": "Dhaqan · Cabdiweli Axmed Muumin", "url": UA, "pages": [
 {"kicker": "Dhaqanka & Deegaanka · Qaybtii 3aad",
  "title": "Dal qalaad iyo da'yarta Soomaaliyeed: dugulka iyo duulka",
  "blocks": [
   {"stats": [["3aad", "qaybta taxanaha: ubucda qoraalka"], ["1901", "Charles Eliot oo madax ka ah xafiiska gumeysiga Bariga Afrika"], ["~100", "sano oo uu socday dagaalka qorsheysan"]]},
   {"card": ["Ujeeddada qaybtan", "Qaybihii hore waxay ahaayeen gogoldhig: jabkii, qaxii iyo sidii Soomaalidu u gaartay dalalka shisheeye. Hadda qoraagu wuxuu gudagelayaa ubucda: waayaha dhallinyarada Soomaaliyeed ee qurbaha."], "n": "?"},
   {"h2": "Milicsi taariikheed: gumeysiga iyo Soomaalida"},
   {"timeline": [
     ["1901", "Charles Eliot", "Madaxii xafiiska gumeysiga Bariga Afrika, oo Soomaaliya ka mid ahayd; nin aqoon u lahaa dhaqanka, afka iyo diinta dadyowga."],
     ["1905", "The East Africa Protectorate", "Buuggiisa caanka ah oo uu kaga taliyey in Soomaalida lagu hafiyo dhaldhalaalka ilbaxnimada maadiga ah."],
     ["Natiijo", "Hayin biyo-ma-daadshe ah", "Qorshuhu wuxuu ahaa: marka ay qabatimaan oo u baahdaan, waa la maamuli karaa.", True]]},
   {"quote": "Soo jiidashada ilbaxnimadu aad bay ugu weyn tahay iyaga, sarraynteenna dhinacaasna lama dooddo; natiijadu shaki ma leh.", "who": "Charles Eliot, 1905 (turjumaad kooban)"}],
  "caption": "🌍 Muxuu qorshaha gumeysigu ka lahaa Soomaalida? Qaybtii 3aad ee taxanaha \"Dal qalaad iyo da'yarta Soomaaliyeed\", Cabdiweli Axmed Muumin wuxuu ku galayaa ubucda qoraalkiisa: waayaha dhallinyarada Soomaaliyeed ee qurbaha.\n\nWuxuu dib u milicsanayaa Charles Eliot, madaxii xafiiska gumeysiga Bariga Afrika 1901, oo buuggiisa 1905 \"The East Africa Protectorate\" ku qoray in soo jiidashada ilbaxnimada maadiga ah ay Soomaalida ka adkaan doonto.\n\nQoraagu wuxuu leeyahay: talada Eliot waxay ahayd in reer miyiga lagu hafiyo dhaldhalaalka magaalada, si markii ay qabatimaan loo maamulo." + SO_END},
 {"kicker": "Ilbaxnimada Galbeedka · Culimada · Suugaanta",
  "title": "Culimada iyo Sayidka: digniintii ilbaxnimada maadiga ah",
  "blocks": [
   {"h2": "Culimada iyo aqoonyahannada ka digay"},
   {"cards": [["Maryan Jamiila", "Waxay qortay sidii dadyowgii Ingiriiska soo galay 1900-meeyadii ugu hafteen dhaldhalaalka, una lumiyeen diintooda iyo dhaqankooda."],
              ["Culimada Carabta", "Sh. Mustafa As-Sibaaci, Mustafa Ar-Raajici iyo Sayid Qudub."],
              ["Culimada Hindiya", "Sh. Abul-Xasan An-Nadwi, gabayaa Maxamed Iqbaal iyo Sh. Al-Mawduudi."],
              ["Yurubiyaan islaamay", "Maxamed Asad iyo Maryan Jamiila oo buugaag dhaxal-gal ah ka qoray."]]},
   {"h2": "Halgankii suugaanta ee Sayid Maxamed"},
   {"quote": "Dirhankuu idiin qubahayaad, dib u go'aysaane", "who": "Sayid Maxamed Cabdulle Xasan"},
   {"vs": {"left": {"label": "Charles Eliot (gumeystaha)", "color": "red", "points": ["Soomaalidu waa reer miyi", "Dhaldhalaalka ayaa jiidan doona", "Haddii ay qabatimaan, waa la maamulayaa"]},
           "right": {"label": "Sayidka (difaaca)", "color": "green", "points": ["Lacagta gaalka ka digtoonaada", "Macaanku waa sun dib u timaada", "Da'yarta: waayeelkiinnii wuu gabay"]}}}],
  "caption": "📚 Culimada Islaamka ee qarnigii 20aad aad bay uga digeen saamaynta ilbaxnimada maadiga ah ee Galbeedka: Maryan Jamiila, Mustafa As-Sibaaci, Sayid Qudub, Abul-Xasan An-Nadwi, Maxamed Iqbaal, Al-Mawduudi iyo Maxamed Asad.\n\nMaryan Jamiila waxay qortay sidii dadyowgii Ingiriiska soo galay 1900-meeyadii ay ugu lumiyeen diintooda iyo dhaqankooda.\n\nSoomaalida dhexdeeda, Sayid Maxamed Cabdulle Xasan wuxuu suugaantiisa ku dagaalay. Qoraagu wuxuu arkaa in Sayidku si toos ah ugu jawaabay fikradda Eliot: lacagta gumeystuhu qubaa hadda way macaan tahay, dabadeed waa la go'i doonaa." + SO_END},
 {"kicker": "Wejiyada dagaalka · Hayaan · Gunaanad",
  "title": "Hayaan baas iyo hoy qalaad: maxay Soomaalidu ku kulantay Yurub?",
  "blocks": [
   {"timeline": [
     ["1", "Kala-daadin iyo xeelad", "Wejigii ugu horreeyay ee dagaalka gumeystaha."],
     ["2", "Waran iyo is-bareerid", "Dagaal iyo waxyeello ay Soomaalidu isku geysato."],
     ["1960", "Maamul la dhaxlay", "Koox yar oo gumeystuhu tababaray ayaa hoggaamisay."],
     ["1991", "Burburkii iyo kala-qaybinta", "Kooxo is-hayay oo dhallinyarada ku qulaamiya erayo kala-fogeyn ah.", True]]},
   {"table": {"head": ["Soomaalida", "Waxay u tageen", "Natiijada"], "colors": ["navy", "blue", "red"], "rows": [
     ["Muslim", "Bulsho diimo kale haysata ama aan diin lahayn", "Khatar dhinaca diinta"],
     ["Afrikaan madow", "Yurub cad oo taariikh addoonsi leh", "Kala-fogaansho bulsheed"],
     ["Reer miyi", "Heerka ugu sarreeya ee ilbaxnimada maadiga", "Indho-sarcaad"],
     ["Afka gumeysiga ma yaqaanin", "Dalal ay magan galeen", "Falgal adag"]]}},
   {"chips": ["Qoysas yar oo dhammaystiran", "Carruur la socotay waalid aan dhalin", "Deegaan ku salaysan kala-sarrayn dhaqaale"]},
   {"author": AA_SO}],
  "caption": "🧳 Qoraagu wuxuu sharxayaa wejiyada dagaalka qorsheysan ee muddo boqol sano ah: kala-daadin iyo xeelad, is-bareerid, maamulkii la dhaxlay 1960-meeyadii, ilaa burburkii 1991.\n\nKadibna wuxuu eegayaa waxa Soomaalidu kula kulantay Yurub: dad Muslim ah oo u tagay bulsho diimo kale haysata, Afrikaan madow oo u tagay Yurub, reer miyi la kulmay heerka ugu sarreeya ee ilbaxnimada maadiga, iyo inta badan dad aan aqoon afka dalka. Qoysas yar ayaa dhammaystirnaa, carruur badanna waxay la socdeen waalid aan dhalin.\n\nQaybta xigta: sida Yurub u aragtay Soomaalida iyo meelaha laga dejiyey." + SO_END},
]}

# ======================= B: Somali =======================
fb = {"issue": "Caddadka 18aad · Sept 2026", "short": "Amni · Mustafe Cismaan Faarax", "url": UB, "pages": [
 {"kicker": "Siyaasad · Falanqayn amni",
  "title": "Daacish iyo Al-Shabaab: sidee ay xeeladahoodu isu beddelayaan?",
  "blocks": [
   {"card": ["Warbixinta Qaramada Midoobay", "Laba isbeddel: Daacish-Soomaaliya si weyn ayaa loo wiiqay, Al-Shabaab-na waxay beddelaysaa qaabka hawlgalladeeda. Nuxurku ma aha in la jebiyey, ee waa in cadaadisku ku qasbay inay is beddelaan."], "n": "!"},
   {"stats": [["150–250", "dagaalyahan Daacish ah oo hadda la qiyaasay"], ["900–1,500", "qiyaastii hore ee dagaalyahannada"], ["31 Dis", "2026: dhammaadka muddada AUSSOM"]]},
   {"h2": "Daacish-Soomaaliya: hoos u dhac, balse aan dhammaan"},
   {"timeline": [
     ["2025", "Hawlgalka Hilaac", "Puntland oo qabsatay saldhigyo, bakhaarro hub iyo marinno sahay, iyadoo taageero cir ah ka helaysa saaxiibo caalami ah."],
     ["Kadib", "Xeelad cusub", "Daacish oo ka fogaatay dagaal fool-ka-fool ah: miinooyin, gaadmo iyo weerarro yaryar."],
     ["2026", "Isku day soo laabasho", "Markii hawlgalladu yaraadeen: Cal-Miskaad, Togga Jaceel iyo buuraha Golis.", True]]},
   {"chips": ["Inta badan: buuraha Cal-Miskaad, gobolka Bari", "Dagaalyahanno ajnabi ah oo yaraaday"]},
   {"card": ["Maxay Daacish u baahan tahay?", "Uma baahna inay dagaal toos ah ku guulaysato: meelaha dowladdu ka maqan tahay, cabsi, xirid waddooyin iyo weerarro kooban ayaa ku filan."], "n": "?"}],
  "caption": "🛡️ Warbixin cusub oo Qaramada Midoobay ayaa muujinaysa laba isbeddel oo Soomaaliya ka socda: Daacish-Soomaaliya si weyn ayaa loo wiiqay, Al-Shabaab-na waxay beddelaysaa qaabka hawlgalladeeda.\n\nDagaalyahannada Daacish waxaa hadda lagu qiyaasaa 150–250, halkii hore loo malaynayey 900–1,500. Sababta: hawlgalka Hilaac ee Puntland bilowgii 2025, oo lagu qabsaday saldhigyo, bakhaarro hub iyo marinno sahay.\n\nHase yeeshee, markii hawlgalladu yaraadeen horraantii 2026, Daacish waxay isku dayday inay ku soo laabato Cal-Miskaad, Togga Jaceel iyo buuraha Golis. Mustafe Cismaan Faarax ayaa falanqaynaya." + SO_END},
 {"kicker": "Dhaqaalaha · Al-Shabaab · Xiriirada dibadda",
  "title": "Al-Shabaab: weerarro yar, awood weli jirta",
  "blocks": [
   {"h2": "Daacish: dhaqaale wiiqmay, shabakad aan burburin"},
   {"chips": ["Doorkeedii shabakadda Daacish waa lumay", "Lacagta ay u diri jirtay faracyada Afrika waa yaraatay", "Weli waxay baad ka qaaddaa qaar ka mid ah ganacsatada Bari"]},
   {"h2": "Saddexda awoodood ee Al-Shabaab weli haysato"},
   {"cards": [["Dhaqaale", "Dakhligu wuu dhacay, gaar ahaan Muqdisho, balse xitaa qiyaasta hoose waxay maalgelin kartaa hawlgallo iyo hub."],
              ["Hoggaan", "Saraakiil qaraxyada iyo dhaqaalaha qaabilsanaa ayaa la dilay; boosaskooda si degdeg ah ayaa loo buuxiyey."],
              ["Shabakad dhuleed", "Koox ka weyn Daacish, dhul ahaan ka fidsan."],
              ["Weerarro yar = ?", "Kadib weerarradii badnaa ee 2025, way yaraadeen; tani ma aha hoos u dhac awoodeed, waa urursi."]]},
   {"card": ["Walaaca ugu weyn: Yemen", "Xubno Al-Shabaab ah ayaa u safray Yemen, halkaas oo ay xiriir iyo tababar ka heleen, iyadoo xiriirku la leeyahay Al-Qaacida Yemen iyo Xuutiyiinta."], "n": "⚠"},
   {"chips": ["Hub fog", "Madaafiic", "Ka-hortagga diyaaradaha aan duuliyaha lahayn", "Khatar ku ah ciidamada Soomaaliya iyo AUSSOM"]}],
  "caption": "⚠️ Al-Shabaab ma aha koox burburtay. Kadib weerarradii badnaa ee 2025, tirada weerarradu way yaraatay, gaar ahaan Muqdisho iyo hareeraheeda, balse falanqeeyuhu wuxuu sheegayaa in kooxuhu mararka qaar weerarrada yareeyaan si ay awood u urursadaan.\n\nKooxdu weli waxay leedahay dhaqaale, hoggaan iyo shabakad dhuleed oo ballaaran. Saraakiil sare oo la dilay ayaa si degdeg ah loo beddelay.\n\nArrinta ugu walaaca badan: xiriirka sii xoogaysanaya ee ay la leedahay Al-Qaacida Yemen iyo Xuutiyiinta. Haddii ay hesho aqoon hub fog, madaafiic iyo ka-hortagga diyaaradaha aan duuliyaha lahayn, khatarta ciidamada Soomaaliya iyo AUSSOM way kordhaysaa." + SO_END},
 {"kicker": "Is-barbardhig · Talooyin · Gunaanad",
  "title": "Laba kooxood, laba istaraatiijiyadood: maxaa Soomaaliya laga doonayaa?",
  "blocks": [
   {"table": {"head": ["", "Daacish-Soomaaliya", "Al-Shabaab"], "colors": ["navy", "blue", "red"], "rows": [
     ["Saldhigyada", "Inta badan waa laga qabsaday", "Dhul ballaaran ayay ku fidsan tahay"],
     ["Dhaqaalaha", "Wuu yaraaday", "Weli wuu badan yahay, wuu qarsoon yahay"],
     ["Hoggaanka", "Kan sare weli wuu nool yahay", "Si degdeg ah ayuu isu beddelaa"],
     ["Xeeladda", "Badbaado iyo dib-u-dhis", "Weerarro yar, xiriirro dibadeed"]]}},
   {"cards": [["Puntland", "Guusha militari ha ku xoojiso amni joogto ah, maamul rayid ah iyo adeegyo bulsho."],
              ["Dowladda Federaalka", "Daacish ha u aqoonsato khatar qaran, Puntland-na ha la yeelato iskaashi sirdoon, dhaqaale iyo amni."],
              ["Ka dhanka Al-Shabaab", "Hawlgal dhuleed, la-dagaallanka maalgelinta, ilaalinta xeebaha iyo dabagalka xiriirrada dibadda."],
              ["AUSSOM 31 Dis 2026", "Meelaha ciidamada laga saaro waa in loo diyaariyo qorshe amni iyo maamul."]]},
   {"author": AB_SO}],
  "caption": "🧭 Labada kooxood isku xaalad ma aha: Daacish waxaa laga qabsaday saldhigyadeedii, dhaqaalaheeduna wuu yaraaday, balse hoggaankeeda sare weli wuu nool yahay. Al-Shabaab waa ka weyn tahay, dhaqaale badan bay leedahay, waxayna awood u leedahay inay hoggaanka beddesho.\n\nTalooyinka: Puntland ha ku xoojiso guusha amni joogto ah iyo maamul rayid ah; dowladda federaalku ha u aqoonsato Daacish khatar qaran, ha la shaqayso Puntland; Al-Shabaab-na waxaa looga baahan yahay istaraatiijiyad isku xirta hawlgallada dhulka, maalgelinta iyo xeebaha. Muddada AUSSOM waxay dhammaanaysaa 31 Diseembar 2026." + SO_END},
]}

# ======================= A: English =======================
xa = {"issue": "Issue 18 · Sept 2026", "short": "Culture · Cabdiweli Axmed Muumin", "url": UA, "pages": [
 {"kicker": "Culture & Environment · Part 3",
  "title": "Foreign lands and Somali youth: familiar faces, a different people",
  "blocks": [
   {"stats": [["Part 3", "of the series: the heart of the argument"], ["1901", "Charles Eliot heads Britain's East Africa colonial office"], ["~100", "years of a planned campaign, the author says"]]},
   {"card": ["What this part is about", "Earlier parts set the scene: the collapse, the flight, and how Somalis reached foreign countries. Now the author turns to his core subject: the lives of young Somalis abroad."], "n": "?"},
   {"h2": "Looking back: colonialism and the Somalis"},
   {"timeline": [
     ["1901", "Charles Eliot", "Head of the colonial office for all East Africa, Somalia included; a man who knew peoples' cultures, languages and faiths."],
     ["1905", "The East Africa Protectorate", "His well-known book advised winning Somalis over with the glitter of material civilisation."],
     ["Result", "An easily led people", "The plan: once they grew used to it and came to need it, they could be governed.", True]]},
   {"quote": "The attractions of civilisation are so great for them, and our superiority in this respect so incontestable, that there can hardly be any doubt as to the result.", "who": "Charles Eliot, 1905, p. 122 (as cited)"}],
  "caption": "What did colonial planners expect of Somalis? In Part 3 of his series, Cabdiweli Axmed Muumin revisits Charles Eliot's 1905 book, which bet that Western material civilisation would win Somalis over." + EN_END},
 {"kicker": "Western civilisation · Scholars · Poetry",
  "title": "Scholars and the Sayyid: warnings about material civilisation",
  "blocks": [
   {"h2": "Scholars who sounded the alarm"},
   {"cards": [["Maryam Jameelah", "Wrote how groups arriving in Britain in the 1900s were dazzled and lost their faith and culture."],
              ["Arab scholars", "Sheikh Mustafa al-Siba'i, Mustafa al-Rafi'i and Sayyid Qutb."],
              ["South Asian scholars", "Abul Hasan Nadwi, the poet Muhammad Iqbal and Abul A'la Maududi."],
              ["European converts", "Muhammad Asad and Maryam Jameelah, who wrote lasting books."]]},
   {"h2": "The Sayyid's battle in verse"},
   {"quote": "The coins he showers on you, you will pay for later.", "who": "Sayyid Mohamed Abdullah Hassan (paraphrased translation)"},
   {"card": ["The author's reading", "The Sayyid warned those working for the colonisers: the gift tastes sweet now, but it is a poison they will feel later. He also told the young that their elders had failed them."], "n": "!"},
   {"vs": {"left": {"label": "Charles Eliot (coloniser)", "color": "red", "points": ["Somalis are pastoralists", "The glitter will win them", "Once hooked, they can be ruled"]},
           "right": {"label": "The Sayyid (resistance)", "color": "green", "points": ["Beware the coloniser's money", "Sweetness that turns to poison", "To the young: your elders failed"]}}}],
  "caption": "Muslim scholars from Maryam Jameelah to Sayyid Qutb and Muhammad Iqbal warned against Western materialism. Among Somalis, the author says, Sayyid Mohamed Abdullah Hassan answered Eliot in verse." + EN_END},
 {"kicker": "Phases · Exile · Conclusion",
  "title": "A hard journey to a foreign home: what Somalis met in Europe",
  "blocks": [
   {"timeline": [
     ["1", "Division and trickery", "The first phase of the colonial campaign."],
     ["2", "Spears and infighting", "War and harm Somalis inflicted on each other."],
     ["1960", "An inherited system", "A small elite trained by the coloniser took charge; poet Guhaad Cabdi-Gahayr warned of them."],
     ["1991", "Collapse and division", "Rival groups filling young minds with divisive slogans.", True]]},
   {"table": {"head": ["Somalis were", "They came to", "The effect"], "colors": ["navy", "blue", "red"], "rows": [
     ["Muslim", "Societies of other faiths or none", "A risk to faith"],
     ["Black Africans", "White Europe, with a history of slavery", "Social distance"],
     ["Pastoralists", "The peak of material civilisation", "Bewilderment"],
     ["Without colonial languages", "Their host countries", "Hard to integrate"]]}},
   {"chips": ["Few families arrived intact", "Many children came with non-parent guardians", "Neighbourhoods shaped by class and wealth"]},
   {"note": "Next part: how European society saw Somalis, and where in its big cities they were settled."},
   {"author": AA_EN}],
  "caption": "From 1960s rule by a colonial-trained elite to the 1991 collapse, then exile: Muslim, Black and pastoral Somalis arrived in Europe often without the language or intact families. Next: where they settled." + EN_END},
]}

# ======================= B: English =======================
xb = {"issue": "Issue 18 · Sept 2026", "short": "Security · Mustafe Cismaan Faarax", "url": UB, "pages": [
 {"kicker": "Politics · Security analysis",
  "title": "ISIS and Al-Shabaab: how are their tactics changing?",
  "blocks": [
   {"card": ["The UN report", "Two shifts: ISIS-Somalia has been badly weakened, and Al-Shabaab is changing how it operates. The point is not that they are defeated, but that pressure has forced them to adapt."], "n": "!"},
   {"stats": [["150–250", "ISIS fighters, the current UN estimate"], ["900–1,500", "the earlier estimate"], ["31 Dec", "2026: the AUSSOM mandate ends"]]},
   {"h2": "ISIS-Somalia: sharply down, not out"},
   {"timeline": [
     ["2025", "Operation Hilaac", "Puntland seized bases, arms depots and supply routes, with air support from international partners."],
     ["Then", "New tactics", "ISIS avoided head-on fighting: mines, ambushes and small attacks."],
     ["2026", "Attempts to return", "As operations slowed: Cal-Miskaad, Togga Jaceel and the Golis mountains.", True]]},
   {"chips": ["Mostly in the Cal-Miskaad mountains, Bari region", "Fewer foreign fighters joining"]},
   {"card": ["What does ISIS need?", "It need not win head-on battles: exploiting gaps where the state is absent, spreading fear, blocking roads and small attacks are enough."], "n": "?"}],
  "caption": "A UN report shows ISIS-Somalia down to 150–250 fighters (from 900–1,500) after Puntland's 2025 Operation Hilaac, while Al-Shabaab changes tactics. Mustafe Cismaan Faarax analyses." + EN_END},
 {"kicker": "Finances · Al-Shabaab · Foreign links",
  "title": "Al-Shabaab: fewer attacks, strength intact",
  "blocks": [
   {"h2": "ISIS: finances hit, network not destroyed"},
   {"chips": ["Lost much of its role in the global ISIS network", "Sends less money to other African affiliates", "Still extorts some traders in Bari"]},
   {"h2": "Al-Shabaab's three remaining strengths"},
   {"cards": [["Money", "Revenue fell, especially from Mogadishu, but even the low estimate can fund operations and weapons."],
              ["Leadership", "Senior explosives and finance officers were killed; their posts were quickly refilled."],
              ["Territorial network", "Far larger than ISIS and spread across more ground."],
              ["Fewer attacks = ?", "After many attacks in 2025 they fell; that may mean regrouping, not weakness."]]},
   {"card": ["The biggest worry: Yemen", "Al-Shabaab members have travelled to Yemen for contacts and training, as links grow with Al-Qaeda in Yemen and the Houthis."], "n": "⚠"},
   {"chips": ["Long-range weapons", "Artillery", "Counter-drone skills", "A threat to Somali forces and AUSSOM"]}],
  "caption": "Al-Shabaab's attacks fell after 2025, but it keeps money, leadership and territory. The biggest worry: growing ties with Al-Qaeda in Yemen and the Houthis, and the skills they could bring." + EN_END},
 {"kicker": "Comparison · Recommendations · Conclusion",
  "title": "Two groups, two strategies: what must Somalia do?",
  "blocks": [
   {"table": {"head": ["", "ISIS-Somalia", "Al-Shabaab"], "colors": ["navy", "blue", "red"], "rows": [
     ["Bases", "Most major bases lost", "Spread over wide territory"],
     ["Finances", "Sharply reduced", "Still large and well hidden"],
     ["Leadership", "Top leaders still alive", "Replaced quickly"],
     ["Strategy", "Survive and rebuild", "Fewer attacks, foreign links"]]}},
   {"cards": [["Puntland", "Lock in military gains with lasting security, civilian government and public services."],
              ["Federal government", "Treat ISIS as a national threat; cooperate with Puntland on intelligence, finance and security."],
              ["Against Al-Shabaab", "Combine ground operations, counter-financing, coastal security and tracking foreign links."],
              ["AUSSOM, 31 Dec 2026", "Areas troops leave need a clear security and governance plan."]]},
   {"quote": "Real success means never letting a group come back.", "who": "The analysis' conclusion (summary)"},
   {"author": AB_EN}],
  "caption": "ISIS is fighting to survive; Al-Shabaab is regrouping. With AUSSOM's mandate ending on 31 Dec 2026, the author urges lasting security and governance so the groups cannot return." + EN_END},
]}

for obj, sub in [(fa, "fb-big/a"), (fb, "fb-big/b"), (xa, "x-big/a"), (xb, "x-big/b")]:
    os.makedirs(os.path.join(D, sub), exist_ok=True)
    json.dump(obj, open(os.path.join(D, sub, "big.json"), "w"), ensure_ascii=False, indent=1)
    for p in obj["pages"]:
        c = p["caption"]
        if sub.startswith("x"):
            print(sub, len(c)); assert len(c) <= 270, sub
        assert "http" not in c and "maragmagazine" not in c and "link" not in c.lower(), sub
